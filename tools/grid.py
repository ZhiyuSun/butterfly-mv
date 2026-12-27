"""Find the tempo and the first beat of a song. The film uses 164.92 BPM and 0.1795 s.

  python tools/grid.py song.mp3
"""
import sys,librosa,numpy as np
y,sr=librosa.load(sys.argv[1],sr=22050)
hop=128
oe=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop)
T=librosa.frames_to_time(np.arange(len(oe)),sr=sr,hop_length=hop)
S=np.abs(librosa.stft(y,n_fft=1024,hop_length=hop));f=librosa.fft_frequencies(sr=sr,n_fft=1024)
low=S[f<130].mean(0);lo=np.maximum(0,np.diff(low,prepend=low[0]))
sn=S[(f>1500)&(f<8000)].mean(0);sn=np.maximum(0,np.diff(np.log1p(sn),prepend=0))
best=[]
for bpm in np.arange(160,170,.02):
    p=60/bpm
    ph=np.exp(-2j*np.pi*T/p)
    best.append((abs((oe*ph).sum()),bpm,(-np.angle((oe*ph).sum())/(2*np.pi)*p)%p))
best.sort(reverse=True);print(best[:4])
_,bpm,off=best[0];p=60/bpm
n=int((T[-1]-off)/p)
bt=off+p*np.arange(n)
def at(e,t,w=.04):
    return np.array([e[(T>x-w)&(T<x+w)].max() for x in t])
L=at(lo,bt);H=at(sn,bt)
for k in range(4): print('phase',k,'low',L[k::4].mean().round(3),'snare',H[k::4].mean().round(3))
