# Synthesizes an original ambient-tech background track (no samples) -> music.wav
import numpy as np, wave
import sys
SR=44100; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 28.0; BPM=96; beat=60/BPM
t=np.arange(int(SR*DUR))/SR; out=np.zeros_like(t); 
def note(m): return 440*2**((m-69)/12)
def env(n,a,r):  # attack/release envelope for n samples
    e=np.ones(n); A=int(a*SR); R=int(r*SR)
    e[:A]=np.linspace(0,1,A); e[-R:]*=np.linspace(1,0,R); return e
def add(sig,start):
    i=int(start*SR); j=min(len(out),i+len(sig)); out[i:j]+=sig[:j-i]
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
bar=4*beat
# pad
k=0;s=0.0
while s<DUR:
    ch=chords[k%4]; n=int((bar*2+.5)*SR); tt=np.arange(n)/SR; sig=np.zeros(n)
    for m in ch+[ch[0]-12]:
        f=note(m)
        for det in (-.15,.15): sig+=np.sin(2*np.pi*(f+det)*tt)+.3*np.sin(4*np.pi*(f+det)*tt)
    add(.035*sig*env(n,1.2,1.2),s); s+=bar*2; k+=1
# arpeggio pluck from 5.6s
s=5.6;i=0
while s<DUR-1.5:
    ch=chords[int(s//(bar*2))%4]; m=ch[[0,1,2,1][i%4]]+12
    n=int(.5*SR);tt=np.arange(n)/SR
    sig=(np.sin(2*np.pi*note(m)*tt)+.4*np.sin(4*np.pi*note(m)*tt))*np.exp(-tt*7)
    add(.06*sig,s); s+=beat/2; i+=1
# kick + hat from 5.6s until 26s
s=5.6
while s<DUR-2:
    n=int(.35*SR);tt=np.arange(n)/SR
    f=50+90*np.exp(-tt*30); kick=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)
    add(.32*kick,s)
    hn=int(.06*SR); h=np.random.default_rng(int(s*100)).standard_normal(hn); h=np.diff(h,prepend=0)*np.exp(-np.arange(hn)/SR*60)
    add(.03*h,s+beat/2); s+=beat
# whooshes at scene changes
for w in ([float(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else (5.3,11.0,17.0,22.8)):
    n=int(1.0*SR); x=np.random.default_rng(int(w*10)).standard_normal(n)
    x=np.convolve(x,np.ones(30)/30,'same'); e=np.sin(np.pi*np.arange(n)/n)**2
    add(.12*x*e,w-0.6)
# master fade
out*=np.minimum(1,np.minimum(t/1.5,(DUR-t)/2.0)).clip(0,1)
out=np.tanh(out*1.4); out/=np.abs(out).max()*1.12
pcm=(out*32767).astype(np.int16); st=np.stack([pcm,pcm],1)
with wave.open(sys.argv[3] if len(sys.argv)>3 else "music.wav",'wb') as wf: wf.setnchannels(2);wf.setsampwidth(2);wf.setframerate(SR);wf.writeframes(st.tobytes())
print('ok')
