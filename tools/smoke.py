"""Draw 24 frames of every shot: catches errors and estimates the render time."""
import os,sys,time;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src'))
from film import *
tot=0
for i,x in enumerate(SC):
    a,b=bounds(i);N=24;t=time.time();worst=0
    for j in range(N):
        n=int(a+(b-1-a)*j/(N-1));t1=time.time()
        try:draw(i,n)
        except Exception as e:print('ERR',x[0],n,(n-a)/(b-a),repr(e));break
        worst=max(worst,time.time()-t1)
    d=(time.time()-t)/N;tot+=d*(b-a);print(f'{x[0]:9s} {b-a:4d}f {d*1000:5.0f}ms worst {worst*1000:4.0f}',flush=True)
print('total cpu min',tot/60)
