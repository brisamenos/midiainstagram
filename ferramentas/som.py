# Biblioteca de som sintetizado (tudo original, sem músicas de terceiros)
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=44100
rng=np.random.default_rng(11)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def nf(m): return 440*2**((m-69)/12)
class Mix:
    def __init__(s,dur): s.N=int(SR*dur); s.L=np.zeros(s.N); s.R=np.zeros(s.N)
    def add(s,sig,t,g=1.0,pan=0.0):
        i=int(t*SR)
        if i>=s.N: return
        n=min(len(sig),s.N-i); gl=g*(1-max(pan,0)); gr=g*(1+min(pan,0))
        s.L[i:i+n]+=sig[:n]*gl; s.R[i:i+n]+=sig[:n]*gr
    def save(s,nome,peak=0.89,fade=0.25):
        m=np.stack([s.L,s.R],1); m=np.tanh(m*1.2)
        m/=max(np.max(np.abs(m)),1e-9)/peak
        k=int(fade*SR); m[-k:]*=np.linspace(1,0,k)[:,None]
        wavfile.write(nome,SR,(m*32767).astype(np.int16))
def T(n): return np.arange(n)/SR
def saw(f,n,h=16):
    t=T(n); x=np.zeros(n)
    for k in range(1,h+1): x+=np.sin(2*np.pi*f*k*t)/k*((-1)**(k+1))
    return x*0.6
def kick():
    n=int(0.45*SR); t=T(n); f=48+110*np.exp(-t*28)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7.5)*0.95
def clap():
    n=int(0.3*SR); t=T(n); x=hp(lp(rng.standard_normal(n),3500),900); e=np.exp(-t*18)
    for k in (0.0,0.011,0.022): e+=np.where((t>=k)&(t<k+0.006),1.0,0)*0.6
    return x*e*0.35
def hat(o=False):
    n=int((0.18 if o else 0.05)*SR); t=T(n)
    return hp(rng.standard_normal(n),7000)*np.exp(-t*(14 if o else 70))*0.12
def bass(m,d):
    n=int(d*SR); t=T(n); x=saw(nf(m),n)+0.6*np.sin(2*np.pi*nf(m-12)*t)
    e=np.minimum(1,t/0.004)*np.exp(-t*3)
    return lp(x,520)*e*0.42
def pluck(m,d=0.3,g=0.16):
    n=int(d*SR); t=T(n); f=nf(m)
    return (np.sin(2*np.pi*f*t)+0.35*np.sin(4*np.pi*f*t)+0.12*np.sin(6*np.pi*f*t))*np.exp(-t*9)*g
def pad(ms,d,g=0.05,cut=1300):
    n=int(d*SR); t=T(n); x=sum(saw(nf(m)*(1+q),n,10) for m in ms for q in (-0.003,0.003))
    e=np.minimum(1,t/0.25)*np.minimum(1,(d-t)/0.3)
    return lp(x,cut)*e*g
def groove(mx,t0,t1,bpm=120,prog=((57,60,64),(53,57,60),(48,52,55),(55,59,62)),roots=(45,41,48,43)):
    B=60/bpm; bar=4*B; b=0; t=t0
    while t<t1-0.01:
        c=prog[b%4]; r=roots[b%4]; d=min(bar,t1-t)
        mx.add(pad(c,d),t,1)
        for i in range(8):
            tt=t+i*B/2
            if tt<t1 and (i%2==1 or i==0): mx.add(bass(r,B/2*0.95),tt)
        for i in range(8):
            tt=t+i*B/2
            if tt<t1: mx.add(pluck(c[i%3]+12),tt,0.9,0.3 if i%2 else -0.3)
        for k in range(4):
            tt=t+k*B
            if tt>=t1: break
            mx.add(kick(),tt)
            if k%2==1: mx.add(clap(),tt)
            mx.add(hat(k==3),tt+B/2); mx.add(hat(),tt+B/4,1,-0.4); mx.add(hat(),tt+3*B/4,1,0.4)
        t+=bar; b+=1
def pop(g=0.5,f=900):
    n=int(0.12*SR); t=T(n); fr=f*(1+2*np.exp(-t*60))
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*30)*g
def ping(g=0.35):  # notificação (2 notas)
    out=np.zeros(int(0.35*SR))
    for k,(m,dt) in enumerate(((84,0),(91,0.09))):
        n=int(0.25*SR); t=T(n); x=(np.sin(2*np.pi*nf(m)*t)+0.3*np.sin(4*np.pi*nf(m)*t))*np.exp(-t*14)
        i=int(dt*SR); out[i:i+n]+=x[:len(out)-i]
    return out*g
def whoosh(d=0.4,g=0.3,sobe=True):
    n=int(d*SR); t=T(n); x=rng.standard_normal(n); e=np.sin(np.pi*t/d)**2
    y=np.zeros(n); seg=int(0.02*SR)
    for i in range(0,n,seg):
        fc=(400+3600*(i/n)) if sobe else (4000-3600*(i/n))
        y[i:i+seg]=bp(x[max(0,i-200):i+seg],fc*0.7,min(fc*1.3,20000))[-len(y[i:i+seg]):]
    return y*e*g
def scratch(g=0.5):  # "disco arranhado"
    n=int(0.45*SR); t=T(n); x=rng.standard_normal(n)
    f=1200+900*np.sin(2*np.pi*7*t); y=np.zeros(n); seg=int(0.01*SR)
    for i in range(0,n,seg): y[i:i+seg]=bp(x[max(0,i-300):i+seg],f[i]*0.6,f[i]*1.4)[-len(y[i:i+seg]):]
    return y*np.exp(-t*3)*g
def trombone_triste(g=0.32):  # "uó uó uó uóóó"
    notas=[(58,0.42),(57,0.42),(56,0.42),(55,1.3)]; out=[]
    for m,d in notas:
        n=int(d*SR); t=T(n); vib=1+0.012*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/0.3)
        f=nf(m)*vib*(1-0.015*np.exp(-t*20))
        ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*ph)/k for k in range(1,12))
        x=lp(x,1100)*(0.6+0.4*np.minimum(1,t/0.08))
        e=np.minimum(1,t/0.04)*np.minimum(1,(d-t)/0.06)
        out.append(x*e)
    return np.concatenate(out)*g
def hit(g=0.8):  # impacto grave
    n=int(1.4*SR); t=T(n); f=40+70*np.exp(-t*12)
    x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.2)+lp(rng.standard_normal(n),1200)*np.exp(-t*9)*0.5
    return x*g
def drone(d,g=0.15,m=38):
    n=int(d*SR); t=T(n); x=np.sin(2*np.pi*nf(m)*t)+0.5*np.sin(2*np.pi*nf(m+7)*t*1.002)+lp(rng.standard_normal(n),300)*0.6
    e=np.minimum(1,t/0.5)*np.minimum(1,(d-t)/0.3)*(0.8+0.2*np.sin(2*np.pi*0.5*t))
    return x*e*g
def tique(g=0.18):
    n=int(0.04*SR); t=T(n); return hp(rng.standard_normal(n),3000)*np.exp(-t*120)*g
def batida_coracao(g=0.6):
    out=np.zeros(int(0.5*SR))
    for dt,a in ((0,1),(0.16,0.7)):
        n=int(0.2*SR); t=T(n); x=np.sin(2*np.pi*np.cumsum(55+30*np.exp(-t*30))/SR)*np.exp(-t*18)*a
        i=int(dt*SR); out[i:i+n]+=x
    return out*g
def tada(g=0.25):
    n=int(1.6*SR); t=T(n); x=sum(saw(nf(m),n,10) for m in (60,64,67,72))
    return lp(x,2500)*np.minimum(1,t/0.01)*np.exp(-t*1.6)*g
def guizo(g=0.10):  # sininho de trenó (ruído metálico curto)
    n=int(0.12*SR); t=T(n); x=sum(np.sin(2*np.pi*f*t) for f in (5200,6800,8300,9900))*0.25+hp(rng.standard_normal(n),6000)*0.6
    return x*np.exp(-t*35)*g
def sino(m,d=0.9,g=0.13):  # sino/glockenspiel
    n=int(d*SR); t=T(n); f=nf(m)
    return (np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)+0.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*10))*np.exp(-t*3.2)*g
# Jingle Bells (domínio público, 1857): mi mi mi, mi mi mi, mi sol dó ré mi
JINGLE=[(76,.25),(76,.25),(76,.5),(76,.25),(76,.25),(76,.5),(76,.25),(79,.25),(72,.375),(74,.125),(76,1.0)]
def jingle(mx,t0,bpm=120,g=0.16,ate=None):
    B=60/bpm; t=t0
    for m,d in JINGLE:
        if ate and t>=ate: break
        mx.add(sino(m,max(0.5,d*B*2),g),t); t+=d*B*2
def boom(g=0.5):  # fogos
    n=int(1.6*SR); t=T(n); x=lp(rng.standard_normal(n),900)*np.exp(-t*3.5)+np.sin(2*np.pi*np.cumsum(60+40*np.exp(-t*10))/SR)*np.exp(-t*4)
    c=hp(rng.standard_normal(n),3000)*np.exp(-((t-0.25)**2)/0.02)*0.35  # estalinhos
    return (x+c)*g
