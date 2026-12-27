from kit import *
BEAT=60/164.92;BAR=4*BEAT;T0=.1795+12*BAR;N=int(round(9*BAR*30));FPS=30
R=random.Random
# ---- cached cloud layers
def mk_far():
    s,c=surf(2600,300);rn=R(4)
    for cx,cy,sc in ((330,150,.55),(120,230,.4),(640,250,.42),(1250,170,.5),(1700,235,.45),(2150,140,.6)):
        puffs(c,[(cx+dx*sc,cy+dy*sc,r*sc) for dx,dy,r in ((-190,30,60),(-110,-5,85),(0,-40,115),(110,-10,90),(200,28,62))],sh=(.16,.10,.2),lit=(0,.03,.12))
    return s
def mk_big():
    s,c=surf(1500,900);rn=R(4);P=[]
    cols=[(1180,210,118),(1300,150,130),(1440,130,140),(1575,185,120),(1090,330,110),(1235,300,150),(1405,280,165),(1570,310,150),(1700,300,105),(1010,470,120),(1140,450,150),(1310,430,175),(1490,440,175),(1660,450,150),(1790,470,120),(930,610,110),(1060,600,150),(1230,590,170),(1420,590,185),(1610,600,170),(1770,610,150),(1890,620,120),(840,700,90),(980,720,120),(1150,720,150),(1340,730,160),(1540,730,160),(1730,730,150),(1880,730,120),(2010,720,110)]
    for x,y,r in cols:
        P.append((x,y,r))
        for k in range(3):
            a=rn.uniform(-pi*1.05,.05);P.append((x+cos(a)*r*.78,y+sin(a)*r*.72,r*rn.uniform(.30,.48)))
    P.sort(key=lambda p:p[1]+p[2]*.3);c.translate(-700,30)
    puffs(c,P,sh=(.36,.10,.12),sh2=(.17,.10,.25),lit=(0,.06,.22));return s
FAR,BIG=mk_far(),mk_big()
TW=2600
def town():
    rn=R(7);o=[];x=0
    while x<TW-60:
        w=rn.uniform(38,110);h=rn.uniform(18,58);d=rn.choice((.52,.62,.45,.7));o.append((x,w,h,d,rn.random()<.55,[rn.random()<.7 for _ in range(12)]));x+=w*rn.uniform(.72,.98)
    return o,[(rn.uniform(0,TW),rn.uniform(12,30)) for _ in range(34)]
TOWN,TREES=town()
r_=R(3);GW=2300
GR=[(r_.uniform(0,GW),r_.random()**1.3,r_.uniform(12,36),r_.uniform(-4,6),r_.choice(((1,0,.5),(.5,0,.8),(1,0,.7))),r_.uniform(1.6,3.2)) for _ in range(1050)]
SPK=[(r_.uniform(0,2200),r_.uniform(828,858),r_.uniform(20,90)) for _ in range(66)]
SF=[(150+k*245+r_.uniform(-50,50),r_.uniform(58,86),r_.uniform(10,120),r_.uniform(-.3,.3),k) for k in range(12)];SFW=12*245
def levee(x):return 846+.0000415*max(0,x+60)**2+.012*(x+60)
def ease(x):x=min(1,max(0,x));return x*x*(3-2*x)
V=560.  # ground speed px/s
KX=600
def bfly(t,bob=1.):
    """screen position; t from scene start; let go at 1 bar"""
    u=t-BAR
    k=[(0,(728,720)),(.35,(850,630)),(.9,(930,480)),(1.7,(1010,330)),(2.9,(1180,410)),(4.1,(1080,240)),(5.4,(1290,300)),(7.0,(1180,380)),(8.6,(1330,250)),(10.2,(1250,330)),(12,(1400,200))]
    if u<=0:return None
    ts=[a for a,_ in k];i=max(0,min(len(k)-2,np.searchsorted(ts,u,side='right')-1));f=(u-ts[i])/(ts[i+1]-ts[i])
    g=lambda j:np.array(k[min(max(j,0),len(k)-1)][1],float);p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2)
    p=.5*((2*p1)+(-p0+p2)*f+(2*p0-5*p1+4*p2-p3)*f*f+(-p0+3*p1-3*p2+p3)*f**3)
    b=u/BEAT;p[1]+=(-13*sin(2*pi*b/2+.6)-7*sin(2*pi*b+.4))*bob;return p
RB=[(-1,.30,4),(-.66,.02,9),(-.30,.35,4),(.02,.0,10),(.36,.22,4),(.62,.05,7),(1,.4,3.5)]
def frame(t):
    s,c=surf();beat=t/BEAT;kick=math.exp(-((t%BAR)/.16))
    c.set_source(grad(0,0,0,820,(0,(.97,0,0)),(.45,(.74,0,0)),(1,(.24,0,0))));c.paint()
    c.set_source_surface(FAR,round(-t*14),410);c.paint()
    c.set_source_surface(BIG,round(730-t*9),-30);c.paint()
    c.rectangle(0,770,W,60);fill(c,(.20,0,0))
    sx=t*120
    for x,w,h,d,g,ww in TOWN:
        x=(x-sx)%TW-150;y0=832
        if x>W:continue
        if g:poly(c,[(x,y0),(x,y0-h),(x+w*.5,y0-h-w*.2),(x+w,y0-h),(x+w,y0)]);fill(c,(d,.75,.2))
        else:c.rectangle(x,y0-h*1.3,w,h*1.3);fill(c,(d,.0,.25))
        for k in range(min(12,int(w/14))):
            if ww[k]:c.rectangle(x+6+k*13,y0-h*.62,6,8);fill(c,(.05,0,.8))
    for x,r in TREES:
        x=(x-sx)%TW-150;circ(c,x,828,r);fill(c,(.82,0,.5))
    c.rectangle(0,822,W,260);fill(c,(.42,0,0))
    for x,y,l in SPK:
        x=(x-t*170)%2200-140;c.move_to(x,y);c.line_to(x+l,y);stroke(c,(0,0,0),2.2)
    # poles : one comes in on every bar, recedes to the left
    ph=t/BAR;PL=[]
    for k in range(-2,12):
        z=1.0+(ph%1)*.55+(k)*.55
        if z<=.42:continue
        x=900+958/z;yb=842+168/z;h=960/z;PL.append((x,yb,h,24/z))
    for f,l in ((.965,-.46),(.965,.46),(.885,-.46),(.885,.46),(.70,.1)):
        pts=[(x+h*.23*l,yb-h*f) for x,yb,h,w in PL]
        for i in range(len(pts)-1):
            a,b=pts[i],pts[i+1];sag=abs(a[0]-b[0])*.10
            c.move_to(*a);c.curve_to(a[0]+(b[0]-a[0])*.33,a[1]+(b[1]-a[1])*.33+sag,a[0]+(b[0]-a[0])*.66,a[1]+(b[1]-a[1])*.66+sag,*b);stroke(c,(1,0,0),max(1.1,3.4*PL[i][3]/24))
    for x,yb,h,w in PL[::-1]:
        c.rectangle(x-w/2,yb-h,w,h+110);fill(c,(1,0,0))
        for f,l in ((.94,.23),(.86,.18)):
            c.rectangle(x-h*l/2,yb-h*f,h*l,w*.7);fill(c,(1,0,0))
            for k in (-.46,-.22,.22,.46):c.rectangle(x+h*l*k-w*.2,yb-h*f-w*.8,w*.4,w*.9);fill(c,(1,0,0))
        c.rectangle(x+w*.5,yb-h*.74,w*1.6,h*.10);fill(c,(1,0,0))
    xs=list(range(-60,2061,60))
    poly(c,[(x,levee(x)) for x in xs]+[(2060,1200),(-60,1200)]);fill(c,(.80,0,.55))
    poly(c,[(x,levee(x)+15) for x in xs]+[(x,levee(x)+48) for x in xs[::-1]]);fill(c,(.06,0,.18))
    for x0,q,h,dx,col,w in GR:
        x=(x0-t*V)%GW-100;yb=1092-q*(1092-levee(x)-78)
        c.move_to(x,yb);c.curve_to(x+2,yb-h*.5,x+6,yb-h*.8,x+12+dx,yb-h);stroke(c,col,w)
    # runner : a footfall on every beat
    rr=1-ease((t-BAR-.15)/.6);un=1-ease((t-BAR-.2)/1.6)
    ky=levee(KX)+36
    ks,kc=surf();hand=runner(kc,KX+10*sin(t*.9),ky,300,beat*pi+.35,'kid',col=(1,0,0),skin=(.14*un,.62,.45),shirt=(0,0,0),hat=(.05+.6*un,.95,.6),look=.12+.28*ease((t-BAR)/.8),reach=rr,lean=.22)
    for x0,r,dy,a,k in SF:
        x=(x0-t*V)%SFW-160
        if x>W+120:continue
        sunflower(c,x,levee(x)+70+dy,r,a+.10*sin(beat*pi+k),k,stem=330)
    world=arr(s).copy()
    # ---- where colour may print
    m=C.ImageSurface(C.FORMAT_A8,W,H);mc=C.Context(m);mc.set_source_rgba(1,1,1,1)
    u=t-BAR;A=None
    if u>0:
        rad=ease(u/3.2)*560+ease((u-3)/4)*300
        for cx,cy,k in ((KX,820,.62),(120,1000,1.0)):
            q=rad*k+1;g=C.RadialGradient(cx,cy,q*.6,cx,cy,q);g.add_color_stop_rgba(0,1,1,1,1);g.add_color_stop_rgba(1,1,1,1,0);mc.set_source(g);mc.paint()
        m.flush();mk=np.frombuffer(m.get_data(),np.uint8).reshape(H,m.get_stride())[:,:W].copy()
        fl=ease((t-4.55*BAR)/(1.1*BAR))*2500      # full sheet prints from bar 7
        if fl>0:
            b=bfly(t);g=C.RadialGradient(b[0],b[1],fl*.75,b[0],b[1],fl+1);g.add_color_stop_rgba(0,1,1,1,1);g.add_color_stop_rgba(1,1,1,1,0);mc.set_source(g);mc.paint()
        # wake : past positions blown back by the run
        L_=min(u,2.9);ages=np.linspace(0,L_,90)
        P=[]
        for a in ages:
            p=bfly(t-a+1e-6,math.exp(-a/.12))
            if p is None:p=np.array((728,720.))
            P.append((p[0]-a*430-a*a*20,p[1]+52*(1-math.exp(-a*1.4))+18*sin(a*2.4-t*1.8)*min(1,a)))
        P=np.array(P[::-1]);d=np.gradient(P,axis=0);nn=np.stack([-d[:,1],d[:,0]],1);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
        tt=np.linspace(0,1,90);sp=(74*np.sin(np.clip(tt*.94+.06,0,1)*pi)**.7*(1-tt*.35))*min(1,u/1.2)+4
        rib=C.ImageSurface(C.FORMAT_A8,W,H);rc=C.Context(rib);rc.set_source_rgba(1,1,1,1)
        for o,a,w0 in RB:
            i0=int(a*89);q=P+nn*(o*sp)[:,None]
            for cc in (rc,mc):
                cc.set_source_rgba(1,1,1,1);ribbon(cc,q[i0:],lambda v:w0*sin(pi*min(1,v+.02))**.6+.3);cc.fill()
        rib.flush();ra=np.frombuffer(rib.get_data(),np.uint8).reshape(H,rib.get_stride())[:,:W]
    m.flush();ma=np.frombuffer(m.get_data(),np.uint8).reshape(H,m.get_stride())[:,:W]
    A=reveal(world,ma)
    if u<=0:mk=ma
    # the boy keeps his own colour from the first frame
    if u>0:
        bx=bfly(t)[0];ramp=(255*np.clip((np.arange(W)-bx+780)/760,0,.95)).astype(np.uint16)[None,:]
        k=ra.astype(np.uint16)
        for ch,v in ((0,240),(1,ramp),(2,0)):A[:,:,ch]=((A[:,:,ch].astype(np.uint16)*(255-k)+v*k)//255).astype(np.uint8)
    A=over(A,reveal(arr(ks),mk))
    f,fc=surf()
    # flap: a hard down-stroke on each beat, glide on the 4th
    b=beat%1;fl=.22+.95*math.exp(-b*3.2)*(1 if int(beat)%4!=3 else .45)
    if u>0:
        p=bfly(t);p2=bfly(t+.05);p1=bfly(max(BAR+1e-3,t-.05));vx,vy=(p2-p1)/.1
        g=ease(u/2.0);sz=58+98*g+18*sin(u*.9)
        butterfly(fc,p[0],p[1],sz,yaw=-.40+.25*sin(u*1.3),pitch=-.55+.12*sin(u*1.9),roll=-.55-math.atan2(vy,460)*.55,flap=fl,main=(0,1,.35),edge=(1,.6,0),seed=3)
    else:
        butterfly(fc,hand[0]+20,hand[1]-24,58,yaw=-.4,pitch=-.5,roll=-.5,flap=.9-.25*math.exp(-b*4),main=(0,1,.35),edge=(1,.6,0),seed=3)
    o=int(round(kick*2))
    return over(A,arr(f))
