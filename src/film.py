"""The film: 48 shots on the bar grid of the song.

  python src/film.py list                              every shot, its bars and frames
  python src/film.py still <shot> <0..1> out.png       one frame
  python src/film.py sheet out.png shot:.1,.5 ...      contact sheet
  python src/film.py render [shot ...]                 one mp4 per shot into build/seg
  python src/film.py mux song.mp3 out.mp4              join the shots and add the song
"""
import sys,subprocess,os,time
from kit2 import *
from kit import BUILD
import act1,act2,act3,act4
# name, start bar, end bar, function
SC=act1.LIST+act2.LIST+act3.LIST+act4.LIST
END=int(round(258.03*30))
SEG=os.path.join(BUILD,'seg')
def bounds(i):
    a=KF(SC[i][1]) if i else 0
    b=KF(SC[i+1][1]) if i+1<len(SC) else END
    return a,b
def draw(i,n):
    name,k0,k1,fn=SC[i][:4];op=SC[i][4] if len(SC[i])>4 else {}
    s=Sc(n/FPS,k0,k1);r=fn(s);A,inks=r[0],r[1];o=r[2] if len(r)>2 else {}
    kick=s.kick*(1.6 if s.bi%4==0 else .8);k=int(round(kick*op.get('kick',1)))
    off=[(0,0),(3+k,-2),(-2,3+k)]
    if op.get('slam'):   # plates slide into register on the cut
        e=math.exp(-s.t/.055)*op['slam'];off=[(0,0),(3+k+int(70*e),-2-int(16*e)),(-2-int(60*e),3+k+int(22*e))]
    return press(A,inks,seed=int(s.k)+1+i*3,off=o.get('off',off),dirt=o.get('dirt',1.),paper=o.get('paper',PAPER))
def render(i):
    a,b=bounds(i);o=os.path.join(SEG,f'{i:02d}_{SC[i][0]}.mp4');tmp=o[:-4]+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','27','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-threads','1','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
    t0=time.time()
    for n in range(a,b):p.stdin.write(draw(i,n).tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename(tmp,o)
    print(i,SC[i][0],b-a,'f',round(time.time()-t0,1),'s',round(os.path.getsize(o)/1e6,1),'MB',flush=True)
def mux(song,out):
    seg=[os.path.join(SEG,f'{i:02d}_{x[0]}.mp4') for i,x in enumerate(SC)];miss=[os.path.basename(q) for q in seg if not os.path.exists(q)]
    if miss:sys.exit('not rendered yet: '+', '.join(miss))
    l=os.path.join(BUILD,'list.txt');open(l,'w').write(''.join(f"file '{q}'\n" for q in seg))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',l,'-i',song,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',out],check=True);print(out)
def idx(nm):return [i for i,x in enumerate(SC) if x[0]==nm][0]
def sheet(items,out,cols=3,w=640):
    ims=[]
    for nm,ks in items:
        i=idx(nm);a,b=bounds(i)
        for q in ks:
            n=int(a+(b-1-a)*q) if q<=1 else KF(q);im=cv2.resize(draw(i,min(max(n,a),b-1)),(w,w*9//16),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{nm} {q}',(8,20),0,.55,(255,255,255),3);cv2.putText(im,f'{nm} {q}',(8,20),0,.55,(255,0,0),1);ims.append(im)
    while len(ims)%cols:ims.append(np.zeros_like(ims[0]))
    save(np.vstack([np.hstack(ims[r:r+cols]) for r in range(0,len(ims),cols)]),out)
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else ''
    if m=='list':
        for i,x in enumerate(SC):print(i,x[0],x[1],x[2],bounds(i))
    elif m=='still':save(draw(idx(sys.argv[2]),(lambda a,b,q:int(a+(b-1-a)*q))(*bounds(idx(sys.argv[2])),float(sys.argv[3]))),sys.argv[4])
    elif m=='sheet':
        it=[(a.split(':')[0],[float(z) for z in a.split(':')[1].split(',')]) for a in sys.argv[3:]];sheet(it,sys.argv[2])
    elif m=='render':
        os.makedirs(SEG,exist_ok=True)
        from multiprocessing import Pool
        L_=list(range(len(SC))) if sys.argv[2:]==[] else [idx(x) for x in sys.argv[2:]]
        L_.sort(key=lambda i:-(bounds(i)[1]-bounds(i)[0]))
        with Pool(int(os.environ.get('JOBS',os.cpu_count() or 2))) as p:p.map(render,L_,chunksize=1)
    elif m=='mux':mux(sys.argv[2],sys.argv[3])
    else:sys.exit(__doc__)
