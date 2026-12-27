import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src'))
from kit import *
rn=random.Random(2)
s,c=surf()
c.set_source(grad(0,0,0,860,(0,(.92,.70,0)),(.28,(.55,.80,.10)),(.55,(.10,.80,.55)),(.8,(0,.55,.90)),(1,(0,.25,.95))));c.paint()
# sun
circ(c,1180,575,410);fill(c,(0,.10,1))
circ(c,1180,575,322);fill(c,(0,0,.62))
# streak clouds
for k in range(26):
    y=rn.uniform(60,700);x=rn.uniform(-200,W);l=rn.uniform(220,760);w=rn.uniform(5,20)*(1-y/1400)
    ribbon(c,[(x+l*i/30,y+sin(i*.35+k)*5) for i in range(31)],lambda t:w*sin(pi*t)**.7+.2)
    fill(c,(.62-.0006*y,.85,.12) if y<330 else (.0,.92,.55) if y<560 else (0,.62,.95))
# city skyline 
x=-10
while x<W:
    w=rn.uniform(26,86);h=rn.uniform(26,120)*(1+.7*sin(x*.004)**2);c.rectangle(x,842-h,w,h);fill(c,(.42,.86,.35));
    for i in range(int(w//11)):
        for j in range(int(h//15)):
            if rn.random()<.26:c.rectangle(x+4+i*11,842-h+6+j*15,5,7);fill(c,(0,.05,1))
    x+=w*rn.uniform(.8,1.05)
# train
c.rectangle(-20,760,1290,74);fill(c,(.34,1,.1))
c.rectangle(-20,826,1290,9);fill(c,(.8,1,0))
for k in range(9):
    x0=-60+k*148
    if x0>1150:break
    for j in range(3):
        c.rectangle(x0+10+j*44,775,34,27);fill(c,(0,.04,.9))
    c.rectangle(x0+141,760,3,70);fill(c,(.8,1,0))
poly(c,[(1200,760),(1262,760),(1290,800),(1296,835),(1200,835)]);fill(c,(.34,1,.1));poly(c,[(1236,772),(1258,772),(1276,800),(1236,800)]);fill(c,(0,.04,.9))
c.rectangle(0,834,W,20);fill(c,(.6,1,.1))
# embankment
smooth(c,[(-80,884),(400,874),(960,872),(1500,880),(2000,896),(2000,1200),(-80,1200)],True,.5);fill(c,(1,.72,0))
def gy(x):return 876+((x-900)/1000)**2*12
for k in range(520):
    x0=rn.uniform(-10,W);h=rn.uniform(10,30);yb=gy(x0)+rn.uniform(0,6);c.move_to(x0,yb+6);c.curve_to(x0,yb-h*.5,x0-4,yb-h*.8,x0-10,yb-h);stroke(c,(1,.72,0),rn.uniform(1.5,3))
for k in range(260):
    x0=rn.uniform(-10,W);yb=rn.uniform(920,1090);h=rn.uniform(14,34);c.move_to(x0,yb);c.curve_to(x0,yb-h*.5,x0-5,yb-h*.8,x0-12,yb-h);stroke(c,(.8,.95,.0) if rn.random()<.6 else (.55,.9,.3),rn.uniform(1.6,3))
# year posts
def post(x,txt):
    y=gy(x);c.rectangle(x-5,y+22,10,104);fill(c,(0,0,.15));c.rectangle(x-62,y+40,124,46);fill(c,(0,0,.15))
    c.select_font_face("Klee One",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(38);e=c.text_extents(txt);c.move_to(x-e[2]/2-e[0],y+77);fill_txt(txt)
def fill_txt(t):c.set_source_rgba(1,.72,0,1);c.show_text(t)
S=(1,.80,0)
for x,t in ((250,'1999'),(620,'2006'),(990,'2014'),(1395,'2026')):post(x,t)
# in-between echoes
for x,h,ph,kd in ((410,232,1.9,'kid'),(505,262,3.3,'teen'),(770,300,2.2,'teen'),(870,305,3.8,'teen'),(1150,318,2.0,'adult'),(1262,320,3.4,'adult')):
    t,tc=surf();runner(tc,x,gy(x)+4,h,ph,kd,col=(.0,1,.35),skin=(.0,1,.35),shirt=(.0,1,.35),lean=.24)
    c.set_source_surface(t);c.paint_with_alpha(.55)
runner(c,280,gy(280)+4,214,.35,'kid',col=S,skin=S,shirt=S,hat=(0,.95,1),lean=.22,look=.25)
runner(c,650,gy(650)+4,292,.55,'teen',col=S,skin=S,shirt=S,lean=.24,look=.2)
runner(c,1020,gy(1020)+4,314,.3,'teen',col=S,skin=S,shirt=S,lean=.24,bag=False,look=.2)
runner(c,1420,gy(1420)+4,330,.45,'adult',col=S,skin=S,shirt=S,lean=.28,reach=1,look=.35)
# wind + butterfly
for o,w0,a in ((-34,5,.1),(-8,8,0),(16,4,.25),(40,5,.05)):
    p=spline([(420,330+o*1.6),(760,250+o*1.4),(1100,330+o*1.1),(1400,330+o*.7),(1712,282+o*.2)],200)[int(a*200):];ribbon(c,p,lambda t:w0*sin(pi*min(1,t+.02))**.6+.3);fill(c,(0,.75,1))
butterfly(c,1735,262,132,yaw=-.35,pitch=-.5,roll=-.55,flap=.5,main=(0,1,1),edge=(1,.8,0),line=(1,.8,0),seed=5)
save(press(arr(s),('blue','pink','yellow')),'2_run.png')
