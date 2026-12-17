import json,re,unicodedata
A='/home/claude/arch'
META=re.compile(r'^(Documentaire|Fiction|Film|Drame|Animation|Comédie|Biopic|Court|Réalis|Avec|avec|Durée|De |Un film|Musical|Ciné|Drame|Thriller|Western|Comedie|Moyen|Docu)',re.I)
WHEN=re.compile(r'^(lun|mar|mer|jeu|ven|sam|dim)(\.|di|credi|edi|anche)?\s+\d',re.I)
def clean(s):
    s=s.replace('|l ','Il ').replace('|l','Il').replace('||','Il').replace('|!','Il').replace('!l','Il').replace('’',"'")
    s=re.sub(r'(\w)-\n(\w)',r'\1\2',s)
    s=re.sub(r'\s*\n\s*',' ',s)
    s=re.sub(r' +',' ',s).strip()
    s=s.replace(' .','.').replace(' ,',',').replace("..","…" ) if False else s
    return s
def norm(s):
    s=unicodedata.normalize('NFD',s.lower());s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',s)
def blocks(y):
    return {b['img']:b for b in json.load(open(f'{A}/{y}/blocks.json'))}
def parse(text):
    L=[l.strip() for l in text.splitlines()]
    L=[l for l in L if l]
    if not L: return None
    title=L[0];meta=[];when=None;i=1
    def ismeta(i):
        l=L[i];prev=L[i-1] if i>1 else ''
        if META.match(l) or WHEN.match(l) or re.search(r'à pa\S* de \d+ ans',l): return True
        if i==1 and re.match(r"^[A-ZÀ-Ý' ,&-]{6,}$",l): return True
        if re.search(r'(Durée|\b\d ?h ?\d\d\b|\b\d+ ?mi?n\b|Réalis)',l) and len(l)<110: return True
        if i>1 and prev.rstrip().endswith((',','/','et')): return True
        if i>1 and i<6 and len(l)<25 and not l.endswith(('.','!','?')): return True
        return False
    while i<len(L) and ismeta(i):
        if WHEN.match(L[i]): when=L[i]
        elif meta and not META.match(L[i]) and not re.search(r'à pa\S* de \d+ ans',L[i]) and not re.match(r'^[A-ZÀ-Ý][a-zà-ÿ]+ ?:',L[i]): meta[-1]=meta[-1].rstrip()+' '+L[i]
        else: meta.append(L[i])
        i+=1
    rest=[]
    for l in L[i:]:
        letters=[c for c in l if c.isalpha()]
        if rest and (re.match(r"^[A-ZÀ-ÝŒ0-9'’ ,.:!?&-]{7,}",l) or (len(letters)>5 and sum(c.isupper() for c in letters)/len(letters)>0.8)): break
        rest.append(l)
    body='\n'.join(rest)
    # drop junk tail
    body=re.sub(r'\n.{0,3}$','',body)
    p=clean(body);n=None
    m=re.search(r'\s*\S{0,2}po\S{0,3} toute la famille\.?\s*$',p)
    if m: p=p[:m.start()];n='Pour toute la famille.'
    d=dict(t=title,m=' · '.join(meta),w=when,p=p)
    if n: d['n']=n
    return d
def page(y,p):
    return open(f'{A}/{y}/pg/p-{p:02d}.txt').read()
def between(y,p,a,b=None):
    t=page(y,p);i=t.find(a);assert i>=0,(y,p,a)
    j=t.find(b,i+len(a)) if b else len(t)
    assert j>=0,(y,p,b)
    return t[i+len(a):j]
def paras(t):
    out=[]
    for para in re.split(r'\n\s*\n',t):
        c=clean(para)
        if len(c)>2: out.append(c)
    return out
def films_from(y,pages=None,skip=(),rename={}):
    out=[]
    for img,b in blocks(y).items():
        if pages and b['page'] not in pages: continue
        if img in skip: continue
        f=parse(b['text'])
        if not f or len(f['p'])<60: continue
        f['img']=img
        if img in rename: f.update(rename[img])
        out.append(f)
    return out
GFIX=[('. .','.'),('.…','…'),('Durée :1','Durée : 1'),('Durée:','Durée :'),('réalisée par','réalisée par'),('parJoseph','par Joseph'),('Sam Neil!','Sam Neill'),('lawfeek','Tawfeek'),('AvecAlexander','Avec Alexander'),('...','…'),('7"° art','7ᵉ art'),('1°° ','1ʳᵉ '),('1° ','1ᵉʳ '),('swing.et','swing et'),('CINEZIO','CINEZIQ'),('Cinezigq','Cineziq'),(' ..','.'),('..','.'),(' ,',','),('|',''),('tranchaït','tranchait'),('souhaïitent','souhaitent'),('«','« '),('»',' »'),('«  ','« '),('  »',' »')]
def save(y,d,fix=()):
    s=json.dumps(d,ensure_ascii=False,indent=1)
    for a,b in list(GFIX)+list(fix): s=s.replace(a,b)
    open(f'/home/claude/build/{y}.json','w').write(s)

def seg(y,p,a,b=None):
    return a+between(y,p,a,b)

WHENB=re.compile(r'^(lun|mar|mer|jeu|ven|sam|dim)\.?\s?\d',re.I)
HDR=re.compile(r'(/|^(Réalis|réalis|avec|Avec|De |de |film accompagné|accompagné|intervenant|en présence|en partenariat|à pa\S* de)|^\(?\d{4}\)?.{0,12}$)',re.I)
def parseB(text):
    L=text.split('\n')
    L=[l.strip() for l in L]
    while L and not L[0]: L.pop(0)
    if not L: return None
    title=L[0].strip(' »+«|*'); i=1
    if re.match(r'^(Animation|Documentaire|Fiction|Film)\s*/',L[0]): title='';i=0
    hdr=[]
    def nxt(k):
        for x in L[k+1:]:
            if x: return x
        return ''
    while i<len(L):
        l=L[i]
        if not l: i+=1; continue
        if WHENB.match(l) or HDR.search(l) or (i==1 and re.match(r'^[a-zé]',l) and len(l)<25) or (hdr and len(l)<35 and (WHENB.match(nxt(i)) or HDR.search(nxt(i)))): hdr.append(l); i+=1; continue
        break
    if hdr and re.match(r'^[a-zé]',hdr[0]) and len(hdr[0])<25 and not HDR.search(hdr[0]): title+=' '+hdr.pop(0)
    meta=[];when=[];note=[]
    for l in hdr:
        if WHENB.match(l): when.append(re.sub(r'\s*\[\d+\]','',l))
        elif re.match(r'^(film )?(accompagné|intervenant|en présence|en partenariat)',l,re.I): note.append(l)
        elif meta and not re.match(r'^(Réalis|avec|Avec|Documentaire|Fiction|Animation|Film|à pa)',l,re.I): meta[-1]+=' '+l
        else: meta.append(l)
    body=[];cur=[]
    rest=L[i:]
    for k,l in enumerate(rest):
        nxt=rest[k+1] if k+1<len(rest) else ''
        if l and re.match(r'^(Animation|Documentaire|Fiction|Film|Court)[^\n]{0,25}/',nxt): break
        if re.match(r'^(Animation|Documentaire|Fiction)[^\n]{0,25}/',l): break
        if re.search(r'(BULLETIN|IÉSION|ADHÉSION|^NOM\b|^PRÉNOM)',l): break
        if re.match(r'^\W*\w?\s?Avertissement',l): note.append(' '.join(rest[k:k+4]));break
        if not l:
            if cur: body.append(' '.join(cur)); cur=[]
        else: cur.append(l)
    if cur: body.append(' '.join(cur))
    d=dict(t=title,m=' · '.join(meta),w=' / '.join(when) or None,p=[clean(b) for b in body if len(clean(b))>8])
    if note:
        n=clean(' '.join(note)); n=re.sub(r'^\W+','',n); d['n']=n[0].upper()+n[1:]
    return d
def films_fromB(y,keep):
    out=[]
    for img,b in blocks(y).items():
        if img not in keep: continue
        tx=b['text'];tl=tx.split('\n')
        if len(tl[0].strip())<4: tx='\n'.join(tl[1:])
        f=parseB(re.sub(r'^(.*),\n\s*\n',r'\1, ',tx,count=1)); f['img']=img
        if f['w']: f['w']=re.sub(r'\b1h00\b','11h00',f['w']); f['t']=keep[img]
        f['p']=[re.sub(r'\s*(\[.*|\(?\s*-?1[2468]\)?\s*\S{0,3}|[({]|\b[a-z]{1,2}|\s[A-ZÉ])$','',x) for x in f['p']]
        f['p']=[x for x in f['p'] if sum(c.isupper() for c in x)<0.3*max(1,sum(c.isalpha() for c in x)) and not re.search(r'(ibre mais nécessaire|participation\s*$|chèque|ASSOCIATION CINEZIQ)',x) and len(x)>8 and sum(c.isalpha() for c in x)>0.6*len(x)]
        for k,x in enumerate(f['p']):
            m=re.search(r'\s*\W?\w?\s?(Avertissement.*)$',x)
            if m: f['p'][k]=x[:m.start()]; f['n']=((f.get('n') or '')+' '+m.group(1)).strip()
        f['p']=[x for x in f['p'] if x]
        f['p']=[re.sub(r'(?<=[.!?…»"])[^.!?…»"]{0,30}[:;][^.!?…»"]{0,30}$','',x) for x in f['p']]
        if f.get('n'): f['n']=re.sub(r'^[.eE•]\s+','',re.sub(r'\s*\b[eE•]\s+(?=Avertissement)','. ',f['n']))
        f['m']=re.sub(r'\s*\[\d+\]','',f['m'])
        out.append(f)
    return out
