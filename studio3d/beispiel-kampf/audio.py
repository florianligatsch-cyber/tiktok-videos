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
add(fx,0,wind(D),.07)
add(fx,.1,boom(),.5);add(fx,.1,ice(),.2);add(fx,a(1)-.05,ice(1.0),.28);add(fx,a(1),thud(),.25)
add(fx,a(2)-.1+.35,whoosh(.4),.2);add(fx,a(2)-.1+.70,boom(),.6);add(fx,a(2)-.1+.72,crumble(),.35)
add(fx,a(3)-.1,hum(.8),.06);add(fx,a(3)-.1+.68,slash(),.3)
add(fx,a(4,1)-.1,zapp(),.07);add(fx,a(4,1)+.6,zapp(),.06);add(fx,a(4,1)+1.1,zapp(),.05)
add(fx,a(5)-.12,boom(1,1.8),.6)
for q in np.arange(a(5),b(5,0)+.4,.33):add(fx,q,zapp(.4),.14)
add(fx,a(5,1),rise(.9)[::-1],.12)
for q in np.arange(a(6),a(6)+1.5,.42):add(fx,q,thud(),.3)
add(fx,a(8)-.1,whoosh(),.14);add(fx,a(8)+.05,zapp(),.09)
t9=a(9)-.12;add(fx,t9+.2,whoosh(.5),.25);add(fx,t9+.6,boom(),.6);add(fx,t9+.63,crumble(),.28)
add(fx,a(9,1)-.05,whoosh(.6),.28)
for h in(a(9,2)-.1+.12,a(9,3)-.02+.12):add(fx,h-.12,whoosh(.2),.2);add(fx,h,punch(),.6);add(fx,h,boom(1,.8),.3);add(fx,h,zapp(),.16)
c0=b(9)+.02;q=0
while q<1.35:add(fx,c0+q,punch(),.42);add(fx,c0+q-.07,whoosh(.16),.16);add(fx,c0+q,ice(.4),.12);q+=.26
add(fx,a(10)-.1,ice(1.4),.34);add(fx,a(10)+.3,ice(1.2),.3);add(fx,a(10)+.25,thud(),.3)
add(fx,a(11)-.12+.45,slash(),.42);add(fx,a(11)-.12+.55,punch(),.5);add(fx,a(11)-.12+.56,ice(),.2)
t=a(11,1)-.12;add(fx,t+.45,whoosh(.5),.32);add(fx,t+1.14+.3,boom(1,1.8),.8);add(fx,t+1.14+.32,crumble(1.5),.5);add(fx,t+1.14+1.05,thud(1.2),.35)
add(fx,a(12),zapp(),.05)
for h in(.12,.5,.88):add(fx,a(12,1)-.12+h,punch(),.55);add(fx,a(12,1)-.12+h-.08,whoosh(.18),.15)
add(fx,b(13)+.05,boom(1,1),.55);add(fx,b(13)+.03,ice(1),.3)
for q in(0,.35,.75):add(fx,a(14)-.1+q,zapp(.25),.07)
add(fx,a(14)+1.12,thud(.7,.5),.3)
for q in np.arange(a(14)+1.4,a(17),.95):add(fx,q,beat(),.55)
add(fx,a(15)-.3,rise(2.2),.16);add(fx,a(15)+.5,ice(1.2),.18)
add(fx,a(18)-.55,rise(.4),.2);add(fx,a(18)-.2,wind(b(18)-a(18)+.6),.16)
add(fx,a(18,3)-.1,hum(1.6),.09);add(fx,a(18,3),ding(1047,2),.06);add(fx,a(18,3)+.25,ding(1568,2),.05);add(fx,a(18,3)+.5,ding(2093,2),.04);add(fx,b(18)-.3,rise(.75),.25)
add(fx,a(19)-.75,boom(1.1,2),.75);add(fx,a(19)-.7,zapp(.6),.2);add(fx,a(19)-.02+.2,boom(1,1.2),.6);add(fx,a(19)+.2,zapp(.5),.16)
add(fx,a(20)-.3,whoosh(.5),.25);add(fx,a(20)+.72+.3,punch(),.45);add(fx,a(20)+1.04,boom(1,1.5),.55);add(fx,a(20)+1.04,zapp(.6),.25)
add(fx,a(20,1)-.1,hum(b(20)-a(20,1)+1.4),.16)
for q in np.arange(a(20,1),a(21)-.3,.24):add(fx,q,zapp(.35),.17)
add(fx,b(20)+.0,rise(a(21)-b(20)),.42)
add(fx,a(21)-.02,boom(1.3,2.8),1.0);add(fx,a(21),punch(),.6);add(fx,a(21),zapp(.9),.35);add(fx,a(21)+.1,crumble(2),.4);add(fx,a(21,1)-.1,whoosh(.8),.3)
for q in(1.5,1.75,1.95):add(fx,a(21,1)+q-.1,thud(1.1),.35)
add(fx,a(23,2)+.63,punch(),.4);add(fx,a(23,2)+.63,boom(1,1.8),.5);add(fx,a(23,2)+.65,zapp(.7),.18);add(fx,a(23,2)+.65,ding(1047,2),.06)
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
epic(.1,a(4)-.15,.95);low(a(4)-.1,a(5)-.2,DM,.8);epic(a(5)-.12,b(5,0)+.35,1.0,MJ);low(a(5,1)-.05,a(6)-.2,DM,.9);epic(a(6)-.15,a(8)-.15,.6);epic(a(8)-.1,a(9)-.1,.85);epic(a(9)-.1,a(10)-.1,1.05,DM,152);epic(a(10)-.05,a(12)-.1,.95,DM,152);epic(a(12)-.05,a(14)-.15,.62)
low(a(15)-.3,a(17)-.2,DM,.55);soft(a(17)-.1,a(18)-.3,[(38,[57,62,65]),(46-12,[58,62,65]),(41,[57,60,65]),(36,[55,60,64])],1.0,.4);soft(a(18)-.2,b(18)+.1,[(38,[57,62,66]),(45,[57,61,64]),(35,[59,62,66]),(43,[59,62,67])],1.5,.34);low(a(18)-.2,b(18)+.2,MJ,.6)
epic(a(19)-.75,b(20)+.05,1.05,MJ,140);low(b(20)+.05,a(21)-.05,MJ,1.0);epic(a(21,1)-.1,a(22)-.3,1.0,MJ,140);low(a(22)-.4,a(23)-.2,DM,.6);epic(a(23)-.2,b(23)-.1,.7,MJ,120)
add(mu,a(23,2)+.63,brass([50,57,62,66,69],2.4,.26));add(mu,a(23,2)+.63,strg([38,50,57,62,66,74],2.4,.2));add(mu,a(23,2)+.63,taiko(1.2),.7)
ir=rng.standard_normal((2,int(1.1*SR)))*np.exp(-tt(1.1)*5.5);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
def st(x,w):x=x[:N];return np.stack([x+w*fftconvolve(x,ir[c])[:N] for c in(0,1)])
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same');duck=1-.58*np.clip(env/.05,0,1)
m=st(mu,.3)*duck*.52+st(fx,.16)*(.45+.55*duck)*.6+np.stack([vo,vo])*1.15
m*=np.minimum(1,(D-np.arange(N)/SR)/.35)
m=np.tanh(m*1.0)/np.tanh(1.0)
W.write('mix.wav',SR,(np.clip(m,-1,1).T*32000).astype('int16'))
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voice',r(vo),'music',r(mu[:N]*duck),'fx',r(fx[:N]))
