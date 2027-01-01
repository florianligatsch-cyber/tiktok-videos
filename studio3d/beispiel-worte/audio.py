exec(open('audio_a.py').read())
F=lambda t,x,g:add(fx,t,x,g)
COST=[];[COST.extend(x[1]+.03 for x in L[l]['words']) for l in (0,1,2,3,4,6,8,9,10,11,12)]
# Zaehler-Klick je Wort, wird gegen Ende hoeher
n=len(COST)
for i,t in enumerate(COST):
    f=900+900*i/n;z=tt(.05);F(t,np.sin(2*np.pi*f*z)*np.exp(-z*90),.10)
def squawk(f=1500):t=tt(.22);return np.sign(np.sin(2*np.pi*(f*t+40*np.sin(2*np.pi*30*t)/30*6)))*np.exp(-t*12)*.4+filt(noise(.22),[2000,7000],'band')*np.exp(-t*18)*.5
def splat():t=tt(.6);return boom(1,.6)+filt(noise(.6),[300,2500],'band')*np.exp(-t*9)*1.1
def fall(d):t=tt(d);return np.sin(2*np.pi*np.cumsum(1500-1150*t/d)/SR)*np.minimum(1,t/.1)*.5
def moan(d=1.1):t=tt(d);f=230+120*np.sin(np.pi*t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)*.8
def scratch():t=tt(.35);return filt(noise(.35),[900,5000],'band')*np.sin(2*np.pi*(6+18*t)*t)*np.exp(-t*5)
good=lambda t,g=.07:[F(t+k*.06,ding(f,1.5),g) for k,f in enumerate((784,988,1175,1568))]
# 0 1
F(0,boom(1,1),.35);F(0,whoosh(.3),.2);z=w(0,4);F(z-.05,boom(1,1.6),.5);F(z-.05,buzz(.5),.18);F(w(0,6)-.05,whoosh(.25),.2);F(w(0,7),stampf(),.35)
F(LS(1)-.05,whoosh(.25),.14);F(w(1,5),ding(1320,.7),.05);F(w(1,8),pop(),.3);F(w(1,8),boing(0,380),.18)
# 2
F(LS(2)-.05,whoosh(.25),.14);[F(LS(2)+.1+k*.12,pop(),.18) for k in range(3)];F(w(2,7)-.05,whoosh(.25),.14);[F(w(2,7)+.05+k*.28,pop(),.2) for k in range(3)];F(w(2,7),pix(w(2,12)-w(2,7),0),.16)
F(w(2,12)-.05,thud(),.5);F(w(2,12),buzz(.3),.12);F(w(2,15),filt(noise(.5),[1500,4500],'band')*np.sin(2*np.pi*3*tt(.5)),.10)
# 3
for k in range(3):F(w(3,3)+k*.12,ding((988,1245,1480)[k],1.2),.09)
F(w(3,5)-.05,ding(660,1.8),.08);F(w(3,7)-.05,boom(1,1.3),.3);F(w(3,7)+.3,stampf(),.35);F(w(3,7)+.3,bell(147,2),.12)
# 4 5
F(LS(4)-.05,stampf(),.32);[F(w(4,3)+k*.11,tick(k%2),.16) for k in range(14)];F(w(4,3)+1,boing(1,260),.12);F(LS(5)-.03,ding(1760,1),.09);F(w(5,2)-.05,pop(),.3);F(w(5,2),moan(1),.16)
# 6 Wal
F(LS(6)-.05,fall(LE(6)+.16-LS(6)),.16);F(LS(6),moan(1.2),.14);z=LE(6)+.24;F(z,splat(),.75);F(z,thud(1.3),.6);F(z+.12,boing(0,300),.25);F(z+.3,moan(.8),.12)
# 7 Otto: KEIN Klick (Spur)
F(LS(7)-.3,whoosh(.25),.16);F(LS(7)-.2,boing(1,200),.15);F(LS(7)+.05,ding(1318,1),.05)
# 8 9 10
F(LS(8)-.05,stampf(),.32);F(w(8,3)-.15,whoosh(.3),.2);F(w(8,3),squawk(),.30);F(w(8,3)+.05,pop(),.25)
for k in range(5):F(w(9,k)-.02,squawk(1700),.10);F(w(9,k)+.15,thud(1,.3),.45);F(w(9,k)+.02,coin(),.07)
F(LS(10)-.05,scratch(),.35);F(w(10,1)-.1,stampf(),.14);F(w(10,4),coin(.7),.10)
# 11 12
F(LS(11)-.08,ding(523,2.4),.10);F(LS(11),wind(4.5),.07);F(w(11,5),ding(784,1.8),.08);F(w(11,8),whoosh(.25),.10);F(w(11,14)-.05,boom(1,1.3),.25);F(w(11,17)-.1,stampf(),.35);F(w(11,17)-.1,ding(392,2),.1)
[F(q,step(),.24) for q in np.arange(LS(12),LS(12)+1,.25)];F(w(12,3),filt(noise(.7),[400,2200],'band')*np.sin(np.pi*tt(.7)/.7),.16);F(w(12,6),boom(1,1.2),.4)
[F(q,beat(),.4) for q in np.arange(LS(12)+.3,LE(12),.7)]
# Gefahr
z=LE(12)+.08;F(z,rumble(LE(13)+.5-z),.45);F(z,moan(1.1),.22);F(z,buzz(.25),.2);F(z+.3,buzz(.25),.2);F(LS(13)-.05,rise(LE(13)-LS(13)+.35),.32);F(w(13,1),whoosh(.3),.2)
Z=LE(13);F(Z+.05,whoosh(.5),.5);F(Z+.25,punch(),.5);F(Z+.42,boom(1.1,1.8),.6);F(Z+.5,crumble(.8),.3)
F(Z+1.15,tt(1.5)*0+np.sin(2*np.pi*5200*tt(1.5))*np.exp(-tt(1.5)*2.2),.05);[F(Z+1.2+k*.75,beat(),.5) for k in range(2)];F(Z+1.37,stampf(),.25)
# 14-16
F(LS(14)-.05,boom(1,1.2),.3);good(LS(14),.09);F(LS(14),cheer(1),.05)
F(w(15,2)-.02,coin(),.22);F(w(15,2),ding(1568,1.4),.10);F(w(15,7)-.02,coin(1.12),.2);z=w(15,13);F(z,stampf(),.2);good(z+.1,.08);F(z+.15,cheer(1.8),.10);F(z+.2,firew(),.16)
F(LS(16)-.1,rew(.55),.28);F(w(16,6),ding(1318,1.5),.1);F(w(16,6),stampf(),.25)
# 17-20
F(LS(17)-.05,whoosh(.2),.1);[F(LS(17)+.5+k*.15,ding((988,1245,1480)[k],1.1),.07) for k in range(3)];[F(q,beat(),.35) for q in np.arange(LS(18)-.1,w(18,2)-.2,.62)]
z=w(18,2)-.05;F(z,scratch(),.6);F(z+.3,stampf(),.35);F(z+.3,boing(0,420),.2);F(LS(19)-.02,boing(1,300),.16);F(w(19,1),beepv([392,330,262],.11),.13)
F(LS(20)-.06,filt(noise(.2),[1500,8000],'band')*np.exp(-tt(.2)*9),.5);F(LS(20),cheer(1.8),.12);z=w(20,2);F(z+.25,stampf(),.32);good(z,.07)
# 21 22
F(LS(21)-.08,whoosh(.3),.16);F(w(21,1),stampf(),.35);F(w(21,2),pop(),.22);F(w(21,6),coin(),.18);F(w(21,6),stampf(),.25);F(w(21,7),pop(),.25);F(w(21,7)+.3,stampf(),.3);F(w(21,7),ding(1175,1.5),.08)
F(LS(22)-.05,boing(1,240),.15);F(w(22,3),pop(),.35);F(w(22,3)+.3,pop(),.3);F(LE(22)+.1,ding(1568,1.2),.1);F(LE(22)+.2,ding(2093,1.4),.08)
# Musik
drive(0,LS(2)-.1,1.15,150);bouncy(LS(2)-.05,LS(3)-.12,1.1,128);soft(LS(3)-.06,w(3,7)-.1,MAJ,1.2,.3);low(w(3,7)-.1,LS(4)-.1,DM,1.1)
bouncy(LS(4)-.06,LS(6)-.1,1.15,126);drive(LS(6)-.06,LE(6)+.18,1.0,156);bouncy(LS(7)-.3,LS(9)-.1,1.1,126);drive(LS(9)-.05,LS(10)-.1,1.0,150);sneaky(LS(10)-.05,LS(11)-.12,1.15,120)
soft(LS(11)-.06,LS(12)-.1,[(45,[57,60,64]),(41,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])],1.35,.42);low(LS(12)-.1,LE(12)+.05,NT,1.1);epic(LE(12)+.08,LE(13)+.45,1.0,DM,160)
soft(LS(14)-.03,LS(15)-.05,MAJ,1.3,.22);bouncy(LS(15)-.05,w(15,13)-.05,1.05,128);epic(w(15,13)-.02,LS(16)-.12,.9,MJ,140);sneaky(LS(16)-.05,LS(17)-.1,1.15,120)
soft(LS(17)-.06,w(18,2)-.1,MAJ,1.35,.34);bouncy(LS(19)-.05,LS(20)-.1,1.05,126);epic(LS(20)-.08,LS(21)-.1,.8,MJ,138);bouncy(LS(21)-.08,LS(22)-.1,1.15,126);sneaky(LS(22)-.06,D-.15,1.2,120)
exec(open('audio_z.py').read())
