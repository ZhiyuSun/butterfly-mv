import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src'))
from kit import *
rn=random.Random(5)
s,c=surf()   # inks: blue, orange, night
c.set_source(grad(0,0,0,430,(0,(.95,0,.95)),(1,(.75,0,.55))));c.paint()
# far street : tower slabs with cold windows
for x,w,h in ((-20,210,420),(180,130,330),(300,170,400),(470,90,280),(560,120,350),(1240,120,340),(1350,150,410),(1500,110,300),(1600,180,420),(1770,180,390)):
    c.rectangle(x,430-h,w,h);fill(c,(.9,0,rn.choice((.75,.9,.6))))
    for i in range(int(w//18)):
        for j in range(int(h//22)):
            if rn.random()<.42:c.rectangle(x+7+i*18,430-h+9+j*22,10,11);fill(c,(rn.choice((.1,.35,.5)),0,0))
c.set_source(rgrad(900,430,20,620,(0,(.18,0,0,1)),(.35,(.35,0,0,.75)),(1,(.6,0,.3,0))));c.paint()
# ground
c.rectangle(0,430,W,H);c.set_source(grad(0,430,0,H,(0,(.55,0,.15)),(.25,(.8,0,.5)),(1,(1,0,.92))));c.fill()
vx,vy=900,430
def gp(X,Z):  # ground point: X metres, Z depth
    k=1/Z;return (vx+X*620*k,vy+400*k)
# crosswalk
for k in range(-9,10):
    a,b=k*.62,k*.62+.34;q=[gp(a,.60),gp(b,.60),gp(b,2.6),gp(a,2.6)];poly(c,q);fill(c,(.30,0,.0))
    c.save();poly(c,q);c.clip()
    for j in range(34):
        z=rn.uniform(.6,2.6);p=gp(rn.uniform(a,b),z);c.save();c.translate(*p);c.scale(1,.22);circ(c,0,0,rn.uniform(4,34)/z);c.restore();fill(c,(.72,0,.3))
    c.restore()
# reflections of the lit far street
for k in range(120):
    x=rn.uniform(300,1500);y=rn.uniform(440,640);l=rn.uniform(20,110);c.move_to(x,y);c.line_to(x+l*.0,y+l*.6);stroke(c,(.2,0,0,.6),rn.uniform(1.5,5))
# crowd passing with umbrellas
def person(x,z,sc,ph,dn):
    gx,gy=gp(x,z);h=700/z*sc
    col=(1,0,dn);hip=(gx,gy-h*.46)
    for q in (ph,ph+pi):
        a=.36*cos(q);kn=limb(hip,a,h*.23);an=limb(kn,a-.28*max(0,-sin(q))-.05,h*.23);capsule(c,hip,kn,h*.045,h*.036);fill(c,col);capsule(c,kn,an,h*.036,h*.026);fill(c,col);capsule(c,an,(an[0]+h*.05,an[1]),h*.02,h*.015);fill(c,col)
    smooth(c,[(gx-h*.095,gy-h*.79),(gx,gy-h*.805),(gx+h*.095,gy-h*.79),(gx+h*.085,gy-h*.38),(gx-h*.085,gy-h*.38)],True,.8);fill(c,col)
    circ(c,gx+h*.012,gy-h*.875,h*.060);fill(c,col)
    ux,uy=gx+h*.05,gy-h*.985;r=h*.33
    c.save();c.translate(ux,uy);c.rotate(rn.uniform(-.14,.10));c.move_to(-r,0);c.curve_to(-r*.8,-r*.62,r*.8,-r*.62,r,0)
    for i in range(4):
        x1=r-(i+1)*r/2;c.curve_to(x1+r*.36,-r*.12,x1+r*.14,-r*.12,x1,0)
    c.close_path();fill(c,(1,0,max(0,dn-.35)));c.move_to(0,-r*.46);c.line_to(0,h*.22);stroke(c,col,max(1.4,h*.008));c.restore()
    # reflection
    c.save();c.rectangle(gx-h*.14,gy+h*.01,h*.28,h*.42);c.set_source(grad(0,gy,0,gy+h*.42,(0,(1,0,dn*.9,.75)),(1,(1,0,dn,0))));c.fill();c.restore()
for x,z,dn,ph in ((-2.6,2.9,.45,.4),(-1.7,2.6,.55,1.7),(-.75,3.0,.4,2.9),(.35,2.8,.5,.9),(1.35,2.5,.6,2.2),(2.7,3.0,.4,.3),(-3.3,2.0,.85,2.4)):person(x,z,1,ph,dn)
# puddle
def blob(cx,cy,rx,ry,seed,n=14,j=.16):
    r=random.Random(seed);return [(cx+cos(2*pi*i/n)*rx*(1+r.uniform(-j,j)),cy+sin(2*pi*i/n)*ry*(1+r.uniform(-j,j))) for i in range(n)]
B=blob(660,872,560,150,3);smooth(c,B,True,1);fill(c,(.42,0,.08))
c.save();smooth(c,B,True,1);c.clip()
c.set_source(grad(0,720,0,1030,(0,(.75,0,.35)),(.5,(.45,0,.05)),(1,(.22,0,0))));c.paint()
for x,w in ((250,26),(330,60),(470,34),(860,52),(960,24),(1060,70)):c.rectangle(x,700,w,330);fill(c,(.82,0,.45,.6))
# ink bleeding out of the wings
for (cx,cy,rx,ry,d) in ((640,880,420,112,.16),(610,884,310,86,.34),(640,876,215,62,.62)):
    smooth(c,blob(cx,cy,rx,ry,int(rx),18,.13),True,1);fill(c,(max(0,.30-d*.4),d,0))
for k in range(9):
    a=rn.uniform(0,2*pi);l=rn.uniform(200,400);p=bez((640,878),(640+cos(a)*l*.4,878+sin(a)*l*.05),(640+cos(a+.4)*l*.8,878+sin(a+.4)*l*.24),(640+cos(a+.2)*l,878+sin(a+.2)*l*.27),40)
    ribbon(c,[tuple(q) for q in p],lambda t:13*(1-t)**.8+.6);fill(c,(0,.72,0))
c.restore();smooth(c,B,True,1);stroke(c,(.10,0,0),3)
# ripples
for x,y,r in ((380,850,46),(930,905,60),(820,800,30),(300,930,34),(1060,850,26),(560,975,42)):
    for q in (1,.58):c.save();c.translate(x,y);c.scale(1,.27);circ(c,0,0,r*q);c.restore();stroke(c,(.02,0,0),2.6)
# fallen butterfly, half open, wet
butterfly(c,640,848,190,yaw=.12,pitch=-1.02,roll=.42,flap=.34,flap2=.10,main=(0,1,0),edge=(1,.3,.4),line=(1,0,.4),seed=8,tones=[(0,1,0),(.10,.84,0),(.30,.72,0)])
# the shoes that stop
def shoe(x,y,sc,flip=1):
    c.save();c.translate(x-25,y+6);c.scale(1,.12);circ(c,0,0,215*sc);c.restore();fill(c,(1,0,.9))
    c.save();c.translate(x,y);c.scale(sc*flip,sc)
    c.move_to(-150,-150);c.curve_to(-156,-80,-160,-30,-150,0);c.line_to(120,0);c.curve_to(196,-2,206,-46,150,-66);c.curve_to(90,-80,30,-104,4,-158);c.close_path();fill(c,(1,0,1))
    c.rectangle(-152,-8,330,15);fill(c,(.55,0,.0))
    c.move_to(60,-60);c.curve_to(110,-50,150,-46,176,-36);stroke(c,(.35,0,0),5)
    for i in range(3):c.move_to(18+i*20,-118+i*15);c.line_to(44+i*20,-128+i*16);stroke(c,(.45,0,0),4)
    c.move_to(6,-154);c.curve_to(34,-104,92,-82,150,-68);c.curve_to(196,-50,200,-20,176,-3);stroke(c,(.12,0,0),4.5)
    c.move_to(-154,-2);c.line_to(178,-2);stroke(c,(.12,0,0),4)
    # trouser
    poly(c,[(-176,-1200),(70,-1200),(38,-138),(-60,-104),(-172,-128)]);fill(c,(1,0,.80));poly(c,[(-176,-1200),(-96,-1200),(-120,-118),(-172,-128)]);fill(c,(1,0,1))
    c.move_to(-20,-1200);c.line_to(-34,-128);stroke(c,(.75,0,.35),4);c.restore()
shoe(1668,950,.86,-1);shoe(1420,1008,.98,-1)
for x,y in ():
    c.save();c.translate(x-20,y);c.scale(1,.13);circ(c,0,0,250);c.restore();c.set_source(rgrad(x,y,0,260,(0,(1,0,1,.0)),(1,(1,0,1,0))));c.fill()
# rain : knocked-out paper
for k in range(420):
    d=rn.random();x=rn.uniform(-60,W+60);y=rn.uniform(-60,H);l=30+150*d*d;c.move_to(x,y);c.line_to(x-l*.12,y+l);stroke(c,(.12,0,0),.9+2.0*d*d)
for k in range(90):
    x=rn.uniform(0,W);y=rn.uniform(560,1070)
    for a in (-2.3,-1.57,-.8):c.move_to(x+cos(a)*4,y+sin(a)*3);c.line_to(x+cos(a)*13,y+sin(a)*12);stroke(c,(.10,0,0),1.8)
save(press(arr(s),('blue','orange','night')),'3_rain.png')
