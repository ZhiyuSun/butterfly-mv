from kit2 import *
from diary import *
# ink order here : blue, orange, night
def towers(c,y,seed,hr,wr,col,lit,winp=.35,off=0,span=2400,wsz=(9,11),wst=(17,22)):cityrow(c,y,seed,hr,wr,col,lit,off=off,span=span,winp=winp,wsz=wsz,wst=wst)
def tie(c,x,y,s,col=(0,0,0),knot=(.2,0,.1)):
    poly(c,[(x-s*.12,y),(x+s*.12,y),(x+s*.17,y+s*.75),(x,y+s*.95),(x-s*.17,y+s*.75)]);fill(c,col)
HAIRS=('short','long','bob','bald','cap','bun')
def sitter(c,x,y,s,i,nod,suit,hero_=False):
    """seated passenger, facing us, head bowed over a phone ; y = seat line, s = shoulder width"""
    r=random.Random(i*7+1);skin=(.16,0,0);hair=(1,0,r.choice((.9,.6,1)))
    # legs
    for sd in (-1,1):
        capsule(c,(x+sd*s*.24,y-s*.02),(x+sd*s*.27,y+s*.62),s*.20,s*.17);fill(c,(1,0,.75) if i%3 else (.8,0,.4));capsule(c,(x+sd*s*.27,y+s*.62),(x+sd*s*.25,y+s*1.30),s*.14,s*.10);fill(c,(1,0,.75) if i%3 else (.8,0,.4));capsule(c,(x+sd*s*.25,y+s*1.36),(x+sd*s*.30,y+s*1.42),s*.12,s*.10);fill(c,(1,0,1))
    smooth(c,[(x-s*.50,y-s*.92),(x,y-s*1.04),(x+s*.50,y-s*.92),(x+s*.54,y-s*.35),(x+s*.40,y+s*.12),(x-s*.40,y+s*.12),(x-s*.54,y-s*.35)],True,.6);fill(c,suit)
    if i%2==0:poly(c,[(x-s*.15,y-s*1.0),(x+s*.15,y-s*1.0),(x,y-s*.45)]);fill(c,(0,0,0));tie(c,x,y-s*.95,s*.45,(.9,0,.3))
    hy=y-s*1.20+nod*s*.05
    capsule(c,(x,y-s*.98),(x,hy+s*.1),s*.13,s*.13);fill(c,skin)
    c.save();c.translate(x,hy);c.scale(1,1.08);circ(c,0,0,s*.27);c.restore();fill(c,skin)
    k=HAIRS[i%6]
    c.new_sub_path();c.arc(x,hy-s*.05,s*.295,pi*.98,pi*2.02);c.curve_to(x+s*.27,hy+s*.10,x+s*.05,hy+s*.12,x-s*.02,hy+s*.06);c.curve_to(x-s*.12,hy+s*.12,x-s*.27,hy+s*.10,x-s*.295,hy-s*.05);c.close_path();fill(c,hair)
    if k in('long','bob'):
        l=.62 if k=='long' else .30
        for sd in (-1,1):capsule(c,(x+sd*s*.25,hy),(x+sd*s*.27,hy+s*l),s*.10,s*.09);fill(c,hair)
    if k=='bun':circ(c,x,hy-s*.36,s*.12);fill(c,hair)
    if k=='cap':c.new_sub_path();c.arc(x,hy-s*.06,s*.32,pi,2*pi);c.close_path();fill(c,(.6,0,.2));c.rectangle(x-s*.36,hy-s*.10,s*.72,s*.08);fill(c,(.6,0,.2))
    # arms, phone and its light
    px,py=x,y-s*.36+nod*s*.03
    for sd in (-1,1):
        e=(x+sd*s*.50,y-s*.30);capsule(c,(x+sd*s*.46,y-s*.80),e,s*.13,s*.12);fill(c,suit);capsule(c,e,(px+sd*s*.13,py+s*.05),s*.115,s*.085);fill(c,suit);circ(c,px+sd*s*.11,py+s*.03,s*.075);fill(c,skin)
    c.rectangle(px-s*.095,py-s*.17,s*.19,s*.31);fill(c,(1,0,1));c.rectangle(px-s*.075,py-s*.15,s*.15,s*.27);fill(c,(0,0,0))
    c.set_source(rgrad(px,py-s*.1,s*.05,s*.75,(0,(0,0,0,.42)),(1,(0,0,0,0))));circ(c,px,py-s*.2,s*.75);c.fill()
# ============ 1:32 the train ============
def train_sc(s):
    S,c=surf();t=s.t;sw=sin(s.B*pi/2)
    c.set_source_rgb(.34,0,.06);c.paint()
    # windows
    wy,wh=150,330
    c.save();c.translate(0,3*abs(sw))
    for k in range(3):
        x0=70+k*610;c.rectangle(x0,wy,560,wh)
    c.save();c.clip();c.set_source(grad(0,wy,0,wy+wh,(0,(.92,0,.55)),(1,(.55,0,.05))));c.paint()
    towers(c,wy+wh+20,3,(80,190),(50,120),(.80,0,.30),(.1,0,0),off=t*160,wsz=(6,8),wst=(12,16));towers(c,wy+wh+20,9,(60,250),(90,190),(1,0,.62),(0,0,0),off=t*520,winp=.28)
    pos=lambda q:(1980-q*330+60*sin(q*2.4),318+70*sin(q*2.7)-26*sin(q*pi/BEAT*.5));x,y=pos(t)
    # it bumps against the glass on every second beat
    P=trail(pos,t,.8,(180,0),n=40,t0=-1);wake(c,P,24,.5,cols=((.2,.2,0),(0,1,0)));c.save()
    hero(c,x,y,92+16*s.kick,s.B,'ni',yaw=.4,pitch=-.4,roll=.5+.2*sin(t*3));c.restore()
    for k in range(20):yy=wy+20+k*17;x=((k*517-t*2600)%2600)-300;c.move_to(x,yy);c.line_to(x+150,yy);stroke(c,(.25,0,0),2)
    c.restore()
    for k in range(3):
        x0=70+k*610;c.rectangle(x0,wy,560,wh);c.set_line_width(16);c.set_source_rgb(.85,0,.4);c.stroke()
        c.save();c.rectangle(x0,wy,560,wh);c.clip()
        for q in (90,150,380):poly(c,[(x0+q,wy),(x0+q+36,wy),(x0+q-150,wy+wh),(x0+q-186,wy+wh)]);fill(c,(0,0,0,.16))
        c.restore()
    c.rectangle(0,0,W,86);fill(c,(.55,0,.2))
    for k in range(7):
        x0=20+k*280;c.rectangle(x0,8,240,66);fill(c,(.05,0,0));c.rectangle(x0+14,20,(70,120,90)[k%3],42);fill(c,(.65,0,.1));
        for j in range(3):c.rectangle(x0+(100,150,120)[k%3],24+j*13,(110,70,96)[k%3],5);fill(c,(.6,0,.1))
    c.rectangle(0,520,W,140);fill(c,(.80,0,.35))
    c.restore()
    c.rectangle(0,776,W,64);fill(c,(1,0,.6));c.rectangle(0,1000,W,90);fill(c,(.62,0,.35))
    # straps swing with the beat
    c.rectangle(0,96,W,9);fill(c,(.9,0,.5))
    for k in range(17):
        x0=30+k*118;a=.13*sw+.02*sin(k);c.save();c.translate(x0,100);c.rotate(a);c.move_to(0,0);c.line_to(0,86);stroke(c,(1,0,.6),6);poly(c,[(0,84),(27,130),(-27,130)]);stroke(c,(0,0,0),10);poly(c,[(0,84),(27,130),(-27,130)]);stroke(c,(1,0,.5),2.4);c.restore()
    for i in range(9):sitter(c,120+i*212,790+2*sin(s.B*pi/2+i),150,i,.5+.5*sin(s.B*pi/2+i*.15),((.92,0,.45),(.6,0,.15),(1,0,.7))[i%3])
    # he stands, holding on, looking at nothing
    c.save();lean=.02*sw;c.translate(1110,1130);c.rotate(lean)
    h=1010;manback(c,0,0,h,suit=(1,0,.80),skin=(.2,0,0),armR=.93,armL=0,wind=.2*sw,seam=(.72,0,.45));c.rectangle(-h*.255,-h*.455,h*.19,h*.135);fill(c,(1,0,1));c.rectangle(-h*.255,-h*.455,h*.19,h*.006);fill(c,(.5,0,.1));c.restore()
    return arr(S),NI
# ============ 1:38 the office front ============
def desk_cell(c,x,y,w,h,i,B,him=False,glow=1,turn=0):
    """one lit window, a person typing at a desk"""
    r=random.Random(i*13+5);c.rectangle(x,y,w,h);fill(c,((.10,0,0),(.22,0,.03),(.05,0,0))[r.randrange(3)])
    fy=y+h*.93;tap=.5*(1+sin(B*pi*2+pi*(i%2)*0))
    c.rectangle(x,y,w,h*.07);fill(c,(.5,0,.12));c.rectangle(x+w*.2,y+h*.07,w*.6,h*.03);fill(c,(0,0,0))
    # shelf, desk, monitor
    c.rectangle(x+w*.04,y+h*.30,w*.13,h*.63);fill(c,(.45,0,.1))
    for k in range(4):c.rectangle(x+w*.055,y+h*(.34+k*.15),w*.10,h*.09);fill(c,(.12,0,0) if (k+i)%2 else (.8,0,.3))
    c.rectangle(x+w*.52,y+h*.62,w*.42,h*.035);fill(c,(1,0,.6));c.rectangle(x+w*.88,y+h*.62,w*.03,h*.32);fill(c,(1,0,.6))
    c.rectangle(x+w*.74,y+h*.34,w*.05,h*.25);fill(c,(1,0,.8));c.rectangle(x+w*.80,y+h*.45,w*.05,h*.17);fill(c,(1,0,.8))
    if glow:poly(c,[(x+w*.74,y+h*.34),(x+w*.74,y+h*.59),(x+w*.46,y+h*.70),(x+w*.46,y+h*.26)]);fill(c,(0,0,0,.7))
    # person facing right
    sx,sy=x+w*.36,y+h*.62;q=h*.30;suit=(1,0,.72) if him or i%2 else (.85,0,.3)
    c.rectangle(sx-q*.42,sy-q*.35,q*.12,q*.75);c.rectangle(sx-q*.42,sy+q*.28,q*.7,q*.12);c.rectangle(sx-q*.02,sy+q*.3,q*.08,q*.72);fill(c,(1,0,.9))
    capsule(c,(sx-q*.05,sy+q*.2),(sx+q*.52,sy+q*.22),q*.15,q*.13);fill(c,(1,0,.85));capsule(c,(sx+q*.52,sy+q*.22),(sx+q*.50,sy+q*.95),q*.12,q*.08);fill(c,(1,0,.85))
    smooth(c,[(sx-q*.24,sy-q*.52),(sx+q*.12,sy-q*.60),(sx+q*.24,sy-q*.2),(sx+q*.18,sy+q*.32),(sx-q*.24,sy+q*.32)],True,.7);fill(c,suit)
    capsule(c,(sx+q*.0,sy-q*.40),(sx+q*.28,sy-q*.02),q*.10,q*.085);fill(c,suit);capsule(c,(sx+q*.28,sy-q*.02),(sx+q*.70,sy-q*.10-q*.05*tap),q*.08,q*.055);fill(c,suit);circ(c,sx+q*.72,sy-q*.10-q*.05*tap,q*.06);fill(c,(.15,0,0))
    nod=q*.03*sin(B*pi);hx,hy=sx+q*.10+turn*0,sy-q*.86+nod;circ(c,hx,hy,q*.21);fill(c,(.12,0,0))
    c.new_sub_path();c.arc(hx-q*.02,hy-q*.02,q*.225,pi*.62,pi*1.86);c.close_path();fill(c,(1,0,1))
    if him:c.move_to(sx+q*.13,sy-q*.56);c.line_to(sx+q*.24,sy-q*.12);stroke(c,(0,0,0),q*.07)
def facade_sc(s):
    S,c=surf();t=s.t;b=s.b;c.set_source_rgb(1,0,.62);c.paint()
    cw,ch=330,262;camy=ease(b/16)*430-40;z=1.0
    path=[(0,4),(1,4),(1,3),(2,3),(3,3),(3,2),(4,2),(4,1),(3,1),(3,1),(3,1),(3,1),(3,1),(3,1),(4,0),(5,-1),(6,-2)]
    cell=lambda q:(40+q[0]*cw+cw*.60,-430+40+q[1]*ch+camy+ch*.40)
    j=min(15,s.bi);f=ease(s.bf/.55);A=cell(path[j]);B_=cell(path[j+1]);hx,hy=lerp(A[0],B_[0],f),lerp(A[1],B_[1],f)-60*sin(f*pi)
    if 8<=b<13:hx+=-34*math.exp(-s.bf*5)*1+30;hy+=8*sin(t*6)
    for r_ in range(-3,8):
        for k in range(6):
            x=40+k*cw;y=-430+40+r_*ch+camy
            if y>H or y<-ch:continue
            i=(r_+5)*7+k;him=(k,r_)==(3,1)
            off=((i*37)%11==0)
            c.rectangle(x-10,y-10,cw-22,ch-24);fill(c,(1,0,1))
            if off and not him:c.rectangle(x,y,cw-42,ch-44);fill(c,(.95,0,.72))
            else:desk_cell(c,x,y,cw-42,ch-44,i,s.B,him)
            d=hypot(x+cw/2-hx,y+ch/2-hy)      # colour that will not stick
            if d<230:c.save();c.rectangle(x,y,cw-42,ch-44);c.clip();c.set_operator(C.OPERATOR_ADD);c.set_source(rgrad(hx,hy,10,230,(0,(0,.55,0,1)),(1,(0,.0,0,1))));c.paint();c.set_operator(C.OPERATOR_OVER);c.restore()
            poly(c,[(x+30,y),(x+70,y),(x+0,y+ch-44),(x-0,y+ch-120)]);fill(c,(0,0,0,.18))
    pos=(hx,hy);hero(c,hx,hy,74,s.B,'ni',yaw=-.3,pitch=-.4,roll=-.35+.25*sin(t*4),flap=.2+.9*math.exp(-s.bf*4))
    if 8<=b<13 and s.bf<.35:
        for a in (-.7,0,.7):c.move_to(hx-70+cos(pi+a)*10,hy+sin(pi+a)*10);c.line_to(hx-70+cos(pi+a)*40,hy+sin(pi+a)*40);stroke(c,(0,0,0),6)
    return arr(S),NI
# ============ 1:44 the crossing from above ============
CR=random.Random(31)
def _crowd():
    L_=[]
    for k in range(92):
        d=CR.choice((0,1));L_.append(dict(d=d,x=CR.uniform(330,1590),y0=CR.uniform(-200,1500),v=CR.uniform(105,165),s=CR.uniform(30,38),ph=CR.uniform(0,6),ph2=CR.random()<.62,c=CR.choice(((1,0,.62),(.8,0,.25),(.55,0,.10),(1,0,.9))),k=k))
    return L_
CROWD=_crowd()
def zebra_ground(c,col=(.86,0,.42),white=(.05,0,0),walk=(.40,0,.10)):
    c.set_source_rgb(*col);c.paint()
    for k in range(-1,11):c.rectangle(290,40+k*104,1340,58);fill(c,white)
    for x0,x1 in ((-10,130),(1790,1930)):c.rectangle(x0,-10,x1-x0,1110);fill(c,walk)
    c.rectangle(130,-10,10,1110);c.rectangle(1780,-10,10,1110);fill(c,white)
    for k in range(14):
        c.rectangle(-10,k*84,140,3);c.rectangle(1790,k*84,140,3);fill(c,(.7,0,.3))
def flow(u,t):
    y=u['y0']+(t*u['v'] if u['d'] else -t*u['v']);return (y+300)%1700-300
def zebra_sc(s):
    S,c=surf();t=s.t;c.save();z=1.08+.10*s.p;c.translate(960,540);c.rotate(.10-.05*s.p);c.scale(z,z);c.translate(-960,-540);zebra_ground(c)
    pos=lambda q:(960+430*sin(q*1.25+2.6)+120*sin(q*3.1),560+230*sin(q*1.9+.4)+60*sin(q*4.3));hx,hy=pos(t)
    L_=sorted(CROWD,key=lambda u:u['k'])
    for ps in (0,1):
        for u in L_:
            y=flow(u,t);x=u['x']+10*sin(t+u['ph']);dx,dy=x-hx,y-hy;d=hypot(dx,dy)+1e-6;ang=pi/2 if u['d'] else -pi/2
            if ps==0:     # long evening shadows
                c.save();c.translate(x,y);c.rotate(.5);c.rectangle(0,-u['s']*.7,250,u['s']*1.4);c.set_source(grad(0,0,250,0,(0,(1,0,.75,.75)),(1,(1,0,.75,0))));c.fill();c.restore()
            else:topman(c,x,y,u['s'],ang+.10*sin(t*2+u['ph']),s.B*pi/2+u['ph'],u['c'],(1,0,1) if u['k']%4 else (.45,0,.2),phone=u['ph2'])
    c.save();c.translate(26,36);butterfly(c,hx,hy,84,yaw=.2,pitch=-.15,roll=sin(t*2)*1.2,flap=flapf(s.B),tones=[(1,0,.7)]*3,edge=(1,0,.7),detail=False);c.restore()
    P=trail(pos,t,.7,(0,0),n=40,t0=-1);wake(c,P,20,.45,cols=((.3,.25,.0),(0,1,0)));vx=pos(t+.05)[0]-hx
    hero(c,hx,hy,96,s.B,'ni',yaw=.2,pitch=-.15,roll=sin(t*2)*1.2,flap=flapf(s.B));c.restore();return arr(S),NI
# ============ 1:49 23:47 at the desk ============
def profile(c,x,y,s,skin,hair,suit,shirt,rim=None,down=0.,blink=0,tiecol=(1,0,.4),eye=(1,0,1)):
    """head and shoulders, facing left. x,y = base of the neck ; s = head height"""
    c.save();c.translate(x,y);c.rotate(-down);capsule(c,(s*.04,s*.16),(s*.02,-s*.35),s*.185,s*.19);fill(c,lerp(skin,(1,0,.5),.22));c.restore()
    smooth(c,[(x-s*.62,y+s*1.6),(x-s*.60,y+s*.62),(x-s*.34,y+s*.18),(x+s*.02,y-s*.02),(x+s*.46,y+s*.10),(x+s*1.0,y+s*.36),(x+s*1.22,y+s*.95),(x+s*1.30,y+s*1.7)],True,.7);fill(c,suit)
    poly(c,[(x-s*.36,y+s*.12),(x-s*.06,y-s*.10),(x-s*.05,y+s*.34),(x-s*.34,y+s*.98),(x-s*.44,y+s*.60)]);fill(c,shirt);poly(c,[(x-s*.36,y+s*.24),(x-s*.22,y+s*.26),(x-s*.27,y+s*.44),(x-s*.24,y+s*1.25),(x-s*.46,y+s*1.25),(x-s*.36,y+s*.44)]);fill(c,tiecol)
    c.save();c.translate(x,y);c.rotate(-down)
    H_=[(-.16,-1.20),(-.36,-1.08),(-.43,-.90),(-.45,-.78),(-.55,-.60),(-.47,-.55),(-.47,-.47),(-.44,-.43),(-.46,-.36),(-.40,-.25),(-.22,-.20),(.02,-.32),(.24,-.52),(.32,-.86),(.16,-1.18)]
    smooth(c,[(a*s,b*s) for a,b in H_],True,.75);fill(c,skin)
    smooth(c,[(a*s,b*s) for a,b in ((-.42,-.92),(-.47,-1.10),(-.28,-1.32),(.05,-1.38),(.36,-1.22),(.46,-.90),(.38,-.58),(.22,-.42),(.18,-.62),(.10,-.72),(.03,-.92),(-.12,-1.02),(-.30,-.98))],True,.8);fill(c,hair)
    c.save();c.translate(s*.10,-s*.66);c.scale(.75,1);circ(c,0,0,s*.10);c.restore();fill(c,skin);c.new_sub_path();c.arc(s*.10,-s*.66,s*.05,-1.6,1.6);stroke(c,eye,s*.014)
    c.move_to(-s*.40,-s*.875);c.curve_to(-s*.36,-s*.90,-s*.30,-s*.89,-s*.24,-s*.85);stroke(c,hair,s*.026)
    if blink:c.move_to(-s*.38,-s*.74);c.line_to(-s*.28,-s*.73);stroke(c,eye,s*.022)
    else:c.save();c.translate(-s*.34,-s*.745);c.scale(.7,1);circ(c,0,0,s*.034);c.restore();fill(c,eye)
    c.move_to(-s*.45,-s*.44);c.line_to(-s*.35,-s*.425);stroke(c,eye,s*.016)
    if rim:smooth(c,[(a*s,b*s) for a,b in ((-.42,-.92),(-.45,-.78),(-.55,-.60),(-.47,-.55),(-.47,-.47),(-.44,-.43),(-.46,-.36),(-.40,-.25))],False,.75);stroke(c,rim,s*.03)
    c.restore()
def desk_sc(s):
    S,c=surf();t=s.t;b=s.b;off=b>=12
    c.set_source_rgb(1,0,.80);c.paint()
    # blinds with a wing shadow passing
    c.rectangle(760,60,1100,640);c.save();c.clip();c.set_source_rgb(.62,0,.12) ;c.paint();towers(c,720,5,(140,430),(90,170),(.92,0,.5),(.2,0,0),winp=.3)
    q=(b-4)/6.
    if -.1<q<1.15:x=lerp(1960,620,q);y=350+60*sin(q*9);butterfly(c,x,y,210+30*s.kick,yaw=.4,pitch=-.3,roll=.45,flap=flapf(s.B),tones=[(0,1,0),(0,.8,0),(.1,.62,0)],edge=(1,.3,.4),line=(1,0,.4),seed=3)
    for k in range(17):c.rectangle(740,60+k*40,1140,23);fill(c,(1,0,.62));c.rectangle(740,60+k*40,1140,3);fill(c,(.55,0,.2))
    c.restore();c.rectangle(760,60,1100,640);c.set_line_width(14);c.set_source_rgb(1,0,1);c.stroke()
    # wall clock
    c.rectangle(150,96,330,128);fill(c,(1,0,1));text(c,315,188,'23:47' if (s.bi%2==0 or 1) and b<13 else '23:48',92,(0,0,0) ,'Dela Gothic One');
    # monitor
    if not off:c.set_source(rgrad(500,600,60,1150,(0,(0,0,0,.72)),(1,(0,0,0,0))));c.paint()
    c.rectangle(110,330,640,470);fill(c,(1,0,1));c.rectangle(134,354,592,410);fill(c,(0,0,0) if not off else (1,0,.86));c.rectangle(390,800,90,80);fill(c,(1,0,1));c.rectangle(300,872,270,18);fill(c,(1,0,1))
    if not off:
        n=0
        for j in range(12):
            for i in range(7):
                x,y=150+i*82,378+j*32;c.rectangle(x,y,76,26);fill(c,(.40,0,0) if j==0 else (.12,0,0));n+=1
                if j and (j*7+i)<b*7.2+7:c.rectangle(x+8,y+8,20+((i*37+j*23)%44),9);fill(c,(1,0,.25))
        k=int(b*7.2+7);i,j=k%7,k//7
        if j<12:c.rectangle(150+i*82,378+j*32,76,26);stroke(c,(1,0,0),4)
    # paper notes stuck on the frame
    for i,(x,y,a) in enumerate(((716,372,.06),(724,470,-.05),(712,566,.04))):
        c.save();c.translate(x,y);c.rotate(a);c.rectangle(0,0,92,80);fill(c,(0,0,0));
        for k in range(4):c.move_to(8,16+k*17);c.line_to(84,16+k*17)
        stroke(c,(.7,0,0),2.4);c.restore()
    c.rectangle(0,890,W,200);fill(c,(1,0,.92))
    if not off:c.rectangle(110,890,640,10);fill(c,(.2,0,0))
    c.rectangle(860,820,92,90);fill(c,(.35,0,.1) if not off else (.85,0,.5));c.new_sub_path();c.arc(962,860,26,-1.5,1.5);stroke(c,(.35,0,.1) if not off else (.85,0,.5),10)
    for k in range(3):
        x=890+k*18;c.move_to(x,806);c.curve_to(x-14,780+6*sin(t*2+k),x+16,752,x+4*sin(t*2+k),720);stroke(c,(.3,0,.1) if not off else (.8,0,.5),4)
    look=ease((b-7)/.8)*(1-ease((b-10.5)/.8))
    lit=(.14,0,0) if not off else (.78,0,.42)
    profile(c,1300,838+4*sin(s.B*pi/4),500,lit,(1,0,1),(.95,0,.42) if not off else (1,0,.70),(.05,0,0) if not off else (.62,0,.25),rim=(0,0,0) if not off else None,down=.16-.14*look+(.10*ease((b-12)/2)),blink=(int(b*2)%13==5) or off)
    return arr(S),NI
# ============ 1:55 street, the first drops ============
SIGNS=(('酒場',130,340),('カメラ',92,420),('薬',150,170),('ラーメン',96,470),('本',150,170),('電気',118,300),('質',140,160),('時計',112,290),('花',150,170),('ビデオ',94,400))
def street_sc(s):
    S,c=surf();t=s.t;b=s.b;v=150;c.set_source(grad(0,0,0,900,(0,(1,0,.92)),(1,(.75,0,.42))));c.paint()
    towers(c,860,21,(300,620),(120,240),(1,0,.80),(.45,0,.1),winp=.25,off=t*40,span=2800);towers(c,890,22,(420,760),(240,380),(1,0,.95),(.55,0,.2),winp=.12,off=t*95,span=3600)
    c.rectangle(0,880,W,210);c.set_source(grad(0,880,0,H,(0,(.86,0,.6)),(1,(1,0,.95))));c.fill()
    bx,by=0,0;pos=lambda q:(940+60*sin(q*1.1),430+150*sin(q*1.35+.4)-28*sin(q*pi/BEAT*.5)+60*ease((q-5)/2));hx,hy=pos(t)
    for i in range(16):
        nm,w,h=SIGNS[i%10];x=(i*330+200-t*v*1.55)%5280-300;y=170+((i*71)%190)
        if x>W+200:continue
        d=abs(x-hx)<w*.5+60;fl=1 if (s.n//2+i)%29 else 0;hot=max(0,1-abs(x-hx)/260)
        c.rectangle(x-w/2-60,y+30,60,10);fill(c,(1,0,1))
        c.set_source(rgrad(x,y+h/2,20,h*.95,(0,(0,.35*hot,0,.55*fl)),(1,(0,0,0,0))));circ(c,x,y+h/2,h*.95);c.fill()
        c.rectangle(x-w/2,y,w,h);fill(c,lerp((0,0,0),(0,.75,0),hot) if fl else (.6,0,.3));c.rectangle(x-w/2+7,y+7,w-14,h-14);stroke(c,(1,0,.6),4)
        k=len(nm);sz=min(w*.72,(h-40)/k);c.select_font_face('Noto Sans CJK JP',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz)
        for j,ch in enumerate(nm):
            if ch=='ー':c.save();c.translate(x,y+20+(j+.5)*(h-40)/k);c.rotate(pi/2);c.move_to(-sz/2,sz*.37);c.text_path(ch);c.restore()
            else:c.move_to(x-sz/2,y+20+(j+.5)*(h-40)/k+sz*.37);c.text_path(ch)
        c.set_source_rgb(1,0,.5);c.fill()
        for q in range(9):yy=905+q*17;ww=w*(.8-q*.05)*(.6+.4*sin(q*2+t*5));c.move_to(x-ww/2,yy);c.line_to(x+ww/2,yy);stroke(c,(.1,.4*hot,0,.75-.07*q),6)
    # passers-by ; umbrellas go up one after another
    for i in range(11):
        dr=1 if i%3 else -1;x=((i*263+t*(dr*95-v))%2700)-300;op=ease((b-7-i*.9)/1.2);h=430+((i*37)%60)
        walker(c,x,1010+((i*29)%50),h,s.B*pi/2+i*1.3,(1,0,.92),umb=max(.12,op) if op>0 else None,phone=op<=0 and i%2==0,dirn=dr,ucol=(.70,0,.25) if i%2 else (.95,0,.55),umbtilt=.08*dr)
    wash=ease((b-9)/11)*.25
    P=trail(pos,t,1.0,(-260,0),n=44,t0=-1);wake(c,P,34,.6,cols=((.1,.3,0),(0,1,0)));hero(c,hx,hy,128,s.B,'ni',yaw=-.35,pitch=-.42,roll=-.4+.3*sin(t*2.2),wash=wash)
    n=int(ease((b-6)/14)*300)
    if n:rain(c,t,n,.10,(.06,0,0),2000,5)
    return arr(S),NI
# ============ 2:02 right above him ============
def miss_sc(s):
    S,c=surf();t=s.t;b=s.b;v=230;c.set_source(grad(0,0,0,H,(0,(.92,0,.62)),(1,(.42,0,.10))));c.paint()
    towers(c,1000,25,(380,760),(170,330),(.80,0,.36),(.05,0,0),winp=.24,off=t*60,span=3000,wsz=(13,16),wst=(26,32))
    for i in range(6):
        nm,w,h=SIGNS[(i+3)%10];w,h=w*1.5,h*1.25;x=(i*760+120-t*v*.6)%4560-400;y=40;c.set_source(rgrad(x,y+h/2,20,h,(0,(0,0,0,.40)),(1,(0,0,0,0))));circ(c,x,y+h/2,h);c.fill();c.rectangle(x-w/2,y,w,h);fill(c,(.25,0,.03));c.rectangle(x-w/2+9,y+9,w-18,h-18);stroke(c,(1,0,.6),5)
        k=len(nm);sz=min(w*.7,(h-50)/k);c.select_font_face('Noto Sans CJK JP',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz)
        for j,ch in enumerate(nm):
            if ch=='ー':c.save();c.translate(x,y+25+(j+.5)*(h-50)/k);c.rotate(pi/2);c.move_to(-sz/2,sz*.37);c.text_path(ch);c.restore()
            else:c.move_to(x-sz/2,y+25+(j+.5)*(h-50)/k+sz*.37);c.text_path(ch)
        c.set_source_rgb(1,0,.5);c.fill()
    c.rectangle(0,1000,W,90);fill(c,(.9,0,.5))
    for i in range(5):walker(c,(i*520-t*v*1.1+200)%2600-300,1090,520,s.B*pi/2+i,(.98,0,.62),umb=1,ucol=(.80,0,.30),dirn=-1)
    # him, large, under a wide umbrella
    x=960-20*s.p;h=1020;bob=6*abs(sin(s.B*pi/2));walker(c,x,1690-bob,h,s.B*pi/2,(1,0,.94),umb=None,skin=(.20,0,0),head=1.5)
    ux,uy,r=x+60,1690-bob-h*1.02,430;c.move_to(ux,uy-r*.46);c.line_to(ux,uy+380);stroke(c,(.55,0,.2),10);circ(c,ux,uy+384,30);fill(c,(.20,0,0));capsule(c,(x-10,uy+470),(ux+10,uy+420),44,34);fill(c,(1,0,.94))
    umbrella(c,ux,uy,r,(.22,0,.02),.03*sin(s.B*pi/2),rib=(.9,0,.35))
    # it knocks : beats 1,2,3 ... then the wind takes it
    kn=lambda q:abs(sin(q*pi))  # height above the cloth between knocks
    def pos(q):
        bb=q/BEAT
        if bb<1:u=bb;return (lerp(500,800,u),lerp(120,uy-r*.40-70,ease(u)))
        if bb<4:u=bb-1;return (800+u*70,uy-r*.40-62-95*kn(u))
        u=bb-4;return (1010+u*u*62,uy-r*.40-62-150*u-14*u*u)
    hx,hy=pos(t);P=trail(pos,t,.8,(-200,-30),n=44,t0=0)
    if t>.05:wake(c,P,30,.6,cols=((.1,.25,0),(0,1,0)))
    hero(c,hx,hy,128,s.B,'ni',yaw=-.3,pitch=-.45,roll=-.25+.3*sin(t*5)-(max(0,b-4)*.12),wash=.24)
    if 1<=b<4.4 and s.bf<.4:
        px,py=pos(int(b)*BEAT)
        for a in (-2.6,-2.0,-1.1,-.5):c.move_to(px+cos(a)*86,py+62+sin(a)*20);c.line_to(px+cos(a)*(120+60*s.bf),py+62+sin(a)*(36+40*s.bf));stroke(c,(0,0,0),7*(1-s.bf*2))
    rain(c,t,360,.10,(.05,0,0),2100,5,clip=lambda X,Y:abs(X-ux)<r*.95 and Y>uy-r*.25)
    for k in range(7):q=(t*1.3+k*.29)%1;ex=ux+(-r if k%2 else r)*(.98-.0*k)*(1 if k<4 else .5);circ(c,ex,uy+8+q*q*520,6);fill(c,(0,0,0))
    return arr(S),NI
# ============ 2:05 drops on the wing (macro) ============
MR=random.Random(41);DROPS=[]
for k in range(46):
    q=k*.5 if k<8 else 4+(k-8)*.23;DROPS.append((q,MR.uniform(120,1800),MR.uniform(90,960),MR.uniform(52,150),MR.randrange(999)))
def macro_sc(s):
    S,c=surf();t=s.t;b=s.b;c.save();z=1.06+.10*s.p;c.translate(960,540);c.rotate(-.05+.05*s.p+.012*sin(s.B*pi)*math.exp(-s.bf*3));c.scale(z,z);c.translate(-960,-540)
    c.set_source_rgb(1,0,.85);c.paint()
    F=[([(-200,900),(700,-300),(2300,-200)],(0,1,0)),([(-200,900),(2300,-200),(2300,620)],(.0,.80,0)),([(-200,900),(2300,620),(1500,1400),(-200,1300)],(.10,.64,0))]
    rr=random.Random(7)
    for P,col in F:
        poly(c,P);fill(c,col);c.save();poly(c,P);c.clip()
        for k in range(44):
            a=rr.random();e=lerp(P[1],P[2],a);s0,s1=rr.uniform(.05,.4),rr.uniform(.6,1.02);A=lerp(P[0],e,s0);E_=lerp(P[0],e,s1);c.move_to(*A);c.line_to(*E_);stroke(c,(col[0],col[1]*.35,0),rr.uniform(3,17))
        c.restore();poly(c,P);stroke(c,(0,0,0),9);
    for k in range(6):c.move_to(1250+k*70,-60);c.line_to(1700+k*70,1100)
    stroke(c,(.42,.3,0),3)
    # washing : paper shows through, ink creeps outwards and runs down
    for q,x,y,r,sd in DROPS:
        u=(b-q)/3.4
        if u<=0:continue
        e=eout(u,2.4);r2=random.Random(sd);R_=r*e*1.7
        c.set_source(rgrad(x,y,R_*.15,R_,(0,(.03,.06,0,.96)),(.55,(.03,.10,0,.80)),(1,(.03,.14,0,0))));circ(c,x,y,R_);c.fill()
        for j in range(3):   # the colour runs down and leaves pale tracks
            xx=x+r2.uniform(-.62,.62)*r;l=ease(u*.7-j*.08)*r2.uniform(260,760);w0=r2.uniform(5,15)
            if l>8:
                Q=[(xx+9*sin(v*5+sd)+4*sin(v*13+sd),y+l*v) for v in np.linspace(0,1,20)];ribbon(c,Q,lambda v:w0*(.35+.65*min(1,v*3))*(1 if v<.94 else .8));fill(c,(.03,.12,0))
                c.save();c.translate(Q[-1][0],Q[-1][1]);c.scale(1,2.0);circ(c,0,0,w0*.72);c.restore();fill(c,(0,.78,0))
        if u<.24:
            k=u/.24
            circ(c,x,y,r*(.3+1.25*k));stroke(c,(0,0,0),11*(1-k)+.3);circ(c,x,y,r*(.15+.7*k));stroke(c,(0,0,0),6*(1-k)+.3)
            for j in range(11):
                a=2*pi*j/11+sd;d=r*(.5+1.7*k);l=r*.42*(1-k);c.move_to(x+cos(a)*d,y+sin(a)*d);c.line_to(x+cos(a)*(d+l),y+sin(a)*(d+l));stroke(c,(0,0,0),8*(1-k)+.3)
    c.restore();rain(c,t,int(30+110*s.p),.10,(0,0,0),2600,8,l=(80,260),w=(2,6));return arr(S),NI
# ============ 2:09 the canyon ============
def corridor(c,z0,col,sky,lit,t,n=9,gap=1.5,hw=1.25,F=760,vp=(960,430),winp=.4,ground=True,fr=0,his=(2.4,5.2),lit2=None):
    """street canyon, camera at height 0 looking forward"""
    pj=lambda x,y,z:(vp[0]+x/z*F,vp[1]-y/z*F)
    base=int(z0//gap);bl=[]
    for k in range(base+n,base-1,-1):
        zn=k*gap-z0;zf=zn+gap*.92
        if zf<.16:continue
        zn=max(.14,zn)
        for sd in (-1,1):
            r=random.Random(k*2+(sd>0));w=hw+r.uniform(0,.28);h=r.uniform(*his);g=-.95
            fog=min(1,zn/(n*gap*.85));cc=lerp(col,sky,fog**1.3)
            poly(c,[pj(sd*w,g,zn),pj(sd*w,h,zn),pj(sd*(w+2.5),h,zn),pj(sd*(w+2.5),g,zn)]);fill(c,lerp(cc,(1,0,1),.25*(1-fog)))
            Q=[pj(sd*w,g,zn),pj(sd*w,h,zn),pj(sd*w,h,zf),pj(sd*w,g,zf)];poly(c,Q);fill(c,cc)
            nz,ny=6,int((h-g)/.30);lc=lerp(lit,sky,fog)
            for i in range(nz):
                za,zb=zn+(zf-zn)*(i+.2)/nz,zn+(zf-zn)*(i+.8)/nz
                if za<.2:continue
                for j in range(1,ny):
                    if r.random()<winp:
                        ya=g+j*.30;poly(c,[pj(sd*w,ya,za),pj(sd*w,ya+.17,za),pj(sd*w,ya+.17,zb),pj(sd*w,ya,zb)])
                if i==nz-1 or True:fill(c,lc if (i+k)%3 or lit2 is None else lerp(lit2,sky,fog))
    return pj
def canyon_sc(s):
    S,c=surf();t=s.t;b=s.b;sway=.18*sin(t*1.3);fl=max([math.exp(-(b-q)*2.2) for q in (0,8,12) if b>=q]+[0])
    sky=(.66-.5*fl,0,.30-.3*fl);c.set_source(grad(0,0,0,640,(0,(.95,0,.8*(1-fl))),(1,sky)));c.paint()
    c.save();c.translate(960,540);c.rotate(sway*.6);c.scale(1.18,1.18);c.translate(-960,-540)
    c.rectangle(-400,430,2800,1000);c.set_source(grad(0,430,0,1080,(0,sky),(.3,(.9,0,.6)),(1,(1,0,.95))));c.fill()
    pj=corridor(c,1+t*3.5,(1,0,.86),sky,(.06,0,0),t,winp=.33)
    for k in range(60):
        r=random.Random(k);z=((r.random()*9-t*3.5)%9)+.35;x=r.uniform(-1.1,1.1);p=pj(x,-.95,z);w=26/z;c.move_to(p[0]-w,p[1]);c.line_to(p[0]+w,p[1]);stroke(c,(.25,0,.05),max(1,5/z))
    for q,x0 in ((0,1240),(8,700),(12,1060)):
        if 0<=b-q<1:bolt_(c,x0,-120,x0-120,430,13*math.exp(-(b-q)*1.8),int(q)+4)
    # rain streaking out of the vanishing point
    r=np.random.RandomState(4)
    for k in range(330):
        a=r.rand()*2*pi;d=((r.rand()+t*1.5*(.6+.6*r.rand()))%1);d0=60+d*d*1400;l=16+d*d*230;cx,cy=960,360;c.move_to(cx+cos(a)*d0,cy+sin(a)*d0);c.line_to(cx+cos(a)*(d0+l),cy+sin(a)*(d0+l)+l*.25);stroke(c,(0,0,0) if k%3 else (.2,0,0),.8+d*d*4)
    c.restore()
    pos=lambda q:(960+300*sin(q*1.5)+50*sin(q*5.2),540+90*sin(q*2.3+1)+24*sin(q*7));x,y=pos(t);P=[]
    for a in np.linspace(0,min(.75,t+.3),46):p=pos(t-a);k=1+a*2.2;P.append((960+(p[0]-960)*k,p[1]+a*260+a*a*420))
    wake(c,np.array(P[::-1]),70,1.0,cols=((.05,.25,0),(0,1,0)))
    r=random.Random(3)      # drops of orange coming off
    for k in range(34):
        u=(r.random()+t*.9)%1;p=pos(t-u*.5);c.save();c.translate(960+(p[0]-960)*(1+u)+r.uniform(-60,60)*u,p[1]+40+u*u*620);circ(c,0,0,(3+7*r.random())*(1-u*.3));c.restore();fill(c,(0,1,0))
    hero(c,x,y,178,s.B,'ni',yaw=.2*cos(t*1.5),pitch=-.85+.2*sin(t*3.1),roll=.42*cos(t*1.5)*-1+.12*sin(t*9),flap=.05+1.1*math.exp(-(s.B*2%1)*2.4) if b%8>=6 else .05+1.05*math.exp(-(s.B%1)*3),wash=.20+.12*s.p)
    return arr(S),NI
from act1 import bolt as bolt_
# ============ 2:15 the wind takes the umbrellas ============
def gale_sc(s):
    S,c=surf();t=s.t;b=s.b;c.set_source(grad(0,0,0,H,(0,(1,0,.75)),(1,(.55,0,.12))));c.paint()
    r=random.Random(12)
    for k in range(18):
        y=r.uniform(-40,820);x=(r.uniform(0,3000)-t*r.uniform(500,900))%3200-700;l=r.uniform(500,1100);ribbon(c,[(x+l*i/24,y+26*sin(i*.4+k+t*2)) for i in range(25)],lambda v:r.uniform(16,17)*sin(pi*v)**.8+.2);fill(c,(.80,0,.42) if k%2 else (.42,0,.08))
    towers(c,940,31,(160,460),(110,210),(.95,0,.55),(.25,0,0),winp=.25,off=t*30,span=2700);c.rectangle(0,930,W,160);fill(c,(1,0,.9))
    # people leaning in
    for i in range(7):
        x=150+i*285+20*sin(t+i);h=330+((i*53)%50);c.save();c.translate(x,1010);c.rotate(.22+.05*sin(s.B*pi/2+i));walker(c,0,0,h,s.B*pi/2*.8+i,(1,0,1),umb=.95 if i%3==0 else None,ucol=(.8,0,.35),umbtilt=.8,amp=.8);c.restore()
    U=[]
    for k in range(30):
        q=r.uniform(-1,14);sp=r.uniform(520,900);y0=r.uniform(120,980);z=r.uniform(.5,1.5);U.append((z,q,sp,y0,k))
    U.sort()
    pos=lambda q:(860+170*sin(q*1.7)+80*sin(q*4.1)-0,470+150*sin(q*2.2+1)+50*sin(q*5.3));hx,hy=pos(t);done=False
    for z,q,sp,y0,k in U:
        if z>1.05 and not done:
            done=True;P=trail(pos,t,.8,(-760,60),n=44,t0=-1);wake(c,P,40,.8,cols=((.05,.2,0),(0,1,0)));hero(c,hx,hy,150,s.B,'ni',yaw=-.6,pitch=-.4+.3*sin(t*4),roll=-.3+.5*sin(t*3.3),flap=.05+1.1*math.exp(-(s.B%1)*2.6),wash=.34)
        u=(b-q)*BEAT
        if u<0:continue
        x=W+260-u*sp*1.5*z**.5;y=y0-120*sin(u*2+k)-u*50
        if x<-300:continue
        umbrella(c,x,y,150*z,((.12,0,0),(0,0,0),(.34,0,.05),(.05,0,0))[k%4],-u*3.2+k,stick=118*z*1.0,stickcol=(1,0,1),inv=.5+.5*sin(u*5+k),rib=(.9,0,.4))
    rain(c,t,360,.75,(.05,0,0),2300,6,l=(40,200));return arr(S),NI
# ============ 2:21 straight down ============
RING=[(-2.5,-1.7,1.35,1.1,2.9),(-.95,-1.9,1.0,.9,2.1),(.35,-1.85,1.05,.9,2.7),(1.6,-1.7,1.3,1.1,3.3),(-2.95,-.35,1.4,1.0,2.2),(1.85,-.35,1.3,1.0,2.1),(-2.6,.95,1.4,1.2,3.1),(1.65,1.0,1.4,1.2,2.6),(-.95,1.25,.95,.9,2.3),(.25,1.3,1.05,.9,2.9)]
def well(c,VX,VY,cols,wins,Z0=.16,F=560,hk=1.,edge=(1,.8,0),winp=(.46,.70),seed=21,dz=0,lights=None):
    pj=lambda x,y,z:(VX+x/max(z,.08)*F,VY+y/max(z,.08)*F);rb=random.Random(seed);FA=[]
    for i,(x,y,w,d,h) in enumerate(RING):
        h*=hk;x1,y1=x+w,y+d
        if x>0:FA.append((i,(x,y),(x,y1),h,0))
        if x1<0:FA.append((i,(x1,y),(x1,y1),h,1))
        if y>0:FA.append((i,(x,y),(x1,y),h,2))
        if y1<0:FA.append((i,(x,y1),(x1,y1),h,3))
    FA.sort(key=lambda f:-hypot((f[1][0]+f[2][0])/2,(f[1][1]+f[2][1])/2))
    for i,a,b,h,f in FA:
        col=cols[f];q=[pj(*a,Z0),pj(*b,Z0),pj(*b,h),pj(*a,h)];poly(c,q);fill(c,col);c.save();poly(c,q);c.clip()
        n=int(hypot(b[0]-a[0],b[1]-a[1])/.105);m=int(h/.13);bk=[[],[]]
        for j in range(m+1):
            z0=.18+j*.13-dz%.13;z1=z0+.082
            if z1>h-.03 or z0<.1:
                for k in range(n):rb.random()
                continue
            for k in range(n):
                r=random.Random((i*31+f)*1009+(j+int(dz//.13))*37+k).random()
                if r<winp[1]:bk[0 if r<winp[0] else 1].append(((k+.18)/n,(k+.82)/n,z0,z1))
        for t_ in (0,1):
            for u0,u1,z0,z1 in bk[t_]:
                P=lambda u,z:pj(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,z);poly(c,[P(u0,z0),P(u1,z0),P(u1,z1),P(u0,z1)])
            fill(c,wins[t_])
        c.restore();poly(c,[pj(*a,h),pj(*b,h)],False);stroke(c,edge,3)
    return pj
def down_sc(s):
    S,c=surf();t=s.t;b=s.b;c.save();c.translate(960,540);c.rotate(.25*sin(t*.9)+t*.05);c.scale(1.25,1.25);c.translate(-960,-540)
    c.set_source_rgb(1,0,.75);c.paint()
    # the street at the bottom : lanes, cars, umbrellas
    c.rectangle(700,-200,520,1500);fill(c,(.92,0,.62));c.rectangle(-200,330,2400,260);fill(c,(.92,0,.62))
    for k in range(10):c.rectangle(955,-160+k*150+(t*0),10,80);c.rectangle(-100+k*230,456,120,9);fill(c,(.2,0,0))
    for k in range(8):
        y=(k*210+t*170)%1500-200;x=840 if k%2 else 1040;y=y if k%2 else 1100-y;c.rectangle(x-26,y-46,52,92);fill(c,(.35,0,.1) if k%3 else (0,0,0));sd=1 if k%2 else -1;poly(c,[(x-18,y+sd*46),(x+18,y+sd*46),(x+58,y+sd*210),(x-58,y+sd*210)]);fill(c,(0,0,0,.30))
    well(c,960,460,((1,0,.75),(1,0,.62),(1,0,.95),(.9,0,.45)),((.0,0,0),(.45,0,.1)),hk=1.25,edge=(.6,0,.2),winp=(.30,.55),dz=t*.10)
    r=np.random.RandomState(6)
    for k in range(380):
        a=r.rand()*2*pi;u=(r.rand()+t*(.9+.5*r.rand()))%1;d=(1-u)**1.8;d0=40+d*1300;l=8+d*170;c.move_to(960+cos(a)*d0,460+sin(a)*d0);c.line_to(960+cos(a)*(d0+l),460+sin(a)*(d0+l));stroke(c,(0,0,0),.7+d*4)
    c.restore()
    h=.5+.5*cos(b/16*2*pi*1.5);pos=lambda q:(960+240*sin(q*2.1)*(.5+.5*cos(q/BEAT/16*3*pi)),540+190*cos(q*1.7)*(.6+.4*cos(q/BEAT/16*3*pi)));x,y=pos(t);sz=lerp(78,250,h)*(1+.07*s.kick)
    r=random.Random(5)
    for k in range(40):   # orange threads falling with the rain
        u=(r.random()+t*1.1)%1;p=pos(t-u*.45);q=ein(u,1.4);xx,yy=lerp(p[0],960,q*.8)+r.uniform(-50,50)*(1-u),lerp(p[1],480,q*.8);c.move_to(xx,yy);c.line_to(lerp(xx,960,.10),lerp(yy,480,.10));stroke(c,(0,1,0),(1-u)*8+1)
    hero(c,x,y,sz,s.B,'ni',yaw=.3*sin(t*3),pitch=-.15,roll=t*1.1+.4*sin(t*4),flap=.05+1.1*math.exp(-(s.B%1)*2.6),wash=.42);return arr(S),NI
# ============ 2:27 the wing tears ============
SCRAP=[(.72,.83),(1.16,.80),(1.06,.22),(.78,.27),(.70,.40),(.80,.52),(.68,.62)]
def tear_sc(s):
    S,c=surf();t=s.t;b=s.b;hit=6.;tb=b-hit;fl=math.exp(-max(0,tb)*.9) if tb>=0 else 0;white=0<=tb<.7
    c.set_source(grad(0,0,0,H,(0,(1,0,.95)),(1,(.85,0,.4))));c.paint();r=random.Random(8)
    for lay in range(3):
        P=[(((r.uniform(0,2500)-t*(220+lay*200))%2600)-300,r.uniform(-60,H+60),r.uniform(150,300)) for _ in range(12)];d=.96-lay*.14;puffs(c,P,sh=(1,0,d*(1-.7*fl)),sh2=(1,0,(d-.12)*(1-.75*fl)),lit=(.9-.6*fl,0,(d-.25)*(1-.8*fl)))
    slow=t if tb<0 else (hit*BEAT+(tb*BEAT)*.28)
    rain(c,slow,300,.42,(0,0,0),2500,9,l=(60,240),w=(1.4,5))
    if 0<=tb<3:bolt_(c,1500,-60,1135,420,30*math.exp(-tb*.9),77);bolt_(c,820,-60,300,1120,12*math.exp(-tb*1.2),41)
    x=960+70*sin(slow*3.1)+20*sin(slow*9);y=540+50*sin(slow*2.6)+(max(0,tb)**2)*2.2;yaw=-.12+.25*sin(slow*2.8);pitch=-.42+.25*sin(slow*3.7);roll=.12*sin(slow*4.4)+(.05*max(0,tb));fp=.05+1.05*math.exp(-(s.B%1)*2.6) if tb<0 else .16+.10*sin(slow*8);sz=300
    P=trail(lambda q:(960+70*sin(q*3.1),540+50*sin(q*2.6)),slow,.6,(-1100,120),n=30,t0=-1)
    if tb<4:wake(c,P,90,1.4*(1-max(0,tb)/4),cols=((.05,.15,0),(0,1,0)))
    hero(c,x,y,sz,s.B,'ni',yaw,pitch,roll,flap=fp,torn=tb>=0,wash=.46)
    if tb>=0:     # the lost corner turns away in slow motion
        u=tb*BEAT;c.save();c.translate(x+260+u*190+u*u*26,y-190-u*70+u*u*26);c.rotate(-.1+u*1.0);c.scale(cos(u*1.5+.2),1);P=[((a-.9)*sz,-(b_-.55)*sz) for a,b_ in SCRAP];poly(c,P);fill(c,(.05,.55,0));c.save();poly(c,P);c.clip()
        for k in range(7):c.move_to(-120,-90+k*30);c.line_to(140,-120+k*34)
        stroke(c,(.02,.2,0),7);c.restore();poly(c,P);stroke(c,(0,0,0),4);c.restore()
    A=arr(S)
    if white:A=A.copy();A[:,:,0]=255-A[:,:,0];A[:,:,2]=(A[:,:,2]*.25).astype(np.uint8)
    return A,NI
# ============ 2:33 falling ============
def fall_sc(s):
    S,c=surf();t=s.t;b=s.b;kt=(s.T-KT(108))/BEAT     # near-silence sits on beats 1..3 of bar 108
    if kt>=1.15:
        # everything stops : bare paper, one small shape
        u=kt-1.15;sz=96;x,y=960,470+u*9;hero(c,x,y,sz,s.B,'ni',yaw=.5,pitch=-.2,roll=2.5+u*.05,flap=.62,torn=True,wash=.55)
        for k in range(4):
            q=(k*.61)%1;c.move_to(700+k*190,220+k*170+u*14);c.line_to(697+k*190,262+k*170+u*14);stroke(c,(.55,0,0),3)
        return arr(S),NI
    c.set_source_rgb(1,0,.80);c.paint();v=900+t*240;off=t*900+t*t*120
    near=ease((b-9)/4)
    cw,ch=330,262
    for r_ in range(-1,6):
        for k in range(7):
            y=(r_*ch-off)%(7*ch)-ch;x=-60+k*cw;i=(r_*7+k+int((r_*ch-off)//(7*ch))*3)%97
            c.rectangle(x-10,y-10,cw-22,ch-24);fill(c,(1,0,1))
            if i%4==1:c.rectangle(x,y,cw-42,ch-44);fill(c,(.95,0,.72))
            else:desk_cell(c,x,y,cw-42,ch-44,i,s.B)
            if y>-ch:c.rectangle(x,y,cw-42,ch-44);fill(c,(1,0,.5,.30))
    for k in range(70):
        r=random.Random(k);x=r.uniform(0,W);l=r.uniform(120,420);y=H-((r.uniform(0,1700)+t*2600*r.uniform(.8,1.3))%1900)+200;c.move_to(x,y);c.line_to(x,y+l);stroke(c,(0,0,0),r.uniform(1,5))
    pos=lambda q:(960+190*sin(q*2.6),lerp(330,560,ease(q/3))+40*sin(q*5));x,y=pos(t);P=trail(pos,t,.7,(0,-820),n=40,t0=-1);wake(c,P,60,1.0*(1-.4*s.p),cols=((.05,.15,0),(0,1,0)))
    hero(c,x,y,190-30*near,s.B,'ni',yaw=.9*sin(t*4.2),pitch=-.3+.8*sin(t*3.1),roll=t*2.7,flap=.5+.35*sin(t*9),torn=True,wash=.5);return arr(S),NI
# ============ 2:39 the puddle ============
def blob(cx,cy,rx,ry,seed,n=14,j=.16):
    r=random.Random(seed);return [(cx+cos(2*pi*i/n)*rx*(1+r.uniform(-j,j)),cy+sin(2*pi*i/n)*ry*(1+r.uniform(-j,j))) for i in range(n)]
def shoe(c,x,y,sc,lift=0,rot_=0,flip=-1,leg=True):
    if y-lift>0:c.save();c.translate(x-25,y+6);c.scale(1,.12);circ(c,0,0,215*sc*(1-lift/400));c.restore();fill(c,(1,0,.9))
    c.save();c.translate(x,y-lift);c.rotate(rot_);c.scale(sc*flip,sc)
    c.move_to(-150,-150);c.curve_to(-156,-80,-160,-30,-150,0);c.line_to(120,0);c.curve_to(196,-2,206,-46,150,-66);c.curve_to(90,-80,30,-104,4,-158);c.close_path();fill(c,(1,0,1));c.rectangle(-152,-8,330,15);fill(c,(.55,0,0))
    c.move_to(60,-60);c.curve_to(110,-50,150,-46,176,-36);stroke(c,(.35,0,0),5)
    for i in range(3):c.move_to(18+i*20,-118+i*15);c.line_to(44+i*20,-128+i*16);stroke(c,(.45,0,0),4)
    c.move_to(6,-154);c.curve_to(34,-104,92,-82,150,-68);c.curve_to(196,-50,200,-20,176,-3);stroke(c,(.12,0,0),4.5);c.move_to(-154,-2);c.line_to(178,-2);stroke(c,(.12,0,0),4)
    if leg:poly(c,[(-176,-1200),(70,-1200),(38,-138),(-60,-104),(-172,-128)]);fill(c,(1,0,.80));poly(c,[(-176,-1200),(-96,-1200),(-120,-118),(-172,-128)]);fill(c,(1,0,1));c.move_to(-20,-1200);c.line_to(-34,-128);stroke(c,(.75,0,.35),4)
    c.restore()
PB=random.Random(5);SPL=[(PB.uniform(0,W),PB.uniform(560,1070),PB.random()) for _ in range(120)]
def step(b,b0,x0,x1,y):
    """one stride between beats b0 and b0+.9"""
    u=min(1,max(0,(b-b0)/.9));e=ease(u);return lerp(x0,x1,e),y,100*sin(pi*u),-.35*sin(pi*u)
def puddle_sc(s):
    S,c=surf();t=s.t;b=s.b;z=1.02+.10*ease(s.p);c.save();c.translate(700,800);c.scale(z,z);c.translate(-700,-800);r=random.Random(5)
    c.set_source(grad(0,0,0,430,(0,(.95,0,.95)),(1,(.75,0,.55))));c.rectangle(-200,-200,2400,640);c.fill()
    for x,w,h in ((-20,210,420),(180,130,330),(300,170,400),(470,90,280),(560,120,350),(1240,120,340),(1350,150,410),(1500,110,300),(1600,180,420),(1770,180,390)):
        c.rectangle(x,430-h,w,h);fill(c,(.9,0,r.choice((.75,.9,.6))))
        for i in range(int(w//18)):
            for j in range(int(h//22)):
                if r.random()<.42:c.rectangle(x+7+i*18,430-h+9+j*22,10,11);fill(c,(r.choice((.1,.35,.5)),0,0))
    c.set_source(rgrad(900,430,20,620,(0,(.18,0,0,1)),(.35,(.35,0,0,.75)),(1,(.6,0,.3,0))));c.rectangle(-200,-200,2400,640);c.fill()
    c.rectangle(-200,430,2400,H);c.set_source(grad(0,430,0,H,(0,(.55,0,.15)),(.25,(.8,0,.5)),(1,(1,0,.92))));c.fill()
    gp=lambda X,Z:(900+X*620/Z,430+400/Z)
    for k in range(-9,10):
        a,b_=k*.62,k*.62+.34;q=[gp(a,.56),gp(b_,.56),gp(b_,2.6),gp(a,2.6)];poly(c,q);fill(c,(.30,0,0));c.save();poly(c,q);c.clip()
        for j in range(26):zz=r.uniform(.6,2.6);p=gp(r.uniform(a,b_),zz);c.save();c.translate(*p);c.scale(1,.22);circ(c,0,0,r.uniform(4,34)/zz);c.restore();fill(c,(.72,0,.3))
        c.restore()
    for k in range(110):x=r.uniform(300,1500);y=r.uniform(440,640);l=r.uniform(20,110);c.move_to(x,y);c.line_to(x,y+l*.6);stroke(c,(.2,0,0,.6),r.uniform(1.5,5))
    for i,(x0,zz,dn,ph,v) in enumerate(((-2.6,2.9,.45,.4,.34),(-1.4,2.6,.55,1.7,-.30),(-.45,3.0,.4,2.9,.28),(.9,2.8,.5,.9,-.36),(1.8,2.5,.6,2.2,.33),(3.4,3.0,.4,.3,-.3),(-4.2,2.2,.8,2.4,.42),(4.6,2.3,.75,1.4,-.42),(-6.2,2.7,.5,.4,.36))):
        X=(x0+v*t+5)%11-5;gx,gy=gp(X,zz);h=700/zz
        walker(c,gx,gy,h,s.B*pi/2+ph,(1,0,dn),umb=1,ucol=(1,0,max(0,dn-.3)),dirn=1 if v>0 else -1,umbtilt=.06);c.rectangle(gx-h*.12,gy+2,h*.24,h*.42);c.set_source(grad(0,gy,0,gy+h*.42,(0,(1,0,dn*.9,.7)),(1,(1,0,dn,0))));c.fill()
    B=blob(660,872,560,150,3);smooth(c,B,True,1);fill(c,(.42,0,.08));c.save();smooth(c,B,True,1);c.clip();c.set_source(grad(0,720,0,1030,(0,(.75,0,.35)),(.5,(.45,0,.05)),(1,(.22,0,0))));c.paint()
    for x,w in ((250,26),(330,60),(470,34),(860,52),(960,24),(1060,70)):c.rectangle(x+6*sin(t*2+x),700,w,330);fill(c,(.82,0,.45,.6))
    g=eout(b/20,2.2)
    for (rx,ry,d) in ((420,112,.16),(310,86,.34),(215,62,.62)):
        k=.25+.75*g;smooth(c,blob(640,880,rx*k,ry*k,int(rx),18,.13),True,1);fill(c,(max(0,.30-d*.4),d,0))
    r2=random.Random(15)
    for k in range(9):
        a=r2.uniform(0,2*pi);l=r2.uniform(200,400)*g;p=bez((640,878),(640+cos(a)*l*.4,878+sin(a)*l*.05),(640+cos(a+.4)*l*.8,878+sin(a+.4)*l*.24),(640+cos(a+.2)*l,878+sin(a+.2)*l*.27),40);ribbon(c,[tuple(q) for q in p],lambda v:13*(1-v)**.8+.6);fill(c,(0,.72,0))
    c.restore();smooth(c,B,True,1);stroke(c,(.10,0,0),3)
    shield=ease((b-19.2)/1.2)
    for i,(x,y,r_) in enumerate(((380,850,46),(930,905,60),(820,800,30),(300,930,34),(1060,850,26),(560,975,42),(740,930,38))):
        u=(t*1.15+i*.37)%1
        if shield>.5 and 330<x<1000:continue
        for q in (1,.58):c.save();c.translate(x,y);c.scale(1,.27);circ(c,0,0,r_*1.6*q*u+2);c.restore();stroke(c,(.02,0,0),3.4*(1-u)+.2)
    # impact splash
    if b<3:
        r3=random.Random(2)
        for k in range(26):
            a=r3.uniform(-pi*.95,-.05*pi);d=b*r3.uniform(80,250);x=640+cos(a)*d;y=860+sin(a)*d*1.2+b*b*120
            if y<930:circ(c,x,y,r3.uniform(3,11));fill(c,(0,.8,0) if k%3==0 else (0,0,0))
    hero(c,640,848,190,s.B,'ni',yaw=.12,pitch=-1.02,roll=.42,flap=.34+.05*sin(t*1.7)*math.exp(-t*.25)+(.5*math.exp(-t*3)),flap2=.10,torn=True,wash=.12+.16*g,seed=8)
    # strangers' legs hurry through
    for q0,dr in ((4.5,-1),(9.5,1)):
        u=(b-q0)/3.2
        if 0<u<1:
            for j in (0,1):
                x=lerp(-500,2500,u if dr>0 else 1-u)+dr*(j*330-160)+dr*130*sin(u*9+j*pi);shoe(c,x,1080,1.35,lift=max(0,60*sin(u*18+j*pi)),flip=dr)
    # his : two strides, then they stop
    if b>14.6:
        a=step(b,15,2150,1668,950);d=step(b,17,2360,1420,1008);e=step(b,14.4,2500,2150,950)
        if b<15:a=e
        shoe(c,a[0],a[1],.86,a[2],a[3]);shoe(c,d[0],d[1],.98,d[2],d[3])
    c.restore()
    if shield>0:c.set_source(rgrad(980,60,500,1500,(0,(1,0,.6,.0)),(1,(1,0,.6,.0))));c.paint()
    cl=(lambda x,y:210<x<1500 and r_ok(x,y,shield)) if shield>.02 else None
    rain(c,t,420,.12,(.10,0,0),2000,5,clip=cl)
    for i,(x,y,p) in enumerate(SPL):
        if (int(t*9)+i)%4 or (shield>.5 and 210<x<1500):continue
        for a in (-2.3,-1.57,-.8):c.move_to(x+cos(a)*4,y+sin(a)*3);c.line_to(x+cos(a)*14,y+sin(a)*13)
        stroke(c,(.10,0,0),1.9)
    if shield>0:    # rim of his umbrella slides in over the frame
        y=lerp(-260,-30,shield);c.move_to(120,y-300);c.line_to(120,y+70)
        for i in range(5):x0=120+i*300;c.curve_to(x0+90,y+10,x0+210,y+10,x0+300,y+70+ (0 if i<4 else 0))
        c.line_to(1620,y-300);c.close_path();fill(c,(1,0,1));
        for i in range(6):circ(c,120+i*300,y+72+40*((t*.9+i*.3)%1)**2*6,5);fill(c,(0,0,0))
    return arr(S),NI
def r_ok(x,y,sh):return y>60 and random.Random(int(x)//7).random()<sh
# ============ 2:50 picking it up ============
def hands_sc(s):
    S,c=surf();t=s.t;b=s.b;c.set_source_rgb(1,0,.82);c.paint()
    # wet asphalt far below, out of focus
    r=random.Random(4)
    for k in range(-6,8):poly(c,[(960+k*300-60,-20),(960+k*300+110,-20),(960+k*430+160,1100),(960+k*430-100,1100)]);fill(c,(.62,0,.32))
    for k in range(50):x,y,q=r.uniform(0,W),r.uniform(0,H),r.uniform(14,60);circ(c,x,y,q);fill(c,(1,0,.7) if k%2 else (.5,0,.2))
    for k in range(9):
        x,y=r.uniform(0,W),r.uniform(0,H);
        u=(t*.9+k*.23)%1;circ(c,x,y,120*u);stroke(c,(.3,0,.05),4*(1-u)+.2)
    up=eout(b/3.2,3);y0=lerp(980,560,up)+8*sin(t*1.8)
    # hands : cupped, wrists at the bottom corners
    sk=(.18,0,0);ln=(1,0,.45);op=ease((b-5)/1.6)
    hand(c,792-26*op,y0+215,290,.20,-1,sk,ln,curl=.10,sleeve=(1,0,.95),spread=.05);hand(c,1128+26*op,y0+215,290,-.20,1,sk,ln,curl=.10,sleeve=(1,0,.95),spread=.05)
    hero(c,960,y0+70,262,s.B,'ni',yaw=.12,pitch=-.62,roll=.14+.04*sin(t*1.6),flap=lerp(.62,.16,op)+.03*sin(t*5),torn=True,wash=.34,seed=8)
    # drops of ink leaving it
    for k in range(7):
        u=((b*.42+k*.19)%1);x=800+k*52+(k%3)*14;circ(c,x,y0+150+u*u*560,9-3*u);fill(c,(0,.8,0) if k%2 else (.1,.2,0))
    if op>.35:   # one fold lifts and there is writing underneath
        g=ease((b-6)/1.2);c.save();c.translate(905,y0+84);c.rotate(-.35);P=[(-150*g,-46),(0,-30),(0,86),(-150*g,96)];poly(c,P);fill(c,(0,0,0));poly(c,P);stroke(c,(1,0,.2),4);poly(c,P);c.clip()
        for i,ch in enumerate('とおく'):vtext(c,-26-i*44,-6,'のぼく' if i==1 else 'とおく' if i==0 else 'とどく',34,(1,0,.2),seed=i)
        c.restore()
    return arr(S),NI
# ============ 2:56 the diary ============
def page_sc(s):
    S,c=surf();t=s.t;b=s.b;c.set_source_rgb(1,.62,0);c.paint();r=random.Random(8)
    for k in range(150):x,y,q=r.uniform(0,W),r.uniform(0,H),r.uniform(3,15);circ(c,x,y,q);fill(c,(.72,.2,0));circ(c,x-q*.25,y-q*.3,q*.35);fill(c,(.1,0,0))
    # unfold on beats 0,1,2 ; then hold and drift in
    z=lerp(.80,.90,ease(b/16));c.save();c.translate(960,505);c.rotate(-.045+.012*sin(t*.5));c.scale(z,z)
    if b<3:
        i=2-int(b);th=pi*(1-ease((b%1)/.62));k=lerp(1.35,1.0,b/3);c.scale(k,k);cx,cy=lerp((-375,-190),(0,0),ease(b/3));c.translate(-cx,-cy);foldstage(c,i,th,folds=1,stains=1,torn=(i==0))
    else:
        c.save();c.translate(14,18);poly(c,TORNPAGE);fill(c,(1,1,.2));c.restore();diary(c,1,999,folds=1,stains=1,torn=True)
        c.move_to(-690,-440)
        # wet ring where something falls on the page
        u=(b-12.4)/2.2
        if u>0:
            e=eout(u);R_=64*e;P=[(140+cos(a)*R_*random.Random(i).uniform(.9,1.1),310+sin(a)*R_*random.Random(i+9).uniform(.9,1.1)) for i,a in enumerate(np.linspace(0,2*pi,13)[:-1])];smooth(c,P,True,1);fill(c,(.22,.05,0,.55));smooth(c,P,True,1);stroke(c,(.45,.1,0),3)
    c.restore()
    if 11.4<b<12.4:u=(b-11.4);circ(c,1088,lerp(-40,785,ein(u,2)),13);fill(c,(.35,0,0));circ(c,1084,lerp(-44,781,ein(u,2)),5);fill(c,(0,0,0))
    cap=(('今天，我用这张纸折一只蝴蝶。',3.4,8.4),('在飞到远方的我身边之前，它不会停下来。',8.6,16.2))
    for tx,a,e in cap:caption(c,tx,min(1,(b-a)/.5)*min(1,(e-b)/.4) if a<b<e else 0,y=1040,sz=42)
    return arr(S),OY
LIST=[('train',63,67,train_sc),('facade',67,71,facade_sc),('zebra',71,75,zebra_sc),('desk',75,79,desk_sc),('street',79,84,street_sc),('miss',84,86,miss_sc),('macro',86,89,macro_sc),('canyon',89,93,canyon_sc,dict(slam=1)),('gale',93,97,gale_sc),('down',97,101,down_sc,dict(slam=.7)),('tear',101,105,tear_sc),('fall',105,109,fall_sc),('puddle',109,115,puddle_sc),('hands',115,117,hands_sc),('page',117,121,page_sc)]
