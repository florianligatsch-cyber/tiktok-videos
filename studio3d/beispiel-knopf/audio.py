exec(open('audio_a.py').read())
F=lambda t,x,g:add(fx,t,x,g)
def rustle(d=.45):t=tt(d);return filt(noise(d),[1800,8000],'band')*(rng.random(len(t)//960+1).repeat(960)[:len(t)]**2)*np.sin(np.pi*t/d)*1.3
def rip():t=tt(.4);return filt(noise(.4),[700,6000],'band')*(.6+.4*np.sign(np.sin(2*np.pi*55*t)))*np.exp(-t*5)
def shutter():x=np.zeros(int(.16*SR));y=filt(noise(.03),[1500,9000],'band')*np.exp(-tt(.03)*120);x[:len(y)]+=y;i=int(.09*SR);x[i:i+len(y)]+=y*.7;return x
def typew():return filt(noise(.04),[1200,7000],'band')*np.exp(-tt(.04)*130)+.5*np.sin(2*np.pi*320*tt(.04))*np.exp(-tt(.04)*90)
def launch(d):t=tt(d);return filt(noise(d),[60,900],'band')*3*np.minimum(1,t/.12)*np.exp(-t*.9)+filt(noise(d),[900,5000],'band')*.5*np.exp(-t*1.6)
def knock():t=tt(.12);return np.sin(2*np.pi*190*t)*np.exp(-t*45)+.4*filt(noise(.12),1500)*np.exp(-t*60)
def slurp():t=tt(.3);return np.sin(2*np.pi*np.cumsum(300+900*t/.3)/SR)*np.sin(np.pi*t/.3)*.6
def splash():t=tt(.8);return filt(noise(.8),[500,5000],'band')*np.exp(-t*6)*(1+.5*np.sin(2*np.pi*14*t))
def cricket():return np.concatenate([np.sin(2*np.pi*4300*tt(.022))*np.hanning(len(tt(.022))) if q%2==0 else np.zeros(int(.018*SR)) for q in range(8)])
def flut(d=.6):t=tt(d);return filt(noise(d),[300,2500],'band')*(.5+.5*np.sign(np.sin(2*np.pi*17*t)))*np.sin(np.pi*t/d)
def fallw(d=.8,up=1):t=tt(d);f=(500+900*t/d) if up else (1400-900*t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)*.5
def moo(d=.95,f=150):t=tt(d);fr=f*(1+.25*np.sin(np.pi*np.clip(t/d,0,1)))*(1-.12*t/d);p=np.cumsum(fr)/SR;x=sum(np.sin(2*np.pi*p*k)/k**.9 for k in range(1,14));o=.25+.75*np.sin(np.pi*np.clip(t/d,0,1));return (filt(x,[180,900],'band')*o+filt(x,350)*.5)*np.minimum(1,t/.08)*np.minimum(1,(d-t)/.2)*.45
def cluck(f=620):t=tt(.11);return np.sin(2*np.pi*np.cumsum(f*(1+1.3*t/.11))/SR)*np.exp(-t*22)+.3*filt(noise(.11),[800,3000],'band')*np.exp(-t*40)
def bawk():return np.concatenate([cluck(),np.zeros(int(.05*SR)),cluck(),np.zeros(int(.04*SR)),(lambda t:np.sin(2*np.pi*np.cumsum(700+900*np.sin(np.pi*t/.35))/SR)*np.sin(np.pi*t/.35)*.8)(tt(.35))])
def snore(d=1.1):t=tt(d);return filt(noise(d),[90,700],'band')*(.5+.5*np.sign(np.sin(2*np.pi*(26+8*t)*t)))*np.sin(np.pi*t/d)*1.5
def alarm(d=1.5):t=tt(d);return (np.sin(2*np.pi*2093*t)+.7*np.sin(2*np.pi*2637*t)+.4*np.sin(2*np.pi*3951*t))*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*np.minimum(1,(d-t)/.25)*np.minimum(1,t/.01)*.5
def squeak(f=900):t=tt(.14);return np.sin(2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*t/.14)))/SR)*np.sin(np.pi*t/.14)*.5
AM=[(45,[57,60,64]),(41,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])]
good=lambda t,g=.07:[F(t+k*.06,ding(f,1.5),g) for k,f in enumerate((784,988,1175,1568))]
P0=w(0,5)+.22;RING=LE(15)+.30
def smash(z,g=1):F(z,thud(1.1,.35),.5*g);F(z,stampf(),.32*g);F(z,ding(880,.5),.06*g);F(z+.03,beepv([880,1320],.06),.07*g)
# 0
F(0,boom(1,1.1),.3);[F(t,beepv([1760],.09),.16) for t in(.02,.38,.75,1.05)];F(.0,rise(P0),.16);smash(P0);F(P0,boom(1,1.2),.3);F(w(0,10),stampf(),.42);F(w(0,10),boom(1,1.5),.4)
[F(w(1,0)+k*.45,tick(k%2),.3) for k in range(4)];[smash(w(1,k)) for k in(6,7,8)]
# 2 3
F(LS(2)-.1,rew(.35),.18);[smash(LS(2)+k*.48,.55) for k in range(4)];F(w(2,9),stampf(),.26);smash(w(2,12),.4);F(w(2,14),stampf(),.28);F(w(2,14)+.1,boing(0,300),.13)
[F(LS(3)+.15+i*.3,pop(),.22) for i in range(3)];z=w(3,10)-.05;F(z,rumble(1.8),.3);F(z,crumble(1.3),.3);[F(z+k*.28,beepv([1760],.09),.11) for k in range(5)];F(w(3,14),stampf(),.3);smash(w(3,14)+.45)
# 4 5 6
F(LS(4)-.05,stampf(),.3);F(w(4,3)-.15,flut(.5),.26);F(w(4,3)+.02,bawk(),.16);[smash(w(4,k)-.01,.5) for k in(4,5,6)];[F(w(4,k),cluck(),.2) for k in(4,5,6)];F(w(4,7),ding(1760,1.2),.08);F(w(4,7)+.35,bawk(),.1)
tktk(LS(5),LS(6),.3,.22);F(w(5,4),boing(0,260),.16);F(w(5,5)+.15,cluck(480),.16);z=LS(6)-.06;[F(z+k*.17,step(),.3) for k in range(5)];[F(z+k*.3,beepv([1760],.09),.15) for k in range(5)];F(w(6,3)-.05,pop(),.45);F(w(6,3),bawk(),.2)
z=LE(6)+.3;smash(z);F(z,splash(),.3);F(z+.02,slurp(),.2);F(z+.1,flut(.6),.22)
# 7 8 9
F(LS(7)-.05,stampf(),.3);smash(w(7,3),.7);F(w(7,3)+.1,coin(),.07);smash(w(8,3),.7);z=LE(8)+.12;F(z,snore(1.0),.42);[F(z+k*.36,tick(k%2),.3) for k in range(4)];F(LS(9)+.35,snore(.9),.26);F(w(9,2),stampf(),.28);z=LE(9)+.14;F(z-.35,beepv([1760],.09),.16);smash(z,1.1)
# 10 11 12
F(LS(10)-.05,bell(131,3.5),.3);[F(LS(10)+k*.5,cricket(),.045) for k in range(5)];smash(w(10,1),.45);smash(w(10,5),.4);F(w(10,8),fallw(.6,0),.08);smash(w(10,9),.3);z=w(10,12)-.05;F(z-.15,whoosh(.25),.25);F(z,punch(),.5);F(z,boom(1,1.5),.48)
z=LS(11)-.03;F(z,stampf(),.35);F(z,boing(1,260),.12);[F(w(11,1)+k*.33,beepv([1480],.09),.13) for k in range(6)];[F(LS(12)+k*.17,squeak(1000+120*(k%2)),.10) for k in range(10)];z=LE(12)+.05;F(z,ding(2093,1.5),.1);F(z+.07,ding(2637,1.5),.07)
# 13 14 15
[F(w(13,k),beepv([660+110*k],.1),.12) for k in range(3)];z=w(13,3);F(z,stampf(),.4);F(z,boom(1,1.3),.35);F(z+.05,boing(0,360),.14);F(w(14,3),alarm(.28),.10);F(w(14,3)+.1,ding(1568,1),.06)
[(F(w(15,k),boom(1,1.1),.38),F(w(15,k),beepv([1760,1760],.1),.15)) for k in range(3)];F(LS(15),rise(RING-LS(15)),.22);F(RING,alarm(1.25),.5);F(RING,stampf(),.4);F(RING+.02,boom(1,1.2),.35)
# 16 17
z=LS(16)-.35;F(z,rumble(2.6),.55);F(z,creak(1.4),.16);z=w(16,4);F(z,boom(1.2,2.2),.6);F(z,whoosh(.4),.25);F(z+.02,brass([38,50,57,62],1.6,1.),.3);F(LS(17)-.05,rumble(1.6),.28);good(w(17,3),.07)
# 18 19 20
F(LS(18)-.05,whoosh(.5),.18);F(w(18,3),stampf(),.24);F(w(18,7),stampf(),.36);F(w(18,7),boom(1,1.4),.38);[smash(w(18,8)+k*.5,.5) for k in range(3)];F(w(18,14),thud(),.3);F(w(18,17),stampf(),.3);F(w(18,17)+.05,beepv([392,330,262],.12),.1)
F(LS(19)-.03,boom(1.1,1.8),.45);F(LS(19),rumble(1.7),.25);[F(w(19,5)+k*.12,pop(),.26) for k in range(3)];z=LS(20)-.05;F(z,rumble(2.0),.5);F(z,crumble(1.3),.35);F(z+.9,boom(1.2,2),.5);F(w(20,4),wind(1.9),.25);F(w(20,10),stampf(),.28);F(w(20,10),cheer(1.6),.1)
# 21 22
K=[LS(21)-.08,w(21,5)-.05,w(21,7)-.05];F(K[0],splash(),.35);[(F(k,boom(1.1,1.2),.48),F(k-.05,whoosh(.25),.22)) for k in K];F(K[0]+.5,boom(1,1),.4);F(K[2]+.5,boom(1,1),.35);F(K[2],ding(1568,1.8),.08)
F(LS(22)-.05,alarm(.35),.12);z=w(22,4);F(z,alarm(.5),.15);F(w(22,6),stampf(),.26);z=w(22,8)-.05;F(z,boom(1,1.4),.35);F(z,wind(D-z),.14);[F(q,beat(),.45) for q in np.arange(z+.2,w(22,13)-.1,.6)];F(w(22,11),creak(.8),.24);z=w(22,13);F(z,punch(),.5);F(z,boom(1.2,2),.42);F(z,rumble(1.3),.25);F(z+.45,stampf(),.35)
# Musik
drive(0,LS(2)-.1,1.15,150);bouncy(LS(2)-.05,LS(3)-.1,1.0,126);sneaky(LS(3)-.05,w(3,6)-.1,1.2,120);drive(w(3,6)-.05,LS(4)-.15,1.05,156);bouncy(LS(4)-.05,LS(5)-.1,1.15,130);sneaky(LS(5)-.05,LS(6)-.1,1.2,118);drive(LS(6)-.05,LE(6)+.28,1.1,164);bouncy(LE(6)+.45,LE(8)+.1,1.1,126);sneaky(LE(8)+.3,LS(10)-.1,1.1,116)
low(LS(10)-.05,w(10,12)-.1,DM,1.5);drive(w(10,12),LS(12)-.1,1.1,158);sneaky(LS(12)-.05,LS(13)-.1,1.2,122);sneaky(LS(13)-.05,w(13,3)-.1,1.2,122);bouncy(w(13,3)+.2,LS(15)-.1,1.0,128);drive(LS(15)-.05,RING-.05,1.15,164);low(LS(16)-.3,w(16,4)-.05,DM,1.6);epic(w(16,4)+.1,LS(18)-.1,.8,DM,140)
bouncy(LS(18)-.05,LS(19)-.05,1.15,128);epic(LS(19),LS(21)-.1,.65,MJ,148);bouncy(LS(21)-.05,w(22,8)-.1,1.2,130);low(w(22,8),w(22,13)-.05,DM,1.5);epic(w(22,13)+.1,D-.1,.8,DM,150)
exec(open('audio_z.py').read())
