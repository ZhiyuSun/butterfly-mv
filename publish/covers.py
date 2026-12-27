"""Seven covers for four platforms, all cropped from build/base_4k.png (run base4k.py first)."""
import os
from PIL import Image,ImageDraw,ImageFont
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=os.path.join(ROOT,'build','social');os.makedirs(OUT,exist_ok=True)
FT=os.environ.get('NOTO_CJK_BLACK','/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc')
def font(sz):   # SC face of the collection
    for i in range(10):
        f=ImageFont.truetype(FT,sz,index=i)
        if f.getname()[0]=='Noto Sans CJK SC':return f
BLUE=(26,46,140);RED=(244,74,24);PAPER=(248,247,242);SH=(30,24,104);YEL=(255,214,0)
BASE=Image.open(os.path.join(ROOT,'build','base_4k.png')).convert('RGB')
def crop(w,h):
    W,H=BASE.size;cw=min(W,round(H*w/h));ch=round(cw*h/w);x=(W-cw)//2;y=(H-ch)//2
    return BASE.crop((x,y,x+cw,y+ch)).resize((w,h),Image.LANCZOS)
def strip(im,cx,cy,t,col,sz,ang,face='cjk',bg=PAPER,padx=.24,pady=.15,sh=.055):
    f=font(sz) if face=='cjk' else ImageFont.truetype(os.path.join(ROOT,'fonts','DelaGothicOne-Regular.ttf'),sz);bb=f.getbbox(t);tw,th=bb[2]-bb[0],bb[3]-bb[1]
    w,h=int(tw+2*padx*sz),int(th+2*pady*sz);m=int(sz*.6);L=Image.new('RGBA',(w+2*m,h+2*m),(0,0,0,0));d=ImageDraw.Draw(L)
    e=int(sz*.05);P=[(m,m+e),(m+w-e,m),(m+w,m+h-e//2),(m+e,m+h)];o=int(sz*sh)
    d.polygon([(x+o,y+o) for x,y in P],fill=SH+(255,));d.polygon(P,fill=bg+(255,));d.text((m+padx*sz-bb[0],m+pady*sz-bb[1]),t,font=f,fill=col+(255,))
    L=L.rotate(ang,Image.BICUBIC);im.paste(L,(int(cx-L.width/2),int(cy-L.height/2)),L);return (cx-w/2,cy-h/2,cx+w/2,cy+h/2)
def vertical(im,sz,y1,s2,gap):
    w,h=im.size;a=strip(im,w*.5,y1,'Butter-Fly',RED,sz,1.4,'dela');b=strip(im,a[2]-s2*2.1,y1+gap,'自制MV',BLUE,s2,-1.4,bg=YEL,padx=.3,pady=.2,sh=.07);return a,b
def wide(im,sz,cy,s2):
    w,h=im.size;return strip(im,w*.208,cy,'Butter-Fly',RED,sz,1.6,'dela'),strip(im,w*.785,cy,'自制MV',BLUE,s2,-1.4,bg=YEL,padx=.3,pady=.2,sh=.06)
JOBS=[('bilibili',1920,1080),('bilibili',1440,1080),('shipinhao',1080,1260),('shipinhao',1920,1080),('xiaohongshu',1080,1440),('douyin',1080,1440),('douyin',1920,1080)]
for p,w,h in JOBS:
    im=crop(w,h)
    if w==1920:b=wide(im,104,590,124)
    elif w==1440:b=vertical(im,132,720,84,146)
    elif h==1260:b=vertical(im,140,826,88,154)
    else:b=vertical(im,140,950,92,156)
    im.save(os.path.join(OUT,f'cover_{p}_{w}x{h}.jpg'),quality=94,subsampling=0);print(p,w,h,'text to',round(max(q[3] for q in b)/h,3),[tuple(round(v) for v in q) for q in b])
