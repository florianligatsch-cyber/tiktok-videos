import json,numpy as np,scipy.io.wavfile as W
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;tl=json.load(open('tl.json'));L=tl['lines'];D=tl['dur'];N=int(D*SR);rng=np.random.default_rng(3)
a=lambda l,s=0:L[l]['segs'][s][0];b=lambda l,s=-1:L[l]['segs'][s][1]
vo=np.zeros(N)
for l in L:
    x=W.read(f"v/{l['i']:02}.wav")[1]/32768.;i=int(l['s']*SR);vo[i:i+len(x)]+=x[:N-i]
fx=np.zeros(N+SR*4);mu=np.zeros(N+SR*6)
def add(buf,t,x,g=1.):
    i=int(max(t,0)*SR);x=x[:len(buf)-i];buf[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*SR))/SR
def filt(x,f,k='low'):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
noise=lambda d:rng.standard_normal(int(d*SR))
def boing(up=1,f=240):
    t=tt(.42);fr=f*(1+1.1*np.clip(t/.16,0,1)) if up else f*2*(1-.55*np.clip(t/.2,0,1));fr=fr*(1+.12*np.sin(2*np.pi*17*t)*np.exp(-t*7))
    p=2*np.pi*np.cumsum(fr)/SR;return (np.sin(p)+.3*np.sin(2*p))*np.exp(-t*9)*np.clip(t/.004,0,1)
def thud(g=1,d=.5):t=tt(d);return g*(np.sin(2*np.pi*(48*t+16*(1-np.exp(-t*22))))*np.exp(-t*8)+.5*filt(noise(d),700)*np.exp(-t*16))
def whoosh(d=.35):t=tt(d);e=np.sin(np.pi*t/d)**2;return filt(noise(d),[500,3200],'band')*e
def rumble(d):t=tt(d);return filt(noise(d),150)*4*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.5)+.35*filt(noise(d),[200,900],'band')*(.5+.5*np.sin(2*np.pi*13*t))*np.minimum(1,(d-t)/.5)
def step():t=tt(.09);return filt(noise(.09),900)*np.exp(-t*50)*2.5
def ding(f=1318,d=1.2):t=tt(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*4))*np.exp(-t*4)
def beat():
    x=np.zeros(int(.5*SR));t=tt(.2);k=np.sin(2*np.pi*52*t)*np.exp(-t*18);x[:len(k)]+=k;i=int(.2*SR);x[i:i+len(k)]+=.7*k;return x

def boom(g=1,d=1.4):t=tt(d);return g*(np.sin(2*np.pi*(38*t+26*(1-np.exp(-t*16))))*np.exp(-t*3.6)+.45*filt(noise(d),420)*np.exp(-t*5)+.35*filt(noise(d),[900,5000],'band')*np.exp(-t*22))
def zapp(d=.35):t=tt(d);return filt(noise(d),[1800,9000],'band')*(rng.random(len(t)//480+1).repeat(480)[:len(t)]>.45)*np.exp(-t*7)*1.1+.25*np.sign(np.sin(2*np.pi*(90+20*np.sin(60*t))*t))*np.exp(-t*8)
def ice(d=.8):
    x=filt(noise(d),[2500,11000],'band')*np.exp(-tt(d)*9)*.5
    for q in range(9):
        t0=int(rng.random()*d*.5*SR);z=tt(.3);f=1800+rng.random()*4200;y=np.sin(2*np.pi*f*z)*np.exp(-z*22)*.22;x[t0:t0+len(y)]+=y[:len(x)-t0]
    return x
def punch():t=tt(.35);return 1.1*np.sin(2*np.pi*(55*t+14*(1-np.exp(-t*30))))*np.exp(-t*11)+.9*filt(noise(.35),[300,2600],'band')*np.exp(-t*28)
def slash():d=.4;t=tt(d);e=np.exp(-((t-.1)/.07)**2);return filt(noise(d),[1500,7500],'band')*e+.12*np.sin(2*np.pi*(2400+1500*t)*t)*np.exp(-t*9)
def rise(d):t=tt(d);e=(t/d)**2;return filt(noise(d),[400,4000],'band')*e*.7+.3*np.sin(2*np.pi*(70*t+130*t**2/d))*e
def crumble(d=1.1):
    x=filt(noise(d),700)*np.exp(-tt(d)*3.5)
    for q in range(14):
        i0=int(rng.random()*d*.7*SR);y=thud(.4,.2);x[i0:i0+len(y)]+=y[:len(x)-i0]
    return x
hum=lambda d:(lambda t:(np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*82.5*t)+.4*np.sin(2*np.pi*110.7*t))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)*(1+.3*np.sin(2*np.pi*9*t)))(tt(d))
wind=lambda d:(lambda t:filt(noise(d),[200,900],'band')*(.6+.4*np.sin(2*np.pi*.23*t))*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5))(tt(d))
def grow(t,g=.22,f=240):add(fx,t,boing(1,f),g);add(fx,t+.03,thud(),g*1.3)

def tick(hi=1):t=tt(.05);return np.sin(2*np.pi*(2600 if hi else 1900)*t)*np.exp(-t*110)+.4*filt(noise(.05),5000,'high')*np.exp(-t*160)
def pix(d=.8,up=1):
    x=np.zeros(int(d*SR));n=int(d*34)
    for q in range(n):
        f=700*2**(((q/n)*2.2 if up else 2.2-(q/n)*2.2)+rng.random()*.4);z=tt(.045);y=np.sign(np.sin(2*np.pi*f*z))*np.exp(-z*70)*.35;i0=int(q/n*(d-.06)*SR);x[i0:i0+len(y)]+=y
    return x
def beepv(fs,d=.09):return np.concatenate([np.sin(2*np.pi*f*tt(d))*np.exp(-tt(d)*14) for f in fs])
def buzz(d=.5):t=tt(d);return filt(np.sign(np.sin(2*np.pi*116*t))+np.sign(np.sin(2*np.pi*155*t)),1500)*np.minimum(1,(d-t)/.05)*.5

def coin(k=1):return ding(1976*k,.5)+np.concatenate([np.zeros(int(.07*SR)),ding(2637*k,.7)])[:int(.5*SR)]
def cash():
    x=np.zeros(int(.9*SR));z=filt(noise(.09),3500,'high')*np.exp(-tt(.09)*40);x[:len(z)]+=z*.8;y=ding(2349,.8);x[int(.1*SR):int(.1*SR)+len(y)]+=y[:len(x)-int(.1*SR)];return x
crk=np.concatenate([np.sin(2*np.pi*4300*tt(.022))*np.hanning(len(tt(.022))) if q%2==0 else np.zeros(int(.018*SR)) for q in range(8)])
add(fx,0,boom(1,.8),.25);add(fx,.03,beepv([392,330,262],.14),.16);add(fx,a(1)-.12,whoosh(),.14)
for q in range(5):add(fx,a(1,1)+.45+q*.12,coin(1+.06*q),.03)
for q in range(9):add(fx,a(2)+.65+q*.14,tick(q%2),.12)
add(fx,a(2,1)+1.6,cash(),.10);add(fx,a(2,2)-.1,cash(),.09)
add(fx,a(2,4)-.15,boom(1,1.4),.45);[add(fx,a(2,4)-.1+k*.08,ding(f,1),.05) for k,f in enumerate((784,988,1175,1568))]
add(fx,a(3,1)-.05,thud(),.3)
add(fx,a(4)-.1,beepv([440,311],.18),.14);add(fx,a(4,1)-.05,thud(),.35)
add(fx,a(5,1)-.05,beepv([880,1175,1480],.07),.13);add(fx,a(5,2)-.15,whoosh(.25),.2);add(fx,a(5,2)+.1,punch(),.3);add(fx,a(5,2)+.12,ding(2637,1),.08)
add(fx,a(6)-.05,buzz(.4),.14);add(fx,b(6)-.05,beepv([392,330],.14),.1)
add(fx,a(7,1)-.05,cash(),.12);add(fx,a(7,1)-.02,ding(1568),.06)
sc=a(8)-.12;add(fx,sc-.05,filt(noise(.35),[900,5000],'band')*np.sin(2*np.pi*(6+18*tt(.35))*tt(.35))*np.exp(-tt(.35)*5),.5)
for q in(.55,1.0,1.5,2.0):add(fx,a(8)+q,crk,.06)
add(fx,a(9)-.1,whoosh(.3),.1)
for q in np.arange(0,1.2,.22):add(fx,a(9)+q,ding(3100,.12)+0,.05)
add(fx,a(9)+1.38,coin(),.13);add(fx,a(9,2)+.78,coin(1.12),.13)
add(fx,a(10)+.83,coin(1.25),.24);[add(fx,a(10)+.9+q,zapp(.12),.10) for q in(0,.22,.45,.65)]
add(fx,a(10,1)+.75,beepv([330,262],.18),.13)
add(fx,a(11)-.15,wind(a(12)-a(11)+.3),.08);add(fx,a(11,1)+.1,thud(),.3)
for q in np.arange(a(11,2),a(12)-.2,.58):add(fx,q,step(),.2)
for q in np.arange(a(12)-.1,a(12)+1.1,.185):add(fx,q,step(),.2)
add(fx,a(12,1)-.05,whoosh(),.12);add(fx,a(13)-.05,ding(1175,1.2),.05)
t1=a(14,1);t2=a(14,2)
for q in range(10):add(fx,t1+q*(t2-t1-.1)/10,tick(q%2),.30)
add(fx,t1-.05,rise(t2-t1),.24);add(fx,t2-.02,thud(1.4,.8),.6);add(fx,t2,cash(),.2)
J=b(15);add(fx,a(15,1),rise(J-a(15,1)),.26);add(fx,J-.02,boom(1.1,2.2),.6);add(fx,J,cash(),.25);[add(fx,J+k*.07,ding(f,2),.08) for k,f in enumerate((784,988,1175,1568,1976,2349))]
for q in range(26):add(fx,J+.05+rng.random()*1.1,ding(1800+rng.random()*2600,.3),.018)
cr=filt(noise(1.7),[500,3200],'band')*np.minimum(1,tt(1.7)/.15)*np.minimum(1,(1.7-tt(1.7))/.9)*(.7+.3*np.sin(2*np.pi*7*tt(1.7)));add(fx,J+.05,cr,.10)
add(fx,a(16)-.1,whoosh(),.12);add(fx,a(17)+.33,boing(1,300),.2);add(fx,a(17)+.4,cash(),.16);[add(fx,a(17)+.4+k*.07,ding(f,1.6),.06) for k,f in enumerate((1047,1319,1568,2093))]
# music
mid=lambda n:440*2**((n-69)/12)
def mar(n,d=.5):t=tt(d);f=mid(n);return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*30))*np.exp(-t*8)*np.clip(t/.003,0,1)
def pia(n,d=2.2):t=tt(d);f=mid(n);return sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.6+k*.9))/k**1.6 for k in range(1,7))*np.clip(t/.004,0,1)*np.clip((d-t)/.1,0,1)
def bas(n,d=.3):t=tt(d);f=mid(n);return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*5)*np.clip(t/.005,0,1)
def pad(ns,d):t=tt(d);e=np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5);return sum(np.sin(2*np.pi*mid(n)*t+.6*np.sin(2*np.pi*.3*t+n))+.3*np.sin(4*np.pi*mid(n)*1.002*t) for n in ns)*e/len(ns)
hat=lambda:filt(noise(.05),6000,'high')*np.exp(-tt(.05)*90);kick=lambda:np.sin(2*np.pi*(45*tt(.25)+7*(1-np.exp(-tt(.25)*35))))*np.exp(-tt(.25)*14);snap=lambda:filt(noise(.1),[1200,4500],'band')*np.exp(-tt(.1)*45)
MAJ=[(48,[60,64,67]),(45,[57,60,64]),(41,[57,60,65]),(43,[59,62,67])];MIN=[(45,[57,60,64]),(41,[57,60,65]),(50,[57,62,65]),(40,[56,59,64])]
def bouncy(t0,t1,g=1,bpm=124):
    e=30/bpm;i=0;pat=[0,2,1,2,0,2,1,3]
    while t0+i*e<t1-.02:
        t=t0+i*e;c=MAJ[(i//8)%4];ns=c[1]+[c[1][0]+12];k=i%8
        if k not in(3,):add(mu,t,mar(ns[pat[k]]+12),.10*g)
        if k%4==0:add(mu,t,bas(c[0]-0),.22*g);add(mu,t,kick(),.2*g)
        if k in(2,6):add(mu,t,snap(),.12*g);[add(mu,t,mar(n),.035*g) for n in c[1]]
        if k%2:add(mu,t,hat(),.05*g)
        i+=1
def soft(t0,t1,ch,g=1,st=.42):
    i=0
    while t0+i*st<t1-.05:
        c=ch[(i//6)%4];ns=[c[0],c[1][0],c[1][1],c[1][2],c[1][1],c[1][0]+12];add(mu,t0+i*st,pia(ns[i%6]),.075*g)
        if i%6==0:add(mu,t0+i*st,pad([c[0]]+c[1],min(st*6+.5,t1-t0-i*st+.4)),.05*g)
        i+=1
def drive(t0,t1,g=1,bpm=150):
    e=30/bpm;i=0
    while t0+i*e<t1-.02:
        t=t0+i*e;c=MIN[(i//8)%4];add(mu,t,bas(c[0]-(0 if i%2 else 0),.18),.2*g);add(mu,t,mar(c[1][i%3]+12,.25),.05*g);add(mu,t,hat(),.05*g)
        if i%2==0:add(mu,t,kick(),.3*g)
        if i%4==2:add(mu,t,snap(),.16*g)
        i+=1

def brass(ns,d,g):
    t=tt(d);e=np.minimum(1,t/.03)*np.exp(-t*1.3)*np.minimum(1,(d-t)/.08);x=sum(sum(np.sin(2*np.pi*mid(n)*k*(1+.0015*q)*t+q)/k**1.25 for k in range(1,8)) for n in ns for q in(-1,1));return filt(x,2600)*e*g/len(ns)
def strg(ns,d,g):
    t=tt(d);e=np.minimum(1,t/.12)*np.minimum(1,(d-t)/.15);x=sum(sum(np.sin(2*np.pi*mid(n)*(1+.002*q)*k*t+q*k)/k**1.4 for k in range(1,7)) for n in ns for q in(-1,0,1));return filt(x,3000)*e*g/len(ns)/2
taiko=lambda g=1:g*(np.sin(2*np.pi*(62*tt(.6)+9*(1-np.exp(-tt(.6)*25))))*np.exp(-tt(.6)*7)+.25*filt(noise(.6),900)*np.exp(-tt(.6)*30))
DM=[[38,50,57,62,65],[34,46,58,62,65],[41,53,57,60,65],[36,48,55,60,64]];MJ=[[38,50,57,62,66],[45,52,57,61,64],[35,47,59,62,66],[43,50,59,62,67]]
def epic(t0,t1,lv,ch=DM,bpm=140):
    e=30/bpm;i=0
    while t0+i*e<t1-.02:
        t=t0+i*e;c=ch[(i//8)%4];k=i%8;left=t1-t
        if k==0:add(mu,t,strg(c[1:],min(8*e+.1,left+.1),.13*lv));add(mu,t,bas(c[0],min(.9,left+.05)),.34*lv)
        if lv>.7 and k in(0,3,6):add(mu,t,brass([c[1],c[2],c[3]],min(.7,left+.1),.15*lv))
        if k in(0,3,6)or(lv>.9 and k==7):add(mu,t,taiko(),.5*lv)
        if lv>.6:add(mu,t,strg([c[2+[0,1,2,1,0,2,1,2][k]]+12],e*.85,.13*lv))
        if lv>.6 and k==4:add(mu,t,snap(),.3*lv)
        if lv>.6:add(mu,t,hat(),.06*lv)
        i+=1
def low(t0,t1,ch=DM,g=1):
    t=t0;i=0
    while t<t1-.1:
        d=min(3.4,t1-t);add(mu,t,strg(ch[i%4][:4],d+.1,.10*g));add(mu,t,pad(ch[i%4][:3],d+.1),.09*g);i+=1;t+=3.4

NT=[[45,57,60,64],[41,57,60,65],[36,55,60,64],[43,55,59,62]]
def sneaky(t0,t1,g=1,bpm=120,ch=NT):
    e=30/bpm;i=0;pat=[0,2,1,3,2,1,0,2]
    while t0+i*e<t1-.03:
        t=t0+i*e;c=ch[(i//8)%4];k=i%8;ns=c[1:]+[c[1]+12]
        add(mu,t,mar(ns[pat[k]]+12,.35),.085*g)
        if k in(0,3,6):add(mu,t,bas(c[0],.3),.24*g)
        if k%4==0:add(mu,t,kick(),.24*g)
        if k%4==2:add(mu,t,snap(),.12*g)
        add(mu,t,hat(),(.05 if k%2 else .025)*g)
        if k==0:add(mu,t,strg(c[1:],min(8*e+.1,t1-t+.1),.035*g))
        i+=1

AM=[(45,[57,60,64]),(41,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])]
bouncy(.05,a(2,4)-.2,1.1,126);epic(a(2,4)-.15,a(4)-.15,.75,MJ,120);soft(a(4)-.1,a(5)-.12,AM,1,.36);bouncy(a(5)-.1,a(6)-.12,1.1,128);sneaky(a(6)-.1,a(7)-.12,1,126)
t0=a(7)-.1;e=60/128
def funk(t0,t1):
    i=0;L_=[45,45,57,45,43,45,48,50]
    while t0+i*e/2<t1-.03:
        t=t0+i*e/2;k=i%8
        add(mu,t,bas(L_[k]-12*(k!=2),.2)+0,.40);add(mu,t,hat(),.07)
        if k%2==0:add(mu,t,kick(),.42)
        if k in(2,6):add(mu,t,snap(),.36)
        if k in(1,3,6):add(mu,t,brass([57,60,64,67],.16,.20))
        if k in(0,3,5,7):add(mu,t,mar([81,84,88,86][(i//2)%4],.2),.07)
        i+=1
funk(t0,a(8)-.13)
soft(a(8)+.4,a(9)-.15,AM,.7,.42);bouncy(a(9)-.1,a(10)-.12,1,116);low(a(10)-.1,a(11)-.2,NT,.6)
soft(a(11)-.12,a(12)-.15,AM,1.35,.46);low(a(11)-.1,a(12)-.1,[[45,57,60,64],[41,53,57,60]],.6);sneaky(a(12)-.1,a(13)-.1,.9,140);low(a(13)-.1,a(14,1)-.05,[[43,55,59,62],[43,55,60,62]],.8)
soft(a(15)-.05,a(15,1),MAJ,1.2,.3);epic(b(15)-.02,a(16)-.1,1.0,[[48,55,60,64,67],[53,57,60,65,69]],140);bouncy(a(16)-.08,a(17)-.1,1.0,118);bouncy(a(17)-.08,D-.75,1.25,128);add(mu,D-.72,pia(72,1.6),.10);add(mu,D-.72,pia(48,1.6),.12);add(mu,D-.72,mar(84,.6),.12)
ir=rng.standard_normal((2,int(1.1*SR)))*np.exp(-tt(1.1)*5.5);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
def st(x,w):x=x[:N];return np.stack([x+w*fftconvolve(x,ir[c])[:N] for c in(0,1)])
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same');duck=1-.58*np.clip(env/.05,0,1)
m=st(mu,.3)*duck*.52+st(fx,.16)*(.45+.55*duck)*.6+np.stack([vo,vo])*1.15
m*=np.minimum(1,(D-np.arange(N)/SR)/.25)
m=np.tanh(m*1.0)/np.tanh(1.0)
W.write('mix.wav',SR,(np.clip(m,-1,1).T*32000).astype('int16'))
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voice',r(vo),'music',r(mu[:N]*duck),'fx',r(fx[:N]))
