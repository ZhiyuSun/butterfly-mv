from kit2 import *
rn=random.Random(8)
BX,BY,BW,BH=-690,-440,860,880
OPS=[]   # (clip poly|None, pts, col, width, group)
def cray(pts,col,w,rep=3,j=5,g=''):
    for r in range(rep):OPS.append((None,[(x+rn.uniform(-j,j),y+rn.uniform(-j,j)) for x,y in pts],col,w*rn.uniform(.6,1),g))
def scrib(P,col,ang,step,w,g=''):
    xs=[p[0] for p in P];ys=[p[1] for p in P];cx,cy=sum(xs)/len(xs),sum(ys)/len(ys);R=max(max(xs)-min(xs),max(ys)-min(ys))*.62;t=-R;k=0
    while t<R:
        a=(cx+cos(ang)*-R-sin(ang)*t+rn.uniform(-8,8),cy+sin(ang)*-R+cos(ang)*t);b=(cx+cos(ang)*R-sin(ang)*(t+step*.6),cy+sin(ang)*R+cos(ang)*(t+step*.6)+rn.uniform(-6,6))
        q=[a,(a[0]*.66+b[0]*.34+rn.uniform(-5,5),a[1]*.66+b[1]*.34+rn.uniform(-5,5)),(a[0]*.34+b[0]*.66,a[1]*.34+b[1]*.66+rn.uniform(-5,5)),b]
        if k%2:q=q[::-1]
        OPS.append((P,q,col,w*rn.uniform(.6,1.1),g));t+=step;k+=1
ox,oy=-170,-60
U=[(0,-10),(60,-190),(200,-250),(290,-170),(230,-30),(90,20)];Lw=[(0,10),(110,30),(200,90),(180,200),(80,210),(20,100)]
for sd in (-1,1):
    for gg in (U,Lw):
        q=[(ox+sd*(x*.98+(6 if sd<0 else 0)),oy+y*(1 if sd>0 else .94)) for x,y in gg];cray(q+[q[0]],(.15,1,.2),8,2,4,'fly');scrib(q,(0,.98,.25),.9*sd,10.5,11,'fly')
for sd in (-1,1):
    for (x,y,r) in ((165,-140,34),(110,110,24)):
        q=[(ox+sd*x+r*cos(a),oy+y+r*sin(a)) for a in np.linspace(0,2*pi,9)[:-1]];scrib(q,(0,.2,1),.3,8,9,'fly')
cray([(ox,oy-70),(ox+3,oy+40),(ox-2,oy+150)],(1,.5,0),17,3,3,'fly')
cray([(ox,oy-70),(ox-30,oy-140),(ox-62,oy-150)],(1,.5,0),7,2,3,'fly');cray([(ox,oy-70),(ox+26,oy-146),(ox+60,oy-160)],(1,.5,0),7,2,3,'fly')
scrib([(-700,300),(-420,230),(-120,270),(200,220),(200,460),(-700,460)],(.75,0,1),.12,14,12,'bg')
S=[(-560+92*cos(a),-290+88*sin(a)) for a in np.linspace(0,2*pi,12)[:-1]];cray(S+[S[0]],(0,.35,1),8,2,4,'bg');scrib(S,(0,.1,1),.6,11,11,'bg')
for k in range(11):
    a=2*pi*k/11;cray([(-560+118*cos(a),-290+114*sin(a)),(-560+165*cos(a),-290+160*sin(a))],(0,.3,1),9,1,3,'bg')
for k in range(5):
    y=-400+k*30;cray([(-390,y),(-200,y+12),(0,y-6),(160,y+8)],(.55,0,0),11,1,5,'bg')
b2,c2=-520,215
cray([(b2+34*cos(a),c2-98+34*sin(a)) for a in np.linspace(0,2*pi,10)],(1,.3,0),6,2,2,'boy');cray([(b2-36,c2-112),(b2,c2-140),(b2+56,c2-108)],(0,1,.3),13,3,3,'boy');cray([(b2,c2-60),(b2,c2+40)],(.9,0,0),26,3,4,'boy')
for q in ([(b2,c2-40),(b2+44,c2-88),(b2+78,c2-120)],[(b2,c2-36),(b2-46,c2-70)],[(b2,c2+40),(b2-26,c2+110)],[(b2,c2+40),(b2+30,c2+108)]):cray(q,(1,.3,0),9,2,3,'boy')
cray([(b2-2,c2-88),(b2+8,c2-78),(b2+20,c2-88)],(1,0,0),4,1,0,'boy');cray([(b2+12,c2-106),(b2+13,c2-100)],(1,0,0),7,1,0,'boy')
NOP=len(OPS);NFLY=sum(o[4]=='fly' for o in OPS)
LEN=[];
for o in OPS:LEN.append(sum(hypot(o[1][i+1][0]-o[1][i][0],o[1][i+1][1]-o[1][i][1]) for i in range(len(o[1])-1))**.6+4)
CUM=np.cumsum([0]+LEN);
def at(prog):
    """index + fraction of the stroke being drawn"""
    x=prog*CUM[-1];i=min(NOP-1,int(np.searchsorted(CUM,x,side='right')-1));return i,min(1,(x-CUM[i])/LEN[i])
PFLY=CUM[NFLY]/CUM[-1]
PAGE=[(-750,-500),(750,-500),(750,500),(-750,500)]
TORNPAGE=[(-750,-500),(750,-500),(750,238),(712,264),(698,330),(632,360),(610,422),(544,448),(500,500),(-750,500)]
CREASE=(((-750,-500),(750,520)),((750,-500),(-300,500)),((0,-500),(0,500)),((-750,120),(750,60)),((0,0),(260,500)),((-750,-200),(0,-500)))
FOLDT=(([(-750,-500),(0,-500),(0,0)],.05),([(-750,-500),(0,0),(-750,120)],.11),([(750,-500),(750,60),(0,0)],.08),([(-750,120),(0,0),(-300,500),(-750,500)],.03),([(0,0),(-300,500),(260,500)],.10),([(0,0),(750,60),(750,500),(260,500)],.02))
TXT=('きょう、この紙で','ちょうをおります。','とおくのぼくに','とどくまで、','とまらないちょう。')
NCH=sum(map(len,TXT))+9
def diary(c,prog=1.,chars=999,folds=0.,stains=0.,torn=False,blank=False,date=('八月一日','日よう日','はれ'),clip=True,tip=False,text2=True,patch=0,note=0,tape=0):
    """draws the picture-diary page in its own coordinates; returns the crayon tip"""
    pg=TORNPAGE if torn else PAGE;tp=None
    if patch:memo(c,note)
    c.save();poly(c,pg);fill(c,(0,0,0))
    if patch and torn:poly(c,TORNPAGE);stroke(c,(.55,0,0),3)
    if clip:poly(c,pg);c.clip()
    if folds:
        for q,d in FOLDT:poly(c,q);fill(c,(d*folds,0,0))
    c.rectangle(BX,BY,BW,BH);stroke(c,(.85,0,0),4);c.rectangle(230,-440,460,880);stroke(c,(.85,0,0),4)
    for k in range(1,6):x=230+k*460/6;c.move_to(x,-440);c.line_to(x,440);stroke(c,(.55,0,0),2.2)
    c.select_font_face('Klee One');c.set_font_size(30);c.move_to(-688,-455);c.set_source_rgba(.85,0,0,1);c.show_text('なつやすみ　えにっき　　1999')
    if not blank and prog>0:
        i,f=at(prog);last=None
        c.save();c.rectangle(BX+4,BY+4,BW-8,BH-8);c.clip()
        for k in range(i+1):
            cl,q,col,w,g=OPS[k]
            if cl is not last:
                c.restore();c.save();c.rectangle(BX+4,BY+4,BW-8,BH-8);c.clip()
                if cl is not None:smooth(c,cl,True,.7);c.clip()
                last=cl
            smooth(c,q,False,1)
            if k==i and f<1:
                L_=LEN[k]**1.9*1.2+30;L_=sum(hypot(q[j+1][0]-q[j][0],q[j+1][1]-q[j][1]) for j in range(len(q)-1));c.set_dash([L_*f,L_*3]);stroke(c,(*col,.92),w);c.set_dash([])
                s=f*(len(q)-1);j=min(int(s),len(q)-2);tp=(lerp(q[j][0],q[j+1][0],s-j),lerp(q[j][1],q[j+1][1],s-j),col)
            else:stroke(c,(*col,.92),w)
        c.restore()
    cw=460/6;X=lambda k:690-cw*(k+.5);n=chars;ink=(1,.25,0)
    vtext(c,X(0),-372,date[0],50,ink,n=n,seed=1);n-=len(date[0]);vtext(c,X(0),-130,date[1],50,ink,n=max(0,n),seed=2);n-=len(date[1]);vtext(c,X(0),130,date[2],50,ink,n=max(0,n),seed=3);n-=len(date[2])
    if not blank:
        for k,t in enumerate(TXT):vtext(c,X(k+1),-385,t,54,ink,step=72 if len(t)<9 else 74,n=max(0,n),seed=10+k);n-=len(t)
    if folds:
        for a,b in CREASE:
            c.move_to(*a);c.line_to(*b);stroke(c,(.30*folds,0,0,folds),3.2);c.move_to(a[0]+3,a[1]+3);c.line_to(b[0]+3,b[1]+3);stroke(c,(0,0,0,folds),2.6)
    if stains:
        r=random.Random(4)
        for (cx,cy,rr) in ((300,360,170),(-640,430,150),(60,-420,120)):
            q=[(cx+rr*cos(a)*r.uniform(.85,1.15),cy+rr*.8*sin(a)*r.uniform(.85,1.15)) for a in np.linspace(0,2*pi,15)[:-1]];smooth(c,q,True,1);fill(c,(.10,.12,0,.45*stains));smooth(c,q,True,1);stroke(c,(.12,.42,0,stains),4)
    c.restore()
    if tape:tapes(c,tape)
    return tp
def memo(c,note=0,dx=0,dy=0):
    c.save();c.translate(dx,dy);P=[(430,190),(750,190),(750,500),(430,500)];poly(c,P);fill(c,(0,0,0));poly(c,P);stroke(c,(.75,0,0),3)
    for k in range(1,9):x=430+k*36;c.move_to(x,190);c.line_to(x,500);stroke(c,(.62,0,0),2.6)
    if note:vtext(c,720,316,'とどいたよ',42,(1,.0,0),font='Klee One',step=40,n=note,seed=3,wob=1)
    c.restore()
def tapes(c,n=2):
    for i,(x,y,a) in enumerate(((632,372,.45),(520,474,.30))):
        if i<n:c.save();c.translate(x,y);c.rotate(a);c.rectangle(-58,-19,116,38);c.set_source_rgba(0,.05,.62,1);c.fill();c.rectangle(-58,-19,116,38);stroke(c,(.35,.2,.6),2);c.restore()
def crayon(c,x,y,col=(0,1,.25),s=1.,ang=.55,wrap=(.0,.75,.15)):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s)
    poly(c,[(26,-32),(250+40,-32),(290,32),(26,32)]);
    c.save();c.translate(10,14);c.rectangle(26,-30,270,62);fill(c,(.35,0,0,.0));c.restore()
    poly(c,[(0,-7),(34,-28),(34,28),(0,7)]);fill(c,col);c.rectangle(34,-28,300,56);fill(c,col);c.rectangle(70,-31,220,62);fill(c,wrap)
    for q in (84,268):c.rectangle(q,-31,9,62);fill(c,(1,.4,0))
    c.move_to(110,0);c.curve_to(140,-20,170,20,240,0);stroke(c,(0,0,0),7);c.restore()
# back of the page: the boy coloured it orange all over
_bk=None
def backpaint(c,seed=5):
    r=random.Random(seed);c.set_source_rgb(0,.88,.25);c.paint()
    for k in range(150):
        x=r.uniform(-900,900);y=r.uniform(-650,600);L_=r.uniform(200,700);a=-.75+r.uniform(-.08,.08);c.move_to(x,y);c.line_to(x+cos(a)*L_,y+sin(a)*L_);stroke(c,r.choice(((0,.45,.12),(0,1,.3),(0,.3,.08),(0,1,.4))),r.uniform(4,13))
# ---- folding on the beat -------------------------------------------------
def refl(p,a,b,th):
    d=np.array(b,float)-a;d/=np.linalg.norm(d);v=np.array(p,float)-a;al=d*(v@d);pe=v-al;return tuple(np.array(a)+al+pe*cos(th))
R0=[(-750,-500),(750,-500),(750,500),(-750,500)]
# every step: (fixed polygon, flap polygon, crease a,b)
STEPS=[([(-750,-500),(0,-500),(0,500),(-750,500)],[(0,-500),(750,-500),(750,500),(0,500)],(0,-500),(0,500)),
       ([(-750,-500),(0,-500),(0,0),(-750,0)],[(-750,0),(0,0),(0,500),(-750,500)],(-750,0),(0,0)),
       ([(-750,-500),(0,0),(-750,0)],[(-750,-500),(0,-500),(0,0)],(0,0),(-750,-500)),
       ([(-750,-500),(-750,0),(-375,0),(-375,-250)],[(-375,-250),(-375,0),(0,0)],(-375,-250),(-375,0))]
def foldstage(c,i,th,**kw):
    """i = finished folds, th = angle of the running fold (0 flat .. pi folded)"""
    fx,fl,a,b=STEPS[i]
    def paint(face):
        if face=='front':diary(c,clip=False,**kw)
        else:c.save();backpaint(c);c.restore()
    # what is visible on the resting sheet
    under='front' if i==0 else 'back' if i in (1,3) else 'back'
    c.save();poly(c,fx);c.clip();paint('front' if i==0 else 'back');c.restore()
    q=[refl(p,a,b,th) for p in fl]
    face=('front' if i==0 else 'back') if th<pi/2 else 'back'
    c.save();poly(c,q);c.clip()
    if face=='front':
        # squeeze the page about the crease
        c.translate(a[0],0);c.scale(max(.002,cos(th)),1);c.translate(-a[0],0);paint('front')
    else:paint('back')
    c.restore();sh=abs(sin(th));poly(c,q);fill(c,(1,0,0,.38*sh))
    for P in (fx,q):poly(c,P);stroke(c,(.55,.2,0),4)
    for j in range(i):pass
