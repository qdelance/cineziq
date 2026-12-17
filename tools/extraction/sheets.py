import sys,glob
from PIL import Image,ImageDraw
y=sys.argv[1]
fs=sorted(glob.glob(f'{y}/pg/v-*.png'));ims=[Image.open(f).convert('RGB') for f in fs]
w=max(i.size[0] for i in ims);h=max(i.size[1] for i in ims);c=min(8,len(ims));r=(len(ims)+c-1)//c
S=Image.new('RGB',(w*c,h*r),'white')
for k,im in enumerate(ims):S.paste(im,((k%c)*w,(k//c)*h))
S.save(f'{y}/pages.png')
fs=[f for f in sorted(glob.glob(f'{y}/img/i-*.png'))]
keep=[]
for f in fs:
  im=Image.open(f)
  if im.mode in('L','1') and im.size[0]<400: continue
  if im.size[0]*im.size[1]<15000: continue
  keep.append(f)
c=8;r=(len(keep)+c-1)//c
S=Image.new('RGB',(c*200,r*150),'white');d=ImageDraw.Draw(S)
for k,f in enumerate(keep):
  im=Image.open(f).convert('RGB');im.thumbnail((195,125));x=(k%c)*200;yy=(k//c)*150
  S.paste(im,(x,yy));d.rectangle([x,yy+127,x+110,yy+147],fill='black');d.text((x+3,yy+131),f.split('/')[-1]+' '+str(Image.open(f).size[0]),fill='yellow')
S.save(f'{y}/imgs.png');print(y,len(keep))
