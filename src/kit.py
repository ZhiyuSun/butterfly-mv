"""Drawing kit: ink-density canvas, print simulation, paper butterfly, people, clouds.

Everything is drawn into one ARGB cairo surface whose R, G and B channels are the
densities of three inks, not colours. press() turns that into a printed sheet.
"""
import cairocffi as C, numpy as np, ctypes, math, random, cv2, os, subprocess
from math import sin,cos,pi,atan2,hypot
W,H=1920,1080
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));BUILD=os.path.join(ROOT,'build')
def load_press(gain=None):
    """compile press.c when needed and load it; gain = steepness of the dot edge"""
    src=os.path.join(ROOT,'src','press.c');so=os.path.join(BUILD,f'press_{gain or "film"}.so')
    if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(src):
        os.makedirs(BUILD,exist_ok=True)
        subprocess.run([os.environ.get('CC','gcc'),'-O3','-march=native','-ffast-math','-shared','-fPIC']+([f'-DDOT_GAIN={gain}f'] if gain else [])+[src,'-o',so,'-lm'],check=True)
    return ctypes.CDLL(so)
L=load_press()
_f=lambda a:np.asarray(a,np.float32).ctypes.data_as(ctypes.POINTER(ctypes.c_float))
_pitch=np.array([5.8,5.8,5.4],np.float32);_ang=np.array([45,75,15],np.float32)
L.press_init(W,H,_f(_pitch),_f(_ang))
INK=dict(blue=(28,78,196),orange=(255,92,48),yellow=(255,214,0),pink=(255,72,150),night=(22,24,74),teal=(0,150,140))
PAPER=(245,244,239)
def surf(w=W,h=H):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h);c=C.Context(s);c.set_antialias(C.ANTIALIAS_BEST);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);return s,c
def arr(s):
    # copied: the buffer belongs to the surface and is freed with it
    s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4).copy()
def press(a,inks,seed=1,off=((0,0),(3,-2),(-2,3)),dirt=1.,paper=PAPER):
    a=np.ascontiguousarray(a);out=np.empty((H,W,3),np.uint8)
    ink=np.array([INK[i] if isinstance(i,str) else i for i in inks],np.float32).ravel();pp=np.array(paper,np.float32);of=np.array(off,np.int32).ravel()
    L.press(a.ctypes.data_as(ctypes.c_void_p),W*4,_f(ink),of.ctypes.data_as(ctypes.c_void_p),_f(pp),seed,ctypes.c_float(dirt),out.ctypes.data_as(ctypes.c_void_p));return out
def save(img,p):cv2.imwrite(p,img[:,:,::-1])
def over(a,b):
    """b (premultiplied BGRA) over a"""
    al=255-b[:,:,3:4].astype(np.uint16);return (b+((a.astype(np.uint16)*al+127)//255)).clip(0,255).astype(np.uint8)
def reveal(a,m):
    """inks 1,2 only print where mask m (uint8) allows; ink0 may be thinned there"""
    a=a.copy();m16=m.astype(np.uint16)
    for ch in (1,0): a[:,:,ch]=(a[:,:,ch].astype(np.uint16)*m16//255)
    return a
def poly(c,pts,close=True):
    c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    if close:c.close_path()
def smooth(c,pts,close=False,k=.5):
    n=len(pts);g=(lambda i:pts[i%n]) if close else (lambda i:pts[min(max(i,0),n-1)])
    c.move_to(*pts[0])
    for i in range(n if close else n-1):
        p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2);t=k/3*1.0
        c.curve_to(p1[0]+(p2[0]-p0[0])*t,p1[1]+(p2[1]-p0[1])*t,p2[0]-(p3[0]-p1[0])*t,p2[1]-(p3[1]-p1[1])*t,*p2)
    if close:c.close_path()
def fill(c,col,add=False):
    if add:c.set_operator(C.OPERATOR_ADD)
    c.set_source_rgba(*(col if len(col)==4 else (*col,1)));c.fill()
    if add:c.set_operator(C.OPERATOR_OVER)
def stroke(c,col,w):
    c.set_line_width(w);c.set_source_rgba(*(col if len(col)==4 else (*col,1)));c.stroke()
def circ(c,x,y,r):c.new_sub_path();c.arc(x,y,r,0,2*pi)
def capsule(c,p,q,r1,r2):
    a=atan2(q[1]-p[1],q[0]-p[0]);c.new_sub_path();c.arc(p[0],p[1],r1,a+pi/2,a-pi/2+2*pi);c.arc(q[0],q[1],r2,a-pi/2,a+pi/2);c.close_path()
def ribbon(c,path,w):
    """tapered stroke along path (list of pts), w(t)->half width"""
    P=np.array(path,float);d=np.gradient(P,axis=0);n=np.stack([-d[:,1],d[:,0]],1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    t=np.linspace(0,1,len(P));ww=np.array([w(x) for x in t])[:,None]
    pts=np.concatenate([P+n*ww,(P-n*ww)[::-1]]);poly(c,[tuple(p) for p in pts])
def bez(p0,p1,p2,p3,n=80):
    t=np.linspace(0,1,n)[:,None];p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3))
    return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3
def spline(pts,n=200):
    P=np.array(pts,float);m=len(P)-1;o=[]
    for s in np.linspace(0,m,n):
        i=min(int(s),m-1);t=s-i;g=lambda j:P[min(max(j,0),m)]
        p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2)
        o.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    return np.array(o)
# ---------- the paper butterfly ----------
UP=[(0.0,.34),(.46,.86),(1.16,.80),(1.06,.22),(.42,-.02),(0,.02)]
LO=[(0.0,.06),(.40,.00),(.86,-.20),(.74,-.66),(.34,-.74),(0,-.30)]
FACETS=[  # (polygon, base tone)
 ([(0,.34),(.46,.86),(1.16,.80)],0), ([(0,.34),(1.16,.80),(1.06,.22)],2), ([(0,.34),(1.06,.22),(.42,-.02),(0,.02)],1),
 ([(0,.06),(.40,.0),(.86,-.20)],2), ([(0,.06),(.86,-.20),(.74,-.66)],0), ([(0,.06),(.74,-.66),(.34,-.74),(0,-.30)],1)]
def rot(yaw,pitch,roll):
    cy,sy,cp,sp,cr,sr=cos(yaw),sin(yaw),cos(pitch),sin(pitch),cos(roll),sin(roll)
    return np.array([[cr,-sr,0],[sr,cr,0],[0,0,1]])@np.array([[1,0,0],[0,cp,-sp],[0,sp,cp]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])
def butterfly(c,x,y,size,yaw=0,pitch=0,roll=0,flap=.5,flap2=None,main=(0,.95,0),tones=None,line=(1,0,0),detail=True,seed=0,edge=(1,.2,0),patch=None,torn=False,under=(0,0,0)):
    """size = half wing span px. tones: 3 densities for facets"""
    if flap2 is None:flap2=flap*.86
    R=rot(yaw,pitch,roll);d=4.2
    def pj(u,v,side,th):
        p=R@np.array([side*u*cos(th),v,u*sin(th)]);k=d/(d-p[2]);return (x+p[0]*k*size,y-p[1]*k*size),p
    tones=tones or [tuple(m*f for m in main) for f in (1,.80,.56)]
    rnd=random.Random(seed)
    halves=[]
    for side in (-1,1):
        z=(R@np.array([side*.6*cos(flap),0,.6*sin(flap)]))[2];halves.append((z,side))
    halves.sort()
    for _,side in halves:
        for fi in (3,4,5,0,1,2):
            pts,t=FACETS[fi];th=flap if fi<3 else flap2
            q=[pj(u,v,side,th) for u,v in pts];xy=[a for a,_ in q]
            n=np.cross(q[1][1]-q[0][1],q[2][1]-q[0][1]);n=n/(np.linalg.norm(n)+1e-9);n=n*(1 if n[2]>0 else -1)
            l=float(n@np.array([-.45,.62,.64]));lit=0 if l>.78 else 1 if l>.45 else 2
            tone=(t+lit)//2 if detail else t
            tone=min(2,max(0,(t+lit+1)//2))
            col=tones[2-tone]
            poly(c,xy);fill(c,col)
            if detail and size>50:
                c.save();poly(c,xy);c.clip()
                # crayon grain: pale scratches following the wing
                for k in range(int(9)):
                    a=rnd.random();u0,v0=pts[0];
                    pa=np.array(pts[1])*(1-a)+np.array(pts[-1] if len(pts)==3 else pts[2])*a
                    s0=rnd.uniform(.12,.4);s1=rnd.uniform(.6,1.02)
                    A=pj(u0+(pa[0]-u0)*s0,v0+(pa[1]-v0)*s0,side,th)[0];B=pj(u0+(pa[0]-u0)*s1,v0+(pa[1]-v0)*s1,side,th)[0]
                    c.move_to(*A);c.line_to(*B);stroke(c,(*[v*.42 for v in col],.85),size*rnd.uniform(.006,.017))
                c.restore()
            if detail and size>26:
                poly(c,xy);stroke(c,(0,0,0),max(1.1,size*.011))
        if patch and side==patch[0] and size>30:   # mended corner made of other paper
            th=flap;pp=[(.66,.30),(.72,.80),(1.16,.80),(1.06,.22)]
            xy=[pj(u,v,side,th)[0] for u,v in pp];poly(c,xy);fill(c,patch[1])
            c.save();poly(c,xy);c.clip()
            for k in range(7):
                v=.28+k*.08;A=pj(.6,v,side,th)[0];B=pj(1.2,v+.01,side,th)[0];c.move_to(*A);c.line_to(*B);stroke(c,patch[2],max(1,size*.012))
            c.restore();poly(c,xy);stroke(c,(0,0,0),max(1.1,size*.011))
            tp=[(.60,.44),(.62,.58),(.80,.56),(.78,.42)];poly(c,[pj(u,v,side,th)[0] for u,v in tp]);fill(c,patch[3])
    # body: the folded ridge
    b=[pj(0,.46,1,0)[0],pj(.055,.1,1,1.2)[0],pj(0,-.44,1,0)[0],pj(.055,.1,-1,1.2)[0]];poly(c,b);fill(c,edge)
def mini(c,x,y,s,ang,fl,col,col2):
    """tiny butterfly: two folded wings, 8 points"""
    ca,sa=cos(ang),sin(ang)
    def T(u,v):return (x+(u*ca-v*sa)*s,y+(u*sa+v*ca)*s)
    w=cos(fl)
    for sd,cc in ((-1,col2),(1,col)):
        poly(c,[T(0,-.3),T(sd*.5*w,-.85),T(sd*1.1*w,-.75),T(sd*1.0*w,-.1),T(sd*.3*w,.05),T(sd*.8*w,.3),T(sd*.55*w,.75),T(0,.3)]);fill(c,cc)
# ---------- people ----------
def limb(o,a,l):return (o[0]+l*sin(a),o[1]+l*cos(a))
def runner(c,x,y,h,ph,kind='kid',col=(1,0,0),skin=None,shirt=None,hat=None,look=0,reach=0.,lean=.2,bag=True):
    """x,y = ground point under hip, h = body height"""
    skin=skin or col;shirt=shirt or col;D=pi/180
    leg=h*(.44 if kind=='kid' else .49);tor=h*(.30 if kind=='kid' else .31);hd=h*(.092 if kind=='kid' else .066)
    bob=abs(sin(ph))*h*.035
    hip=(x,y-leg*.97-bob);sh=(hip[0]+tor*sin(lean),hip[1]-tor*cos(lean))
    th=leg*.5;tw=h*(.040 if kind=='kid' else .043)
    def legp(p):
        a=(12+44*cos(p))*D;k=(16+92*max(0,-sin(p+.35))**1.1)*D
        kn=limb(hip,a,th);an=limb(kn,a-k,th*1.02);fa=a-k+(82 if cos(p)>-.2 else 60)*D
        return kn,an,limb(an,fa,h*.075)
    def leg_draw(p,cc,cs):
        kn,an,to=legp(p)
        capsule(c,kn,an,tw*(.72 if kind=='kid' else 1.02),tw*(.5 if kind=='kid' else .74));fill(c,cs)
        capsule(c,an,to,tw*.62,tw*.42);fill(c,cc)
        q=(hip[0]+(kn[0]-hip[0])*(.86 if kind=='kid' else 1),hip[1]+(kn[1]-hip[1])*(.86 if kind=='kid' else 1))
        capsule(c,hip,q,tw*1.55,tw*(1.35 if kind=='kid' else 1.08));fill(c,cc)
    def arm_draw(p,cc,cs,r=0):
        a=(-6+46*cos(p))*D;e=(78+18*cos(p))*D
        if r:a=a*(1-r)+((106 if kind=='kid' else 122)*D)*r;e=e*(1-r)+(10*D)*r
        s0=(sh[0]-tor*.02,sh[1]+tor*.10);el=limb(s0,a,tor*.52);hn=limb(el,a+e,tor*.50)
        capsule(c,el,hn,tw*.62,tw*.46);fill(c,cs);circ(c,*hn,tw*.60);fill(c,cs)
        capsule(c,s0,el,tw*.98,tw*(.95 if kind=='kid' else .74));fill(c,cc)
        return hn
    far=ph+pi
    arm_draw(ph,shirt,skin);leg_draw(far,col,skin if kind=='kid' else col)
    leg_draw(ph,col,skin if kind=='kid' else col)
    # torso
    px=cos(lean);py=sin(lean);bw=tw*2.0
    if kind=='adult':   # jacket with flying tail
        T=[(sh[0]-bw*.95*px,sh[1]-bw*.3),(sh[0]+bw*.75,sh[1]-bw*.1),(hip[0]+bw*1.0,hip[1]+bw*.15),(hip[0]-bw*.2,hip[1]+bw*.75),(hip[0]-bw*2.2,hip[1]+bw*.35+sin(ph*2)*bw*.35),(hip[0]-bw*1.0,hip[1]-bw*.6)]
    else:
        T=[(sh[0]-bw*.62*px,sh[1]-bw*.20),(sh[0]+bw*.62,sh[1]-bw*.02),(hip[0]+bw*.80,hip[1]-bw*.5),(hip[0]+bw*.66,hip[1]+bw*.22),(hip[0]-bw*.86,hip[1]+bw*.30),(hip[0]-bw*.74,hip[1]-bw*.6)]
        
    smooth(c,T,True,.35 if kind!='adult' else .8);fill(c,shirt)
    if kind=='teen' and bag:
        bx,by=hip[0]-bw*2.4,hip[1]-bw*.6+sin(ph*2)*bw*.5
        c.move_to(sh[0]+bw*.3,sh[1]);c.line_to(bx+bw*.6,by-bw*.4);stroke(c,col,tw*.35)
        poly(c,[(bx-bw*1.1,by-bw*.7),(bx+bw*1.1,by-bw*.35),(bx+bw*.95,by+bw*.95),(bx-bw*1.25,by+bw*.6)]);fill(c,col)
    # head
    nk=limb(sh,pi-lean*.6,hd*.9);hc=(nk[0]+hd*.55,nk[1]-hd*.62)
    capsule(c,sh,hc,tw*.72,tw*.6);fill(c,skin)
    circ(c,*hc,hd);fill(c,skin)
    c.save();c.translate(*hc);c.rotate(-look)
    if kind=='kid':
        c.new_sub_path();c.arc(0,-hd*.12,hd*1.10,pi*1.0,2*pi);c.close_path();fill(c,hat or col)
        poly(c,[(hd*.7,-hd*.32),(hd*1.95,-hd*.18),(hd*1.9,hd*.0),(hd*.7,-hd*.02)]);fill(c,hat or col)
        c.new_sub_path();c.arc(-hd*.35,hd*.08,hd*.72,pi*.55,pi*1.25);c.close_path();fill(c,col)
    else:
        poly(c,[(hd*.95,-hd*.35),(hd*.55,-hd*1.18),(-hd*.2,-hd*1.32),(-hd*1.2,-hd*1.12),(-hd*1.75,-hd*.72),(-hd*1.2,-hd*.45),(-hd*1.65,-hd*.05),(-hd*1.0,hd*.1),(-hd*1.15,hd*.55),(-hd*.35,hd*.35),(-hd*.1,-hd*.3)]);fill(c,col)
    c.restore()
    if kind=='adult':
        t0=(sh[0]+bw*.55,sh[1]+bw*.05);c.move_to(*t0);c.curve_to(t0[0]-bw*.6,t0[1]-bw*.7,t0[0]-bw*1.6,t0[1]+bw*.1,t0[0]-bw*2.9,t0[1]-bw*.55+sin(ph*2)*bw*.4);stroke(c,skin,tw*.42)
    hn=arm_draw(ph+pi,shirt,skin if kind!='adult' else skin,reach)
    if kind=='adult' and not reach and bag:
        c.save();c.translate(*hn);c.rotate(.35);poly(c,[(-bw*1.2,0),(bw*1.2,0),(bw*1.2,bw*1.7),(-bw*1.2,bw*1.7)]);fill(c,col);c.restore()
    return hn
# ---------- clouds ----------
def puffs(c,P,lit=(0,0,0),sh=(.30,0,0),sh2=None,ox=-.24,oy=-.30):
    for x,y,r in P:
        c.save();circ(c,x,y,r);c.clip();c.set_source_rgb(*sh);c.paint()
        if sh2:circ(c,x+r*ox*.5,y+r*oy*.45,r*.97);fill(c,sh2)
        circ(c,x+r*ox,y+r*oy,r*.94);fill(c,lit);c.restore()
def grad(x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for o,col in st:g.add_color_stop_rgba(o,*(col if len(col)==4 else (*col,1)))
    return g
def rgrad(x,y,r0,r1,*st):
    g=C.RadialGradient(x,y,r0,x,y,r1)
    for o,col in st:g.add_color_stop_rgba(o,*(col if len(col)==4 else (*col,1)))
    return g
def sunflower(c,x,y,r,ang=0,seed=0,stem=None,tilt=.8):
    rn=random.Random(seed)
    if stem:
        c.move_to(x,y);c.curve_to(x+stem*.05,y+stem*.3,x-stem*.06,y+stem*.7,x+stem*.02,y+stem);stroke(c,(.95,0,.7),r*.15)
        for k,(f,sd) in enumerate(((.38,1),(.58,-1),(.8,1))):
            lx,ly=x+stem*.02,y+stem*f;c.save();c.translate(lx,ly);c.rotate(sd*.5+(0 if sd>0 else pi))
            c.move_to(0,0);c.curve_to(r*.5,-r*.75,r*1.3,-r*.55,r*1.75,r*.05);c.curve_to(r*1.2,r*.45,r*.5,r*.4,0,0);fill(c,(.80,0,.75) if k%2 else (.62,0,.8));c.move_to(r*.1,0);c.line_to(r*1.5,0);stroke(c,(.25,0,.7),r*.03);c.restore()
    c.save();c.translate(x,y);c.rotate(ang);c.scale(1,tilt)
    for ring,(n,l,wd,col) in enumerate(((17,1.0,.17,(.42,.45,1)),(15,.88,.16,(.12,.12,1)))):
        for k in range(n):
            c.save();c.rotate(2*pi*k/n+ring*.2+rn.uniform(-.06,.06));q=l*rn.uniform(.92,1.06)*r
            c.move_to(r*.3,0);c.curve_to(r*.5,-wd*r*1.3,q*.85,-wd*r,q,0);c.curve_to(q*.85,wd*r,r*.5,wd*r*1.3,r*.3,0);fill(c,col);c.restore()
    circ(c,0,0,r*.46);fill(c,(.95,.7,.6));circ(c,-r*.03,-r*.04,r*.33);fill(c,(.7,.75,.6))
    for k in range(60):
        a=k*2.39996;q=r*.42*math.sqrt(k/60);circ(c,q*cos(a),q*sin(a),r*.018);fill(c,(.2,.5,1))
    c.restore()
