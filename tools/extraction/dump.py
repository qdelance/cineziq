import sys
from lib import *
y=int(sys.argv[1])
for f in films_from(y): print(f"{f['img']} p{blocks(y)[f['img']]['page']} | {f['t']} | {f['m'][:90]} | {f['w']} | {f['p'][:40]}")
