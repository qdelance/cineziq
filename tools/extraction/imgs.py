import sys,json
from lib import *
y=int(sys.argv[1]);B=blocks(y)
for p in json.load(open(f'{A}/{y}/imgpos.json')):
  if p['area']<0.02: continue
  b=B.get(p['img']);t=(b['text'].split('\n')[0][:40] if b and b['text'] else '')
  print(p['page'],p['img'],p['bbox'],p['area'],'|',t)
