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
# 0 1
F(0,boom(1,1.1),.3);F(0,wind(w(1,7)+1),.16);z=w(0,3)-.05;F(z,whoosh(.25),.25);F(z,thud(),.35);[F(z+k*.12,squeak(700+k*90),.07) for k in range(4)];z=w(0,6)-.12;F(z,rise(.5),.2);F(z+.05,whoosh(.55),.32);F(z+.5,boom(1,1.4),.42)
F(w(1,4),coin(),.10);z=w(1,11)-.04;F(z,buzz(.4),.26);F(z,stampf(),.4);F(z,grd(.9),.2)
# 2 3
F(w(2,3)-.02,pop(),.3);F(w(2,3),fallw(.8),.13);[F(w(2,5)+.17+i*.16,pop(),.16) for i in range(5)];F(w(2,7),fallw(.7),.1);z=w(2,8);F(z,rise(w(2,12)-z),.2);F(w(2,10),beepv([392,330,262],.12),.1);z=w(2,12);F(z,stampf(),.4);F(z,boom(1,1.4),.4);F(z+.1,fallw(.6),.12)
F(LS(3)-.05,whoosh(.25),.14);F(w(3,1),stampf(),.34);[F(w(3,4)+k*.16,coin(1+.04*(k%3)),.05) for k in range(6)];F(w(3,9),ding(220,1.2),.1)
# 4 5
F(LS(4)-.05,stampf(),.3);z=w(4,3);F(z,punch(),.45);F(z,boom(1,1.2),.45);F(w(4,5),ding(1760,1.2),.07);z=w(4,5)+.52;F(z,pop(),.5);F(z,fallw(1.0),.22);F(z,flut(.9),.12)
F(LS(5)-.05,cricket(),.08);F(LS(5)+.25,cricket(),.07);F(w(5,3),stampf(),.26);F(w(5,4)-.05,whoosh(.25),.2);[F(w(5,4)+k*.22,squeak(820),.06) for k in range(3)]
# 6 7
F(LS(6)-.05,stampf(),.3);z=w(6,7)-.1;F(z,boing(1,200),.14);F(z+.2,moo(.5,165),.25);z+=.75;F(z,pop(),.35);F(z,fallw(1.0),.2);F(z+.02,moo(.75,210),.42);F(LS(7)-.05,wind(LE(7)-LS(7)+.3),.24);F(w(7,1)-.3,moo(.4,150),.18);F(w(7,6),stampf(),.3);F(w(7,6)+.08,moo(.45,190),.22)
# 8-12
z=LS(8);F(z,buzz(.35),.28);F(z,boom(1,1.2),.4);tktk(z,LS(9),.3,.14);F(w(8,3)-.05,punch(),.3);F(w(8,3),stampf(),.3);F(w(8,3)+.05,ding(1568,1.),.08)
[F(LS(9)+k*.3,rustle(.25),.16) for k in range(3)];z=w(9,6)-.03;F(z,stampf(),.45);F(z,boom(1,1.5),.42);z=LS(10)-.03;F(z,boing(0,340),.2);[F(w(10,1)+.05+k*.2,pop(),.17) for k in range(3)]
F(w(11,4),fallw(.6),.13);F(w(11,8)-.06,rustle(.35),.32);F(w(11,9)+.35,ding(1319,1.6),.09);F(w(11,9)+.43,ding(1760,1.6),.07)
F(LS(12)-.1,creak(.4),.16);z=w(12,4);F(z,stampf(),.28);good(z,.05)
# 13
F(w(13,3),ding(1976,1.4),.11);F(w(13,4)-.15,rew(.5),.24);F(w(13,6),fallw(.9),.12);[F(w(13,9)+.1+k*.25,coin(.9-.08*k),.06) for k in range(3)];F(w(13,14),beepv([392,330],.13),.09);z=w(13,18)-.15;F(z,pix(.5,1),.1);good(z+.3,.08)
# 14 15
z=w(14,0);F(z,bell(131,4),.35);F(z,boom(1,1.5),.4);F(z+.25,squeak(700),.1);z=w(14,2)-.04;F(z,whoosh(.5),.35);F(z,fallw(1.3,0),.16);F(z,wind(LS(15)-z+.2),.35);F(LS(15)-.55,rise(.45),.24)
z=LS(15)-.03;F(z,punch(),.5);F(z,stampf(),.4);F(z,ding(1175,1.5),.1);F(z+.07,ding(1568,1.5),.08);F(LS(15),wind(LS(17)-LS(15)),.16)
# 16 17
for z in(w(16,3)-.05,w(16,6)-.05,w(16,11)-.05):F(z,thud(),.45);F(z,whoosh(.25),.16);F(z,boing(1,230),.1)
F(w(16,13),moo(.55,175),.25);z=w(17,5);F(LS(17),fallw(z-LS(17),0),.2);F(LS(17),rise(z-LS(17)),.28);F(z,boom(1.2,2),.6);F(z,crumble(.7),.3);F(z,cheer(2.2),.14);good(z+.1,.07);F(w(17,11),grd(.8),.2);F(w(17,11)+.3,thud(),.35);F(w(17,17),stampf(),.24);good(w(17,17),.07)
# 18-20
F(LS(18)-.05,cheer(1.8),.16);F(LS(18),firew(.6),.14);F(w(18,1),stampf(),.25);z=w(18,4);F(z-.05,rew(.3),.14);F(z,wind(LS(20)-z),.3);F(w(18,7),coin(),.1);F(w(18,7)+.15,boing(0,300),.14);F(w(19,1),stampf(),.26);F(LE(19)+.05,cricket(),.07)
F(LS(20)-.05,whoosh(.4),.14);z=w(20,5);F(z,boom(1,1.1),.3);F(z,pix(.6,1),.08);z=w(20,9);F(z,stampf(),.32);F(z,ding(1175,1.5),.09);F(w(20,12),wind(D-w(20,12)),.35);F(w(20,13)+.35,fallw(.7),.18);F(D-.55,rise(.5),.2)
# Musik
drive(0,LS(2)-.1,1.15,150);sneaky(LS(2)-.05,LS(4)-.1,1.25,124);bouncy(LS(4)-.05,w(4,5)+.5,1.15,128);drive(w(4,5)+.52,LS(5)-.1,1,160);sneaky(LS(5)-.05,LS(6)-.1,1.1,118);bouncy(LS(6)-.05,LS(8)-.12,1.15,130)
drive(LS(8)-.06,w(9,6)-.1,1.1,152);sneaky(w(9,6)+.2,LS(12)-.1,1.2,118);soft(LS(12)-.05,LS(14)-.12,AM,1.5,.3);low(LS(14)-.05,LS(15)-.1,DM,1.5);epic(LS(15)-.02,w(17,5)-.02,.75,DM,150)
bouncy(w(17,5)+.25,w(17,12)-.1,1.1,128);soft(w(17,12)-.05,LS(18)-.1,MAJ,1.6,.26);bouncy(LS(18)-.05,LS(20)-.1,1.2,130);sneaky(LS(20)-.05,w(20,6)-.1,1.15,118);drive(w(20,6)-.05,D-.1,1.0,150)
exec(open('audio_z.py').read())
