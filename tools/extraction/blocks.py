# For each year: image positions per page, map to extracted image index (pdfimages order = xref appearance order per page)
import pymupdf,sys,json,subprocess,glob,os
from PIL import Image
y,f=sys.argv[1],sys.argv[2]
doc=pymupdf.open(f)
# pdfimages -list mapping page->list of (num, objid, type)
L=subprocess.run(['pdfimages','-list',f],capture_output=True,text=True).stdout.splitlines()[2:]
pl={}
for l in L:
  c=l.split()
  pl.setdefault(int(c[0]),[]).append((int(c[1]),int(c[10]),c[2]))
out=[]
for pi,page in enumerate(doc,1):
  W,H=page.rect.width,page.rect.height
  infos=page.get_image_info(xrefs=True)
  objs=[o for o in pl.get(pi,[]) if o[2]=='image']
  for inf in infos:
    x=inf['xref'];bb=inf['bbox']
    m=[o for o in objs if o[1]==x]
    if not m: continue
    num=m[0][0]
    area=(bb[2]-bb[0])*(bb[3]-bb[1])/(W*H)
    out.append(dict(page=pi,img=f'i-{num:03d}.png',bbox=[round(v/W,3) if i%2==0 else round(v/H,3) for i,v in enumerate(bb)],area=round(area,3)))
json.dump(out,open(f'{y}/imgpos.json','w'),indent=0)
print(y,len(out))
