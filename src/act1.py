from kit2 import *
from diary import *
import levee
# ============ 0:00 crayon ============
def tabletop(c,t):
    """wood grain desk in flat blue"""
    c.set_source_rgb(.78,0,0);c.paint();r=random.Random(3)
    for k in range(9):
        y=k*135-40;c.rectangle(-300,y,2600,3.5);fill(c,(1,0,0))
        for j in range(9):
            x=r.uniform(-200,2100);l=r.uniform(200,700);yy=y+r.uniform(18,118);c.move_to(x,yy);c.curve_to(x+l*.3,yy+r.uniform(-8,8),x+l*.6,yy+r.uniform(-8,8),x+l,yy);stroke(c,(.55,0,0) if j%2 else (.95,0,0),r.uniform(1.5,3.5))
def crayon_sc(s):
    S,c=surf()
    e=ease((s.T-1.0)/4.7);z=lerp(2.15,1.0,ease(s.T/5.9));cx,cy=lerp(-170,0,ease(s.T/5.9)),lerp(-60,0,ease(s.T/5.9))
    c.save();c.translate(960,540);c.rotate(lerp(.05,-.03,ease(s.T/6)));c.scale(z,z);c.translate(-cx,-cy);c.save();c.translate(-960,-540);tabletop(c,0);c.restore()
    c.rectangle(-734,-478,1500,1000);fill(c,(1,0,0))
    pr=0 if s.T<1.02 else min(1,.02+ .47*ease((s.T-1.02)/2.9)*1+ .51*max(0,min(1,(s.T-3.7)/2.1)))
    ch=int(max(0,(s.T-3.3)/.056));tp=diary(c,pr,ch)
    for i,(x,y,a,col) in enumerate(((-860,250,1.35,(0,.25,1)),(-905,-120,1.75,(.7,0,1)),(-840,-420,1.5,(1,.1,0)))):crayon(c,x,y,col,.9,a,(col[0]*.6,col[1]*.6,col[2]*.7+.1))
    if s.T<1.02:tp=(-150+30*math.exp(-s.T*3),-90-160*(1-ease(s.T/1.0)),(0,1,.25))
    if tp and pr<1:
        x,y,col=tp;j=3*sin(s.T*38);crayon(c,x+j,y-abs(j),(0,1,.25) if col[0]<.5 and col[1]>.4 else col,1.05,-.62+.10*sin(s.T*7),(0,.7,.1) if col[1]>.4 and col[0]<.5 else (col[0]*.6,col[1]*.6,col[2]*.6))
    c.restore();return arr(S),OY
# ============ 0:06 title ============
def title_sc(s):
    S,c=surf();b=s.b
    c.set_source(grad(0,0,0,H,(0,(.92,0,0)),(.55,(.62,0,0)),(1,(.12,0,0))));c.paint()
    for i,(y,r,v,sd) in enumerate(((960,90,16,3),(1040,130,34,5),(1130,160,64,9))):
        puffrow(c,y-30*ease(b/8),sd,r,(.34,.0,.0),(0,0,0),(.15,0,0),x0=-400-s.t*v,x1=2300)
    # letters : plates arrive one after the other
    f='Dela Gothic One';sz=236;y=575
    c.select_font_face(f);c.set_font_size(sz);wl=c.text_extents('Butter')[4];wr=c.text_extents('Fly')[4];gap=200;x0=960-(wl+gap+wr)/2
    def word(col,dx=0,dy=0,op=False):
        for ch,x in (('Butter',x0),('Fly',x0+wl+gap)):
            c.move_to(x+dx,y+dy);c.text_path(ch)
        if op:c.set_operator(C.OPERATOR_ADD)
        c.set_source_rgba(*col,1);c.fill();c.set_operator(C.OPERATOR_OVER)
    p=eout(b/.5)
    word((1,.0,0),10+60*(1-p),12+60*(1-p))
    word((0,0,0))
    if b>=1:
        q=eout((b-1)/.45);word((0,0,1),-90*(1-q),0,True)
    if b>=2:
        q=eout((b-2)/.45);c.save()
        for ch,x in (('Butter',x0),('Fly',x0+wl+gap)):c.move_to(x+80*(1-q),y);c.text_path(ch)
        c.clip();c.set_operator(C.OPERATOR_ADD);c.set_source(grad(0,y-240,0,y+20,(0,(0,.15,0)),(1,(0,.95,0))));c.paint();c.set_operator(C.OPERATOR_OVER);c.restore()
    # the hyphen is a folded paper butterfly ; it opens on bar two
    hx,hy=x0+wl+gap/2,y-86
    if b<4:
        w=eout((b-.5)/.4)*74
        if w>1:poly(c,[(hx-w,hy-15),(hx+w,hy-15),(hx+w-12,hy+15),(hx-w+12,hy+15)]);fill(c,(0,1,.35));c.move_to(hx-w+10,hy+2);c.line_to(hx+w-14,hy-2);stroke(c,(0,.3,.1),3)
    else:
        u=(b-4);o=eout(u/.5);pos=lambda t:(hx+max(0,t-1.6)**2*95,hy-max(0,t-1.4)**2*62+10*sin(t*3))
        if u>1.6:
            P=trail(pos,u,1.6,(-120,0),n=50,t0=1.2);wake(c,P,40,.8)
        x,yy=pos(u);butterfly(c,x,yy,lerp(60,150,o)+u*10,yaw=lerp(1.3,-.3,o),pitch=-.5*o,roll=lerp(pi/2,-.25,o)-.10*max(0,u-1.4),flap=flapf(s.B),main=(0,1,.35),edge=(1,.6,0),seed=3)
    return arr(S),OY
# ============ 0:09 folding ============
def fold_sc(s):
    S,c=surf();b=s.b
    # snaps on beats 1,3,5,7 ; opens on 9
    ts=[1,3,5,7];ctr=[(0,0),(-375,0),(-375,-250),(-520,-190),(-560,-170)];zz=[.86,1.02,1.32,1.62,1.75]
    i=sum(b>=q for q in ts);cur=i-1
    j=max(0,i-1);e=eout((b-ts[j])/.8,4) if i else 0
    cx,cy=lerp(ctr[j],ctr[min(4,j+1)],e) if i else ctr[0];z=lerp(zz[j],zz[min(4,j+1)],e) if i else zz[0]
    pop=1+.035*math.exp(-(b%1)/.25)
    c.save();c.translate(960,540);c.rotate(-.03+.012*sin(b*.8)+.05*i);c.scale(z*pop,z*pop);c.translate(-cx,-cy)
    c.save();c.translate(-1500,-900);c.scale(1.6,1.7);tabletop(c,0);c.restore()
    if b<9:
        th=0;st=0
        if i:
            f=(b-ts[cur])/.62;th=pi*ease(f) if f<1 else pi;st=cur
        c.save();c.translate(14/z,16/z)
        fx,fl,a,bb=STEPS[st]
        for P in ([fx,[refl(p,a,bb,th) for p in fl]]):poly(c,P);fill(c,(1,0,0))
        c.restore();foldstage(c,st,th)
    c.restore()
    if b>=9:
        u=b-9;o=eout(u/.55,4)
        # flash rings
        for k in range(16):
            a=2*pi*k/16+.1;r0=260+520*o;r1=r0+170*(1-min(1,u/1.6));c.move_to(960+cos(a)*r0,540+sin(a)*r0);c.line_to(960+cos(a)*r1,540+sin(a)*r1);stroke(c,(0,0,0),10*(1-min(1,u/1.8))+.1)
        butterfly(c,960+14*sin(u*2),540-16*sin(u*2.6)-6*u*u,lerp(120,330,o),yaw=lerp(1.2,-.22,o),pitch=lerp(0,-.38,o),roll=lerp(.9,-.16,o),flap=lerp(1.45,.0,o)+.12+.8*math.exp(-(b%1)*3)*(u>1),main=(0,1,.35),edge=(1,.6,0),seed=3)
    return arr(S),OY
# ============ 0:13 the window ============
def bigcloud(c,x,y,sc=1.,a=1):
    c.save();c.translate(x,y);c.scale(sc,sc);c.set_source_surface(levee.BIG,0,0);c.paint();c.restore()
def chime(c,x,y,B,col=(1,0,0),strip=(0,0,0)):
    a=.22*math.exp(-(B%2)*.9)*sin(B*pi*1.5)
    c.move_to(x,y-120);c.line_to(x,y);stroke(c,col,3)
    c.new_sub_path();c.arc(x,y+34,36,pi*.86,pi*2.14);c.close_path();fill(c,(.35,0,0));c.new_sub_path();c.arc(x,y+34,36,pi*.86,pi*2.14);stroke(c,col,4)
    c.save();c.translate(x,y+40);c.rotate(a);c.move_to(0,0);c.line_to(0,60);stroke(c,col,3);c.rectangle(-15,60,30,96);fill(c,strip);c.rectangle(-15,60,30,96);stroke(c,col,3);c.restore()
def room(c,sky,B,t,lit=None,boy=True):
    """1999 room seen from inside : window frame, curtain, desk"""
    WX,WY,WW,WH=470,120,980,640
    sky(c)
    path=[(0,0,W,WY),(0,WY,WX,WH),(WX+WW,WY,W-WX-WW,WH),(0,WY+WH,W,H-WY-WH)]
    for r in path:c.rectangle(*r)
    fill(c,(.70,.0,.06))
    c.rectangle(0,872,W,60);fill(c,(.92,0,.1));c.rectangle(0,872,W,6);fill(c,(1,0,.2))
    c.rectangle(WX-22,WY-22,WW+44,WH+44);c.set_line_width(44);c.set_source_rgb(.86,0,.1);c.stroke()
    c.rectangle(WX+WW/2-11,WY,22,WH);fill(c,(.86,0,.1));c.rectangle(WX,WY+WH*.0,WW,8);fill(c,(1,0,.1))
    # wall things : calendar, poster frame, shelf
    c.rectangle(150,200,190,250);fill(c,(.0,0,.0));c.rectangle(150,200,190,74);fill(c,(.55,.95,.2));text(c,245,258,'8',60,(0,0,0),'Dela Gothic One')
    for i in range(7):
        for j in range(4):c.rectangle(166+i*23,292+j*36,14,16);fill(c,(.45,0,0) if (i,j)!=(0,0) else (0,1,.3))
    c.rectangle(1580,300,250,14);fill(c,(.6,0,.2))
    for k,(w,h) in enumerate(((26,110),(34,132),(22,120),(30,96),(40,128),(24,116))):c.rectangle(1592+sum((26,34,22,30,40,24)[:k])+k*5,300-h,w,h);fill(c,((.35,.5,.3),(.7,.0,.4),(.15,0,.2),(.5,.7,0),(.0,.0,.5),(.75,.2,0))[k])
    chime(c,700,150,B)
def curtain(c,x,y,h,t,sd,col=(.10,0,.06),fold=(.42,0,.1)):
    for k in range(5):
        a=sin(t*2.1-k*.5)*46+sin(t*3.3+k)*12+30
        x0=x+sd*k*26;P=[(x0,y),(x0+sd*(30+a*.2),y+h*.3),(x0+sd*(34+a*.7),y+h*.65),(x0+sd*(44+a*1.3),y+h),(x0+sd*(4+a*1.1),y+h+6),(x0-sd*(2-a*.5),y+h*.6),(x0-sd*2,y+h*.3)]
        smooth(c,P,True,.9);fill(c,col);c.move_to(x0,y);c.curve_to(x0+sd*a*.2,y+h*.35,x0+sd*a*.6,y+h*.65,x0+sd*(4+a*1.1),y+h);stroke(c,fold,3)
def window_sc(s):
    S,c=surf();z=1+.13*ease(s.p);c.translate(990,470);c.scale(z,z);c.translate(-990,-470)
    def sky(c):
        c.set_source(grad(0,100,0,760,(0,(.80,0,0)),(1,(.22,0,0))));c.paint();bigcloud(c,350+s.t*-8,110,.86)
        cityrow(c,770,4,(20,64),(40,100),(.5,0,.1),(.05,0,0),winp=.5)
    room(c,sky,s.B,s.t);curtain(c,486,120,600,s.t,1);curtain(c,1434,120,520,s.t+1.2,-1)
    # desk top edge, scraps, crayons
    c.rectangle(0,930,W,150);fill(c,(.72,0,.15));c.rectangle(0,930,W,8);fill(c,(1,0,.2))
    for i,(x,col) in enumerate(((170,(0,1,.25)),(420,(0,.25,1)),(1480,(.8,0,.9)))):crayon(c,x,985+i*12,col,.42,.1+i*.4,(0,.5,.1))
    # the boy : raises the butterfly on bar 1, runs out on beat 9
    b=s.b;up=ease((b-1.6)/1.0);go=max(0,b-9);x=930+ (go*go*52 if go<20 else 0)
    if go<=0:
        h=boyback(c,x,944-6*abs(sin(b*pi/2))*(b>5),560,shirt=(0,0,0),skin=(0,.62,.45),hat=(0,1,.35),armR=.80*up+.05*sin(b*pi/2)*up,armL=.12*up)
        hx,hy=h[1];butterfly(c,hx+16,hy-46,104,yaw=-.3,pitch=-.4,roll=-.2+.12*sin(b*pi/2),flap=.95-.7*math.exp(-(b%1)*3)*(b>3),main=(0,1,.35),edge=(1,.6,0),seed=3)
        c.rectangle(0,930,W,150);c.save();c.clip();c.restore()
    else:
        hd=runner(c,x,1010,560,s.B*pi+.35,'kid',col=(1,0,0),skin=(0,.62,.45),shirt=(0,0,0),hat=(0,1,.35),look=.1,reach=1,lean=.24);butterfly(c,hd[0]+30,hd[1]-40,104,yaw=-.4,pitch=-.5,roll=-.5,flap=.6,main=(0,1,.35),edge=(1,.6,0),seed=3)
    return arr(S),OY
def levee_sc(s):return levee.frame(s.t),OY
# ============ 0:26 the fields from above ============
FRR=random.Random(5);PLOT=[]
def _plots():
    ys=[-700];
    while ys[-1]<3400:ys.append(ys[-1]+FRR.uniform(170,290))
    for j in range(len(ys)-1):
        x=-500+FRR.uniform(-80,80)
        while x<2500:
            w=FRR.uniform(210,430);PLOT.append((x,ys[j],w,ys[j+1]-ys[j],FRR.randrange(6),FRR.random(),FRR.randrange(9999)));x+=w
_plots()
FCOL=(((.42,0,1),(.62,0,1)),((.05,.18,1),(.05,.42,1)),((.20,0,.95),(.42,0,1)),((.72,0,.85),(.9,0,.9)),((.0,.62,.75),(.05,.85,.6)),((.10,.05,.55),(.25,.1,.7)))
def fields_sc(s):
    S,c=surf();t=s.t;b=s.b;c.set_source_rgb(.10,0,0);c.paint();adv=t*300
    pos=lambda q:(960+330*sin(q*1.35-.9),560+70*sin(q*2.0)-20*sin(q*pi/BEAT*.5));hx,hy=pos(t)
    c.save();c.translate(960,540);c.rotate(-.20+.05*t);c.scale(1.10+.05*t,1.10+.05*t);c.translate(-960,-540)
    for x,y,w,h,k,ph,sd in PLOT:
        yy=(y+1500+adv)%4100-1500
        if yy>1500 or yy+h<-420:continue
        # each beat another ring of fields takes colour
        d=hypot(x+w/2-960-(hx-960)*.7,(yy+h/2-560)*1.0);on=ease((b*150+90-d)/90) if d>0 else 1
        c1=lerp((.40+.10*(k%3),0,0),FCOL[k][0],on);c2=lerp((.72,0,0),FCOL[k][1],on);r=random.Random(sd);q=8
        P=[(x+q,yy+q),(x+w-q,yy+q),(x+w-q,yy+h-q),(x+q,yy+h-q)];poly(c,P);fill(c,c1);c.save();poly(c,P);c.clip()
        if k in (0,2):
            for i in range(int(w/17)+1):c.move_to(x+i*17,yy);c.line_to(x+i*17,yy+h)
            stroke(c,c2,5)
        elif k==1:
            for i in range(int(w/38)+1):
                for j in range(int(h/38)+1):circ(c,x+18+i*38+(j%2)*19,yy+18+j*38,11);fill(c,c2);circ(c,x+18+i*38+(j%2)*19,yy+18+j*38,4.5);fill(c,lerp((.9,0,0),(.9,.7,.4),on))
        elif k==3:
            for i in range(26):circ(c,x+r.uniform(0,w),yy+r.uniform(0,h),r.uniform(16,34));fill(c,c2 if i%2 else lerp((.55,0,0),(.5,0,.9),on))
        elif k==4:     # a house and its yard
            c.rectangle(x+w*.2,yy+h*.2,w*.56,h*.52);fill(c,c2);c.rectangle(x+w*.2,yy+h*.46,w*.56,5);fill(c,(1,.4,.2) if on>.5 else (1,0,0))
            for i in range(14):c.move_to(x+w*.2+i*w*.04,yy+h*.2);c.line_to(x+w*.2+i*w*.04,yy+h*.72)
            stroke(c,lerp((.5,0,0),(.2,1,.6),on),2)
        else:
            for i in range(int(h/22)+1):c.move_to(x,yy+i*22);c.line_to(x+w,yy+i*22+8)
            stroke(c,c2,7)
        c.restore()
    # the river, and the bank with a very small boy on it
    R1=[(1330+90*sin((yy-adv)*.0021),yy) for yy in range(-500,1700,60)];poly(c,[(x-120,y) for x,y in R1]+[(x+120,y) for x,y in R1[::-1]]);fill(c,(.66,0,0))
    for i in range(40):
        yy=(i*71+adv*1.25)%2100-500;x=1330+90*sin((yy-adv)*.0021)+((i*53)%170)-85;c.move_to(x,yy);c.line_to(x+4,yy+40);stroke(c,(.2,0,0),4)
    poly(c,[(x-176,y) for x,y in R1]+[(x-122,y) for x,y in R1[::-1]]);fill(c,(.55,0,.9));poly(c,[(x-160,y) for x,y in R1]+[(x-138,y) for x,y in R1[::-1]]);fill(c,(0,0,.1))
    by=640;bx=1330+90*sin((by-adv)*.0021)-149;circ(c,bx-8,by+16,17);fill(c,(1,0,.1));
    for sd in (-1,1):capsule(c,(bx+sd*7,by+4),(bx+sd*8,by+4+15*sin(s.B*pi)*sd),5,4);fill(c,(1,0,0))
    c.save();c.translate(bx,by);c.scale(1.25,.72);circ(c,0,0,15);c.restore();fill(c,(0,0,0));circ(c,bx,by-2,10.5);fill(c,(0,1,.35));poly(c,[(bx-8,by-10),(bx+8,by-10),(bx+5,by-20),(bx-5,by-20)]);fill(c,(0,.8,.2))
    c.restore()
    c.save();c.translate(150,190);butterfly(c,hx,hy,170,yaw=.1,pitch=-.12,roll=.45*cos(t*1.35-.9)*-1,flap=flapf(s.B),tones=[(1,.3,.2,.75)[:3]]*3,edge=(1,.3,.2),line=(1,.3,.2),detail=False);c.restore()
    P=trail(pos,t,1.6,(0,360),n=70,t0=-2);wake(c,P,64,1.1);hero(c,hx,hy,215,s.B,yaw=.1,pitch=-.12,roll=.45*cos(t*1.35-.9)*-1)
    for i in range(4):     # a few low clouds between us and the ground
        yy=((i*620+t*760)%2300)-500;x=(180,1700,-40,1880)[i];P=[(x+dx,yy+dy,q) for dx,dy,q in ((-120,20,90),(0,-20,130),(120,10,100),(30,60,90))];puffs(c,P,sh=(.18,.08,.15),lit=(0,.02,.08))
    return arr(S),OY
# ============ 0:31 laundry ============
LR=random.Random(12);GAR=[LR.choice(('shirt','sheet','shirt','towel','sock','dress')) for _ in range(40)]
def garment(c,kind,x,y,sw,seed,ink):
    """hung at x,y ; ink 0..1 how much colour has been printed"""
    r=random.Random(seed);c1=((0,1,.3),(0,.1,1),(0,.55,1),(0,.75,.1))[seed%4];c2=((0,0,1),(0,1,.4),(0,1,.2),(.0,.0,.7))[seed%4]
    f=lambda a,yy:x+a+sw*yy
    if kind=='shirt':P=[(-46,0),(46,0),(98,44),(70,86),(50,66),(54,186),(-54,186),(-50,66),(-70,86),(-98,44)]
    elif kind=='sheet':P=[(-112,0),(112,0),(112,210),(-112,210)]
    elif kind=='towel':P=[(-52,0),(52,0),(52,156),(-52,156)]
    elif kind=='dress':P=[(-34,0),(34,0),(44,66),(92,204),(-92,204),(-44,66)]
    else:P=[(-20,0),(20,0),(20,84),(56,104),(46,130),(-6,124),(-20,96)]
    Q=[(f(a,b_/200*60+ (b_/200)**2*30),y+b_) for a,b_ in P]
    poly(c,Q);fill(c,(0,0,0));c.save();poly(c,Q);c.clip()
    if ink>0:
        yy=y+ (1-ink)*0
        if seed%3==0:
            for k in range(9):c.rectangle(x-160+sw*40,y+k*48-6,400,24*ink);fill(c,c1)
        elif seed%3==1:
            c.set_source_rgba(*c1,1);c.rectangle(x-160,y-4,420,230*ink);c.fill()
            for i in range(8):
                for j in range(6):circ(c,x-140+i*44+(j%2)*22+sw*j*10,y+20+j*38,8*ink);fill(c,c2)
        else:
            c.rectangle(x-160,y-4,420,230*ink);fill(c,c1);circ(c,f(0,34),y+100,38*ink);fill(c,c2)
    # folds
    for k in (-.5,.15,.6):
        c.move_to(x+k*60,y);c.curve_to(x+k*60+sw*14,y+70,x+k*80+sw*30,y+130,x+k*90+sw*66,y+220);stroke(c,(.32,0,0),4)
    c.restore();poly(c,Q);stroke(c,(1,0,0),4)
    for a in ((-.7,.7) if kind!='sock' else (0,)):
        xx=x+a*min(46,max(p[0] for p in P));c.rectangle(xx-5,y-15,10,26);fill(c,(1,0,0))
def laundry_sc(s):
    S,c=surf();c.set_source(grad(0,0,0,900,(0,(.95,0,0)),(.6,(.6,0,0)),(1,(.25,0,0))));c.paint()
    bigcloud(c,-260-s.t*22,40,1.05);c.set_source_surface(levee.FAR,900-s.t*26,150);c.paint()
    bx=1120+60*sin(s.t*1.1);v=260/BEAT;sc=s.t*v
    # tiled roofs
    for lay,(yy,sp,col,li) in enumerate(((880,.30,(.52,.0,.12),(.36,0,.1)),(980,.62,(.82,0,.1),(.55,0,.1)))):
        for k in range(-1,9):
            w=520;x=(k*w-sc*sp)%(9*w)-w;h=130+40*((k*7)%3)
            inked=ease((bx-x-300)/300)
            roof=lerp(col,(col[0]*.35,.95,.25),inked) if lay else lerp(col,(col[0]*.5,.55,.1),inked)
            poly(c,[(x-30,yy),(x+90,yy-h),(x+w-90,yy-h),(x+w+30,yy)]);fill(c,roof)
            for q in range(12):c.move_to(x+90+q*(w-180)/11,yy-h);c.line_to(x-30+q*(w+60)/11,yy);stroke(c,lerp(li,(1,.9,.2),inked),2.4)
            c.rectangle(x+80,yy-h-12,w-160,14);fill(c,(1,0,.1));c.rectangle(x,yy,w,300);fill(c,lerp((.3,0,.1),(.12,.05,.5),inked))
            if k%2:
                ax=x+w*.6;c.move_to(ax,yy-h);c.line_to(ax,yy-h-130)
                for q in range(4):c.move_to(ax-44+q*6,yy-h-124+q*17);c.line_to(ax+44-q*6,yy-h-124+q*17)
                stroke(c,(1,0,0),4)
    # line of washing
    lx=lambda x:352+24*sin(x*.0021+.4)
    posx=lambda i:bx+130+260*(i)-sc
    c.move_to(-20,lx(-20))
    for x in range(0,W+60,40):c.line_to(x,lx(x))
    stroke(c,(1,0,0),4)
    for i in range(-4,26):
        x=posx(i)
        if -200<x<W+200:
            hit=(bx-x)/v    # seconds since the butterfly passed
            sw=.55*sin(s.t*2.4+i*.8)+.35+(1.6*math.exp(-max(0,hit)*3.2)*sin(max(0,hit)*13) if hit>0 else 0)
            garment(c,GAR[(i+8)%40],x,lx(x)+4,sw,i+50,back(hit/.26) if hit>0 else 0)
    pos=lambda t:(1120+60*sin(t*1.1),470+165*sin((t/BEAT)*pi/2+.5)-40*sin(t*1.3))
    P=trail(pos,s.t,1.6,(-v,0),n=80,t0=-3);wake(c,P,54,.85)
    x,y=pos(s.t);y2=pos(s.t+.05)[1];hero(c,x,y,158,s.B,yaw=-.45,roll=-.45-(y2-y)*.02,pitch=-.45)
    return arr(S),OY
# ============ 0:36 pool from above ============
def swimmer(c,x,y,s,ph,cap,suit):
    c.save();c.translate(x,y)
    for sd,o in ((1,0),(-1,pi)):
        a=ph+o;rx=cos(a);capsule(c,(s*.26,sd*s*.24),(s*(.26+.62*rx),sd*s*(.30+.16*abs(sin(a)))),s*.085,s*.06);fill(c,(0,.5,.4) if sin(a)>-.2 else (.35,.35,.3))
        k=sin(ph*3+o)*s*.05;capsule(c,(-s*.45,sd*s*.09),(-s*.98,sd*s*.11+k),s*.09,s*.045);fill(c,(0,.5,.4))
    c.save();c.scale(1.6,1);circ(c,-s*.06,0,s*.27);c.restore();fill(c,(0,.5,.4));c.rectangle(-s*.58,-s*.2,s*.22,s*.4);fill(c,suit)
    circ(c,s*.48,0,s*.16);fill(c,cap);c.restore()
    for k in range(5):
        c.move_to(x-s*(1.0+k*.16),y-s*(.12+.09*k));c.curve_to(x-s*(1.15+k*.16),y-s*.04,x-s*(1.15+k*.16),y+s*.04,x-s*(1.0+k*.16),y+s*(.12+.09*k));stroke(c,(0,0,0),6-k)
def pool_sc(s):
    S,c=surf();c.set_source_rgb(.66,0,0);c.paint();c.save();c.translate(960,540);c.rotate(-.16+.02*s.p);c.scale(1.12+.06*s.p,1.12+.06*s.p);c.translate(-960,-540)
    c.rectangle(-300,-300,2600,1800);fill(c,(.10,0,.0))
    c.rectangle(-300,40,2600,1000);fill(c,(.62,0,0))
    r=random.Random(5)
    for k in range(110):   # caustics
        x,y,q=r.uniform(-250,2200),r.uniform(60,1020),r.uniform(26,64);w=.5+.5*sin(s.t*2.6+k)
        smooth(c,[(x+q*(1.3+.25*sin(s.t*2+i+k))*cos(i*pi/3),y+q*(.62+.2*cos(s.t*2.2+i*2+k))*sin(i*pi/3)) for i in range(6)],True,1);stroke(c,(.36-.16*w,0,0),3+2*w)
    pos=lambda t:(-80+t*1/ (2*BAR)*2160+40*sin(t*3),900-t/(2*BAR)*760+70*sin(t*2.6))
    x,y=pos(s.t)
    for j in range(5):
        yy=140+j*200
        c.rectangle(-300,yy+85,2600,30);fill(c,(.88,0,0))if j<4 else c.new_path()
        for i in range(74):
            fx=-280+i*34;wob=5*sin(s.t*3+i*.7+j);on=ease((x-fx-60)/120);col=(0,1,.3) if (i//3)%2 else (0,.05,1)
            c.save();c.translate(fx,yy+wob);c.scale(1.25,.85);circ(c,0,0,13);c.restore();fill(c,lerp((0,0,0) if (i//3)%2 else (1,0,0),col,on))
    for j,(x0,v,cc) in enumerate(((300,250,(0,1,.3)),(60,330,(0,.1,1)),(420,210,(0,.7,1)),(-60,300,(0,1,0)))):
        sx=x0+s.t*v+18*sin(s.B*pi+j);on=ease((x-sx)/200);swimmer(c,sx,240+j*200,104,s.B*pi+j*1.3,lerp((1,0,0),cc,on),lerp((1,0,0),cc,on))
    c.save();c.translate(70,110);sh=(.95,0,0,.55);butterfly(c,x,y,150,yaw=-.3,pitch=-.2,roll=-.9,flap=flapf(s.B),tones=[(.95,0,0)]*3,edge=(.95,0,0),detail=False);c.restore()
    P=trail(pos,s.t,1.3,(-160,60),n=60,t0=-.4);wake(c,P,60,.9);hero(c,x,y,190,s.B,yaw=-.3,pitch=-.2,roll=-.9)
    # pool side
    for y0,h in ((-300,340),(1040,300)):
        c.rectangle(-300,y0,2600,h);fill(c,(.08,0,.0));
        for i in range(60):c.move_to(-300+i*46,y0);c.line_to(-300+i*46,y0+h)
        stroke(c,(.36,0,0),2.5)
    c.rectangle(-300,30,2600,12);c.rectangle(-300,1038,2600,12);fill(c,(1,0,0));c.restore();return arr(S),OY
# ============ 0:39 level crossing ============
def crossing_sc(s):
    S,c=surf();b=s.b;c.set_source(grad(0,0,0,760,(0,(.72,.10,0)),(.55,(.30,.35,.35)),(1,(.05,.45,.9))));c.paint()
    puffrow(c,640,31,120,(.22,.45,.55),(0,.18,.5),(.1,.3,.55),x0=700,x1=2100);cityrow(c,720,8,(30,120),(50,130),(.62,.45,.15),(0,0,.9),winp=.35)
    c.rectangle(0,716,W,370);fill(c,(.35,.18,.35));
    # track bed
    c.rectangle(0,716,W,74);fill(c,(.80,.35,.2))
    for i in range(50):c.rectangle(i*42,734,22,40);fill(c,(1,.5,.1))
    c.rectangle(0,742,W,6);c.rectangle(0,764,W,6);fill(c,(.05,0,.1))
    # butterfly behind the train
    pos=lambda t:(980+t*105+30*sin(t*3),430-t*58+34*sin(t*3.7));x,y=pos(s.t)
    P=trail(pos,s.t,1.7,(-190,24),n=60,t0=-1.2);wake(c,P,46,.75);hero(c,x,y,max(66,118-s.t*13),s.B,yaw=-.35,roll=-.7)
    # train beats 1..7
    tx=2050-(b-.7)*620;L_=2700
    if tx<W+50 and tx+L_>-50:
        for k in range(3):
            x0=tx+k*900;c.rectangle(x0,420,884,322);fill(c,(.05,.05,.1));c.rectangle(x0,560,884,60);fill(c,(0,1,.35));c.rectangle(x0,420,884,20);fill(c,(1,.2,0));c.rectangle(x0,716,884,34);fill(c,(1,.4,0))
            for j in range(6):
                if j%3==1:c.rectangle(x0+26+j*142,458,96,250);fill(c,(.16,.12,.12));c.rectangle(x0+26+j*142,458,96,250);stroke(c,(1,.2,0),4);c.rectangle(x0+40+j*142,474,68,104);fill(c,(.85,.2,0))
                else:
                    c.rectangle(x0+24+j*142,470,118,96);fill(c,(.85,.2,0));c.rectangle(x0+24+j*142,470,118,96);stroke(c,(1,.2,0),4)
                    circ(c,x0+62+j*142,528,17);c.rectangle(x0+44+j*142,544,38,24);fill(c,(1,.4,0))
            for j in (120,220,660,760):circ(c,x0+j,750,24);fill(c,(1,.5,0))
            for j in range(4):c.move_to(x0+j*230,412);c.line_to(x0+j*230+120,412);stroke(c,(1,1,1,0),1)
        for k in range(14):yy=430+k*22;c.move_to(tx+L_+10,yy);c.line_to(tx+L_+60+90*((k*37)%5),yy);stroke(c,(.2,.2,.1),3)
    # road
    poly(c,[(560,1090),(1500,1090),(1240,790),(860,790)]);fill(c,(.55,.12,.2));poly(c,[(1010,1090),(1046,1090),(1038,790),(1024,790)]);fill(c,(0,0,.1))
    # signal posts
    for sx,sc in ((330,1.),(1610,1.)):
        c.rectangle(sx-13,250,26,840);
        fill(c,(0,.05,1));
        for q in range(11):c.rectangle(sx-13,250+q*84,26,42);fill(c,(1,.4,0))
        c.save();c.translate(sx,250)
        for a in (.62,-.62):
            c.save();c.rotate(a);c.rectangle(-118,-15,236,30);fill(c,(0,.05,1))
            for q in (-92,-30,32,94):c.rectangle(q-15,-15,30,30);fill(c,(1,.4,0))
            c.restore()
        c.restore();c.rectangle(sx-86,378,172,20);fill(c,(1,.4,0));on=s.bi%2
        for q,o in ((-62,0),(62,1)):
            circ(c,sx+q,388,42);fill(c,(1,.4,0));circ(c,sx+q,388,28);fill(c,(0,1,.35) if on==o else (.75,.55,0))
            if on==o:circ(c,sx+q,388,54);stroke(c,(0,.8,.3),5)
    up=ease((b-7)/.9)*1.25
    for sx,sd in ((330,1),(1610,-1)):
        c.save();c.translate(sx,770);c.rotate(-sd*up)
        for q in range(12):c.rectangle((q*50+10)*sd-(50 if sd<0 else 0),-12,50,24);fill(c,(0,.05,1) if q%2 else (1,.4,0))
        c.restore();c.rectangle(sx-32,740,64,74);fill(c,(1,.4,0))
    boyback(c,900,1052-8*abs(sin(s.B*pi/2)),430,shirt=(0,0,0),skin=(0,.62,.45),hat=(0,1,.35),armR=.72+.05*sin(s.B*pi),armL=.1)
    return arr(S),OY
# ============ 0:42 up the thunderhead ============
def climb_sc(s):
    S,c=surf();t=s.t;alt=t*430+t*t*46
    c.set_source(grad(0,0,0,H,(0,(.95,0,0)),(1,(.55,0,0))));c.paint()
    gy=760+alt*.62   # the town falls away
    if gy<1500:
        g=1/(1+alt/1500);c.save();c.translate(960,gy);c.scale(g*1.5,g*1.2)
        c.rectangle(-1800,0,3600,1400);fill(c,(.45,0,.5));r=random.Random(2)
        for k in range(150):
            x,y=r.uniform(-1500,1500),r.uniform(20,700);w=r.uniform(30,80);poly(c,[(x,y),(x+w,y-8),(x+w+10,y+30),(x+6,y+40)]);fill(c,r.choice(((.3,.9,.3),(.6,0,.2),(.1,.2,.5),(.8,.3,.2))))
        poly(c,[(-1700,420),(1800,120),(1800,190),(-1700,540)]);fill(c,(.12,0,0));c.restore()
    r=random.Random(77)
    for lay,(sp,rad,sh,lit) in enumerate(((.55,170,(.42,0,0),(.12,0,0)),(1.0,260,(.38,.06,.08),(0,.03,.12)),(1.75,380,(.5,.08,.05),(.03,0,.05)))):
        for sd in (-1,1):
            P=[]
            for k in range(11):
                per=11*rad*.72;y=(k*rad*.72+alt*sp)%per-rad;x=960+sd*(620+lay*170+r.uniform(-60,60)-(90 if lay==0 else 0)+120*(1-ease(t/2.2)))
                P.append((x,y,rad*r.uniform(.75,1.15)));P.append((x-sd*rad*.5,y+rad*.3,rad*r.uniform(.3,.5)))
            r2=random.Random(lay*7+sd);P=[P[j] for j in sorted(range(len(P)),key=lambda j:(j*7)%11+(j%2)*3)];puffs(c,P,sh=sh,sh2=tuple(v*.5 for v in sh),lit=lit)
        if lay==1:
            pos=lambda q:(960+(330-q*20)*sin(q*2.1),600-60*ease(q/2)+60*sin(q*1.7));q=t
            P=trail(pos,q,2.1,(0,430),n=110,t0=-3);wake(c,P,62,1.05,m=None);x,y=pos(q);vx=(pos(q+.05)[0]-x)/.05
            hero(c,x,y,168+20*sin(q*1.3),s.B,yaw=-.2-.0004*vx,pitch=-.35,roll=-vx*.0007)
    for k in range(26):
        x=r.uniform(0,W);sp=r.uniform(2200,3600);y=(r.uniform(0,1400)+t*sp)%1500-250;c.move_to(x,y);c.line_to(x,y+r.uniform(70,220));stroke(c,(0,0,0),r.uniform(1.5,4))
    return arr(S),OY
# ============ 0:48 inside the storm ============
def bolt(c,x0,y0,x1,y1,w,seed,col=(0,0,0)):
    r=random.Random(seed);P=[(x0,y0)];n=11
    for i in range(1,n):f=i/n;P.append((lerp(x0,x1,f)+r.uniform(-70,70),lerp(y0,y1,f)+r.uniform(-14,14)))
    P.append((x1,y1))
    for i in range(n):poly(c,[P[i],P[i+1]],False);stroke(c,col,w*(1-i/n*.7))
    for j in (3,5,8):
        q=[P[j]];d=r.choice((-1,1))
        for i in range(4):q.append((q[-1][0]+d*r.uniform(24,70),q[-1][1]+r.uniform(20,60)))
        poly(c,q,False);stroke(c,col,w*.32)
def storm_sc(s):
    S,c=surf();t=s.t;b=s.b;fl=max(math.exp(-((b-q)%100)*2.4) if b>=q else 0 for q in (0,3,6,7.5,10));hot=any(0<=b-q<.22 for q in (0,3,6,10))
    c.set_source_rgb(.95,0,.8);c.paint();r=random.Random(5)
    for lay in range(4):
        P=[(((r.uniform(0,2400)-t*(80+lay*120))%2500)-250,r.uniform(-60,H+60),r.uniform(120,270)) for _ in range(17)];P.sort(key=lambda p:p[1])
        d=.98-lay*.13;puffs(c,P,sh=(1,0,max(0,d-.75*fl)),sh2=(.95,0,max(0,d-.12-.8*fl)),lit=(max(.15,.86-.7*fl-lay*.05),0,max(0,d-.28-.8*fl)))
    for q,x0,x1 in ((0,500,700),(3,1500,1300),(6,900,820),(7.5,240,420),(10,1300,1500)):
        if 0<=b-q<1.1:bolt(c,x0,-20,x1,H*.92,17*math.exp(-(b-q)*1.6),int(q*10)+3)
    rain(c,t,240,.34,(.08,0,0),2300,3)
    jx=lambda q:90*sin(q*5.1)+60*sin(q*8.3+1);jy=lambda q:70*sin(q*6.2+.5)+36*sin(q*11)
    pos=lambda q:(940+jx(q),560+jy(q)-q*20);P=trail(pos,t,.9,(-520,160),n=40,t0=-1);wake(c,P,40,.8,cols=((0,.35,0),(0,1,0)))
    x,y=pos(t);hero(c,x,y,150,s.B,'ni',yaw=.7*sin(t*4.3),pitch=-.4+.5*sin(t*5.1),roll=-.4+.7*sin(t*3.7+1),flap=.3+.7*abs(sin(t*13)))
    A=arr(S)
    if hot:
        A=A.copy();A[:,:,2]=255-A[:,:,2]//1;A[:,:,0]=np.minimum(A[:,:,0],60)
    return A,NI
# ============ 0:52 above the clouds ============
def above_sc(s):
    S,c=surf();t=s.t;p=ease(t/s.dur)
    c.set_source(grad(0,0,0,760,(0,(.80,.45,0)),(.45,(.30,.55,.25)),(.8,(0,.45,.80)),(1,(0,.18,.9))));c.paint()
    sy=lerp(690,560,p);circ(c,960,sy,380);fill(c,(0,.10,1));circ(c,960,sy,300);fill(c,(0,0,.5))
    for k in range(18):
        a=-pi*(k+.5)/18+.03*sin(t);r0=420+14*sin(t*2+k);poly(c,[(960+cos(a-.012)*r0,sy+sin(a-.012)*r0),(960+cos(a)*1500,sy+sin(a)*1500),(960+cos(a+.012)*r0,sy+sin(a+.012)*r0)]);fill(c,(0,.30,.85))
    up=ease((t-.0)/1.1);rise=lambda q:(960+(260*sin(q*.95-.3)),lerp(1120,430,1-(1-min(1,q/2.6))**3)-q*6+16*sin(q*3))
    pos=rise
    for i,(y,r_,sh,lit,v) in enumerate(((800,80,(.25,.42,.45),(0,.12,.35),6),(890,130,(.35,.5,.3),(0,.10,.28),14))):puffrow(c,y+30*p,40+i,r_,sh,lit,(sh[0]*.4,sh[1]*.6,.4),x0=-500-t*v,x1=2400)
    P=trail(pos,t,2.4,(0,34),n=110,t0=0)
    if t>.1:wake(c,P,44,.8,cols=((0,.25,1),(0,.95,1)))
    x,y=pos(t);hero(c,x,y,lerp(150,84,ease(t/3)),s.B,'py',yaw=-.2+.3*sin(t),pitch=-.45,roll=.35*cos(t*.95-.3)*-1,flap=flapf(s.B) if s.b<8 else lerp(.5,.18,ease((s.b-8)/3)))
    r=random.Random(3)
    if t<1.4:    # burst of torn cloud
        for k in range(26):
            a=r.uniform(-pi*.95,-.05*pi);d=eout(t/1.2)*r.uniform(140,620);q=r.uniform(16,52)*(1-t/1.4);circ(c,760+400*r.random()+cos(a)*d,1000+sin(a)*d+t*t*160,q);fill(c,(0,.05,.12))
    puffrow(c,1010+40*p,50,190,(.5,.55,.2),(.02,.10,.22),(.2,.4,.3),x0=-600-t*30,x1=2500)
    return arr(S),PY
LIST=[('crayon',0,4,crayon_sc),('title',4,6,title_sc,dict(slam=1)),('fold',6,9,fold_sc),('window',9,12,window_sc),('levee',12,18,levee_sc),('fields',18,21,fields_sc),('laundry',21,25,laundry_sc),('pool',25,27,pool_sc),('crossing',27,29,crossing_sc),('climb',29,33,climb_sc),('storm',33,36,storm_sc),('above',36,39,above_sc)]
