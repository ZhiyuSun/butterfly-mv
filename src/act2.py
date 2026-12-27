from kit2 import *
import levee
from act1 import bigcloud
# ============ 0:57 over the sea ============
def sea_sc(s):
    S,c=surf();t=s.t;b=s.b;HY=470
    c.set_source(grad(0,0,0,HY,(0,(.92,0,0)),(1,(.18,0,0))));c.paint()
    circ(c,960,HY-60,150);fill(c,(0,.10,1));
    for k in range(20):
        a=-pi*(k+.5)/20+.05*sin(t*1.4);r0=185+16*(s.bi%2);poly(c,[(960+cos(a-.02)*r0,HY-60+sin(a-.02)*r0),(960+cos(a)*(420+60*(k%2)),HY-60+sin(a)*(420+60*(k%2))),(960+cos(a+.02)*r0,HY-60+sin(a+.02)*r0)]);fill(c,(0,.05,1))
    puffrow(c,HY-16,61,74,(.30,.10,.1),(0,.05,.2),(.12,.05,.2),x0=-100,x1=720);puffrow(c,HY-10,62,86,(.30,.10,.1),(0,.05,.2),(.12,.05,.2),x0=1200,x1=2100)
    c.rectangle(0,HY,W,H);c.set_source(grad(0,HY,0,H,(0,(.62,0,.55)),(.25,(.85,0,.25)),(1,(1,0,.0))));c.fill()
    # sun road
    r=random.Random(3)
    for k in range(120):
        z=((r.random()-t*.62)%1);z=z*z;y=HY+6+z*640;w=(30+z*300)*(.4+r.random());x=960+(r.random()-.5)*(120+z*620);c.move_to(x-w/2,y);c.line_to(x+w/2,y);stroke(c,(0,.05,1) if k%3 else (0,.75,1),2+z*13)
    # wave crests rushing at us
    for k in range(46):
        z=((k/46-t*.36)%1);zz=z**2.4;y=HY+4+zz*760;x0=((k*733)%1000)/1000*W*1.4-W*.2;x0=960+(x0-960)*(.35+zz*1.5);l=(50+zz*620)*(.7+.6*((k*37)%10)/10);am=2+zz*34
        P=[(x0-l/2+l*i/16,y-am*max(0,sin(i/16*pi*3+k))**1.5) for i in range(17)]
        poly(c,P+[(x0+l/2,y+am*.45),(x0-l/2,y+am*.45)]);fill(c,(0,0,0) if k%2 else (.30,0,.35))
    # the whale, bar 2
    u=(b-3.4)/5.2
    if 0<u<1:
        a=lerp(-1.05,.95,u);x=lerp(330,1500,u);y=HY+330-sin(u*pi)*560
        c.save();c.rectangle(0,-200,W,HY+200+230);c.clip();whale(c,x,y,330,a,col=(1,.12,0),belly=(.10,0,.05),rim=(.2,.7,.6));c.restore()
        r=random.Random(9)
        for k in range(70):
            e=r.uniform(0,.5);v=u-e
            if v<0:continue
            sx=(430 if e<.12 or k%2 else 1450);w=(v*2.4)%1
            if k%2 and u<.72:continue
            q=(u-(0 if not k%2 else .72))*3.4
            px=sx+r.uniform(-150,150)*(1+q);py=HY+225-r.uniform(90,520)*q+560*q*q
            if py<HY+260:circ(c,px,py,r.uniform(3,14));fill(c,(0,0,0) if k%3 else (0,.1,.9))
        for sx,on in ((430,u<.4),(1450,u>.68)):
            if on:
                for k in range(3):c.save();c.translate(sx,HY+232);c.scale(1,.16);circ(c,0,0,120+k*70+(u*400 if sx<900 else (u-.68)*700));c.restore();stroke(c,(0,0,0),5)
    # flying fish on the beat
    for q in range(16):
        v=(b-q)/1.9
        if 0<v<1:
            sd=1 if q%2 else -1;x=960+sd*(250+((q*97)%300)+v*260);y=870-sin(v*pi)*(230+((q*53)%120));a=-cos(v*pi)*.9*1
            c.save();c.translate(x,y);c.scale(sd,1);c.rotate(a);smooth(c,[(62,0),(20,-15),(-40,-7),(-70,-24),(-60,0),(-70,22),(-40,8),(20,13)],True,.9);fill(c,(0,.95,.35) if v>.3 else (.1,0,0));f=.4+.6*abs(sin(v*20))
            poly(c,[(16,-6),(-34,-70*f),(-14,-4)]);fill(c,(0,.1,1));circ(c,42,-3,4);fill(c,(1,0,0));c.restore()
    pos=lambda q:(960+250*sin(q*1.25+.2),520+78*sin(q*2.1)-20*sin(q*pi/BEAT*.5))
    x,y=pos(t)
    # wake blown towards the lens
    q=min(t+.5,1.5);P=[];
    for a in np.linspace(0,q,60):
        p=pos(t-a);k=1+a*a*1.5;P.append((960+(p[0]-960)*k,p[1]+a*160+a*a*330))
    wake(c,np.array(P[::-1]),150,2.0);c.save();c.translate(960+(x-960)*1.05,980);c.scale(1,.2);circ(c,0,0,120);c.restore();fill(c,(1,0,0,.8))
    hero(c,x,y,196,s.B,yaw=.25*sin(t*1.25+1.7),pitch=-.95,roll=.32*cos(t*1.25+.2)*-1,flap=.05+1.0*math.exp(-(s.B%1)*3))
    return arr(S),OY
# ============ 1:03 four seasons, one tree ============
def _tree(seed=4):
    r=random.Random(seed);seg=[];tips=[]
    def g(x,y,a,l,w,d):
        x2,y2=x+sin(a)*l,y-cos(a)*l;seg.append((x,y,x2,y2,w,w*.70))
        if d>=2:tips.append((x2,y2))
        if d<6:
            for k in range(2 if d else 3):g(x2,y2,a+(k-(.5 if d else 1))*r.uniform(.55,.95)+r.uniform(-.14,.14),l*r.uniform(.70,.84),w*.66,d+1)
    g(0,0,.02,170,44,0);return seg,tips
SEG,TIPS=_tree()
SEAS=[dict(n='夏',sky=((.92,0,0),(.25,0,.12)),hill=(.62,0,1),hill2=(.85,0,1),leaf=((.62,0,1),(.85,.0,1),(.35,0,1)),yr='2000'),
      dict(n='秋',sky=((.35,.35,.35),(.0,.35,.95)),hill=(.15,.75,1),hill2=(.4,.9,1),leaf=((0,.95,1),(0,.55,1),(.1,1,.9)),yr='2001'),
      dict(n='冬',sky=((.62,0,0),(.12,0,0)),hill=(0,0,0),hill2=(.16,0,0),leaf=None,yr='2002'),
      dict(n='春',sky=((.45,.12,0),(.0,.20,.05)),hill=(.35,0,.95),hill2=(.55,.1,.9),leaf=((0,.50,0),(0,.75,.0),(0,.22,.0)),yr='2003')]
LR=random.Random(6);LEAF=[(LR.gauss(0,46),LR.gauss(0,40),LR.uniform(26,56),LR.randrange(3)) for _ in range(len(TIPS)*2)]
def season(c,i,s):
    d=SEAS[i];t=s.t;c.set_source(grad(0,0,0,800,(0,d['sky'][0]),(1,d['sky'][1])));c.paint()
    if i==0:bigcloud(c,900-t*6,60,.9)
    if i==1:
        for k in range(12):c.save();c.translate(200+k*150+60*sin(k*2),170+34*(k%4)+14*sin(k));c.scale(1,.32);circ(c,0,0,96);c.restore();fill(c,(0,.12,.35))
    if i==3:puffrow(c,640,71,90,(.1,.35,.1),(0,.08,.03),x0=1100,x1=2200)
    # far hills
    smooth(c,[(-100,800),(200,690),(520,760),(900,660),(1300,750),(1700,670),(2050,760),(2050,1200),(-100,1200)],True,.8);fill(c,lerp(d['hill2'],d['sky'][1],.45))
    smooth(c,[(-100,960),(300,860),(860,800),(1400,850),(2050,960),(2050,1300),(-100,1300)],True,.8);fill(c,d['hill'])
    r=random.Random(i+3)
    for k in range(260):
        x=r.uniform(-20,W);y=r.uniform(870,1080);
        if y<820+abs(x-860)*.12+20:continue
        if i==2:
            if k%5==0:c.move_to(x,y);c.line_to(x+r.uniform(10,40),y);stroke(c,(.25,0,0),2)
        else:h=r.uniform(12,30);c.move_to(x,y);c.curve_to(x,y-h*.5,x+4,y-h*.8,x+10,y-h);stroke(c,d['hill2'],2.6)
    # tree
    c.save();c.translate(760,830);w=.012*sin(s.B*pi/2)
    for x,y,x2,y2,w1,w2 in SEG:capsule(c,(x-y*w,y),(x2-y2*w,y2),w1/2,w2/2);fill(c,(1,.55,.2) if i!=2 else (1,.2,.0))
    if i==2:
        for x,y,x2,y2,w1,w2 in SEG:
            if abs(x2-x)>abs(y2-y)*.45:c.move_to(x-y*w,y-w1*.42);c.line_to(x2-y2*w,y2-w2*.42);stroke(c,(0,0,0),max(2.5,w1*.42))
    if d['leaf']:
        o=sorted(range(len(LEAF)),key=lambda k:-LEAF[k][3])
        for k in o:
            tx,ty=TIPS[k%len(TIPS)];lx,ly,q,cc=LEAF[k];x=tx-ty*w+lx+3*sin(s.B*pi/2+k);y=ty+ly
            circ(c,x,y,q);fill(c,d['leaf'][1]);circ(c,x-q*.2,y-q*.22,q*.80);fill(c,d['leaf'][0])
            if k%3==0:circ(c,x-q*.3,y-q*.34,q*.36);fill(c,d['leaf'][2])
    c.restore()
    # a small person under it, a little taller every year
    h=150+i*18;px,py=1090,872
    if i==0:boyback(c,px,py,h,shirt=(0,0,0),skin=(0,.35,.45),hat=(0,.9,1),armR=.8)
    else:
        boyback(c,px,py,h,shirt=((0,.1,1),(1,0,0),(1,.1,0))[i-1],skin=(0,.35,.45),hat=(0,.9,1),armR=.8)
        if i==2:c.rectangle(px-h*.11,py-h*.80,h*.22,h*.07);c.rectangle(px+h*.05,py-h*.78,h*.06,h*.26);fill(c,(0,1,.6))
    c.rectangle(1246,770,9,112);fill(c,(1,.4,0));c.rectangle(1186,776,130,50);fill(c,(0,0,0));c.rectangle(1186,776,130,50);stroke(c,(1,.4,0),3);text(c,1251,814,d['yr'],36,(1,.4,0),'Klee One')
    # what is in the air
    r=random.Random(20+i)
    if i:
        for k in range(110):
            sp=r.uniform(90,230)*(1.0 if i!=2 else .8);x=(r.uniform(0,2200)-t*sp*.9+50*sin(t*2+k))%2200-140;y=(r.uniform(0,1200)+t*sp)%1200-60;q=r.uniform(5,13)
            if i==2:circ(c,x,y,q*.8);fill(c,(0,0,0));continue
            c.save();c.translate(x,y);c.rotate(t*r.uniform(1,4)+k);c.scale(1,.5+.4*sin(t*4+k));c.move_to(-q,0);c.curve_to(-q*.3,-q,q*.6,-q*.8,q*1.2,0);c.curve_to(q*.6,q*.8,-q*.3,q,-q,0);fill(c,d['leaf'][k%2] if i==1 else ((0,.65,0),(0,.35,0))[k%2]);c.restore()
def seasons_sc(s):
    # the butterfly drags the next season in behind it, one bar each
    b=s.b;i=min(3,int(b//4));u=(b-4*i)/4
    S,c=surf()
    x=lerp(-260,W+330,eout(u,1.25))
    y=lambda uu:400+150*sin(uu*pi*2+.5)+30*sin(uu*9)
    prev=(i-1)
    if prev>=0:season(c,prev,s)
    else:season(c,0,s)
    if u<.98 and i>0:
        c.save();P=[(x-60*sin((yy/H)*pi*2.4+u*5)-90*(yy/H),yy) for yy in range(-20,1110,40)]
        poly(c,[(-10,-20)]+P+[(-10,1110)]);c.clip();season(c,i,s);c.restore()
        smooth(c,P,False,1);stroke(c,(0,0,0),12)
    elif i>0:season(c,i,s)
    pos=lambda uu:(lerp(-260,W+330,eout(uu,1.25)),y(uu));Q=[pos(u-a*.011) for a in range(50)][::-1];Q=[(p[0]-(49-j)*2,p[1]) for j,p in enumerate(Q)]
    wake(c,np.array(Q),60,1.0,cols=((0,.2,1),(0,.95,1)));p=pos(u);dy=pos(u+.02)[1]-p[1];hero(c,p[0],p[1],176,s.B,'py',yaw=-.4,pitch=-.45,roll=-.45-dy*.012);return arr(S),PY
# ============ 1:09 fireworks ============
FW=[(420,300,1.1,0),(1420,250,1.2,1),(900,210,1.35,2),(250,430,.8,1),(1650,420,.9,0),(700,330,1.0,3),(1240,330,1.05,2),(480,210,1.0,1),(1500,300,1.1,3),(960,300,1.5,0),(260,260,.9,2),(1720,240,.9,1),(620,260,1.2,0),(1310,220,1.2,2),(960,240,1.7,1),(420,330,1.2,3),(1500,330,1.2,0)]
FC=[((0,1,1),(0,.05,1)),((0,1,.05),(0,.35,0)),((0,.05,1),(0,0,0)),((.0,.75,.0),(0,.1,1))]
def burst(c,x,y,sc,cc,u,seed):
    """u in beats since the bang"""
    if u<0:
        if u>-1.3:v=1+u/1.3;yy=lerp(900,y,1-(1-v)**2);c.move_to(x+8*sin(v*20),yy);c.line_to(x,yy+60*(1-v)+14);stroke(c,(0,.1,1),4)
        return
    if u>5:return
    r=random.Random(seed);e=1-math.exp(-u*1.7);R_=e*230*sc;fade=max(0,1-u/4.6);g=u*u*5
    for ring,(n,k,w) in enumerate(((30,1.,7),(22,.66,6),(12,.33,5))):
        col=FC[cc][ring%2]
        for i in range(n):
            a=2*pi*i/n+ring*.1;rr=R_*k*(1+r.uniform(-.05,.05));q0=max(0,1-.55*fade-.06)*rr*(.45+.4*min(1,u/2));x1,y1=x+cos(a)*rr,y+sin(a)*rr+g*(rr/200)
            if fade>.02:ribbon(c,[(lerp(x+cos(a)*q0,x1,j/6),lerp(y+sin(a)*q0,y1,j/6)) for j in range(7)],lambda v:w*fade*sc*v+.4);fill(c,col);circ(c,x1,y1,w*1.25*fade*sc+.3);fill(c,FC[cc][(ring+1)%2])
    if u<.5:circ(c,x,y,30*sc*(1-u*2)**.5);fill(c,(0,0,0))
def hanabi_sc(s):
    S,c=surf();b=s.b;t=s.t;fl=math.exp(-(b%1)*2.4)
    c.set_source(grad(0,0,0,800,(0,(1,.0,0)),(1,(.86,.35,0))));c.paint()
    r=random.Random(2)
    for k in range(120):circ(c,r.uniform(0,W),r.uniform(0,600),r.uniform(1.2,3));fill(c,(0,0,.3))
    for q in range(17):burst(c,*FW[q][:2],FW[q][2],FW[q][3],b-q,q+1)
    # river with broken reflections
    c.rectangle(0,770,W,320);fill(c,(.74,.35,0))
    for q in range(17):
        u=b-q
        if 0<=u<4:
            x,y,sc,cc=FW[q];f=1-u/4
            for k in range(16):yy=784+k*9;w=(1-math.exp(-u*1.7))*210*sc*(1-k/20)*(.5+.5*abs(sin(k*2.3+t*6)));c.move_to(x-w+16*sin(k+t*5),yy);c.line_to(x+w*.7+16*sin(k*1.7+t*5),yy);stroke(c,(*FC[cc][k%2],1),5*f+.2)
    cityrow(c,784,14,(40,150),(10,42),(1,.8,0),(0,.05,1),winp=.4,wsz=(5,5),wst=(11,13))
    # festival bank : lanterns and heads
    c.rectangle(0,985,W,200);fill(c,(1,1,0))
    for k in range(9):
        x=k*240-60;c.move_to(x,846);c.curve_to(x+80,884,x+160,884,x+240,846);stroke(c,(1,1,0),4);c.rectangle(x-5,846,10,120);fill(c,(1,1,0))
        for j in range(1,4):
            lx=x+j*60;ly=846+38*(1-((j-2)/2)**2)*.9+6;c.save();c.translate(lx,ly);c.rotate(.08*sin(t*2+k+j));c.scale(.82,1);circ(c,0,24,24);c.restore();fill(c,(0,.95,1) if (j+k)%2 else (0,.15,1));c.rectangle(lx-9,ly-3,18,5);c.rectangle(lx-9,ly+45,18,5);fill(c,(1,1,0))
    r=random.Random(8)
    for k in range(64):
        x=k*31+r.uniform(-9,9);y=962+r.uniform(-14,30)-5*abs(sin(s.B*pi/2+k*.7));q=r.uniform(17,24);circ(c,x,y,q);fill(c,(1,1,.0));c.rectangle(x-q*1.5,y+q*.8,q*3,120);fill(c,(1,1,0))
        if k%7==3:capsule(c,(x+q,y+20),(x+q*1.8,y-50),7,6);fill(c,(1,1,0));c.save();c.translate(x+q*1.9,y-62);circ(c,0,0,17);c.restore();fill(c,(0,.1,.9))
        c.new_sub_path();c.arc(x,y,q,-2.4,-.7);stroke(c,(0,.8*fl+.1,.9*fl),3)
    pos=lambda q:(300+q*230+60*sin(q*2.2),560+110*sin(q*1.6+.6)-24*sin(q*4));x,y=pos(t)
    P=trail(pos,t,1.5,(-70,30),n=60,t0=-1);wake(c,P,44,.85,cols=((0,.1,1),(0,.95,1)));hero(c,x,y,142,s.B,'py',yaw=-.35,pitch=-.45,roll=-.5+.3*cos(t*1.6))
    return arr(S),PY
# ============ 1:14 far away ============
def away_sc(s):
    S,c=surf();b=s.b;t=s.t;z=ease((b-6)/10)
    # turning rays of the whole sky
    c.set_source(grad(0,0,0,H,(0,(lerp(.75,.92,z),lerp(.0,.62,z),0)),(.6,(lerp(.35,.10,z),lerp(.10,.75,z),lerp(.2,.6,z))),(1,(0,lerp(.10,.30,z),1))));c.paint()
    cx,cy=960,lerp(520,430,z);a0=t*.16
    for k in range(18):
        a=a0+2*pi*k/18;poly(c,[(cx,cy),(cx+cos(a)*1500,cy+sin(a)*1500),(cx+cos(a+pi/18)*1500,cy+sin(a+pi/18)*1500)]);on=(k+s.bi)%3
        fill(c,((0,.05,1),(0,.62,.95),(0,.0,.35))[on] if z<.02 else (*lerp(((0,.05,1),(0,.62,.95),(0,.0,.35))[on],((.55,.80,.1),(.1,.80,.55),(0,.55,.9))[on],z),1-ease((b-9)/5)*.98))
    sz=lerp(520,66,ease((b-4.5)/11))*(1+.04*s.kick);yy=cy+18*sin(b*pi/2)*(sz/300)
    # horizon comes up for the run
    g=ease((b-8.5)/7)
    if g>0:
        y0=lerp(1260,876,g);circ(c,1180,lerp(1500,575,g),410);fill(c,(0,.10,1));circ(c,1180,lerp(1500,575,g),322);fill(c,(0,0,.62))
        cityrow(c,y0-34,4,(26,86),(30,170),(.42,.86,.35),(0,.05,1),winp=.26,wsz=(5,7),wst=(11,15));c.rectangle(0,y0-36,W,30);fill(c,(.6,1,.1));c.rectangle(0,y0-6,W,400);fill(c,(1,.72,0))
    x=lerp(960,1560,ease((b-9)/7));yy=lerp(yy,330,ease((b-9)/7))
    if b>3:
        P=[(960+(x-960)*(1-v)**1.0+(-900*v*v)*ease((b-3)/6)+30*sin(v*9-t*4),yy+(1200-yy)*v**1.4*ease((b-3)/5)+20*sin(v*8-t*3)) for v in np.linspace(0,1,70)][::-1];wake(c,np.array(P),lerp(170,60,z),lerp(2.4,.8,z)*ease((b-3)/3)+.05,cols=((0,.1,1),(0,.95,1)))
    hero(c,x,yy,sz,s.B,'py',yaw=.12*sin(t*2)-.35*z,pitch=lerp(-.25,-.5,z),roll=.10*sin(t*1.6)-.4*z,flap=.02+1.05*math.exp(-(s.B%1)*2.8))
    return arr(S),PY
# ============ 1:20 the run through 27 years ============
POSTX=430.
def runsky(c,t,warm=1.,seed=2,sunx=1180,suny=575,cloudv=14):
    c.set_source(grad(0,0,0,860,(0,(.92,.70,0)),(.28,(.55,.80,.10)),(.55,(.10,.80,.55)),(.8,(0,.55,.90)),(1,(0,.25,.95))));c.paint()
    circ(c,sunx,suny,410);fill(c,(0,.10,1));circ(c,sunx,suny,322);fill(c,(0,0,.62));rn=random.Random(seed)
    for k in range(26):
        y=rn.uniform(60,700);x=(rn.uniform(-200,2700)-t*cloudv*(1+y/500))%2900-600;l=rn.uniform(220,760);w=rn.uniform(5,20)*(1-y/1400);ribbon(c,[(x+l*i/30,y+sin(i*.35+k)*5) for i in range(31)],lambda t:w*sin(pi*t)**.7+.2);fill(c,(.62-.0006*y,.85,.12) if y<330 else (.0,.92,.55) if y<560 else (0,.62,.95))
RG=random.Random(5);RGR=[(RG.uniform(0,2300),RG.uniform(10,30),RG.uniform(0,6),RG.uniform(1.5,3)) for _ in range(520)];RGB=[(RG.uniform(0,2300),RG.uniform(925,1090),RG.uniform(14,34),RG.random()<.6) for _ in range(230)]
def kindof(yr):
    if yr<2005:return 'kid',lerp(214,268,(yr-1999)/6),True
    if yr<2011:return 'teen',lerp(284,300,(yr-2005)/6),True
    if yr<2016:return 'teen',312,False
    return 'adult',328,True
def ground(c,scroll,gy=876,flowers=0,S=(1,.72,0)):
    c.rectangle(0,gy,W,300);fill(c,S)
    for x0,h,d,w in RGR:x=(x0-scroll)%2300-100;yb=gy+d;c.move_to(x,yb+6);c.curve_to(x,yb-h*.5,x-4,yb-h*.8,x-10,yb-h);stroke(c,S,w)
    for x0,yb,h,q in RGB:x=(x0-scroll*1.25)%2300-100;c.move_to(x,yb);c.curve_to(x,yb-h*.5,x-5,yb-h*.8,x-12,yb-h);stroke(c,(.8,.95,.0) if q else (.55,.9,.3),2.4)
def post(c,x,gy,txt,hot=0):
    z=1+.16*hot;c.rectangle(x-5,gy+22,10,104);fill(c,(0,0,.15));c.rectangle(x-66*z,gy+63-25*z,132*z,50*z);fill(c,(0,0,.15) if not hot else (0,.05,1));text(c,x,gy+77+2*hot,txt,40*z,(1,.72,0),'Klee One')
def train_bg(c,x,y,L_=1310):
    c.rectangle(x,y,L_,74);fill(c,(.34,1,.1));c.rectangle(x,y+66,L_,9);fill(c,(.8,1,0))
    for k in range(int(L_//148)):
        x0=x+10+k*148
        for j in range(3):c.rectangle(x0+j*44,y+15,34,27);fill(c,(0,.04,.9))
def run_sc(s):
    S,c=surf();t=s.t;b=s.b;GY=876;HX=760
    # distance run in beats ; brakes after beat 27
    B0=26.;d=b if b<B0 else B0+ (1-math.exp(-(b-B0)*.62))/.62
    v=1. if b<B0 else math.exp(-(b-B0)*.62)
    sc=d*POSTX;drain=ease((b-25.5)/4.5)
    runsky(c,t,sunx=1180-t*14,suny=575+t*12)
    cityrow(c,842,4,(26,86),(30,210),(.42,.86,.35),(0,.05,1),off=sc*.10,span=2600,winp=.26,wsz=(5,7),wst=(11,15))
    train_bg(c,1500-t*620+max(0,t-6)*0,760);c.rectangle(0,834,W,20);fill(c,(.6,1,.1))
    ground(c,sc)
    for y in range(28):
        x=HX+(y-d)*POSTX
        if -120<x<W+120:post(c,x,GY,str(1999+y),max(0,1-abs(d-y)*2.2)*v)
    # every beat leaves one of his selves standing in the air
    for q in range(max(0,int(d)-3),int(d)+1):
        x=HX+(q-d)*POSTX
        if x>-300 and q<27 and d-q>.10:
            kd,h,bg=kindof(1999+q);u,uc=surf();runner(uc,x,GY+4,h,q*pi+.35,kd,col=(0,1,.35),skin=(0,1,.35),shirt=(0,1,.35),lean=.24,bag=bg);c.set_source_surface(u);c.paint_with_alpha(.62*min(1,(d-q)*3))
    yr=min(2026,1999+d);kd,h,bg=kindof(yr);P_=(1,.80,0);ph=d*pi+.35;am=v
    if b<29.4:runner(c,HX,GY+4,h,ph if am>.12 else ph,kd,col=P_,skin=P_,shirt=P_,hat=(0,.95,1),lean=.05+.19*am,bag=bg,look=.25*am) if am>.30 else walker(c,HX,GY+4,h*1.02,ph,P_,amp=min(1,am*3.2),case=True)
    else:walker(c,HX,GY+4,h*1.02,0,P_,amp=0.0,case=True,head=ease((b-30)/1.2)*3)
    # the butterfly gets away
    far=ease(b/25);pos=lambda q:(lerp(1330,1840,ease(q/BEAT/25))+34*sin(q*2.3),lerp(330,120,ease(q/BEAT/25))+46*sin(q*1.9)-18*sin(q*4.4));sz=lerp(120,15,far)
    if b<27:
        x,y=pos(t);x+=max(0,b-24)**2*22;P=trail(pos,t,lerp(1.6,.7,far),(-430*v,0),n=60,t0=-2);
        if b<23:wake(c,P,lerp(48,10,far),lerp(.8,.22,far),cols=((0,.3,1),(0,.9,1)))
        hero(c,x,y,sz,s.B,'py',yaw=-.35,pitch=-.5,roll=-.5,detail=sz>30)
    A=arr(S).copy()
    if drain>0:   # the colours leave ; blue is all that stays
        yy=np.arange(H)[:,None];k=np.clip((yy/H*1.0+1.25-drain*2.3)/.25,0,1);A[:,:,1]=(A[:,:,1]*k).astype(np.uint8);A[:,:,0]=(A[:,:,0]*k).astype(np.uint8)
        lift=(A[:,:,2]*(1-0*k));A[:,:,2]=np.clip(lift+ (1-k)*26,0,255).astype(np.uint8)
    return A,PY
LIST=[('sea',39,43,sea_sc,dict(slam=1)),('seasons',43,47,seasons_sc),('hanabi',47,51,hanabi_sc,dict(slam=.6)),('away',51,55,away_sc,dict(slam=1)),('run',55,63,run_sc)]
