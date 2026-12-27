from kit2 import *
from diary import *
import levee,act2,act3
from act1 import room,curtain,chime
from act2 import whale,kindof
from act3 import topman,CROWD,flow,zebra_ground,RING,well,walker
PAPERS=[((0,1,1),(0,.62,.9)),((0,1,.1),(0,.6,.05)),((0,.1,1),(0,.30,.95)),((0,0,0),(.22,0,0)),((.9,.1,0),(.5,.0,0)),((0,.55,1),(0,.9,1)),((.55,0,1),(.3,0,.8)),((.0,.45,.0),(0,.2,.0))]
def paperfly(c,X,Y,sc,a,fl,p,q,seed=0,det=34):
    if sc<det:mini(c,X,Y,sc,a,fl,p,q)
    else:
        r=random.Random(seed);butterfly(c,X,Y,sc*1.05,yaw=r.uniform(-.4,.4),pitch=r.uniform(-.7,-.1),roll=-a+pi/2,flap=abs(fl)*.8+.1,main=p,tones=[p,q,tuple(min(1,v*.7+(.18 if i==0 else 0)) for i,v in enumerate(p))],edge=(1,.7,0),line=(1,.6,0),seed=seed)
# ============ 2:56 mending ============
def mend_sc(s):
    S,c=surf();t=s.t;b=s.b;c.set_source_rgb(1,.62,0);c.paint();r=random.Random(8)
    for k in range(90):x,y,q=r.uniform(0,W),r.uniform(0,H),r.uniform(3,13);circ(c,x,y,q);fill(c,(.72,.2,0));circ(c,x-q*.25,y-q*.3,q*.35);fill(c,(.1,0,0))
    zi=ease((b-3.6)/1.0)*(1-ease((b-11.5)/.5));z=lerp(.88,2.35,zi);cx,cy=lerp(0,610,zi),lerp(0,365,zi)
    if b<12:
        c.save();c.translate(960,520);c.rotate(-.045+.05*zi);sh=1+.02*math.exp(-(b%1)*5)*(b>4 and b<6.6);c.scale(z*sh,z*sh);c.translate(-cx,-cy)
        u=eout((b-1)/1.8)
        c.save();c.translate(14,18);poly(c,TORNPAGE);fill(c,(1,1,.2));c.restore()
        n=int(max(0,min(5,b-6.2))) if b>=6.2 else 0
        if b>=1:memo(c,n,dx=(1-u)*620,dy=(1-u)*260)
        diary(c,1,999,folds=1,stains=1,torn=True)
        tapes(c,int(b>=4)+int(b>=5))
        if 5.9<b<11.6:
            k=min(4.99,max(0,b-6.2));i=int(k);f=k-i;px=720+10*sin(f*9);py=316+i*40+16*sin(f*6);a=-.85
            c.save();c.translate(px,py);c.rotate(a);poly(c,[(0,0),(24,-8),(24,8)]);fill(c,(.0,.12,.3));poly(c,[(0,0),(8,-3),(8,3)]);fill(c,(1,.4,0));c.rectangle(24,-9,230,18);fill(c,(.0,.1,1));c.rectangle(24,-3,230,6);fill(c,(0,.45,1));c.rectangle(254,-9,16,18);fill(c,(.4,0,0));c.rectangle(270,-9,20,18);fill(c,(0,.8,.2));c.restore()
        c.restore()
        if b>11:pass
        caption(c,'“收到了。”',min(1,(b-10.2)/.4)*(1-ease((b-11.6)/.35)) if b>10.2 else 0,y=1030,sz=46)
    elif b<14:
        i=int((b-12)*2);f=((b-12)*2)%1;th=pi*ease(f/.75);ctr=[(0,0),(-375,0),(-375,-250),(-520,-190)];zz=[.88,1.05,1.35,1.65]
        c.save();c.translate(960,540);c.rotate(-.045+.05*i);c.scale(zz[i],zz[i]);c.translate(-ctr[i][0],-ctr[i][1]);foldstage(c,i,th,folds=1,stains=1,torn=(i==0),patch=1,note=5,tape=2);c.restore()
    else:
        u=b-14;o=eout(u/.5,4)
        for k in range(16):
            a=2*pi*k/16+.1;r0=260+620*o;r1=r0+200*(1-min(1,u/1.5));c.move_to(960+cos(a)*r0,540+sin(a)*r0);c.line_to(960+cos(a)*r1,540+sin(a)*r1);stroke(c,(0,0,.9),13*(1-min(1,u/1.7))+.1)
        hero(c,960,545-8*sin(u*3),lerp(150,360,o),s.B,'oy',yaw=lerp(1.2,.12,o),pitch=-.35*o,roll=lerp(.9,.10,o),flap=lerp(1.45,.08,o)+.7*math.exp(-(b%1)*3)*(u>.9),patch=True)
    return arr(S),OY
# ============ 3:02 up the stairs ============
def stairs_sc(s):
    S,c=surf();t=s.t;b=s.b;FH=270;f=b/2+.15;cam=f*FH
    c.set_source_rgb(1,.35,0);c.paint()
    yb=lambda fl:760-fl*FH+cam   # floor line in screen space
    XL,XR=560,1360
    i0=int(f)
    for fl in range(i0-3,i0+5):
        y=yb(fl);lit=ease((f-fl+.42)/.10);on=lerp((.92,.2,0),(0,.04,1),lit)
        c.rectangle(330,y-FH,1260,FH);fill(c,on)
        # back wall : door, number, pipes, window
        dk=lerp((1,.45,0),(.10,.55,1),lit)
        side=fl%2
        dx=1420 if side==0 else 380
        c.rectangle(dx,y-190,120,190);fill(c,dk);circ(c,dx+(18 if side==0 else 102),y-92,7);fill(c,lerp((.7,.2,0),(1,.4,0),lit))
        text(c,960,y-FH+104,f'{fl+18}F',74,lerp((.80,.2,0),(.0,.42,1),lit),'Dela Gothic One')
        c.rectangle(800,y-FH+16,320,12);fill(c,lerp((1,.4,0),(0,0,0),lit))
        if lit>.05:poly(c,[(800,y-FH+28),(1120,y-FH+28),(1330,y-20),(590,y-20)]);fill(c,(0,0,.45,.5*lit))
        c.rectangle(330,y-9,1260,18);fill(c,(1,.6,0))
        # flight of steps from this floor to the next
        n=12;a,b_=(XL,XR) if fl%2==0 else (XR,XL);P=[]
        for k in range(n):
            x0=lerp(a,b_,k/n);x1=lerp(a,b_,(k+1)/n);yy=y-(k+1)*FH/n;P+=[(x0,yy),(x1,yy)]
        poly(c,[(a,y)]+P+[(b_,y-FH+24),(a,y+26)]);fill(c,lerp((1,.55,0),(.85,.5,.3),lit))
        for k in range(0,n+1,2):x=lerp(a,b_,k/n);yy=y-k*FH/n;c.move_to(x,yy-4);c.line_to(x,yy-74)
        c.move_to(a,y-74);c.line_to(b_,y-FH-74);stroke(c,lerp((.6,.1,0),(1,.5,0),lit),5)
    for x0,w in ((0,330),(1590,330)):
        c.rectangle(x0,0,w,H);fill(c,(1,.62,0))
    # city through the side, getting lighter
    for x0 in (40,1650):
        c.rectangle(x0,0,230,H);c.set_source(grad(0,0,0,H,(0,(.85-.35*s.p,.25,.0)),(1,(.55-.3*s.p,.35+.2*s.p,.2+.5*s.p))));c.fill();c.save();c.rectangle(x0,0,230,H);c.clip();cityrow(c,H+cam*.18-120,int(x0),(120,420),(50,120),(.95,.4,0),(0,.05,1),x0=x0-100,x1=x0+300,winp=.22);c.restore()
        for k in range(7):yy=(k*FH+cam)%(7*FH)-100;c.rectangle(x0,yy,230,14);fill(c,(1,.62,0))
    e=f-i0;d=1 if i0%2==0 else -1;a,b_=(XL,XR) if d>0 else (XR,XL);x=lerp(a,b_,e);y=yb(i0)-e*FH-2
    P=[]
    for j in range(40):
        ff=f-j*.018;ii=int(ff);ee=ff-ii;aa,bb=(XL,XR) if ii%2==0 else (XR,XL);P.append((lerp(aa,bb,ee)+0,yb(ii)-ee*FH-200))
    wake(c,np.array(P[::-1]),24,.6,cols=((0,.1,1),(0,.95,.4)))
    c.save();c.translate(x,y);c.scale(d,1);hd=runner(c,0,0,232,s.B*pi+.35,'adult',col=(1,.25,0),skin=(0,.40,.35),shirt=(1,.25,0),lean=.34,reach=1,bag=False,look=.2);c.restore()
    hero(c,x+d*(hd[0]+10),y+hd[1]-22,62,s.B,'oy',yaw=-.3*d,pitch=-.4,roll=-.4*d,flap=.45,patch=True)
    return arr(S),OY
# ============ 3:08 the roof ============
def dawn(c,p,HY=760):
    """p 0 dark .. 1 sunrise"""
    c.set_source(grad(0,0,0,HY,(0,(lerp(1,.62,p),lerp(.55,.30,p),0)),(.45,(lerp(.92,.28,p),lerp(.35,.55,p),lerp(0,.25,p))),(.8,(lerp(.75,.0,p),lerp(.35,.55,p),lerp(.1,.75,p))),(1,(lerp(.55,0,p),lerp(.45,.25,p),lerp(.25,1,p)))));c.paint()
def roofA_sc(s):
    S,c=surf();t=s.t;b=s.b;dawn(c,.10+.10*s.p);r=random.Random(3)
    for k in range(50):circ(c,r.uniform(0,W),r.uniform(0,420),r.uniform(1.2,3));fill(c,(0,0,.3,min(1,b/6)))
    puffrow(c,130-t*30,90,150,(1,.6,0),(.92,.35,0),(.96,.5,0),x0=-600+t*90,x1=2500);puffrow(c,300-t*20,91,90,(.95,.6,.1),(.75,.35,.05),(.85,.5,.1),x0=-300+t*140,x1=1200)
    cityrow(c,900,41,(60,260),(40,120),(.92,.55,0),(0,.05,.9),winp=.18);c.rectangle(0,890,W,200);fill(c,(1,.8,0))
    # roof : water tank, fence, door house
    c.rectangle(0,860,W,30);fill(c,(1,.8,0))
    for k in range(40):c.rectangle(560+k*40,770,4,92)
    c.rectangle(560,770,1500,7);fill(c,(1,.8,0))
    c.rectangle(90,470,390,400);fill(c,(1,.8,0));c.rectangle(60,452,450,24);fill(c,(1,.95,0));c.rectangle(150,250,190,210);fill(c,(1,.8,0));poly(c,[(140,250),(245,196),(350,250)]);fill(c,(1,.8,0))
    for x in (160,320):c.rectangle(x,440,10,40);fill(c,(1,.8,0))
    op=eout(b/.35)
    c.rectangle(300,600,150,262);fill(c,(0,.05,1));poly(c,[(450,862),(450,600),(450+520*op,900),(450+640*op,1080),(300,1080),(300,862)]);fill(c,(0,.15,.95,.85))
    poly(c,[(450,600),(450+120*op,622),(450+120*op,886),(450,862)]);fill(c,(.9,.6,0))
    x=lerp(380,1240,ease((b-.4)/5.6));run=b<5.4
    n=int(max(0,1-b/4)*260);
    if n:rain(c,t,n,.10,(.25,.1,.1),2000,4)
    P=[(lerp(380,1240,ease((b-j*.05-.4)/5.6))+70,866-250) for j in range(50)][::-1]
    if b<8:wake(c,np.array(P)+np.array([[0,6*sin(k*.3)] for k in range(50)]),26,.6*(1-ease((b-6)/2))+.05,cols=((0,.1,1),(0,.9,1)))
    if run:hd=runner(c,x,872,300,s.B*pi+.35,'adult',col=(1,.9,0),skin=(0,.35,.45),shirt=(1,.9,0),lean=.30,reach=1,bag=False,look=.2);hero(c,hd[0]+16,hd[1]-34,82,s.B,'py',yaw=-.3,pitch=-.4,roll=-.4,flap=.5,patch=True)
    else:
        h=300;walker(c,x,872,h,0,(1,.9,0),amp=0,skin=(0,.35,.45),phone=False);u=ease((b-5.4)/1.2);hx,hy=x+h*.24,872-h*(.62+.12*u);capsule(c,(x,872-h*.74),(x+h*.12,872-h*(.62+.04*u)),h*.032,h*.028);capsule(c,(x+h*.12,872-h*(.62+.04*u)),(hx,hy),h*.028,h*.02);fill(c,(1,.9,0));hero(c,hx+20,hy-34,82,s.B,'py',yaw=-.3,pitch=-.4,roll=-.3,flap=.5+.2*sin(t*2),patch=True)
    return arr(S),PY
def bigcity(c,p,seed=60,HY=700,full=1):
    for i,(y,hr,wr,col,win,wp) in enumerate(((HY+30,(30,120),(24,60),(.42,.50,.35),(0,.0,.6),.2),(HY+110,(60,200),(40,90),(.62,.62,.25),(0,.05,1),.3),(HY+230,(90,270),(60,130),(.80,.55,.10),(0,.05,1),.34),(HY+390,(120,300),(90,190),(.95,.55,.0),(0,.05,1),.36))):
        def cc(x,rn,col=col,i=i):
            v=rn.random();return lerp(col,((.10,.85,.6),(.05,.30,1),(.15,.65,.15),(.55,.10,.75),(.45,.8,.1),(.65,.2,.2))[int(v*6)],.75 if i>0 else .4)
        cityrow(c,y,seed+i,hr,wr,cc,win,winp=wp,wsz=((4,5),(6,8),(9,11),(13,16))[i],wst=((8,11),(12,16),(17,22),(26,32))[i])
def roofB_sc(s):
    S,c=surf();t=s.t;b=s.b;z=1+.07*ease(s.p);zoom=lambda q:(q.translate(960,560),q.scale(z,z),q.translate(-960,-560));zoom(c);hold=b>=4 and b<6.6
    dawn(c,.22+.18*s.p);HY=700;bigcity(c,0)
    A0=arr(S).copy();m,mc=mask();A0[:,:,0]=(A0[:,:,0]*.12*0).astype(np.uint8) ;A0[:,:,1]=(A0[:,:,1]*.35).astype(np.uint8);y0=HY*A0.shape[0]//H;A0[y0:,:,1]=0;A0[y0:,:,0]=0
    f,fc=surf();zoom(fc);h=800;x=960;dip=ease((b-5.6)/.8)*(1-ease((b-7.0)/.7));up=lerp(.35,1,ease(b/1.8));wind=.6+.4*sin(t*5) if not hold else .15
    fc.rectangle(0,1010,W,80);fill(fc,(1,.85,0));fc.rectangle(0,1010,W,9);fill(fc,(.5,.4,.2))
    a=lerp(.35,.86,up)-.28*dip+.10*ease((b-7.2)/.8)
    hd=manback(fc,x,1262+34*dip+90*(1-up),h,suit=(1,.55,0),skin=(0,.38,.42),hair=(1,.85,0),collar=(0,0,0),armL=a,armR=a,wind=wind,seam=(.8,.3,0),hold=1-.12*dip)
    mx,my=(hd[0][0]+hd[1][0])/2,(hd[0][1]+hd[1][1])/2
    hero(fc,mx,my-54,lerp(200,232,up),s.B,'py',yaw=.10,pitch=-.30,roll=.06*sin(t*3)*(0 if hold else 1),flap=(.62+.10*sin(t*7)) if not hold else .60,patch=True)
    A=over(A0,arr(f))
    return A,PY
# ============ 3:13 colour floods the city ============
def flood_sc(s):
    S,c=surf();t=s.t;b=s.b;HY=690;dawn(c,.40+.6*ease(b/12),HY+40)
    sy=lerp(900,560,ease((b-1)/13));circ(c,1290,sy,230);fill(c,(0,.10,1));circ(c,1290,sy,178);fill(c,(0,0,.55))
    for k in range(14):
        a=-pi*(k+.5)/14+t*.05;r0=262+10*(s.bi%2);poly(c,[(1290+cos(a-.016)*r0,sy+sin(a-.016)*r0),(1290+cos(a)*(900*ease((b-3)/8)+r0),sy+sin(a)*(900*ease((b-3)/8)+r0)),(1290+cos(a+.016)*r0,sy+sin(a+.016)*r0)]);fill(c,(0,.2,.95))
    puffrow(c,HY-10,95,60,(.2,.55,.45),(0,.25,.6),(.08,.4,.55),x0=-200-t*6,x1=900);bigcity(c,1,HY=HY)
    A=arr(S).copy()
    pos=lambda q:(lerp(560,1180,ease(q/5.2))+130*sin(q*1.9),lerp(560,250,ease(q/3.4))+60*sin(q*2.7)-20*sin(q*pi/BEAT*.5));x,y=pos(t)
    m,mc=mask()     # each beat prints the next ring of the city
    k=s.bi+eout(s.bf/.5);R_=80+k*k*8+k*90;mblob(mc,x,y+120,R_,.12)
    r=random.Random(7)
    for i in range(26):
        q=r.uniform(1,12)
        if b>q:mblob(mc,r.uniform(0,W),r.uniform(500,1080),260*eout((b-q)/1.4),.10)
    ma=marr(m);G=A.copy();G[:,:,0]=0;G[:,:,1]=0;G[:,:,2]=np.clip(G[:,:,2].astype(np.int16)+20,0,255).astype(np.uint8)
    # unprinted blocks keep a blue body
    lum=(A[:,:,1].astype(np.float32)*.45+A[:,:,2]);G[:,:,2]=np.clip(lum,0,250).astype(np.uint8);k_=ma[:,:,None].astype(np.uint16);A=((A*k_+G*(255-k_))//255).astype(np.uint8)
    f,fc=surf()
    P=trail(pos,t,1.9,(-150,60),n=70,t0=0)
    if t>.1:wake(fc,P,62,1.0,cols=((0,.05,1),(0,.95,1)))
    fc.rectangle(0,1010,W,80);fill(fc,(1,.85,0));fc.rectangle(0,1010,W,8);fill(fc,(0,.3,1))
    a=lerp(.98,.70,ease((b-3)/4));manback(fc,420,1130,640,suit=(1,.45,0),skin=(0,.38,.42),hair=(1,.85,0),armL=a*.9,armR=a,hold=1-ease(b/1.6),wind=.7+.4*sin(t*5),seam=(.7,.3,0))
    hero(fc,x,y,lerp(230,150,ease(t/3)),s.B,'py',yaw=-.35,pitch=-.45,roll=-.4+.3*cos(t*1.9),flap=flapf(s.B),patch=True)
    return over(A,arr(f)),PY
# ============ 3:19 the crossing looks up ============
UC=[((0,1,1),(0,.75,1)),((0,.05,1),(0,.25,1)),((0,.9,.1),(0,.6,.05)),((.35,0,1),(.55,0,1)),((0,.4,.0),(0,.2,0)),((.9,0,0),(.6,0,0)),((0,.55,1),(0,.35,1))]
def zebra2_sc(s):
    S,c=surf();t=s.t;b=s.b;c.save();z=1.18-.08*s.p;c.translate(960,540);c.rotate(-.05+.06*s.p);c.scale(z,z);c.translate(-960,-540)
    zebra_ground(c,(.55,.25,.05),(0,.0,.05),(.10,.20,.55))
    r=random.Random(6)
    for k in range(16):x,y,q=r.uniform(100,1800),r.uniform(0,1080),r.uniform(20,56);smooth(c,[(x+q*1.7*cos(a)*r.uniform(.8,1.2),y+q*.7*sin(a)*r.uniform(.8,1.2)) for a in np.linspace(0,2*pi,9)[:-1]],True,1);fill(c,(.10,.08,.30))
    pos=lambda q:(lerp(200,1760,q/(4*BAR))+80*sin(q*3),540+250*sin(q*2.1+.4));hx,hy=pos(t)
    slow=min(t,2.6)+ (1-math.exp(-max(0,t-2.6)*1.2))/1.2   # people slow down and stop
    L_=CROWD[:74]
    pts=[(u,u['x'],flow(u,slow+3)) for u in L_]
    for u,x,y in pts:
        c.save();c.translate(x,y);c.rotate(.5);c.rectangle(0,-u['s']*.7,170,u['s']*1.4);c.set_source(grad(0,0,170,0,(0,(.95,.45,0,.75)),(1,(.95,.45,0,0))));c.fill();c.restore()
    for u,x,y in pts:
        i=u['k'];hit=(x-200)/1560*16*.80+((i*7)%5)*.25;col=ease((b-hit)/.5);cl=ease((b-hit-1.4)/.8);fa=ease((b-hit-1.6)/.6);uc,ul=UC[i%7];ang=pi/2 if u['d'] else -pi/2;ang2=atan2(hy-y,hx-x);ang=ang+((ang2-ang+pi)%(2*pi)-pi)*fa
        body=lerp(u['c'],((0,.85,1),(.6,0,1),(0,.6,0),(.8,.3,0),(0,.1,1),(.35,0,0))[i%6],col);amp=1 if t<2.6 else max(0,1-(t-2.6))
        topman(c,x,y,u['s']*1.15,ang,(s.B*pi/2+u['ph'])*1 if amp>.5 else 0,body,(1,.55,0) if i%3 else (.35,.8,.7),face=(0,.30,.36,fa),umb=(u['s']*2.5*(1-cl)*(1+.12*math.exp(-max(0,b-hit)*3)*(b>hit)),lerp((1,.5,0),uc,col),lerp((.82,.3,0),ul,col)) if cl<.97 else None)
    P=trail(pos,t,1.2,(-60,0),n=60,t0=-1);wake(c,P,46,.9,cols=((0,.05,1),(0,.95,1)));vy=(pos(t+.05)[1]-hy)/.05
    c.save();c.translate(60,84);butterfly(c,hx,hy,170,yaw=-.2,pitch=-.15,roll=-pi/2-atan2(vy,300),flap=flapf(s.B),tones=[(.95,.45,0)]*3,edge=(.95,.45,0),detail=False);c.restore()
    hero(c,hx,hy,190,s.B,'py',yaw=-.2,pitch=-.15,roll=-pi/2-atan2(vy,300),patch=True);c.restore();return arr(S),PY
# ============ 3:25 running back to 1999 ============
def flower_row(c,sc,gy,grow,B):
    r=random.Random(17)
    for k in range(26):
        x=(k*150+r.uniform(-40,40)-sc*1.25)%3900-300;q=r.uniform(34,58);dy=r.uniform(20,120)
        if x>W+120 or grow<=0:continue
        sunflower2(c,x,gy+40+dy+(1-grow)*160,q*(.4+.6*grow),r.uniform(-.3,.3)+.1*sin(B*pi+k),k)
def sunflower2(c,x,y,r,ang,seed):
    c.move_to(x,y);c.line_to(x,y+300);stroke(c,(.8,0,1),r*.16);c.save();c.translate(x,y);c.rotate(ang);c.scale(1,.86)
    for ring,(n,l,wd,col) in enumerate(((16,1.0,.18,(0,.45,1)),(14,.86,.17,(0,.08,1)))):
        for k in range(n):
            c.save();c.rotate(2*pi*k/n+ring*.2);q=l*r;c.move_to(r*.3,0);c.curve_to(r*.5,-wd*r*1.3,q*.85,-wd*r,q,0);c.curve_to(q*.85,wd*r,r*.5,wd*r*1.3,r*.3,0);fill(c,col);c.restore()
    circ(c,0,0,r*.44);fill(c,(.85,.8,.6));circ(c,-r*.04,-r*.05,r*.30);fill(c,(.5,.85,.8));c.restore()
def runback_sc(s):
    S,c=surf();t=s.t;b=s.b;GY=850;HX=720;PX=430.;d=min(b,27)+max(0,min(b-27,5))*.55;sc=d*PX;yr=max(1999,2026-b);p=ease(b/26)
    c.set_source(grad(0,0,0,GY,(0,(lerp(.55,.80,p),lerp(.35,.0,p),0)),(.5,(lerp(.12,.45,p),lerp(.50,.05,p),lerp(.25,.05,p))),(1,(0,lerp(.35,.12,p),lerp(1,.55,p)))));c.paint()
    sy=lerp(700,400,ease(b/30));circ(c,1240,sy,330);fill(c,(0,.12,1));circ(c,1240,sy,258);fill(c,(0,0,.55))
    c.set_source_surface(levee.FAR,round(-t*30),120);c.paint()
    puffrow(c,GY-90,71,74,(.18,.35,.3),(0,.10,.30),(.06,.2,.3),x0=-200-t*30,x1=2600)
    cityrow(c,GY-30,4,(26,86),(30,190),(.35,.55,.30),(0,0,.9),off=sc*.10,span=2600,winp=.26,wsz=(5,7),wst=(11,15));c.rectangle(0,GY-36,W,40);fill(c,(.55,.0,.6))
    c.rectangle(0,GY,W,300);fill(c,(.62,0,1));poly(c,[(-10,GY+8),(W+10,GY+8),(W+10,GY+44),(-10,GY+44)]);fill(c,(.04,.10,.25))
    for x0,h,dd,w in act2.RGR:x=(x0-sc)%2300-100;yb=GY+dd;c.move_to(x,yb+6);c.curve_to(x,yb-h*.5,x-4,yb-h*.8,x-10,yb-h);stroke(c,(.75,0,1),w)
    for x0,yb,h,q in act2.RGB:x=(x0-sc*1.25)%2300-100;c.move_to(x,yb);c.curve_to(x,yb-h*.5,x-5,yb-h*.8,x-12,yb-h);stroke(c,(.95,.1,1) if q else (.30,0,1),2.6)
    for y in range(28):
        x=HX+(y-d)*PX
        if -120<x<W+120:
            hot=max(0,1-abs(b-y)*2.2) if b<28 else (y==27)*1.;z=1+.16*hot;c.rectangle(x-5,GY+34,10,104);fill(c,(1,.4,0));c.rectangle(x-66*z,GY+72-25*z,132*z,50*z);fill(c,(0,0,0) if not hot else (0,.05,1));c.rectangle(x-66*z,GY+72-25*z,132*z,50*z);stroke(c,(1,.4,0),3);text(c,x,GY+86+2*hot,str(2026-y),40*z,(1,.5,0),'Klee One')
    # the older selves come off like pages and scatter
    for q in range(max(0,int(b)-3),min(27,int(b)+1)):
        x=HX+(q-d)*PX;e=b-q
        if x>-300 and e>.10:
            kd,h,bg=kindof(2026-q);u,uc=surf();runner(uc,x,GY+30,h*1.12,q*pi+.35,kd,col=(0,.55,1),skin=(0,.55,1),shirt=(0,.55,1),lean=.24,bag=bg);c.set_source_surface(u);c.paint_with_alpha(max(0,.62-.16*e))
            r=random.Random(q)
            for k in range(12):
                v=max(0,e-.3);xx=x+r.uniform(-60,60)-v*r.uniform(-20,120);yy=GY-r.uniform(20,h)-v*r.uniform(40,130);mini(c,xx,yy,11*min(1,v),r.uniform(-1,1)+v,.9*sin(v*9+k),(0,.9,1),(0,.4,1))
    flower_row(c,sc,GY,ease((b-9)/12),s.B)
    kd,h,bg=kindof(yr);ph=min(b,28)*pi+.35;J=max(0,b-28);jy=0
    if J>0:u=min(1,J/3.7);jy=360*(1-(1-u)**2.2)
    near=ease(b/27.5);pos=lambda q:(lerp(1720,1045,ease(q/BEAT/28))+60*sin(q*2.1)*(1-ease(q/BEAT/28)),lerp(170,330,ease(q/BEAT/28))+50*sin(q*1.9)*(1-ease(q/BEAT/28)*.6))
    hxy=pos(t);sz=lerp(30,150,near)
    if b<28.5:P=trail(pos,t,1.5,(-430,0),n=60,t0=-2);wake(c,P,lerp(14,56,near),lerp(.3,.9,near),cols=((0,.05,1),(0,.95,1)))
    if kd=='adult':kw=dict(col=(1,.25,0),skin=(0,.34,.40),shirt=(1,.25,0))
    elif bg:kw=dict(col=(1,.2,0),skin=(0,.34,.40),shirt=(0,0,0)) if kd=='teen' else dict(col=(1,0,0),skin=(0,.40,.45),shirt=(0,0,0),hat=(0,.95,1))
    else:kw=dict(col=(1,.2,0),skin=(0,.34,.40),shirt=(0,.10,1))
    hd=runner(c,HX+jy*.18,GY+30-jy,h*1.12*(1+.10*(J>0)),ph if J<=0 else 28*pi+.35,kd,lean=.24 if J<=0 else .10,bag=bg,look=.30,reach=ease((b-25)/2),**kw)
    x,y=hxy
    if J>0:k=ease(J/2.6);x,y=lerp(hxy[0],hd[0]+26,k),lerp(hxy[1],hd[1]-40,k)
    hero(c,x,y,sz,s.B,'py',yaw=-.35,pitch=-.45,roll=-.45,patch=True,flap=None if J<2.2 else .35+.2*math.exp(-(s.B%1)*2),detail=sz>30)
    if J>1.6:
        k=min(1,(J-1.6)/.7)
        for i in range(14):a=2*pi*i/14;r0=170+60*k;c.move_to(x+cos(a)*r0,y+sin(a)*r0);c.line_to(x+cos(a)*(r0+90*(1-k)+4),y+sin(a)*(r0+90*(1-k)+4));stroke(c,(0,0,0),12*(1-k)+.2)
    return arr(S),PY
# ============ 3:37 every window opens ============
WR=random.Random(23);WINS=[(WR.uniform(0,9.4),WR.randrange(8),WR.randrange(6),WR.uniform(-1,1)) for _ in range(80)]
def windows_sc(s):
    S,c=surf();t=s.t;b=s.b;c.set_source_rgb(.85,.12,0);c.paint();cw,ch=330,262;cam=-t*46;z=1.12-.10*ease(b/12);c.save();c.translate(960,540);c.scale(z,z);c.translate(-960,-540);fly=[]
    for r_ in range(-1,7):
        for k in range(6):
            x=30+k*cw;y=-60+r_*ch+cam
            if y>H+60 or y<-ch-60:continue
            i=(r_+1)*6+k;q0,cc,wc,dr=WINS[i];q0=int(q0*2)/2;on=ease((b-q0)/.25);op=back((b-q0)/.5) if b>q0 else 0
            bgc=((0,.05,1),(0,.55,.15),(0,.15,.4),(.25,0,.15),(0,.35,1),(0,.0,.35))[wc]
            c.rectangle(x-12,y-12,cw-18,ch-20);fill(c,lerp((1,.35,0),(1,.55,0),on));c.rectangle(x,y,cw-42,ch-44);fill(c,lerp((1,.40,0),bgc,on))
            if on>.05:
                w_,h_=cw-42,ch-44;c.save();c.rectangle(x,y,w_,h_);c.clip();px=x+w_*(.38+.1*dr);kid=(i%4==0);hh=h_*(1.25 if not kid else 1.0);sh=((0,0,0),(0,.9,1),(.7,.1,0),(0,.2,1),(0,.6,.05),(.5,0,.9))[i%6]
                if sh==bgc:sh=(0,0,0)
                boyback(c,px,y+h_*1.42,hh*1.05,col=(1,.6,0),shirt=sh,skin=(0,.34,.40),hat=(1,.6,0) if i%3 else (.3,.8,.7),armL=.15+.55*on,armR=.35+.5*math.exp(-max(0,b-q0-.4)*.6)*on,face=True);c.restore()
                # casements swing out
                for sd in (-1,1):
                    x0=x if sd<0 else x+w_;w1=w_*.34*op;P=[(x0,y),(x0+sd*w1,y-16*op),(x0+sd*w1,y+h_+16*op),(x0,y+h_)];poly(c,P);fill(c,(.12,0,.12,.85));poly(c,P);stroke(c,(0,0,0),7)
            else:
                c.rectangle(x+(cw-42)/2-4,y,8,ch-44);fill(c,(1,.55,0));poly(c,[(x+30,y),(x+70,y),(x,y+ch-44),(x,y+ch-120)]);fill(c,(.7,.2,0))
            for j in range(3):
                u=(b-q0-.35-j*1.0)*BEAT
                if u>0:
                    r=random.Random(i*7+j);ax,ay=x+150,y+90;vx,vy=r.uniform(-220,260),r.uniform(-260,-60);k2=u*1.1;sx=ax+vx*u+40*sin(u*4+i);sy=ay+vy*u-60*u*u;sc_=min(r.uniform(70,128),26+(u**1.4)*r.uniform(26,70))
                    if -200<sx<W+200 and sy>-260:fly.append((sc_,sx,sy,r.uniform(-.6,.6)+.4*sin(u*3),.55+.5*sin(s.B*2*pi+j+i),PAPERS[r.randrange(8)],i*7+j))
    c.restore();fly.sort()
    for sc_,x,y,a,fl,(p,q),sd in fly:paperfly(c,x,y,sc_,a,fl,p,q,sd,det=44)
    pos=lambda q:(300+q*360,900-q*190+60*sin(q*3.4));x,y=pos(t);P=trail(pos,t,1.3,(-90,20),n=60,t0=-1);wake(c,P,60,1.0,cols=((0,.05,1),(0,.95,1)));hero(c,x,y,205,s.B,'py',yaw=-.35,pitch=-.45,roll=-.7,patch=True)
    return arr(S),PY
# ============ 3:41 six kinds of paper ============
def tex(c,k):
    """a sheet, 2.6 x 2 units, centred"""
    c.rectangle(-1.4,-1.1,2.8,2.2);fill(c,((0,0,0),(0,.35,.25),(0,.18,.02),(0,0,.12),(.10,0,.25),(0,0,0))[k]);r=random.Random(k+4)
    L=lambda x0,y0,x1,y1,col,w:(c.move_to(x0,y0),c.line_to(x1,y1),stroke(c,col,w))
    if k==0:     # exam
        for i in range(9):y=-.62+i*.2;L(-1.2,y,-1.2+r.uniform(.6,1.5),y,(.9,.3,0),.022);(L(.55,y-.05,.62,y+.03,(0,1,.4),.03),L(.62,y+.03,.76,y-.10,(0,1,.4),.03)) if i%4!=3 and i>1 else None
        text(c,.86,-.55,'100',.52,(0,1,.4),'Yomogi');L(.45,-.44,1.28,-.50,(0,1,.4),.03);L(.47,-.37,1.25,-.42,(0,1,.4),.03)
    if k==1:     # ticket
        c.rectangle(-1.25,-.95,2.5,1.9);stroke(c,(.2,.9,.3),.03);text(c,0,-.45,'乗車券',.30,(1,.6,0));text(c,0,.12,'1999 ▶ 2026',.36,(1,.6,0),'Klee One');text(c,0,.55,'下車前途無効',.17,(1,.6,0));circ(c,1.0,-.62,.10);fill(c,(1,.6,0))
        for i in range(24):L(-1.2+i*.1,.75,-1.2+i*.1,.9,(1,.6,0),.02+.03*r.random())
    if k==2:     # love letter
        for i in range(8):L(-1.2,-.7+i*.22,1.2,-.7+i*.22,(0,.55,.05),.012);
        for i in range(8):
            y=-.75+i*.22;x=-1.1
            while x<.95-.3*(i==7):w=r.uniform(.05,.12);c.move_to(x,y);c.curve_to(x+w*.3,y-.10,x+w*.7,y+.04,x+w,y-.05);stroke(c,(1,.3,0),.02);x+=w+.04
        for x,y,q in ((.0,.05,.5),(.86,-.72,.16),(-.96,.72,.18)):c.move_to(x,y+q*.8);c.curve_to(x-q*1.3,y,x-q*.7,y-q*.9,x,y-q*.25);c.curve_to(x+q*.7,y-q*.9,x+q*1.3,y,x,y+q*.8);fill(c,(0,1,.25,.85))
    if k==3:     # sheet music (an invented run of notes)
        for st in range(4):
            y0=-.82+st*.46
            for i in range(5):L(-1.3,y0+i*.055,1.3,y0+i*.055,(1,.5,0),.010)
            for i in range(13):
                x=-1.1+i*.185;p=r.randrange(9);y=y0+.24-p*.0275;c.save();c.translate(x,y);c.rotate(-.3);c.scale(1.35,1);circ(c,0,0,.032);c.restore();fill(c,(1,.5,0));up=p<5;L(x+(.038 if up else -.038),y,x+(.038 if up else -.038),y-(.19 if up else -.19),(1,.5,0),.014)
    if k==4:     # map
        for i in range(7):
            P=[(-1.4+j*.4,-.9+i*.3+r.uniform(-.09,.09)) for j in range(8)];smooth(c,P,False,1);stroke(c,(0,0,0),.055)
        for i in range(6):P=[(-1.1+i*.44+r.uniform(-.09,.09),-1.1+j*.4) for j in range(7)];smooth(c,P,False,1);stroke(c,(0,0,0),.05)
        smooth(c,[(-1.4,.5),(-.6,.2),(.1,.45),(.7,.0),(1.4,.15)],False,1);stroke(c,(.75,0,0),.17);smooth(c,[(-1.4,-.4),(-.3,-.25),(.5,-.6),(1.4,-.5)],False,1);stroke(c,(0,.55,1),.06)
        for x,y in ((.35,-.35),(-.7,.0)):circ(c,x,y-.14,.10);fill(c,(0,1,.4));poly(c,[(x-.085,y-.10),(x+.085,y-.10),(x,y+.06)]);fill(c,(0,1,.4));circ(c,x,y-.14,.04);fill(c,(0,0,0))
    if k==5:     # receipt
        text(c,0,-.74,'深夜便利店',.24,(1,.4,0));
        for i in range(6):y=-.5+i*.17;L(-1.1,y,-1.1+r.uniform(.5,1.0),y,(1,.4,0),.035);L(1.1-r.uniform(.2,.4),y,1.1,y,(1,.4,0),.035)
        L(-1.15,.52,1.15,.52,(1,.4,0),.014)
        x=-.9
        while x<.9:w=r.uniform(.012,.05);c.rectangle(x,.62,w,.32);fill(c,(1,.4,0));x+=w+r.uniform(.012,.04)
BGS=(((0,.95,1),(0,.75,1)),((.75,0,.1),(.55,0,.05)),((0,.05,1),(0,.22,1)),((0,.55,0),(0,.35,0)),((0,.6,1),(0,.45,1)),((.55,0,1),(.35,0,1)))
def texfly(c,x,y,sz,k,fl,roll=0.):
    c.save();c.translate(x,y);c.rotate(roll)
    for sd in (-1,1):
        for fi in (3,4,5,0,1,2):
            P,tn=FACETS[fi];w=cos(fl if fi<3 else fl*.86);q=[(sd*u*w*sz,-v*sz) for u,v in P];poly(c,q);c.save();c.clip();c.save();c.scale(w*sz*.92,sz*.92);tex(c,k);c.restore()
            sh=(.0,.14,.30)[min(2,tn+(1 if sd>0 else 0)*(tn>0))]
            if sh:poly(c,q);fill(c,(.8,.1,0,sh))
            c.restore();poly(c,q);stroke(c,(1,.5,0) if k!=1 else (0,0,0),4)
    poly(c,[(0,-.46*sz),(.03*sz,-.1*sz),(0,.44*sz),(-.03*sz,-.1*sz)]);fill(c,(1,.8,0));c.restore()
def papers_sc(s):
    S,c=surf();b=s.b;k=min(5,int(b//2));u=b-2*k;A_,B_=BGS[k];c.set_source_rgb(*A_);c.paint()
    for i in range(24):
        a=2*pi*i/24+s.t*.25*(1 if k%2 else -1);poly(c,[(960,540),(960+cos(a)*1300,540+sin(a)*1300),(960+cos(a+pi/24)*1300,540+sin(a+pi/24)*1300)]);fill(c,B_)
    if u<1:
        e=eout(u/.3,4);v=ease((u-.62)/.38);c.save();c.translate(960,540);c.rotate(lerp(-.5,-.06,e)+.03*u);z=lerp(700,430,e);c.scale(z*(1-.85*v),z);c.save();c.translate(.03,.04);c.rectangle(-1.4,-1.1,2.8,2.2);fill(c,(1,.6,0,.9));c.restore();c.rectangle(-1.4,-1.1,2.8,2.2);c.clip();tex(c,k);c.restore()
    else:
        w=u-1;o=eout(w/.35,4);y=540-60*w-300*ein(max(0,w-.55)/.45,2);r=random.Random(k)
        for i in range(12):a=2*pi*i/12;r0=430+240*o;c.move_to(960+cos(a)*r0,540+sin(a)*r0);c.line_to(960+cos(a)*(r0+130*(1-w)),540+sin(a)*(r0+130*(1-w)));stroke(c,(0,0,0),14*(1-w)+.2)
        texfly(c,960+20*sin(b*3),y,lerp(300,470,o),k,lerp(1.4,.12,o)+.75*math.exp(-abs(w-.62)*9),roll=(-1 if k%2 else 1)*.10)
    return arr(S),PY
# ============ 3:45 looking up ============
SR=random.Random(11);SW=[(SR.random(),SR.randrange(2),SR.gauss(0,.20),SR.gauss(0,.11),SR.uniform(.7,1.25),SR.uniform(-.5,.5),SR.uniform(0,6.28),SR.randrange(8)) for _ in range(1150)]
def spiral_sc(s):
    S,c=surf();t=s.t;b=s.b;VX,VY=960,500;c.save();c.translate(960,540);c.rotate(-.12+.05*t);zz=1.22;c.scale(zz,zz);c.translate(-960,-540)
    c.set_source(rgrad(VX,VY,0,1050,(0,(0,.0,.25)),(.22,(0,.12,.85)),(.42,(0,.55,.80)),(.66,(.16,.85,.30)),(1,(.66,.75,0))));c.paint();r=random.Random(3)
    for k in range(40):
        a=r.uniform(0,2*pi)+t*.1;r0=r.uniform(150,420);r1=r0+r.uniform(120,420);w=r.uniform(4,15);ribbon(c,[(VX+cos(a+.12*v)*(r0+(r1-r0)*v),VY+sin(a+.12*v)*(r0+(r1-r0)*v)*.8) for v in np.linspace(0,1,14)],lambda v:w*sin(pi*v)**.7+.2);fill(c,(0,.0,.45) if r0<300 else (.0,.42,.75))
    pj=well(c,VX,VY,((.88,.22,0),(.74,.10,0),(1,.55,0),(.60,0,0)),((0,.10,.95),(.42,.25,.1)),dz=-t*.12)
    L_=[]
    for q0,arm,g1,g2,sz,ra,fp,pp in SW:
        q=((q0**1.25)+t*.055)%1;z=.95+7.4*q;th=arm*pi+.15+z*.80+g1+t*.55;r_=(.98 if z<2.6 else .98+.30*(z-2.6))*(1+g2);X,Y=pj(cos(th)*r_,sin(th)*r_*.80,z);sc=.098*560/z*sz
        if -120<X<W+120 and -120<Y<H+120:L_.append((z,X,Y,sc,th+pi/2+ra,1.05*sin(s.B*2*pi+fp),pp))
    L_.sort(key=lambda q:-q[0])
    for i,(z,X,Y,sc,a,fl,pp) in enumerate(L_):paperfly(c,X,Y,sc,a,fl,*PAPERS[pp],seed=pp,det=60)
    c.restore();e=ease(b/16);x,y=960+40*sin(t*1.6),lerp(620,480,e)
    if b>=0:
        P=np.array([(x+(v**1.2)*170*sin(v*4.4+t*1.5),y+20+v*(720-120*e)) for v in np.linspace(0,1,60)][::-1]);wake(c,P,60,1.1,cols=((0,.05,1),(0,.95,1)))
    hero(c,x,y,lerp(250,176,e)*(1+.03*s.kick),s.B,'py',yaw=.20*sin(t*1.3),pitch=-.42,roll=.14*sin(t*1.7),flap=.08+1.0*math.exp(-(s.B%1)*3),patch=True)
    return arr(S),PY
# ============ 3:51 over the sea again, all of them ============
FR=random.Random(19);FL=[(FR.random(),FR.gauss(0,1),FR.gauss(0,1),FR.uniform(.7,1.3),FR.uniform(0,6.28),FR.randrange(8)) for _ in range(620)]
def seaall_sc(s):
    S,c=surf();t=s.t;b=s.b;HY=560;c.set_source(grad(0,0,0,HY,(0,(.70,.25,0)),(.5,(.20,.45,.15)),(1,(0,.30,.85))));c.paint();SX,SY=1120,HY-90
    for k in range(24):a=-pi*(k+.5)/24+.03*sin(t);poly(c,[(SX,SY),(SX+cos(a-.035)*1700,SY+sin(a-.035)*1700),(SX+cos(a+.035)*1700,SY+sin(a+.035)*1700)]);fill(c,(0,.12,.9,.55) if k%2 else (0,.45,.9,.35))
    circ(c,SX,SY,250);fill(c,(0,.10,1));circ(c,SX,SY,196);fill(c,(0,0,.5));puffrow(c,HY-14,61,64,(.15,.45,.4),(0,.15,.4),(.05,.3,.4),x0=-100-t*8,x1=760);puffrow(c,HY-10,62,76,(.15,.45,.4),(0,.15,.4),(.05,.3,.4),x0=1500-t*8,x1=2200)
    c.rectangle(0,HY,W,H);c.set_source(grad(0,HY,0,H,(0,(.45,.40,.35)),(.3,(.80,.25,.05)),(1,(1,.15,0))));c.fill();r=random.Random(3)
    for k in range(120):
        z=((r.random()-t*.5)%1);z=z*z;y=HY+6+z*540;w=(30+z*300)*(.4+r.random());x=SX+(r.random()-.5)*(160+z*700);c.move_to(x-w/2,y);c.line_to(x+w/2,y);stroke(c,(0,.05,1) if k%3 else (0,.75,1),2+z*12)
    for k in range(38):
        z=((k/38-t*.32)%1);zz=z**2.4;y=HY+4+zz*660;x0=960+(((k*733)%1000)/1000*W*1.4-W*.2-960)*(.35+zz*1.5);l=(50+zz*620)*(.7+.6*((k*37)%10)/10);am=2+zz*30;P=[(x0-l/2+l*i/16,y-am*max(0,sin(i/16*pi*3+k))**1.5) for i in range(17)];poly(c,P+[(x0+l/2,y+am*.45),(x0-l/2,y+am*.45)]);fill(c,(0,.05,.1) if k%2 else (.3,.3,.1))
    for q0,sc_,x0,x1,dd in ((1.0,250,150,900,1),(7.6,330,1800,900,-1)):
        u=(b-q0)/5.4
        if 0<u<1:
            a=lerp(-1.05,.95,u);x=lerp(x0,x1,u);y=HY+240+sc_*.2-sin(u*pi)*430;c.save();c.rectangle(0,-200,W,HY+200+210);c.clip();c.translate(x,y);c.scale(dd,1);whale(c,0,0,sc_,a,col=(1,.30,0),belly=(0,.15,.25),rim=(0,.6,1));c.restore()
            for xx,on in ((x0+80*dd,u<.42),(x1-60*dd,u>.70)):
                if on:
                    v=u if u<.5 else u-.70
                    for k in range(3):c.save();c.translate(xx,HY+212);c.scale(1,.16);circ(c,0,0,100+k*60+v*500);c.restore();stroke(c,(0,0,0),5)
                    for k in range(26):rr=random.Random(k);px=xx+rr.uniform(-140,140)*(1+v*5);py=HY+205-rr.uniform(200,1100)*v+2600*v*v;(circ(c,px,py,rr.uniform(3,12)),fill(c,(0,0,0) if k%3 else (0,.1,.9))) if py<HY+215 else None
    # the stream of paper : from behind us towards the light
    L_=[]
    for q0,g1,g2,sz,fp,pp in FL:
        q=(q0+t*.10)%1;z=.55+9*q**1.4;sp=.36+.12*z**.5;X=960+(g1*sp*430)/z*2.7+ (SX-960)*(1-1/(1+q*4))*1.25+110*sin(q*7-t*.9)/z*2;Y=430+(330/z)+(g2*sp*250)/z*2.5-110*ease(q*1.4);sc=52/z*sz
        if z<1.0:continue
        L_.append((z,X,Y,sc,g1*.3+.2*sin(t*2+fp),1.05*sin(s.B*2*pi+fp),pp))
    L_.sort(key=lambda q:-q[0])
    for z,X,Y,sc,a,fl,pp in L_:
        if -100<X<W+100 and -100<Y<H+100:paperfly(c,X,Y,sc*1.5,a,fl,*PAPERS[pp],seed=pp,det=50)
    x,y=960+180*sin(t*1.1),500+50*sin(t*1.9);P=[]
    for a in np.linspace(0,1.1,50):k=1+a*a*1.8;P.append((960+(180*sin((t-a)*1.1))*k,500+50*sin((t-a)*1.9)+a*170+a*a*330))
    wake(c,np.array(P[::-1]),110,1.7,cols=((0,.05,1),(0,.95,1)));hero(c,x,y,215,s.B,'py',yaw=.2*sin(t*1.1+1.7),pitch=-.85,roll=-.3*cos(t*1.1),flap=.05+1.0*math.exp(-(s.B%1)*3),patch=True)
    return arr(S),PY
# ============ 3:57 into the sun ============
def sun_sc(s):
    S,c=surf();b=s.b;t=s.t;u=b/8;R_=lerp(300,1500,ein(u,2.2));wh=ease((b-3.6)/3.6)
    c.set_source(rgrad(960,520,200,1300,(0,(0,.55,1)),(.5,(0,.95,.8)),(1,(.5,.95,.2))));c.paint()
    for k in range(28):a=2*pi*k/28+t*.12;poly(c,[(960+cos(a-.03)*R_*1.1,520+sin(a-.03)*R_*1.1),(960+cos(a)*(R_*1.1+1500),520+sin(a)*(R_*1.1+1500)),(960+cos(a+.03)*R_*1.1,520+sin(a+.03)*R_*1.1)]);fill(c,(0,.10,1))
    circ(c,960,520,R_);fill(c,lerp((0,.10,1),(0,0,0),wh*.98));circ(c,960,520,R_*.78);fill(c,lerp((0,0,.5),(0,0,0),wh))
    r=random.Random(4)
    for k in range(120):
        a=r.uniform(0,2*pi);v=(r.random()+t*.16)%1;d=lerp(1300,120,v**.8);sc=lerp(120,6,v**.6)*r.uniform(.4,1)*(1-wh*.0);p,q=PAPERS[k%8]
        if d>R_*.0+60 and sc>2:paperfly(c,960+cos(a+v*1.4)*d,520+sin(a+v*1.4)*d*.8,sc*(1-ease((b-5)/2)),a+pi/2,1.05*sin(s.B*2*pi+k),p,q,seed=k,det=50)
    sz=lerp(300,26,ease(b/7.6));y=520+lerp(120,0,ease(b/6))+14*sin(t*4)
    P=np.array([(960+30*sin(v*6-t*4)*(1-v)*0+v*220*sin(t*1.2+v*2),y+v*v*620) for v in np.linspace(0,1,50)][::-1])
    if b<6:wake(c,P,lerp(110,10,ease(b/6)),lerp(1.7,.1,ease(b/6)),cols=((0,.05,1),(0,.95,1)))
    hero(c,960+30*sin(t*2)*(1-u),y,sz,s.B,'py',yaw=0,pitch=-.6,roll=.08*sin(t*3),flap=.05+1.0*math.exp(-(s.B%1)*3),patch=True,detail=sz>30);return arr(S),PY
# ============ 4:00 1999, the same night ============
def sleeper(c,x,y,s,un=0.,breath=0.):
    """boy asleep over the desk ; un = how much of him is still only blue"""
    sk=(.14*un,.62,.45);hat=(.05+.6*un,1,.35);b_=breath*s*.012
    capsule(c,(x-s*.62,y+s*.56),(x-s*.10,y+s*.60),s*.115,s*.10);fill(c,(1,0,.1));c.rectangle(x-s*.92,y+s*.66,s*.56,s*.05);c.rectangle(x-s*.86,y+s*.70,s*.05,s*.6);c.rectangle(x-s*.48,y+s*.70,s*.05,s*.6);fill(c,(1,0,.2))
    B=[(x-s*.66,y+s*.66),(x-s*.68,y+s*.36),(x-s*.56,y+s*.06-b_),(x-s*.32,y-s*.10-b_),(x-s*.10,y-s*.07),(x+s*.02,y+s*.08),(x-s*.12,y+s*.32),(x-s*.32,y+s*.66)]
    smooth(c,B,True,.7);fill(c,(0,0,0));smooth(c,B,True,.7);stroke(c,(.55,0,0),3.5)
    for a in ((-.50,.18,-.30,.52),(-.36,.10,-.22,.40)):c.move_to(x+s*a[0],y+s*a[1]);c.curve_to(x+s*(a[0]-.02),y+s*(a[1]+.2),x+s*(a[2]-.1),y+s*a[3],x+s*a[2],y+s*a[3]);stroke(c,(.35,0,0),3)
    capsule(c,(x+s*.06,y+s*.13),(x+s*.50,y+s*.125),s*.055,s*.045);fill(c,sk);circ(c,x+s*.53,y+s*.125,s*.052);fill(c,sk)
    capsule(c,(x-s*.20,y+s*.05),(x+s*.13,y+s*.13),s*.095,s*.08);fill(c,(0,0,0));capsule(c,(x-s*.20,y+s*.05),(x+s*.13,y+s*.13),s*.095,s*.08);stroke(c,(.55,0,0),3.5);capsule(c,(x-s*.22,y+s*.04),(x+s*.05,y+s*.11),s*.085,s*.075);fill(c,(0,0,0))
    c.save();c.translate(x+s*.13,y-s*.115-b_);c.rotate(.36);circ(c,0,0,s*.20);fill(c,sk);c.new_sub_path();c.arc(-s*.02,0,s*.205,pi*.55,pi*1.2);c.close_path();fill(c,(1,0,.2))
    c.new_sub_path();c.arc(0,-s*.02,s*.22,pi*.98,pi*2.0);c.close_path();fill(c,hat);poly(c,[(s*.14,-s*.06),(s*.40,-s*.03),(s*.39,s*.01),(s*.14,s*.0)]);fill(c,hat)
    c.new_sub_path();c.arc(s*.11,s*.045,s*.032,.1,pi-.1);stroke(c,(1,0,.2),s*.014);c.new_sub_path();c.arc(s*.17,s*.12,s*.022,.2,pi-.4);stroke(c,(1,0,.2),s*.012);c.restore()
def night_sc(s):
    S,c=surf();t=s.t;b=s.b;mr=lerp(1300,118,eout(b/3.2,3.2));mx,my=lerp(960,1130,ease(b/3)),lerp(520,300,ease(b/3))
    def sky(c):
        c.set_source(grad(0,100,0,760,(0,(1,.45,0)),(1,(.72,.15,0))));c.paint();r=random.Random(9)
        for k in range(46):circ(c,r.uniform(470,1450),r.uniform(120,560),r.uniform(1.5,3.6));fill(c,(0,0,.5))
        circ(c,mx,my,min(mr,240));fill(c,(0,0,.30));cityrow(c,770,4,(20,64),(40,100),(1,.5,.1),(0,.05,1),winp=.4)
    room(c,sky,s.B*.5,t);curtain(c,486,120,600,t*.7,1,col=(.12,.05,.25));curtain(c,1434,120,520,t*.7+1.2,-1,col=(.12,.05,.25))
    # lamp and desk
    c.rectangle(0,872,W,300);fill(c,(.80,.35,.25));poly(c,[(660,800),(W+10,800),(W+10,1090),(560,1090)]);fill(c,(.62,.45,.38));poly(c,[(660,800),(W+10,800),(W+10,810),(656,810)]);fill(c,(1,.4,.2));c.move_to(660,800);c.line_to(560,1090);stroke(c,(1,.4,.2),7);c.save();poly(c,[(660,800),(W+10,800),(W+10,1090),(560,1090)]);c.clip();r=random.Random(3)
    for k in range(20):x,y,l=r.uniform(0,W),r.uniform(830,1070),r.uniform(200,600);c.move_to(x,y);c.line_to(x+l,y+r.uniform(-4,4));stroke(c,(.85,.6,.3),2.6)
    c.restore();c.set_source(rgrad(1520,640,30,520,(0,(0,.05,.95,.95)),(1,(0,.2,.9,0))));c.rectangle(900,200,1100,880);c.fill()
    capsule(c,(1660,796),(1640,600),7,7);capsule(c,(1640,600),(1540,560),7,7);fill(c,(1,.5,.2));poly(c,[(1450,640),(1500,540),(1580,540),(1630,640)]);fill(c,(0,1,.4));c.save();c.translate(1540,640);c.scale(1,.16);circ(c,0,0,90);c.restore();fill(c,(0,0,.3));c.save();c.translate(1660,800);c.scale(1,.2);circ(c,0,0,70);c.restore();fill(c,(1,.5,.2))
    c.save();c.translate(1330,905);c.transform(C.Matrix(.44,0,-.16,.18,0,0));diary(c,blank=True,date=('八月二日','',''));c.restore()
    for i,(x,y,col,a) in enumerate(((1010,1000,(0,1,.25),.15),(1110,1035,(0,.25,1),-.12))):crayon(c,x,y,col,.42,a,(0,col[1]*.6,col[2]*.6))
    A=arr(S).copy();pos=lambda q:(lerp(1500,1330,ease((q-1.2)/3.6))+lerp(300,0,ease((q-1.0)/4.4))*cos(q*1.9+.4)-lerp(140,0,ease(q/4)),lerp(250,780,ease((q-1.9)/3.7))+lerp(80,0,ease((q-1)/4.4))*sin(q*2.6))
    m,mc=mask();k=ease((b-3)/9)
    if b>3:x,y=pos(t);mblob(mc,x,y,k*1900,.22)
    ma=marr(m);k_=ma[:,:,None].astype(np.uint16);G=A.copy();G[:,:,2]=np.clip(A[:,:,1].astype(np.float32)*.30+A[:,:,2],0,250).astype(np.uint8);G[:,:,0]=0;G[:,:,1]=0;A=((A*k_+G*(255-k_))//255).astype(np.uint8)
    f,fc=surf();un=1-ease((b-7)/3);sleeper(fc,690,772,390,un,sin(t*1.7));B_=arr(f)
    k2=int(255*(1-un));B_=B_.copy();B_[:,:,0]=(B_[:,:,0].astype(np.uint16)*k2//255);B_[:,:,1]=(B_[:,:,1].astype(np.uint16)*k2//255)
    A=over(A,B_);g,gc=surf();x,y=pos(t);land=ease((t-4.6)/1.0)
    if b>2.4:
        P=trail(pos,t,1.6,(40,-10),n=60,t0=.8)
        if land<1:wake(gc,P,34,.7*(1-land)+.02,cols=((0,.05,1),(0,.95,.4)))
        gc.save();gc.translate(x-6,y+40+30*land);gc.scale(1,.2);circ(gc,0,0,60*land);gc.restore();fill(gc,(1,.4,0,.6))
        hero(gc,x,y,lerp(96,118,land),s.B,'oy',yaw=-.3,pitch=lerp(-.45,-.85,land),roll=-.35*(1-land)+.12,flap=lerp(flapf(s.B*.5+.0),.55+.15*sin(t*2),land),patch=True)
    A=over(A,arr(g))
    if mr>245:   # iris out of the white of the sun
        y_,x_=np.ogrid[:H,:W];d=np.sqrt((x_-mx)**2+(y_-my)**2);w=np.clip((mr-d)/3,0,1)[:,:,None];A=(A*(1-w)).astype(np.uint8);A=np.ascontiguousarray(A)
    return A,OY
def wingpt(x,y,size,yaw,pitch,roll,th,u,v,side=1):
    p=rot(yaw,pitch,roll)@np.array([side*u*cos(th),v,u*sin(th)]);k=4.2/(4.2-p[2]);return (x+p[0]*k*size,y-p[1]*k*size)
# ============ 4:06 the note ============
def note_sc(s):
    S,c=surf();t=s.t;b=s.b;c.save();z=lerp(1.0,2.5,ease((b-3.0)/4.2));fx,fy=lerp(960,1322,ease((b-3)/4.2)),lerp(540,300,ease((b-3)/4.2));c.translate(960,540);c.scale(z,z);c.rotate(.0);c.translate(-fx,-fy)
    from act1 import tabletop
    c.set_source_rgb(.55,.40,.55);c.paint();r=random.Random(3)
    c.rectangle(-300,-300,2600,1700);fill(c,(.35,.40,.62))
    for k in range(60):x,y,l=r.uniform(-300,2000),r.uniform(-200,1300),r.uniform(200,800);c.move_to(x,y);c.line_to(x+l,y+r.uniform(-8,8));stroke(c,(.55,.55,.6),3)
    c.save();c.translate(930,560);c.rotate(-.05);c.save();c.translate(16,20);c.rectangle(-750,-500,1500,1000);fill(c,(1,.5,.2));c.restore();diary(c,blank=True,date=('八月二日','月よう日','はれ'));c.restore()
    for i,(x,y,col,a) in enumerate(((120,930,(0,1,.25),-.5),(60,300,(0,.25,1),1.2))):crayon(c,x,y,col,.8,a,(0,col[1]*.6,col[2]*.6))
    dn=ease(b/2.6);x,y,sz=lerp(1250,1010,dn),lerp(120,560,dn),lerp(560,460,dn);yaw,pit,ro=.02,lerp(-.4,-.10,dn),lerp(-.4,-.08,dn);fl=lerp(.5,.10,ease((b-1.6)/1.2))+.6*math.exp(-(b%1)*3)*(b<2.4)+.03*sin(t*2)
    c.save();c.translate(lerp(90,16,dn),lerp(120,20,dn));butterfly(c,x,y,sz,yaw,pit,ro,fl,tones=[(.8,.4,.3)]*3,edge=(.8,.4,.3),detail=False);c.restore()
    hero(c,x,y,sz,s.B,'oy',yaw,pit,ro,flap=fl,patch=True)
    p0=wingpt(x,y,sz,yaw,pit,ro,fl,.93,.70);p1=wingpt(x,y,sz,yaw,pit,ro,fl,.90,.30);n=5
    for i,ch in enumerate('とどいたよ'):
        q=lerp(p0,p1,i/4);g=min(1,max(0,b-2.2))
        if g>0:c.save();c.translate(*q);c.rotate(-ro*.6);c.select_font_face('Klee One');sz_=48;c.set_font_size(sz_);c.move_to(-sz_/2,sz_*.38);c.text_path(ch);c.set_source_rgba(1,0,0,g);c.fill_preserve();c.set_line_width(2.4);c.stroke();c.restore()
    c.restore();caption(c,'“收到了。”',min(1,(b-6.4)/.6) if b>6.4 else 0,y=1036,sz=56,col=(0,0,0));return arr(S),OY
# ============ 4:10 morning ============
def face_sc(s):
    S,c=surf();t=s.t;b=s.b;op=ease((b-1.0)/.35);sm=ease((b-3)/.6)
    c.set_source(grad(0,0,0,H,(0,(.35,.0,.05)),(1,(.05,.15,.5))));c.paint();c.rectangle(1080,-20,700,640);fill(c,(0,.05,.45));c.rectangle(1080,-20,700,640);c.set_line_width(40);c.set_source_rgb(0,0,0);c.stroke();c.rectangle(1415,-20,24,640);fill(c,(0,0,0));curtain(c,1070,-20,700,t,1,col=(0,0,0),fold=(.25,.1,.1))
    c.rectangle(0,800,W,300);fill(c,(.30,.42,.70));c.rectangle(0,800,W,10);fill(c,(.8,.5,.4))
    sk=(0,.40,.42);x,y,r=780,590-14*sm,300
    smooth(c,[(x-520,820),(x-430,640),(x-200,560),(x+200,560),(x+430,640),(x+520,820)],True,.7);fill(c,(0,0,0));smooth(c,[(x-520,820),(x-430,640),(x-200,560),(x+200,560),(x+430,640),(x+520,820)],True,.7);stroke(c,(.5,0,0),4)
    circ(c,x-r*.98,y+10,54);circ(c,x+r*.98,y+10,54);fill(c,sk)
    c.save();c.translate(x,y);c.rotate(-.05+.05*op);c.scale(1.02,.94);circ(c,0,0,r);c.restore();fill(c,sk)
    c.save();c.translate(x,y);c.rotate(-.05+.05*op)
    c.new_sub_path();c.arc(0,-26,r*1.05,pi*1.0,2*pi);c.close_path();fill(c,(0,1,.35));smooth(c,[(-r*1.02,-30),(-r*.6,-78),(0,-92),(r*.6,-78),(r*1.02,-30),(r*.7,-8),(0,-24),(-r*.7,-8)],True,.7);fill(c,(0,.75,.2));poly(c,[(-r*1.02,-34),(-r*.94,40),(-r*.72,-10)]);poly(c,[(r*1.02,-34),(r*.94,40),(r*.72,-10)]);fill(c,(1,.3,.2))
    for sd in (-1,1):
        ex=sd*104;circ(c,ex*1.45,120,46);fill(c,(0,.75,.45))
        if op<.5:c.new_sub_path();c.arc(ex,54,34,.15,pi-.15);stroke(c,(1,.4,.1),9)
        else:
            c.save();c.translate(ex,58);c.scale(1,op);circ(c,0,0,30);c.restore();fill(c,(1,.55,.1));circ(c,ex+9,47,10);fill(c,(0,0,0))
            if sd>0 or 1:pass
    c.new_sub_path();c.arc(0,104,10,.2,pi-.2);stroke(c,(0,.85,.5),6)
    if sm<.05:c.move_to(-20,158);c.line_to(20,158);stroke(c,(1,.4,.1),7)
    else:c.move_to(-64*sm-12,142);c.curve_to(-40*sm,142+66*sm,40*sm,142+66*sm,64*sm+12,142);c.close_path();fill(c,(1,.6,.2));c.save();c.move_to(-64*sm-12,142);c.curve_to(-40*sm,142+66*sm,40*sm,142+66*sm,64*sm+12,142);c.close_path();c.clip();c.rectangle(-60,138,120,16);fill(c,(0,0,0));c.restore()
    c.restore()
    for sd in (-1,1):capsule(c,(x+sd*470,860),(x+sd*70,850),70,58);fill(c,(0,0,0));capsule(c,(x+sd*470,860),(x+sd*70,850),70,58);stroke(c,(.5,0,0),4)
    capsule(c,(x-190,846),(x+190,846),46,46);fill(c,sk)
    hero(c,1330,770-10*s.kick,190,s.B,'oy',yaw=.55,pitch=-.55,roll=.12,flap=.15+1.0*math.exp(-((s.B/2)%1)*2.6),patch=True);return arr(S),OY
def end_sc(s):
    S,c=surf();t=s.t;b=s.b;c.set_source(grad(0,0,0,H,(0,(.88,0,0)),(1,(.22,0,.05))));c.paint();c.set_source_surface(levee.BIG,round(720-t*10),120);c.paint();c.set_source_surface(levee.FAR,round(-200-t*16),40);c.paint()
    # the house from outside
    c.rectangle(-20,-20,840,1200);fill(c,(0,.10,.55));
    for k in range(16):c.rectangle(-20,20+k*72,840,3);fill(c,(.35,.3,.6))
    poly(c,[(-40,-20),(900,-20),(900,70),(860,104),(-40,104)]);fill(c,(.15,1,.35))
    for k in range(20):c.move_to(k*48,-20);c.line_to(k*48+4,100);stroke(c,(.6,1,.3),4)
    c.rectangle(140,300,560,470);fill(c,(1,.2,.1));c.rectangle(140,300,560,470);c.set_line_width(30);c.set_source_rgb(0,0,0);c.stroke();curtain(c,160,310,440,t,1,col=(0,0,.10),fold=(.3,.1,.1));curtain(c,680,310,440,t+1,-1,col=(0,0,.10),fold=(.3,.1,.1));chime(c,420,300,s.B if s.T<254 else s.B*.0+1.2+0*t)
    up=eout(b/.5,3);x=430;h=700
    hd=boyback(c,x,1090,h,shirt=(0,0,0),skin=(0,.62,.45),hat=(0,1,.35),armR=lerp(.5,.92,up),armL=0)
    # he faces us : cover the back of the head with a face
    hy=1090-h*.875;r=h*.098;circ(c,x,hy+4,r*.98);fill(c,(0,.40,.42));c.new_sub_path();c.arc(x,hy,r*1.1,pi,2*pi);c.close_path();fill(c,(0,1,.35));smooth(c,[(x-r*1.05,hy-4),(x,hy-r*.34),(x+r*1.05,hy-4),(x+r*1.5,hy+6),(x+r*.4,hy+4),(x-r*.6,hy+4)],True,.5);fill(c,(0,.75,.2))
    for sd in (-1,1):c.new_sub_path();c.arc(x+sd*r*.36+6,hy+r*.36,r*.12,pi+.2,2*pi-.2);stroke(c,(1,.5,.1),6);circ(c,x+sd*r*.58+6,hy+r*.56,r*.13);fill(c,(0,.75,.45))
    c.move_to(x-r*.28+6,hy+r*.56);c.curve_to(x-r*.15+6,hy+r*.9,x+r*.15+6,hy+r*.9,x+r*.28+6,hy+r*.56);c.close_path();fill(c,(1,.6,.2))
    c.rectangle(110,770,620,40);fill(c,(0,0,0));c.rectangle(110,806,620,8);fill(c,(.5,.2,.2));c.rectangle(-20,812,840,300);fill(c,(0,.10,.55))
    for k in range(5):c.rectangle(-20,812+k*72,840,3);fill(c,(.35,.3,.6))
    capsule(c,(300,780),(360,776),26,24);fill(c,(0,.40,.42))
    hero(c,hd[1][0]+22,hd[1][1]-66,150,s.B,'oy',yaw=-.3,pitch=-.42,roll=-.25+.05*sin(t*1.6),flap=(.10+.9*math.exp(-t*2.2))+.10*sin(t*2.2)**2,patch=True)
    a=ease((t-1.3)/.7)
    if a>0:
        text(c,1360,520,'1999.8.1 — 2026',56,(1,0,0,a),'Klee One',sp=2)
        text(c,1360,612,'音乐  Butter-Fly / 和田光司',30,(1,0,0,a),'Noto Sans CJK JP',sp=1);text(c,1360,664,'词曲  千綿ヒデノリ    编曲  渡部チェル',26,(1,0,0,a),'Noto Sans CJK JP',sp=1)
    A=arr(S);f=ease((s.T-257.2)/.75)
    if f>0:A=(A*(1-f)).astype(np.uint8);A=np.ascontiguousarray(A)
    return A,OY
LIST=[('mend',121,125,mend_sc),('stairs',125,129,stairs_sc),('roofA',129,131,roofA_sc),('roofB',131,133,roofB_sc),('flood',133,137,flood_sc),('zebra2',137,141,zebra2_sc,dict(slam=.6)),('runback',141,149,runback_sc),('windows',149,152,windows_sc,dict(slam=1)),('papers',152,155,papers_sc),('spiral',155,159,spiral_sc,dict(slam=1)),('seaall',159,163,seaall_sc),('sun',163,165,sun_sc),('night',165,169,night_sc),('note',169,172,note_sc),('face',172,174,face_sc),('end',174,177,end_sc)]
