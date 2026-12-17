import json,sys,subprocess,hashlib,collections
from PIL import Image
y=sys.argv[1]
pos=json.load(open(f'{y}/imgpos.json'))
h=lambda p:hashlib.md5(open(f'{y}/img/{p}','rb').read()).hexdigest()
cnt=collections.Counter(h(p['img']) for p in pos)
res=[]
for p in pos:
  if cnt[h(p['img'])]>1 or p['area']<0.025: continue
  x0,y0,x1,y1=p['bbox']
  if x1-x0>0.95 and y1-y0>0.9: continue
  # next image below overlapping in x
  below=[q['bbox'][1] for q in pos if q['page']==p['page'] and q is not p and q['bbox'][1]>y1-0.01 and min(q['bbox'][2],x1)-max(q['bbox'][0],x0)>0.05 and q['area']>=0.01]
  yb=min(below+[0.96])
  pg=Image.open(f'{y}/pg/p-{p["page"]:02d}.png');W,H=pg.size
  box=(max(0,int((x0-0.01)*W)),int(y1*H),min(W,int((x1+0.01)*W)),int(yb*H))
  txt=''
  if box[3]-box[1]>40:
    pg.crop(box).save('/tmp/c_'+y+'.png')
    txt=subprocess.run(['tesseract','/tmp/c_'+y+'.png','-','-l','fra','--psm','6'],capture_output=True,text=True).stdout.strip()
  res.append(dict(page=p['page'],img=p['img'],bbox=p['bbox'],text=txt))
json.dump(res,open(f'{y}/blocks.json','w'),ensure_ascii=False,indent=1)
print(y,len(res))
