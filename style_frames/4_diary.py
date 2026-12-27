import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src'))
from kit import *
rn=random.Random(8)
s,c=surf()  # blue orange yellow... page lies on wet dark ground
c.set_source_rgb(1,.62,0);c.paint()
for k in range(150):
    x,y,r=rn.uniform(0,W),rn.uniform(0,H),rn.uniform(3,15);circ(c,x,y,r);fill(c,(.72,.2,0));circ(c,x-r*.25,y-r*.3,r*.35);fill(c,(.1,0,0))
c.translate(960,545);c.rotate(-.045)
PW,PH=1500,1000;x0,y0=-PW/2,-PH/2

page=[(x0,y0),(x0+PW,y0),(x0+PW,y0+PH-262),(x0+PW-38,y0+PH-236),(x0+PW-52,y0+PH-170),(x0+PW-118,y0+PH-140),(x0+PW-140,y0+PH-78),(x0+PW-206,y0+PH-52),(x0+PW-250,y0+PH),(x0,y0+PH)]
poly(c,page);fill(c,(0,0,0));c.save();poly(c,page);c.clip()
# facets of old folds : faint tone changes
for q,d in (([(-750,-500),(0,-500),(0,0)],.05),([(-750,-500),(0,0),(-750,120)],.11),([(0,-500),(750,-500),(0,0)],.0),([(750,-500),(750,60),(0,0)],.08),([(-750,120),(0,0),(-300,500),(-750,500)],.03),([(0,0),(-300,500),(260,500)],.10),([(0,0),(750,60),(750,500),(260,500)],.02)):
    poly(c,q);fill(c,(d,0,0))
# picture box (left) and writing column (right, vertical)
bx,by,bw,bh=-690,-440,860,880
c.rectangle(bx,by,bw,bh);stroke(c,(.85,0,0),4)
c.rectangle(230,-440,460,880);stroke(c,(.85,0,0),4)
for k in range(1,6):
    x=230+k*460/6;c.move_to(x,-440);c.line_to(x,440);stroke(c,(.55,0,0),2.2)
# crayon drawing: hill, sun, butterfly, boy
c.save();c.rectangle(bx+4,by+4,bw-8,bh-8);c.clip()
def cray(pts,col,w,rep=5,j=6):
    for r in range(rep):
        q=[(x+rn.uniform(-j,j),y+rn.uniform(-j,j)) for x,y in pts];smooth(c,q,False,1);stroke(c,(*col,.8),w*rn.uniform(.6,1))
def scrib(poly_pts,col,ang,step,w):
    c.save();smooth(c,poly_pts,True,.7);c.clip();xs=[p[0] for p in poly_pts];ys=[p[1] for p in poly_pts];cx,cy=sum(xs)/len(xs),sum(ys)/len(ys);R=max(max(xs)-min(xs),max(ys)-min(ys))
    t=-R
    while t<R:
        a=(cx+cos(ang)*-R-sin(ang)*t+rn.uniform(-8,8),cy+sin(ang)*-R+cos(ang)*t);b=(cx+cos(ang)*R-sin(ang)*(t+step*.6),cy+sin(ang)*R+cos(ang)*(t+step*.6)+rn.uniform(-6,6))
        c.move_to(*a);c.curve_to(a[0]*.66+b[0]*.34+rn.uniform(-5,5),a[1]*.66+b[1]*.34+rn.uniform(-5,5),a[0]*.34+b[0]*.66,a[1]*.34+b[1]*.66+rn.uniform(-5,5),*b);stroke(c,(*col,.92),w*rn.uniform(.6,1.1));t+=step
    c.restore()
scrib([(-700,300),(-420,230),(-120,270),(200,220),(200,460),(-700,460)],(.75,0,1),.12,13,11)
for k in range(5):
    y=-400+k*30;cray([(-680,y),(-400,y+12),(-100,y-6),(160,y+8)],(.55,0,0),11,1,5)
S=[(-560+92*cos(a),-290+88*sin(a)) for a in np.linspace(0,2*pi,12)[:-1]];scrib(S,(0,.1,1),.6,10,10);cray(S+[S[0]],(0,.35,1),8,2,4)
for k in range(11):
    a=2*pi*k/11;cray([(-560+118*cos(a),-290+114*sin(a)),(-560+165*cos(a),-290+160*sin(a))],(0,.3,1),9,1,3)
# butterfly drawn by a child
ox,oy=-170,-60
U=[(0,-10),(60,-190),(200,-250),(290,-170),(230,-30),(90,20)];Lw=[(0,10),(110,30),(200,90),(180,200),(80,210),(20,100)]
for sd in (-1,1):
    for g in (U,Lw):
        q=[(ox+sd*(x*.98+(6 if sd<0 else 0)),oy+y*(1 if sd>0 else .94)) for x,y in g];scrib(q,(0,.98,.25),.9*sd,10,11);cray(q+[q[0]],(.15,1,.2),8,2,4)
    for (x,y,r) in ((165,-140,34),(110,110,24)):
        q=[(ox+sd*x+r*cos(a),oy+y+r*sin(a)) for a in np.linspace(0,2*pi,9)[:-1]];scrib(q,(0,.2,1),.3,7,8)
cray([(ox,oy-70),(ox+3,oy+40),(ox-2,oy+150)],(1,.5,0),17,3,3)
cray([(ox,oy-70),(ox-30,oy-140),(ox-62,oy-150)],(1,.5,0),7,2,3);cray([(ox,oy-70),(ox+26,oy-146),(ox+60,oy-160)],(1,.5,0),7,2,3)
# boy
bx2,by2=-520,215
cray([(bx2,by2-60),(bx2,by2+40)],(.9,0,0),26,3,4);circ(c,bx2,by2-98,34);fill(c,(0,0,0));cray([(bx2+34*cos(a),by2-98+34*sin(a)) for a in np.linspace(0,2*pi,10)],(1,.3,0),6,2,2)
cray([(bx2-36,by2-112),(bx2,by2-140),(bx2+56,by2-108)],(0,1,.3),13,3,3)
for q in ([(bx2,by2-40),(bx2+44,by2-88),(bx2+78,by2-120)],[(bx2,by2-36),(bx2-46,by2-70)],[(bx2,by2+40),(bx2-26,by2+110)],[(bx2,by2+40),(bx2+30,by2+108)]):cray(q,(1,.3,0),9,2,3)
circ(c,bx2+12,by2-102,4);fill(c,(1,0,0));c.move_to(bx2-2,by2-86);c.curve_to(bx2+8,by2-76,bx2+18,by2-78,bx2+22,by2-88);stroke(c,(1,0,0),4)
c.restore()
# handwriting, vertical
def vtext(x,y,t,sz,step=None):
    c.select_font_face("Yomogi");c.set_font_size(sz);step=step or sz*1.08
    for ch in t:
        e=c.text_extents(ch);c.save();c.translate(x+rn.uniform(-2,2),y+rn.uniform(-2,2));
        if ch in '。、':c.translate(sz*.5,-sz*.5)
        c.rotate(rn.uniform(-.06,.06));c.move_to(-sz/2,sz*.38);c.text_path(ch);c.set_source_rgba(1,.25,0,1);c.fill_preserve();c.set_line_width(sz*.035);c.stroke();c.restore();y+=step
vt=lambda x,y,t,sz:(c.select_font_face('Klee One'),c.set_font_size(sz),c.move_to(x,y),c.set_source_rgba(.85,0,0,1),c.show_text(t))
vt(-688,-455,'なつやすみ　えにっき　　1999',30)
cw=460/6;X=lambda k:690-cw*(k+.5)
vtext(X(0),-372,'八月一日',50);vtext(X(0),-130,'日よう日',50);vtext(X(0),130,'はれ',50)
for k,t in ((1,'きょう、この紙で'),(2,'ちょうをおります。'),(3,'とおくのぼくに'),(4,'とどくまで、'),(5,'とまらないちょう。')):vtext(X(k),-385,t,54,72 if len(t)<9 else 74)
# creases
for a,b in (((-750,-500),(750,520)),((750,-500),(-300,500)),((0,-500),(0,500)),((-750,120),(750,60)),((0,0),(260,500)),((-750,-200),(0,-500))):
    c.move_to(*a);c.line_to(*b);stroke(c,(.30,0,0),3.2);c.move_to(a[0]+3,a[1]+3);c.line_to(b[0]+3,b[1]+3);stroke(c,(0,0,0),2.6)
# water stains washing the crayon out
for (cx,cy,rr) in ((300,360,170),(-640,430,150),(60,-420,120)):
    q=[(cx+rr*cos(a)*rn.uniform(.85,1.15),cy+rr*.8*sin(a)*rn.uniform(.85,1.15)) for a in np.linspace(0,2*pi,15)[:-1]]
    smooth(c,q,True,1);fill(c,(.10,.12,0,.45));smooth(c,q,True,1);stroke(c,(.12,.42,0),4)
c.restore()
save(press(arr(s),('blue','orange','yellow')),'4_diary.png')
