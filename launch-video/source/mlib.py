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

def epiano(m,d=1.8):
    t=tt(d);f=hz(m);return (np.sin(2*np.pi*f*t+1.5*np.exp(-t*5)*np.sin(2*np.pi*f*t)+.35*np.exp(-t*18)*np.sin(2*np.pi*14*f*t)))*np.exp(-t*1.7)*np.minimum(1,t*350)*np.minimum(1,(d-t)*12)*(1+.14*np.sin(2*np.pi*4.5*t))*.6
def piano(m,d=2.6):
    t=tt(d);f=hz(m);y=sum(np.sin(2*np.pi*f*k*np.sqrt(1+.0004*k*k)*t+k)*np.exp(-t*(1.1+.55*k))/k**1.7 for k in range(1,9));return flt(y,2600,'low')*np.minimum(1,t*180)*np.minimum(1,(d-t)*8)*.6
def xiao(ns):
    # ns: (start,dur,midi) legato phrase -> array
    d=max(a+b for a,b,_ in ns)+.3;t=tt(d);f=np.zeros_like(t);e=np.zeros_like(t)
    for a,b,m in ns:
        i=(t>=a);f[i]=hz(m);j=(t>=a)&(t<a+b);u=t[j]-a;e[j]=np.minimum(1,u/.09)*np.minimum(1,(b-u)/.12+.0)*(.8+.2*np.minimum(1,u/.4))
    f=np.where(f==0,hz(ns[0][2]),f);al=np.exp(-1/(.022*sr));f=lfilter([1-al],[1,-al],f,zi=[al*f[0]])[0]
    al2=np.exp(-1/(.015*sr));e=lfilter([1-al2],[1,-al2],e)
    f=f*(1+.006*np.sin(2*np.pi*5.1*t)*np.clip(t*1.5,0,1));p=2*np.pi*np.cumsum(f)/sr
    y=np.sin(p)+.28*np.sin(2*p)+.16*np.sin(3*p)+.05*np.sin(4*p);n=flt(rng.normal(size=len(t)),[1200,5200],'band')*.10
    return (y+n)*e*.42
def taiko(f=62,d=1.1,g=1):
    t=tt(d);return np.tanh(1.7*np.sin(2*np.pi*(f*t+3.2*(1-np.exp(-20*t))/2))*np.exp(-t*5.2))*g+.28*flt(rng.normal(size=len(t)),[150,1600],'band')*np.exp(-t*42)*g
def rim(): t=tt(.1);return flt(rng.normal(size=len(t)),[1800,6000],'band')*np.exp(-t*75)*.8+np.sin(2*np.pi*820*t)*np.exp(-t*60)*.4
def shaker(): t=tt(.1);return flt(rng.normal(size=len(t)),[5000,11000],'band')*np.sin(np.pi*np.minimum(1,t/.09))**2*.5
def stac(ms,d=.17):
    t=tt(d+.12);y=sum(sum(2*((hz(m)*(1+c)*t+rng.random())%1)-1 for c in(-.005,.004)) for m in ms);return flt(y,[180,3200],'band')*np.minimum(1,t/.008)*np.exp(-np.maximum(0,t-d)*30)*np.exp(-t*4)/len(ms)*.55
def gong(d=5):
    t=tt(d);return sum(np.sin(2*np.pi*f*t*(1+.004*np.exp(-t*2))+i)*np.exp(-t*(.7+i*.28))*np.minimum(1,t*(40-4*i)) for i,f in enumerate((98,147,211,283,372,467,601)))*.16
def sfx(g=1,booms=True):
    for t,d,v in((3,1,.5),(5.3,.7,.4),(9.9,.6,.38),(13.9,.5,.38),(16.3,.5,.4),(17.85,.6,.38),(20.65,.45,.38),(22.45,.4,.38),(23.95,.5,.38)):put(whoosh(d),t,v*g,send=.2)
    for t in(11,11.5,12):put(wood(900),t,.3*g,send=.2)
    for i,t in enumerate((14.55,15.05,15.55,16.05)):put(pop(360+i*70),t,.42*g,[-.4,.4,.4,-.4][i],send=.2)
    for i in range(9):put(wood(1700+60*i),25.5+i*.09,.18*g,send=.15)
    for j,m in enumerate([83,86,90,95]):put(chime(m),12.45+j*.06,.11*g,send=.5)
    for j,m in enumerate([78,83,86,90]):put(chime(m),26.35+j*.05,.10*g,send=.5)
    put(taiko(58),17.08,.7*g,send=.4)
    if booms:
        for t in(4,6,28):put(boom(),t,.6*g,send=.2)
def finish(name,low=.55,hi=1.5,drive=1.35,outlen=1.1):
    global m,duck
    src=MIX.replace("'v/music.wav'","'v/'+name+'.wav'").replace('m*.55+1.5*','m*low+hi*').replace('*1.35)','*drive)')
    exec(src,globals()|dict(name=name,low=low,hi=hi,drive=drive));print(name)
duck=np.ones(N+sr*4)
MIX="t=tt(2.2);ir=np.stack([flt(rng.normal(size=len(t)),[250,7000],'band')*np.exp(-t*3.4) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))\nwet=np.stack([fftconvolve(bus['wet'][:,c],ir[:,c])[:N+sr*4] for c in(0,1)],1)\nm=bus['dry']+bus['bass']*duck[:,None]*.9+wet*.55*(duck[:,None]*.5+.5)\nm=m[:N];m=np.stack([flt(m[:,c],28,'high') for c in(0,1)],1)\nm=m*.55+1.5*np.stack([flt(m[:,c],420,'high',1) for c in(0,1)],1)\nm=np.tanh(m*.62/np.percentile(np.abs(m),99.5)*1.35);f=np.ones(N);f[-int(1.1*sr):]=np.linspace(1,0,int(1.1*sr))**1.5;m*=f[:,None]\nwavfile.write('v/music.wav',sr,(m/np.abs(m).max()*.94*32767).astype(np.int16))\nfor i in range(0,32,2):print(i,round(20*np.log10(np.sqrt((m[i*sr:(i+2)*sr]**2).mean())+1e-9),1),end=' | ')\n"
