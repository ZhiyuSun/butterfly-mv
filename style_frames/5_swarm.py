import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src'))
from kit import *
rn=random.Random(11)
s,c=surf()  # blue pink yellow
VX,VY=960,470
c.set_source(rgrad(VX,VY,0,1050,(0,(0,.0,.25)),(.22,(0,.12,.85)),(.42,(0,.55,.80)),(.66,(.16,.85,.30)),(1,(.66,.75,0))));c.paint()
for k in range(40):   # cirrus rays
    a=rn.uniform(0,2*pi);r0=rn.uniform(150,420);r1=r0+rn.uniform(120,420);w=rn.uniform(4,15)
    p=[(VX+cos(a+.12*t)*(r0+(r1-r0)*t),VY+sin(a+.12*t)*(r0+(r1-r0)*t)*.8) for t in np.linspace(0,1,24)];ribbon(c,p,lambda t:w*sin(pi*t)**.7+.2);fill(c,(0,.0,.45) if r0<300 else (.0,.42,.75))
# towers in 3D looking straight up. camera at origin, up = +z ; project x/z
F=560
def pj(x,y,z):z=max(z,.08);return (VX+x/z*F,VY+y/z*F)
B=[]
rb=random.Random(21)
ring=[(-2.5,-1.7,1.35,1.1,2.9),(-.95,-1.9,1.0,.9,2.1),(.35,-1.85,1.05,.9,2.7),(1.6,-1.7,1.3,1.1,3.3),
      (-2.95,-.35,1.4,1.0,2.2),(1.85,-.35,1.3,1.0,2.1),(-2.6,.95,1.4,1.2,3.1),(1.65,1.0,1.4,1.2,2.6),(-.95,1.25,.95,.9,2.3),(.25,1.3,1.05,.9,2.9)]
FACES=[]
for i,(x,y,w,d,h) in enumerate(ring):
    x1,y1=x+w,y+d
    # visible walls are those facing the origin
    if x>0:FACES.append((i,(x,y),(x,y1),h,(.88,.22,0),(1,0)))
    if x1<0:FACES.append((i,(x1,y),(x1,y1),h,(.74,.10,0),(1,0)))
    if y>0:FACES.append((i,(x,y),(x1,y),h,(1,.55,0),(0,1)))
    if y1<0:FACES.append((i,(x,y1),(x1,y1),h,(.60,.0,0),(0,1)))
FACES.sort(key=lambda f:-hypot((f[1][0]+f[2][0])/2,(f[1][1]+f[2][1])/2))
Z0=.16
for i,a,b,h,col,_ in FACES:
    q=[pj(*a,Z0),pj(*b,Z0),pj(*b,h),pj(*a,h)];poly(c,q);fill(c,col)
    c.save();poly(c,q);c.clip()
    n=int(hypot(b[0]-a[0],b[1]-a[1])/.105);m=int(h/.13)
    for j in range(m):
        z0=.18+j*.13;z1=z0+.082
        if z1>h-.04:break
        for k in range(n):
            u0,u1=(k+.18)/n,(k+.82)/n;P=lambda u,z:pj(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,z)
            r=rb.random();cc=(0,.10,.95) if r<.46 else (.42,.25,.1) if r<.7 else tuple(v*.82 for v in col)
            poly(c,[P(u0,z0),P(u1,z0),P(u1,z1),P(u0,z1)]);fill(c,cc)
    c.restore();poly(c,[pj(*a,h),pj(*b,h)],False);stroke(c,(1,.8,0),3)
# the swarm: a widening spiral of paper butterflies rising
PAPERS=[((0,1,1),(0,.62,.9)),((0,1,.1),(0,.6,.05)),((0,.1,1),(0,.30,.95)),((0,0,0),(.22,0,0)),((.9,.1,0),(.5,.0,0)),((0,.55,1),(0,.9,1)),((.55,0,1),(.3,0,.8)),((.0,.45,.0),(0,.2,.0))]
SW=[]
for k in range(980):   # two rising arms
    q=rn.random()**1.25;z=.95+7.4*q;arm=rn.randrange(2);th=arm*pi+.15+z*.80+rn.gauss(0,.20)
    r=(.98 if z<2.6 else .98+.30*(z-2.6))*(1+rn.gauss(0,.11))
    X,Y=pj(cos(th)*r,sin(th)*r*.80,z);sc=.098*F/z*rn.uniform(.7,1.25)
    if -90<X<W+90 and -90<Y<H+90:SW.append((z,X,Y,sc,th+pi/2+rn.uniform(-.5,.5),rn.uniform(-1.05,1.05),rn.choice(PAPERS)))
for X,Y,sc,a,p in ((120,930,170,.5,0),(1800,180,150,2.2,1),(1745,985,130,-.6,2),(200,150,110,2.6,3),(560,1010,92,.2,5)):SW.append((.5,X,Y,sc,a,.5,PAPERS[p]))
SW.sort(key=lambda q:-q[0])
for z,X,Y,sc,a,fl,(p,q) in SW:
    if sc<34:mini(c,X,Y,sc,a,fl,p,q)
    else:butterfly(c,X,Y,sc*1.05,yaw=rn.uniform(-.5,.5),pitch=rn.uniform(-.7,-.1),roll=-a+pi/2,flap=rn.uniform(.15,.9),main=p,tones=[p,q,tuple(min(1,v*.7+(.18 if i==0 else 0)) for i,v in enumerate(p))],edge=(1,.7,0),line=(1,.6,0),seed=int(X))
# hero
f,fc=surf()
butterfly(fc,960,492,168,yaw=.20,pitch=-.46,roll=.16,flap=.40,main=(0,1,1),tones=[(0,.96,1),(0,.80,1),(.0,1,.62)],edge=(1,.9,0),line=(1,.9,0),seed=3,patch=(1,(0,0,0),(1,0,0),(0,0,.75)))
save(press(over(arr(s),arr(f)),('blue','pink','yellow')),'5_swarm.png')
