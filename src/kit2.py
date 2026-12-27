from kit import *
import functools
BPM=164.92;BEAT=60/BPM;BAR=4*BEAT;T00=.1795;FPS=30
def KT(k):return T00+k*BAR
def KF(k):return int(round(KT(k)*FPS)) if k>0 else 0
OY=('blue','orange','yellow');PY=('blue','pink','yellow');NI=('blue','orange','night')
def ease(x):x=min(1.,max(0.,x));return x*x*(3-2*x)
def eout(x,n=3):x=min(1.,max(0.,x));return 1-(1-x)**n
def ein(x,n=3):return min(1.,max(0.,x))**n
def lerp(a,b,t):
    if isinstance(a,(tuple,list)):return tuple(x+(y-x)*t for x,y in zip(a,b))
    return a+(b-a)*t
def back(x,s=1.7):x=min(1.,max(0.,x))-1;return x*x*((s+1)*x+s)+1
class Sc:
    """clock of a scene"""
    def __init__(s,T,k0,k1):
        s.T=T;s.t=max(0,T-(KT(k0) if k0>0 else 0));s.B=(T-T00)/BEAT;s.b=s.t/BEAT;s.k=(T-T00)/BAR;s.q=s.b/4;s.dur=KT(k1)-(KT(k0) if k0>0 else 0);s.p=min(1,s.t/s.dur);s.n=int(round(T*FPS));s.bi=int(s.b+1e-4);s.bf=s.b-s.bi
        s.kick=math.exp(-(s.B%1)*BEAT/.09)
def flapf(B,amp=.95,lo=.22,glide=True):
    b=B%1;return lo+amp*math.exp(-b*3.2)*(1 if not glide or int(B)%4!=3 else .45)
TORN=[([(0,.34),(.46,.86),(.74,.83),(.66,.62)],0),([(0,.34),(.66,.62),(.78,.52),(.68,.40),(.76,.27)],2),([(0,.34),(.76,.27),(.66,.10),(.42,-.02),(0,.02)],1)]
import kit
def hero(c,x,y,sz,B,ink='oy',yaw=-.4,pitch=-.5,roll=-.5,flap=None,flap2=None,patch=False,torn=False,seed=3,wash=0,detail=True):
    fl=flapf(B) if flap is None else flap
    if ink=='oy':a=dict(main=(0,1,.35),edge=(1,.6,0));pt=(1,(0,0,0),(1,0,0),(0,0,.75))
    elif ink=='py':a=dict(main=(0,1,1),tones=[(0,.96,1),(0,.80,1),(0,1,.62)],edge=(1,.9,0));pt=(1,(0,0,0),(1,0,0),(0,0,.75))
    else:a=dict(main=(0,1,0),tones=[(0,1,0),(.0,.80,0),(.12,.62,0)],edge=(1,.3,.4));pt=(1,(0,0,0),(1,0,0),(.35,0,0))
    if wash:
        f=1-wash;m=a['main'];ts=a.get('tones') or [tuple(v*g for v in m) for g in (1,.8,.56)];a['tones']=[(v[0]+.10*wash,v[1]*f,v[2]*f) for v in ts]
    if torn:
        old=kit.FACETS;kit.FACETS=TORN+old[3:]   # both upper wings share the list: draw the good one after
        try:_half(c,x,y,sz,yaw,pitch,roll,fl,flap2,a,seed,detail,old)
        finally:kit.FACETS=old
        return
    butterfly(c,x,y,sz,yaw,pitch,roll,fl,flap2,seed=seed,patch=pt if patch else None,detail=detail,**a)
def _half(c,x,y,sz,yaw,pitch,roll,fl,fl2,a,seed,detail,old):
    # left wing whole, right wing torn : clip along the body axis
    R=rot(yaw,pitch,roll);ax=R@np.array([0,1,0]);dx,dy=ax[0],-ax[1];L_=sz*3
    side=R@np.array([1.,0,0]);nx,ny=side[0],-side[1]
    for sgn,fac in ((-1,old),(1,kit.FACETS)):
        c.save();p1=(x-dx*L_,y-dy*L_);p2=(x+dx*L_,y+dy*L_);poly(c,[p1,p2,(p2[0]+sgn*nx*L_,p2[1]+sgn*ny*L_),(p1[0]+sgn*nx*L_,p1[1]+sgn*ny*L_)]);c.clip()
        keep=kit.FACETS;kit.FACETS=fac;butterfly(c,x,y,sz,yaw,pitch,roll,fl,fl2,seed=seed,detail=detail,**a);kit.FACETS=keep;c.restore()
RB=[(-1,.30,4),(-.66,.02,9),(-.30,.35,4),(.02,.0,10),(.36,.22,4),(.62,.05,7),(1,.4,3.5)]
def trail(pos,t,L,drift=(-430,0),sag=0,n=70,t0=0):
    """past positions of pos(t) carried off by the wind; tail first"""
    L=min(L,max(.02,t-t0));P=[]
    for a in np.linspace(0,L,n):
        p=pos(max(t0,t-a));P.append((p[0]+drift[0]*a,p[1]+drift[1]*a+sag*(1-math.exp(-a*1.4))))
    return np.array(P[::-1],float)
def wake(c,P,spread=60,w=1.,cols=((0,.05,.95),(0,.95,.95)),m=None,grow=1,rb=RB):
    """bundle of ribbons, painted into c (knocks the blue out) and into the mask context m"""
    d=np.gradient(P,axis=0);nn=np.stack([-d[:,1],d[:,0]],1);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
    n=len(P);tt=np.linspace(0,1,n);sp=(spread*np.sin(np.clip(tt*.94+.06,0,1)*pi)**.7*(1-tt*.35))*grow+4*w
    for o,a,w0 in rb:
        i0=int(a*(n-1));q=P+nn*(o*sp)[:,None]
        for cc in (c,m):
            if cc is None:continue
            ribbon(cc,q[i0:],lambda v:w*w0*sin(pi*min(1,v+.02))**.6+.3)
            if cc is m:cc.set_source_rgba(1,1,1,1);cc.fill()
            else:
                g=C.LinearGradient(P[0][0],P[0][1],P[-1][0],P[-1][1]);g.add_color_stop_rgba(.15,*cols[0],1);g.add_color_stop_rgba(.95,*cols[1],1);cc.set_source(g);cc.fill()
def mask():
    m=C.ImageSurface(C.FORMAT_A8,W,H);mc=C.Context(m);mc.set_source_rgba(1,1,1,1);mc.set_line_cap(C.LINE_CAP_ROUND);return m,mc
def marr(m):m.flush();return np.frombuffer(m.get_data(),np.uint8).reshape(H,m.get_stride())[:,:W].copy()
def mblob(mc,x,y,r,soft=.4):
    if r<=1:return
    g=C.RadialGradient(x,y,r*(1-soft),x,y,r);g.add_color_stop_rgba(0,1,1,1,1);g.add_color_stop_rgba(1,1,1,1,0);mc.set_source(g);mc.rectangle(x-r-1,y-r-1,2*r+2,2*r+2);mc.fill();mc.set_source_rgba(1,1,1,1)
def text(c,x,y,t,sz,col,font='Noto Sans CJK SC',bold=True,align='c',sp=0,path=False):
    c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);c.set_font_size(sz)
    adv=[c.text_extents(ch)[4]+sp for ch in t];w=sum(adv)-sp;x0=x-(w/2 if align=='c' else w if align=='r' else 0)
    for ch,a in zip(t,adv):c.move_to(x0,y);c.text_path(ch);x0+=a
    if not path:fill(c,col)
    return w
def vtext(c,x,y,t,sz,col,font='Yomogi',step=None,n=None,seed=0,wob=2,heavy=.035):
    rn=random.Random(seed);c.select_font_face(font);c.set_font_size(sz);step=step or sz*1.08
    for i,ch in enumerate(t):
        j=(rn.uniform(-wob,wob),rn.uniform(-wob,wob),rn.uniform(-.06,.06))
        if n is None or i<n:
            c.save();c.translate(x+j[0],y+j[1])
            if ch in '。、':c.translate(sz*.5,-sz*.5)
            c.rotate(j[2]);c.move_to(-sz/2,sz*.38);c.text_path(ch);c.set_source_rgba(*col,1);c.fill_preserve();c.set_line_width(sz*heavy);c.stroke();c.restore()
        y+=step
def caption(c,t,a=1,y=1035,col=(0,0,0),sz=36):
    if a<=0:return
    text(c,W/2,y,t,sz,(*col,a),bold=True,sp=5)
def rain(c,t,n,ang=.12,col=(.12,0,0),v=1900,seed=0,l=(30,150),w=(.9,2.9),clip=None):
    r=np.random.RandomState(seed);X=r.rand(n)*(W+500)-250;Y=r.rand(n)*(H+300);D=r.rand(n)
    for x,y,d in zip(X,Y,D):
        ll=l[0]+(l[1]-l[0])*d*d;sp=v*(.55+.6*d);yy=(y+t*sp)%(H+300)-200;xx=(x-(t*sp)*ang)%(W+500)-250
        if clip and clip(xx,yy):continue
        c.move_to(xx,yy);c.line_to(xx-ll*ang,yy+ll);stroke(c,col,w[0]+(w[1]-w[0])*d*d)
def puffrow(c,y,seed,r,sh,lit,sh2=None,x0=-200,x1=W+200,step=.62,jit=.35):
    rn=random.Random(seed);x=x0;P=[]
    while x<x1:
        q=r*rn.uniform(1-jit,1+jit);P.append((x,y+rn.uniform(-.25,.25)*r,q));x+=q*step*2*.6
    P.sort(key=lambda p:p[1]);puffs(c,P,lit=lit,sh=sh,sh2=sh2)
# ---------- people, more views ----------
def walker(c,x,y,h,ph,col,leg=None,umb=None,phone=False,dirn=1,skin=None,amp=1,umbtilt=0,ucol=None,head=0.,case=False):
    leg=leg or col;skin=skin or col
    if amp==0:ph=pi/2
    c.save();c.translate(x,y);c.scale(dirn,1);hip=(0,-h*.47)
    for q in (ph+pi,ph):
        a=.36*cos(q)*amp;kn=limb(hip,a,h*.235);an=limb(kn,a-(.42*max(0,-sin(q))+.05)*amp,h*.235);capsule(c,hip,kn,h*.046,h*.036);fill(c,leg);capsule(c,kn,an,h*.036,h*.025);fill(c,leg);capsule(c,an,(an[0]+h*.055,an[1]-h*.004),h*.021,h*.015);fill(c,leg)
    smooth(c,[(-h*.085,-h*.79),(-h*.01,-h*.825),(h*.075,-h*.79),(h*.085,-h*.60),(h*.080,-h*.40),(-h*.085,-h*.40),(-h*.09,-h*.62)],True,.6);fill(c,col)
    circ(c,h*.02,-h*.885+head*h*.01,h*.058);fill(c,skin)
    c.new_sub_path();c.arc(h*.012,-h*.895+head*h*.01,h*.062,pi*.75,pi*1.98);c.close_path();fill(c,col)
    s0=(0,-h*.755)
    if phone:
        el=limb(s0,.25,h*.15);hn=limb(el,1.95,h*.13);capsule(c,s0,el,h*.030,h*.027);fill(c,col);capsule(c,el,hn,h*.026,h*.02);fill(c,col)
        c.save();c.translate(*hn);c.rotate(-.35);c.rectangle(-h*.008,-h*.055,h*.016,h*.075);fill(c,(0,0,0));c.restore()
    elif case:
        el=(h*.012,-h*.60);hn=(h*.03,-h*.455);capsule(c,s0,el,h*.034,h*.029);fill(c,col);capsule(c,el,hn,h*.028,h*.02);fill(c,col);c.rectangle(-h*.075,-h*.44,h*.215,h*.15);fill(c,col);c.rectangle(h*.012,-h*.462,h*.042,h*.022);fill(c,col)
    elif umb is None:
        a=-.4*cos(ph)*amp;el=limb(s0,a,h*.16);hn=limb(el,a+.35,h*.14);capsule(c,s0,el,h*.030,h*.026);fill(c,col);capsule(c,el,hn,h*.026,h*.018);fill(c,col)
    if umb:umbrella(c,h*.06,-h*.985,h*.33*umb,ucol or col,umbtilt,stick=h*.33,stickcol=col)
    c.restore()
def umbrella(c,x,y,r,col,rot_=0,stick=0,stickcol=None,inv=0,rib=None):
    c.save();c.translate(x,y);c.rotate(rot_)
    if stick:c.move_to(0,-r*.46);c.line_to(0,stick);stroke(c,stickcol or col,max(1.4,r*.03))
    c.scale(1,1-2*inv)
    c.move_to(-r,0);c.curve_to(-r*.8,-r*.62,r*.8,-r*.62,r,0)
    for i in range(4):
        x1=r-(i+1)*r/2;c.curve_to(x1+r*.36,-r*.12,x1+r*.14,-r*.12,x1,0)
    c.close_path();fill(c,col)
    if rib:
        for k in (-.5,0,.5):c.move_to(0,-r*.46);c.curve_to(k*r*.5,-r*.4,k*r*.95,-r*.2,k*r,0);stroke(c,rib,max(1,r*.018))
    c.restore()
def topman(c,x,y,s,ang,ph,col,hair,phone=False,umb=None,face=None):
    """person from straight above; s = shoulder half-width"""
    c.save();c.translate(x,y);c.rotate(ang)   # facing +x
    st=sin(ph)*s*.62
    for sd in (-1,1):
        c.save();c.translate(sd*st,sd*s*.38);c.scale(1.5,1);circ(c,0,0,s*.24);c.restore();fill(c,hair)
    if phone:
        for sd in (-1,1):capsule(c,(0,sd*s*.85),(s*.85,sd*s*.22),s*.21,s*.15);fill(c,col)
        c.rectangle(s*.78,-s*.2,s*.42,s*.4);fill(c,(0,0,0))
    else:
        for sd in (-1,1):capsule(c,(0,sd*s*.88),(-sd*st*.9,sd*s*1.0),s*.2,s*.15);fill(c,col)
    c.save();c.scale(.52,1.08);circ(c,0,0,s);c.restore();fill(c,col)
    circ(c,s*.06,0,s*.44);fill(c,hair)
    if face is not None and face[3]>0:
        q=face[3];circ(c,s*.06+s*.05*q,0,s*.44*min(1,q*1.1));fill(c,face[:3])
        if q>.6:
            for sd in (-1,1):circ(c,s*.0,sd*s*.16,s*.055);fill(c,(1,0,0))
            c.new_sub_path();c.arc(s*.12,0,s*.15,-pi*.5,pi*.5);stroke(c,(1,0,0),s*.055)
            c.new_sub_path();c.arc(s*.06,0,s*.44,pi*.62,pi*1.38);c.close_path();fill(c,hair)
    if umb:
        r,uc,ul=umb;c.rotate(.3);P=[(cos(2*pi*i/8)*r,sin(2*pi*i/8)*r) for i in range(8)]
        poly(c,P);fill(c,uc)
        for i in range(0,8,2):poly(c,[(0,0),P[i],P[(i+1)%8]]);fill(c,ul)
        circ(c,0,0,r*.06);fill(c,(1,0,0))
    c.restore()
def boyback(c,x,y,h,col=(1,0,0),shirt=(0,0,0),skin=(.14,.62,.45),hat=(.65,.95,.6),armL=0.,armR=0.,turn=0.,face=False):
    """child from behind, feet at x,y. arms: 0 hanging .. 1 straight up"""
    tw=h*.044
    for sd in (-1,1):
        capsule(c,(x+sd*h*.055,y-h*.42),(x+sd*h*.06,y-h*.02),tw*.9,tw*.62);fill(c,skin)
        capsule(c,(x+sd*h*.06,y-h*.02),(x+sd*h*.075,y),tw*.75,tw*.75);fill(c,col)
        capsule(c,(x+sd*h*.05,y-h*.45),(x+sd*h*.062,y-h*.27),tw*1.45,tw*1.4);fill(c,col)
    hands=[]
    for sd,a in ((-1,armL),(1,armR)):
        th=(.18+a*2.35);s0=(x+sd*h*.10,y-h*.70);el=(s0[0]+sd*sin(th)*h*.15,s0[1]+cos(th)*h*.15);th2=th+.25*(1-a)*0+.12*a;hn=(el[0]+sd*sin(th2)*h*.15,el[1]+cos(th2)*h*.15)
        capsule(c,el,hn,tw*.62,tw*.48);fill(c,skin);circ(c,*hn,tw*.62);fill(c,skin);capsule(c,s0,el,tw*1.05,tw*.95);fill(c,shirt);hands.append(hn)
    smooth(c,[(x-h*.115,y-h*.74),(x+h*.115,y-h*.74),(x+h*.105,y-h*.40),(x-h*.105,y-h*.40)],True,.25);fill(c,shirt)
    capsule(c,(x,y-h*.74),(x,y-h*.79),tw*.8,tw*.8);fill(c,skin)
    hx,hy,r=x,y-h*.875,h*.098
    circ(c,hx,hy,r);fill(c,skin)
    c.new_sub_path();c.arc(hx,hy+r*.02,r*1.02,0,pi);c.close_path();fill(c,col)
    c.new_sub_path();c.arc(hx,hy,r*1.1,pi,2*pi);c.close_path();fill(c,hat);c.rectangle(hx-r*1.1,hy-r*.05,r*2.2,r*.22);fill(c,hat)
    if face:
        circ(c,hx,hy+r*.10,r*.93);fill(c,skin);c.new_sub_path();c.arc(hx,hy,r*1.1,pi,2*pi);c.close_path();fill(c,hat)
        for sd in (-1,1):c.new_sub_path();c.arc(hx+sd*r*.36,hy+r*.40,r*.13,pi+.2,2*pi-.2);stroke(c,(1,.5,.1),max(1.5,r*.10))
        c.move_to(hx-r*.34,hy+r*.56);c.curve_to(hx-r*.2,hy+r*.98,hx+r*.2,hy+r*.98,hx+r*.34,hy+r*.56);c.close_path();fill(c,(1,.6,.2));return hands
    c.new_sub_path();c.arc(hx,hy+r*.12,r*.34,pi,2*pi);c.close_path();fill(c,col)
    return hands
def manback(c,x,y,h,suit=(1,0,.6),skin=(.2,0,0),hair=(1,0,1),collar=(0,0,0),armL=0.,armR=0.,wind=0.,seam=(.8,0,.2),hold=0.):
    tw=h*.040
    for sd in (-1,1):
        poly(c,[(x+sd*h*.005,y-h*.50),(x+sd*h*.105,y-h*.50),(x+sd*h*.082,y-h*.02),(x+sd*h*.022,y-h*.02)]);fill(c,suit)
        capsule(c,(x+sd*h*.05,y-h*.012),(x+sd*h*.068,y-h*.008),tw*.72,tw*.6);fill(c,hair)
    hands=[]
    for sd,a in ((-1,armL),(1,armR)):
        th=lerp(.12+a*2.5,2.72,hold);s0=(x+sd*h*.108,y-h*.785);el=(s0[0]+sd*sin(th)*h*.165,s0[1]+cos(th)*h*.165);th2=lerp(th+.10*a,3.68,hold);hn=(el[0]+sd*sin(th2)*h*.15,el[1]+cos(th2)*h*.15)
        circ(c,*hn,tw*.62);fill(c,skin);w0=(hn[0]-(hn[0]-el[0])*.13,hn[1]-(hn[1]-el[1])*.13);capsule(c,el,w0,tw*.7,tw*.66);fill(c,collar);w1=(hn[0]-(hn[0]-el[0])*.24,hn[1]-(hn[1]-el[1])*.24)
        capsule(c,el,w1,tw*.98,tw*.86);fill(c,suit);capsule(c,s0,el,tw*1.18,tw*.98);fill(c,suit);hands.append(hn)
    f=wind*h*.03
    smooth(c,[(x-h*.13,y-h*.80),(x,y-h*.835),(x+h*.13,y-h*.80),(x+h*.115,y-h*.62),(x+h*.13+f,y-h*.42),(x+f,y-h*.415),(x-h*.12+f*.6,y-h*.42),(x-h*.115,y-h*.62)],True,.45);fill(c,suit)
    c.move_to(x,y-h*.80);c.line_to(x+f*.4,y-h*.42);stroke(c,seam,max(1.2,h*.004))
    capsule(c,(x,y-h*.82),(x,y-h*.87),tw*.78,tw*.72);fill(c,skin);c.rectangle(x-tw*1.1,y-h*.838,tw*2.2,tw*.55);fill(c,collar)
    r=h*.064;circ(c,x-r*1.0,y-h*.915,r*.2);fill(c,skin);circ(c,x+r*1.0,y-h*.915,r*.2);fill(c,skin)
    smooth(c,[(x-r,y-h*.90),(x-r*1.08,y-h*.95),(x-r*.6,y-h*.985),(x+r*.1+f*.5,y-h*1.0),(x+r*.8+f,y-h*.982),(x+r*1.1,y-h*.94),(x+r*.95,y-h*.89),(x,y-h*.866)],True,.8);fill(c,hair)
    return hands
def hand(c,x,y,s,ang,flip=1,skin=(.2,0,0),line=(.9,0,.3),curl=.0,sleeve=None,cuff=(0,0,0),spread=.10):
    """open palm, fingers along +y up before rotation. s = palm width"""
    c.save();c.translate(x,y);c.rotate(ang);c.scale(flip,1)
    if sleeve:
        poly(c,[(-s*.46,s*.62),(s*.44,s*.62),(s*.62,s*3.6),(-s*.64,s*3.6)]);fill(c,sleeve);poly(c,[(-s*.44,s*.50),(s*.42,s*.50),(s*.46,s*.86),(-s*.48,s*.86)]);fill(c,cuff)
    lw=max(2,s*.028)
    def cap(p,q,r1,r2):
        capsule(c,p,q,r1+lw,r2+lw);fill(c,line);capsule(c,p,q,r1,r2);fill(c,skin)
    smooth(c,[(-s*.42,-s*.34),(s*.40,-s*.38),(s*.44,s*.1),(s*.33,s*.62),(-s*.33,s*.62),(-s*.46,s*.1)],True,.6);stroke(c,line,lw*2)
    for i,(fx,l,r) in enumerate(((-.36,.62,.105),(-.12,.76,.115),(.13,.72,.112),(.35,.50,.095))):
        a=(fx*1.0)*(.35+spread*4)*.6;p=(fx*s*.98,-s*.30);m=(p[0]+sin(a)*l*s*.55,p[1]-cos(a)*l*s*.55*(1-curl*.4));q=(m[0]+sin(a)*l*s*.5,m[1]-cos(a)*l*s*.5*(1-curl))
        capsule(c,p,m,r*s+lw,r*s*.95+lw);fill(c,line);capsule(c,m,q,r*s*.95+lw,r*s*.78+lw);fill(c,line);capsule(c,p,m,r*s,r*s*.95);fill(c,skin);capsule(c,m,q,r*s*.95,r*s*.78);fill(c,skin)
    smooth(c,[(-s*.42,-s*.34),(s*.40,-s*.38),(s*.44,s*.1),(s*.33,s*.62),(-s*.33,s*.62),(-s*.46,s*.1)],True,.6);fill(c,skin)
    cap((s*.30,s*.28),(s*.62,-s*.05),s*.15,s*.12);cap((s*.62,-s*.05),(s*.74,-s*.36),s*.12,s*.095)
    c.move_to(-s*.30,-s*.10);c.curve_to(-s*.1,s*.02,s*.12,-s*.02,s*.30,-s*.14);stroke(c,line,lw*.7)
    c.restore()
def whale(c,x,y,s,ang,col=(1,.15,0),belly=(.12,0,0),rim=None):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s)
    smooth(c,[(1.0,-.02),(.80,-.21),(.35,-.30),(-.15,-.25),(-.55,-.12),(-.88,-.04),(-.90,.03),(-.55,.05),(-.15,.17),(.35,.24),(.80,.18)],True,1);fill(c,col)
    c.save();smooth(c,[(1.0,-.02),(.80,-.21),(.35,-.30),(-.15,-.25),(-.55,-.12),(-.88,-.04),(-.90,.03),(-.55,.05),(-.15,.17),(.35,.24),(.80,.18)],True,1);c.clip()
    smooth(c,[(1.05,.02),(.6,.03),(.2,.07),(-.2,.10),(-.2,.4),(1.1,.4)],True,1);fill(c,belly)
    for k in range(6):c.move_to(1.0,.05+k*.030);c.curve_to(.6,.06+k*.032,.25,.09+k*.03,-.05,.12+k*.022);stroke(c,col,.009)
    if rim:c.move_to(.95,-.10);c.curve_to(.7,-.26,.2,-.32,-.4,-.17);stroke(c,rim,.03)
    c.restore()
    poly(c,[(-.84,-.05),(-1.20,-.24),(-1.14,-.02),(-1.24,.17),(-.84,.03)]);smooth(c,[(-.84,-.05),(-1.05,-.12),(-1.24,-.28),(-1.13,-.02),(-1.26,.20),(-1.05,.10),(-.84,.03)],True,.7);fill(c,col)
    smooth(c,[(.42,.14),(.26,.24),(.02,.50),(.0,.54),(.10,.50),(.40,.26),(.55,.17)],True,.7);fill(c,col)
    circ(c,.74,-.0,.017);fill(c,(0,0,0));c.restore()
def cityrow(c,y,seed,hr,wr,col,win=None,x0=-20,x1=W+20,off=0,span=None,winp=.3,gap=(.8,1.02),wsz=(6,8),wst=(12,16)):
    rn=random.Random(seed);span=span or (x1-x0+200);x=0
    while x<span:
        w=rn.uniform(*wr);h=rn.uniform(*hr);xx=(x-off)%span+x0-120;top=rn.random();bits=rn.getrandbits(60);wn=win
        if xx<x1:
            c.rectangle(xx,y-h,w+1,h+3);fill(c,col if not callable(col) else col(xx+w/2,rn))
            if top<.25:c.rectangle(xx+w*.4,y-h-14,2.5,16);fill(c,col if not callable(col) else col(xx+w/2,rn))
            if win:
                nx,ny=int((w-6)//wst[0]),int((h-8)//wst[1])
                for i in range(nx):
                    for j in range(ny):
                        if ((bits*(i*7+j*13+3))>>5)%100<winp*100:c.rectangle(xx+6+i*wst[0],y-h+8+j*wst[1],*wsz)
                c.set_source_rgb(*win);c.fill()
        x+=w*rn.uniform(*gap)
