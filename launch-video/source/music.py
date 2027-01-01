import numpy as np
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=32.0;N=int(sr*D);rng=np.random.default_rng(3)
bus={k:np.zeros((N+sr*4,2)) for k in('dry','wet','bass')}
def put(x,t,g=1,pan=0,b='dry',send=0):
    i=int(t*sr)
    if i<0:x=x[-i:];i=0
    st=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*g*1.3
    e=min(i+len(st),len(bus['dry']));bus[b][i:e]+=st[:e-i]
    if send:bus['wet'][i:e]+=st[:e-i]*send
def flt(x,f,k,o=2):return sosfilt(butter(o,f,k,fs=sr,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
tt=lambda d:np.arange(int(d*sr))/sr
def zheng(m,d=1.6,br=.5,bend=0):
    f=hz(m);P=sr/f-.5;n=int(P);fr=P-n
    ex=np.zeros(int(d*sr));b=rng.uniform(-1,1,n);b=lfilter([1-br*.6],[1,-br*.6],b);c=max(1,int(n*.13));b=b-np.roll(b,c);ex[:n]=b
    g=.9965 if m<62 else .994
    a=np.zeros(n+3);a[0]=1;h=.5
    a[n]-=g*h*(1-fr);a[n+1]-=g*(h*(1-fr)+h*fr);a[n+2]-=g*h*fr
    y=lfilter([1],a,ex);y*=np.minimum(1,tt(d)*900)*np.exp(-tt(d)*1.1)
    if bend:
        v=np.arange(len(y))+np.cumsum(.0045*np.sin(2*np.pi*5.6*tt(d))*np.clip((tt(d)-.18)*4,0,1));y=np.interp(v,np.arange(len(y)),y)
    return y/np.max(np.abs(y))
def kick(g=1):t=tt(.42);return np.tanh(1.9*np.sin(2*np.pi*(47*t+ (128/34)*(1-np.exp(-34*t))))*np.exp(-t*7.5))+.25*np.exp(-t*420)*rng.normal(size=len(t))
def clap():
    t=tt(.3);x=flt(rng.normal(size=len(t)),[900,7500],'band');e=sum(np.where(t>=o,np.exp(-(t-o)*(160 if o<.02 else 17)),0) for o in(0,.011,.022));return x*e*.6
def hat(d=.05):t=tt(.16);return flt(rng.normal(size=len(t)),7500,'high')*np.exp(-t/d*1.6)*.5
def wood(f=1100):t=tt(.12);return np.sin(2*np.pi*f*t)*np.exp(-t*55)+.5*np.sin(2*np.pi*f*2.43*t)*np.exp(-t*90)
def boom():t=tt(2.6);return np.tanh(1.5*np.sin(2*np.pi*(36*t+2.6*(1-np.exp(-14*t))))*np.exp(-t*1.9))+.35*flt(rng.normal(size=len(t)),1400,'low')*np.exp(-t*6)
def riser(d):
    t=tt(d);k=t/d;n=rng.normal(size=len(t));y=np.zeros_like(t);B=2400
    for i in range(0,len(t),B):
        pass
    a=flt(n,[500,2000],'band')*(1-k)+flt(n,[2000,9000],'band')*k
    return a*k**2.4*.8+.16*np.sin(2*np.pi*np.cumsum(220*2**(k*2))/sr)*k**2
def whoosh(d=.5):
    t=tt(d);e=np.sin(np.pi*(t/d)**.8)**2;n=rng.normal(size=len(t));return (flt(n,[300,1800],'band')*(1-t/d)+flt(n,[1200,6000],'band')*(t/d))*e
def pop(f=420):t=tt(.14);return np.sin(2*np.pi*np.cumsum(f*(1+1.6*t/.14))/sr)*np.exp(-t*26)
def chime(m,d=2.5):t=tt(d);f=hz(m);return (np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*3)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*7))*np.exp(-t*2.2)*np.minimum(1,t*500)*.5
def pad(ms,d):
    t=tt(d);y=sum(sum(2*((hz(m)*(1+c)*t+rng.random())%1)-1 for c in(-.004,.003,.0007)) for m in ms)
    return flt(y,950,'low',3)*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.3)/len(ms)*.35
def bass(m,d):
    t=tt(d);f=hz(m);y=np.tanh(1.6*(np.sin(2*np.pi*f*t)+.35*(2*((f*t)%1)-1)));return flt(y,500,'low')*np.exp(-t*2.3)*np.minimum(1,t*300)*np.minimum(1,(d-t)*60)
# --- intro: plucks on the cuts
for t,m in zip([0,.5,1,1.5,2,2.25,2.5,2.75],[59,62,66,69,71,74,78,81]):
    put(zheng(m,1.8,.35,1),t,.62,(-1)**int(t*4)*.25,send=.5);put(zheng(m-12,1.8),t,.35,0,send=.3);put(kick(),t,.5 if t<2 else .4)
for i in range(32):
    if i*.125<3: put(wood(1500 if i%4 else 2000),i*.125,.07+.05*(i%4==0)+i*.002,.4*(-1)**i,send=.2)
put(pad([47,54,59],3.6),0,.5);put(riser(1.4),2.6,.55,send=.3);put(whoosh(1.0),3.0,.5)
put(boom(),4,.95,send=.25)
for j,m in enumerate([83,81,78,76,74,71,69,66,64,62,59,57]):put(zheng(m,2,.2),4+j*.045,.3,-.6+j*.1,send=.6)
put(pad([43,50,59,66],2.0),4,.7)
for j,m in enumerate([57,59,62,64,66,69,71,74,76,78,81,83,86,88]):put(zheng(m,1.2,.2),5.05+j*.062,.2+.012*j,-.6+j*.09,send=.5)
put(riser(1.0),5.0,.6);put(whoosh(.7),5.3,.4);put(boom(),6,1,send=.2)
# --- groove
ch=[([47,54,59,62,66],35),([43,50,59,62,66],31),([50,57,62,66,69],38),([45,52,57,61,64],33)]
hook=[[(0,78),(.75,76),(1,74),(1.5,71)],[(0,74),(.5,71),(.75,74),(1.25,76),(1.75,78)],[(0,81),(.75,78),(1,76),(1.5,74)],[(0,76),(.5,74),(1,71),(1.25,69),(1.5,71)]]
alt=[[(0,83),(.25,81),(.75,78),(1.25,81),(1.5,78)],[(0,78),(.5,76),(.75,74),(1.25,71),(1.75,74)],[(0,81),(.5,83),(1,86),(1.5,83)],[(0,81),(.5,78),(.75,76),(1.25,73),(1.5,76)]]
duck=np.ones(N+sr*4)
for bar in range(3,14):
    t0=bar*2;ms,b=ch[(bar-3)%4];soft=bar in(9,10,11);last=bar==13
    put(pad(ms,2.05),t0,.62 if not soft else .8,b='wet' if 0 else 'dry',send=.25)
    for i in range(4):
        t=t0+i*.5
        if 16.7<=t<17:continue
        if not soft or i%2==0:
            put(kick(),t,.78);k=int(t*sr);L=int(.3*sr);duck[k:k+L]=np.minimum(duck[k:k+L],.35+.65*np.linspace(0,1,L)**.7)
        if i%2:put(clap(),t,.5 if not soft else .28,send=.25)
        put(hat(.07),t+.25,.32,.2)
        for q in(.125,.375):put(hat(.025),t+q,.11,-.3)
        for o in(.25,.375) if i%2 else(.25,):put(bass(b+12 if o==.375 else b,.24),t+o,.55,b='bass')
        put(bass(b,.22),t,.35,b='bass')
    for o,m in (alt if bar>=12 or bar in(7,8) else hook)[(bar-3)%4]:
        if 16.5<t0+o<17:continue
        put(zheng(m,1.5,.3,1),t0+o,.5 if not soft else .36,.15,send=.45)
        if bar>=12:put(zheng(m-12,1.5),t0+o,.3,-.25,send=.3)
    for i in range(16):
        if not soft:put(zheng(ms[[1,2,3,4,3,2,4,2][i%8]]+12,.5,.1),t0+i*.125,.085+.03*(i%4==0),.55*(-1)**i,send=.3)
# --- sync sfx
for t in(11,11.5,12):put(wood(900),t,.3,send=.2);put(chime(83+[0,3,7][int((t-11)*2)],1),t,.16,send=.4)
for j,m in enumerate([83,86,90,95]):put(chime(m),12.45+j*.06,.12,send=.5)
for i,t in enumerate((14.55,15.05,15.55,16.05)):put(pop(360+i*70),t,.42,[-.4,.4,.4,-.4][i],send=.2);put(whoosh(.3),t-.02,.2)
put(whoosh(.5),16.3,.4);put(boom(),17.08,.9,send=.2);put(clap(),17.08,.7,send=.4)
for t,d in((9.9,.6),(13.9,.5),(17.85,.6),(20.65,.45),(22.45,.4),(23.95,.5)):put(whoosh(d),t,.38,send=.2)
put(riser(1.6),22.4,.45);put(boom(),24,.7,send=.2);put(boom(),24.7,.55)
for i in range(9):put(wood(1700+60*i),25.5+i*.09,.2,send=.15)
for j,m in enumerate([78,83,86,90]):put(chime(m),26.35+j*.05,.11,send=.5)
for i in range(8):put(clap(),27+i*.125,.1+.05*i)
put(riser(1.0),27,.4)
# --- outro
put(boom(),28,1,send=.3);put(pad([47-4,50,54,57,62,66],3.4),28,.8,send=.5)
for j,m in enumerate([50,57,62,66,69,74,78,81,86,90]):put(zheng(m,3.5,.2,1),28+j*.05,.36,-.5+j*.1,send=.6)
for o,m in((1,78),(1.25,81),(1.5,86)):put(zheng(m,3,.3,1),28+o,.42,.1,send=.7);put(chime(m,2.5),28+o,.1,send=.6)
t=tt(2.2);ir=np.stack([flt(rng.normal(size=len(t)),[250,7000],'band')*np.exp(-t*3.4) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(bus['wet'][:,c],ir[:,c])[:N+sr*4] for c in(0,1)],1)
m=bus['dry']+bus['bass']*duck[:,None]*.9+wet*.55*(duck[:,None]*.5+.5)
m=m[:N];m=np.stack([flt(m[:,c],28,'high') for c in(0,1)],1)
m=m*.55+1.5*np.stack([flt(m[:,c],420,'high',1) for c in(0,1)],1)
m=np.tanh(m*.62/np.percentile(np.abs(m),99.5)*1.35);f=np.ones(N);f[-int(1.1*sr):]=np.linspace(1,0,int(1.1*sr))**1.5;m*=f[:,None]
wavfile.write('v/music.wav',sr,(m/np.abs(m).max()*.94*32767).astype(np.int16))
for i in range(0,32,2):print(i,round(20*np.log10(np.sqrt((m[i*sr:(i+2)*sr]**2).mean())+1e-9),1),end=' | ')
