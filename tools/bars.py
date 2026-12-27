"""Loudness, bass and treble of every beat, bar by bar: where the song hits and where it drops out.

  python tools/bars.py song.mp3
"""
import sys,librosa,numpy as np
y,sr=librosa.load(sys.argv[1],sr=22050);hop=256
S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop));f=librosa.fft_frequencies(sr=sr);T=librosa.frames_to_time(np.arange(S.shape[1]),sr=sr,hop_length=hop)
r=librosa.feature.rms(y=y,hop_length=hop)[0]
b=lambda a,c:S[(f>=a)&(f<c)].mean(0)
lo,mi,hi=b(20,120),b(300,3000),b(6000,11000)
for k in range(0,177):
    a=.1795+k*1.45525;row=[]
    for q in range(4):
        m=(T>=a+q*.36381)&(T<a+(q+1)*.36381);row.append((r[m].mean() if m.any() else 0,lo[m].mean() if m.any() else 0,hi[m].mean() if m.any() else 0))
    row=np.array(row)
    print(f'k{k:3d} {a:7.2f} rms',' '.join(f'{x:.2f}' for x in row[:,0]),' low',' '.join(f'{x:3.0f}' for x in row[:,1]),' hi',' '.join(f'{x:.1f}' for x in row[:,2]))
i=np.where(r>.02)[0];print('sound from',T[i[0]],'to',T[i[-1]])
