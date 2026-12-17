import sys
from PIL import Image
y,p=sys.argv[1],int(sys.argv[2]); w=int(sys.argv[3]) if len(sys.argv)>3 else 1000
im=Image.open(f'{y}/pg/p-{p:02d}.png');im.thumbnail((w,w*2));im.save(f'/tmp/look_{y}_{p}.png')
