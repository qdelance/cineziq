import json, sys, re, os, colorsys
from PIL import Image
from lib import norm, A

OUT = '/home/claude/archsite'
YEARS = [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]


def slug(s):
    s = norm(s)
    return s[:40] or 'x'


def accent(path):
    im = Image.open(path).convert('RGB').resize((60, 80))
    best, bs = (160, 40, 140), 0
    for r, g, b in im.getdata():
        h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        score = sat * (1 - abs(l - 0.45) * 2)
        if score > bs:
            bs, best = score, (r, g, b)
    r, g, b = best
    h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    l = min(max(l, 0.38), 0.5)
    r, g, b = colorsys.hls_to_rgb(h, l, min(1, sat))
    return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))


def conv(y, src, name, maxw=1000):
    os.makedirs(f'{OUT}/img/{y}', exist_ok=True)
    im = Image.open(f'{A}/{y}/img/{src}' if not src.startswith('/') else src)
    if im.mode in ('RGBA', 'LA'):
        bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1]); im = bg
    im = im.convert('RGB')
    if im.size[0] > maxw:
        im = im.resize((maxw, int(im.size[1] * maxw / im.size[0])))
    p = f'img/{y}/{name}.jpg'
    im.save(f'{OUT}/{p}', quality=84)
    return p


YNAV_CSS='<style>.yrs{background:#0b0b0f;color:#fff}.yrs .s{display:flex;gap:2px;max-width:1240px;margin:0 auto;padding:0 max(5vw,16px);overflow-x:auto;scrollbar-width:none;align-items:center}.yrs .h{font:700 18px Antonio,sans-serif;text-decoration:none;padding:12px 14px 12px 0;flex:none;color:#f6b321}.yrs a.y{flex:none;padding:12px 10px;font:600 15px Barlow,sans-serif;text-decoration:none;opacity:.7;color:#fff}.yrs a.y:hover{opacity:1}.yrs a[aria-current]{opacity:1;box-shadow:inset 0 -3px 0 #f6b321}</style>'
def yearnav(cur):
    ys=sorted(YEARS+[2026],reverse=True)
    links=''.join(f'<a class="y" href="{yy}.html"{" aria-current=page" if yy==cur else ""}>{yy}</a>' for yy in ys)
    return YNAV_CSS+'\n<nav class="yrs" aria-label="Éditions"><div class="s"><a class="h" href="index.html">Cinéziq · archives</a>'+links+'</div></nav><script>{const a=document.querySelector(".yrs [aria-current]");if(a){const s=a.parentElement;s.scrollLeft=a.offsetLeft-s.clientWidth/2+a.offsetWidth/2}}</script>'

def build(y):
    d = json.load(open(f'/home/claude/build/{y}.json'))
    # cover: rendered page 1 at good res
    cov = f'{A}/{y}/pg/p-01.png'
    d['cover'] = conv(y, cov, 'couverture', 900)
    ACC={2016:'#9c2a8c',2017:'#3d4fa3',2018:'#7a3d97',2019:'#c4601a',2020:'#23845a',2021:'#a8730c',2022:'#c0392b',2023:'#b8321f',2024:'#b86f00',2025:'#1a86b8'}
    d['accent'] = ACC.get(y) or accent(cov)
    used = set()
    for k in ('films', 'music'):
        for f in d.get(k, []):
            s = slug(f['t'])
            while s in used: s += 'b'
            used.add(s); f['id'] = s
            if f.get('img'):
                f['img'] = conv(y, f['img'], s)
    for x in d.get('extra_imgs', []):
        x['img'] = conv(y, x['img'], slug(x.get('alt', 'photo')))
    # link schedule rows to films / music (a row may cover several short films)
    idx = []
    for f in d.get('films', []) + d.get('music', []):
        full = norm(f['t']); short = norm(re.split(r'[:,]', f['t'])[0])
        idx.append((full, short if len(short) >= 5 else full, f['id']))
    for day in d.get('days', []):
        for r in day['rows']:
            n = norm(r[2])
            hits = [(n.find(full) if full in n else n.find(short), i) for full, short, i in idx if len(full) >= 4 and (full in n or short in n)]
            hits.sort()
            r.append(hits[0][1] if hits else None)
            r.append([i for _, i in hits])
    # film "when" from schedule when missing
    VN = {'ptg': 'Petit Théâtre de la Gare', 'cas': 'Cinéma Le Casino', 'cha': 'Chapiteau'}
    for f in d.get('films', []) + d.get('music', []):
        if f.get('w'):
            continue
        ws = [f"{day['d']} · {r[0]} · {VN.get(r[1], r[1])}" for day in d.get('days', []) for r in day['rows'] if f['id'] in r[4]]
        if ws:
            f['w'] = ' / '.join(ws)
    tpl = open('/home/claude/build/year.html').read()
    html = (tpl.replace('__YEARNAV__', yearnav(y)).replace('__COVER__', d['cover']).replace('__YEAR__', str(y)).replace('__ACC__', d['accent'])
            .replace('__DATA__', json.dumps(d, ensure_ascii=False).replace('</', '<\\/')))
    open(f'{OUT}/{y}.html', 'w').write(html)
    json.dump(dict(year=y,edition=d.get('edition'),dates=d.get('dates'),lead=d.get('lead'),cover=d['cover'],accent=d['accent'],films=len(d.get('films',[])),music=len(d.get('music',[])),covid=bool(d.get('covid')),cc=any(f.get('b')=='ciné-concert' for f in d.get('films',[]))),open(f'/home/claude/build/sum_{y}.json','w'),ensure_ascii=False)
    print(y, len(d.get('films', [])), 'films', len(d.get('music', [])), 'music', d['accent'])


if __name__ == '__main__':
    for y in sys.argv[1:]:
        build(int(y))
