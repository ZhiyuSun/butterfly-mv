import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src'))
from kit import *
rn=random.Random(4)
s,c=surf()
# sky
c.set_source(grad(0,0,0,820,(0,(.97,0,0)),(.45,(.74,0,0)),(1,(.24,0,0))));c.paint()
# far small clouds
for cx,cy,sc in ((330,520,.55),(120,600,.4),(620,640,.42)):
    puffs(c,[(cx+dx*sc,cy+dy*sc,r*sc) for dx,dy,r in ((-190,30,60),(-110,-5,85),(0,-40,115),(110,-10,90),(200,28,62))],sh=(.16,0,0))
    c.rectangle(cx-280*sc,cy+38*sc,560*sc,60*sc);c.set_source(grad(0,cy+38*sc,0,cy+90*sc,(0,(0,0,0,0)),(1,(0,0,0,0))));c.fill()
# the big thunderhead
P=[]
cols=[(1180,210,118),(1300,150,130),(1440,130,140),(1575,185,120),(1090,330,110),(1235,300,150),(1405,280,165),(1570,310,150),(1700,300,105),(1010,470,120),(1140,450,150),(1310,430,175),(1490,440,175),(1660,450,150),(1790,470,120),(930,610,110),(1060,600,150),(1230,590,170),(1420,590,185),(1610,600,170),(1770,610,150),(1890,620,120),(840,700,90),(980,720,120),(1150,720,150),(1340,730,160),(1540,730,160),(1730,730,150),(1880,730,120)]
for x,y,r in cols:
    P.append((x,y,r))
    for k in range(3):
        a=rn.uniform(-pi*1.05,.05);P.append((x+cos(a)*r*.78,y+sin(a)*r*.72,r*rn.uniform(.30,.48)))
P.sort(key=lambda p:p[1]+p[2]*.3)
puffs(c,P,sh=(.36,.10,.12),sh2=(.17,.10,.25),lit=(0,.06,.22))
# horizon haze + town
c.rectangle(0,770,W,60);fill(c,(.20,.0,.0))
x=-20
while x<W+40:
    w=rn.uniform(38,110);h=rn.uniform(18,58);y0=832
    d=rn.choice((.52,.62,.45,.7))
    if rn.random()<.55: poly(c,[(x,y0),(x,y0-h),(x+w*.5,y0-h-w*.2),(x+w,y0-h),(x+w,y0)]);fill(c,(d,.75,.2))
    else: c.rectangle(x,y0-h*1.3,w,h*1.3);fill(c,(d,.0,.25))
    for k in range(int(w/14)):
        if rn.random()<.7:c.rectangle(x+6+k*13,y0-h*.62,6,8);fill(c,(.05,0,.8))
    x+=w*rn.uniform(.72,.98)
for k in range(26):
    tx=rn.uniform(0,W);circ(c,tx,828,rn.uniform(12,30));fill(c,(.82,0,.5))
# river strip
c.rectangle(0,822,W,40);fill(c,(.42,.0,.0))
for k in range(60):
    x0=rn.uniform(0,W);y0=rn.uniform(828,858);c.move_to(x0,y0);c.line_to(x0+rn.uniform(20,90),y0);stroke(c,(0,0,0),2.2)
# poles and wires
def pole(x,yb,h,w):
    c.rectangle(x-w/2,yb-h,w,h+90);fill(c,(1,0,0))
    for f,l in ((.94,.23),(.86,.18)):
        c.rectangle(x-h*l/2,yb-h*f,h*l,w*.7);fill(c,(1,0,0))
        for k in (-.46,-.22,.22,.46):c.rectangle(x+h*l*k-w*.2,yb-h*f-w*.8,w*.4,w*.9);fill(c,(1,0,0))
    c.rectangle(x+w*.5,yb-h*.74,w*1.6,h*.10);fill(c,(1,0,0))
PL=[(1858,1010,960,24),(1470,930,520,13),(1262,890,318,8.5),(1130,868,212,6),(1040,856,150,4.4)]
for f,l in ((.965,-.46),(.965,.46),(.885,-.46),(.885,.46),(.70,.1)):
    pts=[(1858+960*.23*l+560,1010-960*f*1.45)]+[(x+h*.23*l,yb-h*f) for x,yb,h,w in PL]
    for i in range(len(pts)-1):
        a,b=pts[i],pts[i+1];sag=abs(a[0]-b[0])*.10
        c.move_to(*a);c.curve_to(a[0]+(b[0]-a[0])*.33,a[1]+(b[1]-a[1])*.33+sag,a[0]+(b[0]-a[0])*.66,a[1]+(b[1]-a[1])*.66+sag,*b);stroke(c,(1,0,0),max(1.2,3.6-.75*i))
for p in PL[::-1]:pole(*p)
# levee
smooth(c,[(-60,846),(300,858),(760,888),(1200,940),(1700,1010),(2000,1060),(2000,1200),(-60,1200)],True,.6);fill(c,(.80,0,.55))
# path on top
poly(c,[(-60,862),(300,872),(760,902),(1200,952),(1700,1022),(2000,1070),(2000,1110),(1650,1062),(1150,992),(700,936),(300,904),(-60,892)]);fill(c,(.06,.0,.18))
for k in range(900):
    x0=rn.uniform(-20,W);yb=1090-rn.random()**1.3*150
    top=905+max(0,(x0-300))*.105
    if yb<top+24:continue
    h=rn.uniform(12,36);c.move_to(x0,yb);c.curve_to(x0+2,yb-h*.5,x0+6,yb-h*.8,x0+12+rn.uniform(-4,6),yb-h);stroke(c,rn.choice(((1,0,.5),(.5,0,.8),(1,0,.7))),rn.uniform(1.6,3.2))
# runner
hand=runner(c,600,926,262,.35,'kid',col=(1,0,0),skin=(.0,.62,.45),shirt=(0,0,0),hat=(.05,.95,.6),look=.35,reach=1,lean=.22)
# sunflowers: left ones already passed, right ones not yet
for i,(x,y,r) in enumerate(((60,830,84),(212,905,70),(352,968,56),(-10,985,66),(150,1030,60))):sunflower(c,x,y,r,rn.uniform(-.3,.3),i,stem=360)
for i,(x,y,r) in enumerate(((1255,1010,46),(1395,1000,58),(1560,1022,64),(1725,1040,56))):sunflower(c,x,y,r,rn.uniform(-.3,.3),20+i,stem=300)
world=arr(s).copy()
# wake
hx,hy=hand
path=spline([(-120,560),(60,690),(260,740),(470,690),(640,560),(760,420),(900,350),(1040,352),(1165,362)],360)
m=C.ImageSurface(C.FORMAT_A8,1920,1080);mc=C.Context(m);mc.set_source_rgba(1,1,1,1)
d=np.gradient(path,axis=0);nn=np.stack([-d[:,1],d[:,0]],1);nn/=np.linalg.norm(nn,axis=1,keepdims=True)
tt=np.linspace(0,1,len(path));spread=88*np.sin(np.clip(tt*.94+.06,0,1)*pi)**.7*(1-tt*.35)+4
RB=[(-1,.10,.90,4),(-.66,0,.96,9),(-.30,.22,.99,4),(.02,.04,1,10),(.36,.30,.98,4),(.62,0,.95,7),(1,.16,.86,3.5)]
def ribs(cc):
    for o,a,b,w0 in RB:
        i0,i1=int(a*359),int(b*359);q=path+nn*(o*spread)[:,None]
        ribbon(cc,q[i0:i1],lambda t:w0*sin(pi*min(1,t+.02))**.6+.4);cc.fill()
ribs(mc)
g=C.RadialGradient(120,1000,60,120,1000,560);g.add_color_stop_rgba(0,1,1,1,1);g.add_color_stop_rgba(.72,1,1,1,1);g.add_color_stop_rgba(1,1,1,1,0)
mc.set_source(g);mc.paint()
g=C.RadialGradient(600,820,60,600,820,250);g.add_color_stop_rgba(0,1,1,1,1);g.add_color_stop_rgba(.6,1,1,1,1);g.add_color_stop_rgba(1,1,1,1,0);mc.set_source(g);mc.paint()
m.flush();ma=np.frombuffer(m.get_data(),np.uint8).reshape(H,m.get_stride())[:,:W].copy()
# in the ribbons through the sky: thin blue, lay yellow+orange
rib=C.ImageSurface(C.FORMAT_A8,W,H);rc=C.Context(rib);rc.set_source_rgba(1,1,1,1);ribs(rc)
rib.flush();ra=np.frombuffer(rib.get_data(),np.uint8).reshape(H,rib.get_stride())[:,:W].astype(np.float32)/255
A=reveal(world,ma).astype(np.float32)
xx=np.arange(W)[None,:]/W
tgt=np.stack([np.full((H,W),235.)*np.ones(1),np.broadcast_to(255*np.clip((xx-.12)*1.9,0,.95),(H,W)),A[:,:,2]*.0],2)
ground=(np.arange(H)[:,None]<880).astype(np.float32)
k=(ra*ground)[:,:,None];A[:,:,:3]=A[:,:,:3]*(1-k)+tgt*k
A=A.astype(np.uint8)
f,fc=surf()
butterfly(fc,1190,335,196,yaw=-.45,pitch=-.55,roll=-.62,flap=.62,main=(0,1,.35),edge=(1,.6,0),seed=3)
save(press(over(A,arr(f)),('blue','orange','yellow')),'1_release.png')
