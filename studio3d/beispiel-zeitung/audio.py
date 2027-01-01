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
good=lambda t,g=.07:[F(t+k*.06,ding(f,1.5),g) for k,f in enumerate((784,988,1175,1568))]
# 0 1
F(0,boom(1,1.1),.35);F(0,rustle(.5),.35);F(w(0,4)-.05,whoosh(.25),.18);F(w(0,4)+.1,rustle(.3),.2);F(w(0,7)-.05,rise(.3),.14);F(w(0,8),stampf(),.42);F(w(0,8),boom(1,1.4),.4);F(w(0,8),pix(.8,0),.12)
F(LS(1)-.05,rustle(.3),.2);F(w(1,4),stampf(),.34);F(w(1,4),bell(147,2.5),.12)
# 2 3
for i in range(4):F(LS(2)+.1+i*.28+.34,thud(1,.3),.42);F(LS(2)+.1+i*.28,whoosh(.25),.12)
F(w(2,8),stampf(),.26);F(w(2,9)-.05,rustle(.35),.28);z=w(2,15)-.08;F(z,rip(),.45);F(z+.05,boing(1,280),.25);F(z+.1,whistle(.6),.10)
for i in range(4):F(LS(3)+i*.25,shutter(),.30)
# 4
F(LS(4)-.05,whoosh(.25),.12);z=w(4,4);F(z,bell(147,3),.25);F(z,stampf(),.25);tktk(LS(4),LS(5)-.1,.25,.14);[F(w(4,5)+.05+k*.22,pop(),.18) for k in range(3)]
# 5 6
F(LS(5)-.05,stampf(),.32);F(w(5,2)-.05,pop(),.35);F(w(5,2)-.02,thud(.8,.3),.3);F(w(5,2),boing(1,220),.16);[F(w(5,3)+k*.35,boing(1,200),.07) for k in range(3)];F(w(5,7),ding(1760,1.2),.08);F(w(5,7)+.08,ding(2217,1.2),.06)
Z=LE(5)+.08;F(Z,whistle(.9),.14);[F(Z+k*.2,thud(1,.25),.4) for k in range(5)];F(Z,rumble(1.1),.25);z=LE(5)+1.0;F(z,punch(),.5);F(z,boom(1,1.4),.5);F(z,crumble(.8),.35);F(z+.15,ding(520,.8),.08);F(z+.25,ding(410,.8),.07)
F(w(6,1),stampf(),.26);F(w(6,1),beepv([392,311,233],.13),.12)
# 7 8
F(LS(7)-.05,stampf(),.32);F(w(7,4)-.05,whoosh(.25),.14);F(w(7,6),thud(),.45);F(w(7,6),knock(),.35);z=w(7,7)+.32;F(z+.4,boing(1,170),.14);F(z+.6,whoosh(.4),.14);F(z+.2,whistle(.8),.06)
F(LS(8)-.05,knock(),.3);F(w(8,3)-.05,stampf(),.42);z=w(8,6)-.05;F(z,rumble(LE(8)-z+.25),.25);F(z,rise(LE(8)-z+.2),.24);z=LE(8)+.1;F(z,launch(2.2),.34);F(z,boom(1.1,2),.55);F(z+.25,whoosh(.5),.25);F(z+.35,stampf(),.28);F(z+.75,thud(),.4)
# 9 10 11
[F(q,step(),.28) for q in np.arange(LS(9),LE(9),.19)];[F(LS(9)+k*.45,rustle(.45),.22) for k in range(5)];F(w(9,7),boom(1,1.2),.3)
F(LS(10)-.05,rustle(.2),.12);F(w(10,1),stampf(),.34);F(w(10,5)-.05,whoosh(.5),.14);F(w(10,5),ding(392,2.4),.10);F(w(10,5)+.5,stampf(),.22);z=w(10,10)-.05;F(z,bell(147,2.5),.22);tktk(z,LS(11)-.1,.25,.28);[F(q,step(),.26) for q in np.arange(z,LS(11)-.1,.19)];[F(q,beat(),.4) for q in np.arange(z,LS(12)-.2,.6)]
z=LS(11)-.04;F(z,punch(),.65);F(z,crumble(.6),.3);F(z,stampf(),.3);F(w(11,4),boom(1,1.5),.35);F(LE(11)+.1,creak(.75),.22)
# 12-15
z=LS(12)+.08;F(z,ding(1047,1.4),.09);F(z,ding(1318,1.4),.07);F(z+.1,stampf(),.26);F(LS(13),boing(0,360),.16);F(LS(14)-.05,rustle(.25),.16);F(w(14,3),ding(880,1),.06)
z=LE(14)+.06;F(z,rustle(.6),.4);F(z+.05,rise(.6),.18);z=w(15,2);F(z,stampf(),.34);F(z,ding(1175,1.6),.09);F(z+.07,ding(1568,1.6),.07);F(z+.1,slurp(),.18);[F(LE(15)+.02+q,cricket(),.05) for q in(0,.15)]
# 16
good(w(16,1),.07);[F(q,typew(),.28) for q in np.arange(w(16,2),w(16,8)-.1,.105)];F(w(16,8)-.12,ding(2093,1.2),.10);[F(w(16,8)+k*.15,rustle(.25),.14) for k in range(3)];F(w(16,13),stampf(),.3);good(w(16,13),.05)
# 17
F(LS(17)-.1,rew(.5),.24);z=w(17,10);F(z-.5,creak(.5),.2);F(z,pop(),.5);F(z,rip(),.35);F(z+.03,boing(1,300),.22);F(z,stampf(),.25);[F(q,step(),.26) for q in np.arange(w(17,11),w(17,15),.19)];F(w(17,15),beepv([392,330],.13),.09);F(w(17,15)+.05,pop(),.18);F(w(17,15)+.9,pop(),.22)
# 18
z=w(18,2)-.05;F(LS(18)-.1,wind(w(18,6)-LS(18)),.15);F(z,bell(131,4),.38);F(z,boom(1,1.6),.4);F(w(18,5),stampf(),.38);F(w(18,5)+.1,rustle(.5),.14)
z=w(18,6);F(z,ding(1047,2),.09);F(z+.08,ding(1319,2),.08);F(z+.16,ding(1568,2),.08);F(z+.35,splash(),.22);[F(z+.2+k*.5,cricket(),.05) for k in range(2)]
# 19 20
z=w(19,5)-.02;F(LS(19)-.05,ding(988,1.2),.06);F(z-.4,whoosh(.4),.22);F(z,thud(),.4);F(z,rustle(.3),.28);z=w(19,10);F(z-.3,rustle(.35),.3);F(z,stampf(),.4);F(z,boom(1,1.3),.3)
F(LS(20)-.05,rustle(.2),.14);F(w(20,3),pop(),.25);F(w(20,8)-.1,stampf(),.3);F(w(20,8)-.1,ding(1175,1.5),.08);z=w(20,9)-.05;F(z,boom(1,1.3),.35);[F(q,beat(),.42) for q in np.arange(z+.2,D-.3,.7)];F(w(20,12)+.25,stampf(),.4);F(w(20,12)+.2,bell(147,2),.22)
# Musik
AM=[(45,[57,60,64]),(41,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])]
drive(0,LS(2)-.1,1.15,148);bouncy(LS(2)-.05,LS(4)-.12,1.15,126);sneaky(LS(4)-.05,LS(5)-.1,1.2,124);bouncy(LS(5)-.06,LE(5)+.05,1.15,128);drive(LE(5)+.08,LE(5)+1.0,1.1,160);soft(LS(6)-.05,LS(7)-.1,AM,1.1,.3)
sneaky(LS(7)-.06,LS(8)-.1,1.2,122);drive(LS(8)-.06,LE(8)+.08,1.05,152);epic(LE(8)+.1,LS(9)-.1,.95,DM,156);drive(LS(9)-.06,LS(10)-.1,1.15,160);sneaky(LS(10)-.06,w(10,10)-.1,1.2,116);drive(w(10,10)-.08,LS(11)-.05,1.1,160);low(w(11,2)-.05,LS(12)-.05,DM,1.4)
bouncy(LS(12)+.1,LS(14)-.1,.95,118);sneaky(LS(14)-.06,LE(14),1.0,120);soft(LS(15)-.05,LE(15),MAJ,1.2,.3);bouncy(LS(16)-.05,LS(17)-.12,1.1,126);drive(LS(17)-.06,w(17,10)-.05,.95,146);bouncy(w(17,10)+.25,LS(18)-.15,1.05,132);low(LS(18)-.05,w(18,6)-.1,DM,1.2)
soft(w(18,6)-.05,LS(19)-.1,MAJ,1.5,.24);bouncy(LS(19)-.06,LS(20)-.08,1.15,128);bouncy(LS(20)-.05,w(20,9)-.1,1.1,124);sneaky(w(20,9)-.05,D-.1,1.25,116)
exec(open('audio_z.py').read())
