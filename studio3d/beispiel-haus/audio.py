exec(open('audio_a.py').read())
F=lambda t,x,g:add(fx,t,x,g)
def shrink(g=1):
    t=tt(.7);x=np.sin(2*np.pi*np.cumsum(900*np.exp(-t*4.2)+90)/SR)*np.exp(-t*3)*.7;y=grd(.7)*.35;return (x+y[:len(x)])*g
def growS(d=.9):t=tt(d);return (np.sin(2*np.pi*np.cumsum(120+700*(t/d)**2)/SR)*.6+.25*np.sin(4*np.pi*np.cumsum(120+700*(t/d)**2)/SR))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.15)
def quake(d):t=tt(d);return filt(noise(d),170)*4*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.3)+.5*filt(noise(d),[200,1100],'band')*(.5+.5*np.sin(2*np.pi*13*t))*np.minimum(1,(d-t)/.3)
def sweepS():t=tt(.45);return filt(noise(.45),[1200,6500],'band')*np.sin(np.pi*t/.45)**2
def cricket():return np.concatenate([np.sin(2*np.pi*4300*tt(.022))*np.hanning(len(tt(.022))) if q%2==0 else np.zeros(int(.018*SR)) for q in range(8)])
def SHR(t,g=.34):F(t,shrink(),g);F(t,pop(),g);F(t+.05,thud(),g)
# 0
F(0,boom(1,1),.3);F(0,creak(.8),.16);SHR(w(0,2)+.12,.26);F(w(0,3)-.05,whoosh(.25),.15);F(w(0,7),stampf(),.3);F(w(0,7)+.2,boom(1,1.2),.3)
# 1
F(LS(1)-.08,whoosh(.5),.2);F(w(1,3)-.05,pop(),.2);SHR(w(1,5)+.03,.36);F(w(1,9),stampf(),.45);F(w(1,9)-.05,buzz(.35),.14)
# 2 3
F(LS(2)-.05,boing(1,240),.16);F(w(2,1),pop(),.2);F(w(2,1)+.4,pop(),.2);F(w(2,5)-.1,whoosh(.4),.2);F(w(2,10),stampf(),.25);F(w(2,10),boing(0,360),.16)
F(LE(3),shrink(),.36);F(LE(3)+.02,thud(),.4);F(LE(3)+.12,boing(0,420),.16)
# 4
F(LS(4)-.05,ding(988,1.2),.06);F(w(4,5),ding(1760,1.2),.08);F(w(4,5)+.08,ding(2217,1.2),.06);SHR(w(4,11)+.05,.32)
for k in(13,14,15):F(w(4,k)-.05,stampf(),.34);F(w(4,k)-.03,pop(),.25)
# 5
F(LS(5)-.08,bell(147,4),.26);F(LS(5)-.05,boom(1,1.4),.35);[F(q,sweepS(),.30) for q in np.arange(LS(5)+.1,w(5,7),.46)];F(w(5,7)-.05,whoosh(.25),.15);F(w(5,10),stampf(),.45);F(w(5,10),buzz(.4),.14)
F(LS(6)-.05,boom(1,1.4),.4);F(w(6,3),stampf(),.35);[F(LS(6)+q,tick(1),.2) for q in np.arange(0,1.6,.2)]
# 7 8
F(LS(7),filt(noise(.3),[3000,8000],'band')*np.sin(2*np.pi*3*tt(.3)),.1);[F(LS(7)-.05+q,ding(f,.7),.05) for q,f in((0,1568),(.1,2093))]
X8=w(8,1)+.42;SHR(X8,.34);F(X8+.14,beepv([392,330],.1),.08)
# 9
F(LS(9)-.05,stampf(),.32);[F(q,step(),.24) for q in np.arange(w(9,2),LE(9),.2)];F(w(9,5),beepv([880,1175,1480],.07),.16);F(w(9,5),stampf(),.2)
# 10 11
F(LS(10)-.05,ding(1318,1),.06);F(w(10,4)+.12,filt(noise(.35),[900,5000],'band')*np.sin(2*np.pi*(6+18*tt(.35))*tt(.35))*np.exp(-tt(.35)*5),.5);[F(LE(10)+.02+q,cricket(),.04) for q in(0,.13)]
F(LS(11)+.08,punch(),.6);F(LS(11)+.1,whoosh(.5),.35);F(LS(11)+.12,stampf(),.3);F(LE(11)+.12,boing(0,400),.2)
F(LS(12)-.05,thud(1.2),.45);F(LS(12),filt(noise(.3),[300,2500],'band')*np.exp(-tt(.3)*12),.35);F(w(12,3)-.05,whoosh(.3),.15);F(w(12,6),stampf(),.42);F(w(12,6),beepv([392,311,233],.13),.14)
# 13-15
F(LS(13)-.05,stampf(),.32);F(w(13,2),filt(noise(.6),[1500,7500],'band')*np.exp(-tt(.6)*5),.35);F(w(13,2)+.2,boing(1,260),.2);F(w(13,8),stampf(),.25);[F(q,cricket(),.05) for q in np.arange(w(13,3),LS(16),.55)]
[F(LS(14)-.25+q,step(),.2) for q in(0,.18)];X15=w(15,2)+.38;SHR(X15,.36);F(X15+.16,beepv([349,294],.1),.08)
# 16
z=LS(16)-.1;F(z,bell(131,3),.16);F(z,boom(1,1.4),.4);tktk(z,LS(17)-.6,.5,.2);[F(q,beat(),.45) for q in np.arange(z,w(16,11)-.2,.72)];F(z,wind(w(16,11)-z),.10)
F(w(16,4),boom(1,2),.4);F(w(16,7),stampf(),.28);[F(q,step(),.30) for q in np.arange(w(16,8)-.1,w(16,11)-.1,.26)];F(w(16,8),rise(w(16,11)-w(16,8)),.26)
F(w(16,11)-.05,filt(noise(.5),[1500,7500],'band')*np.exp(-tt(.5)*6),.4);F(w(16,11)-.05,whoosh(.3),.35);F(w(16,11)+.05,punch(),.35);F(w(16,11)+.05,stampf(),.3)
# 17 18
F(LS(17)-.1,ding(1047,1.4),.08);F(LS(17),stampf(),.2);F(w(17,3),wind(1.4),.10);F(w(17,11),whoosh(.3),.12);F(w(17,11)+.3,ding(1318,1.4),.08);F(w(17,11)+.4,ding(1661,1.4),.06)
# 19-21
X19=w(19,2)+.12;SHR(X19,.5);F(X19,boom(1,1.6),.55);F(X19,filt(noise(.3),[700,5000],'band')*np.exp(-tt(.3)*16),.6);F(LS(20)-.1,rise(.3)[::-1],.2);F(LS(20)-.05,ding(330,2.2),.10)
F(w(21,4),buzz(.3),.12);F(w(21,8)-.1,whoosh(.4),.2);F(w(21,8)+.0,stampf(),.5);F(w(21,9)+.02,boom(1,1.4),.35)
for k in(10,13,15):F(w(21,k)-.06,whoosh(.15),.2);SHR(w(21,k)+.14,.30)
# 23
z=LS(23)-.08;F(z,boom(1,1.4),.45);[F(q,sweepS(),.36) for q in np.arange(z+.1,w(23,3)-.1,.36)];[F(z+k*.25,tick(k%2),.3) for k in range(4)];F(w(23,3),wind(w(24,0)-w(23,3)),.07)
[F(q,beat(),.34) for q in np.arange(w(23,3),LS(24)-.1,.95)];F(w(23,6),ding(1318,1.6),.10);F(w(23,7),ding(1568,1.6),.08)
F(w(23,14)-.2,rise(LS(24)-w(23,14)+.9),.18)
# 24
for z,g in((w(24,3)-.02,.30),(w(24,5)-.02,.38)):F(z,growS(.6),g*.8);F(z,thud(1.2),.5);F(z,boom(1,1.2),g);[F(z+k*.06,ding(f,1.4),.05) for k,f in enumerate((784,988,1175))]
z=w(24,6)+.05;F(z,growS(.8),.32);F(z,boom(1.1,2.2),.6);F(z+.2,firew(),.4);F(z+.55,firew(),.28);F(z+.1,cheer(2.2),.14);[F(z+k*.06,ding(f,2),.07) for k,f in enumerate((784,988,1175,1568,1976,2349))];F(z+.3,stampf(),.35)
# 25 26
z=LS(25)-.1;F(z,quake(LE(26)-z+.2),.30);F(w(25,4),boom(1,1.6),.45);[F(w(25,8)+q,pop(),.24) for q in(0,.35,.7)];F(w(25,13),beepv([392,330],.14),.1)
F(LS(26)-.05,ding(880,1.4),.07);z=LE(26)+.03;F(z,growS(.6),.3);F(z,boom(1.1,2),.6);F(z,firew(),.3);F(z,cheer(1.8),.14);[F(z+k*.05,ding(f,1.8),.07) for k,f in enumerate((1047,1319,1568,2093))]
# 27 28
z=w(27,4);F(LS(27)-.05,whoosh(.25),.14);F(z,pop(),.4);F(z,boing(1,300),.25);F(w(27,7),stampf(),.3);F(w(27,7),coin(),.14)
F(LS(28)-.1,whoosh(.4),.16);F(w(28,3),stampf(),.35);F(w(28,3),ding(1175,1.4),.09);F(w(28,4)-.05,boom(1,1.3),.35);z=w(28,6)-.08;F(z,creak(1.5),.22);[F(q,beat(),.45) for q in np.arange(z,D-.2,.7)];F(w(28,9),pop(),.35);F(w(28,9)+.12,pop(),.35);F(w(28,9)+.35,stampf(),.4);F(w(28,9)+.1,ding(622,2),.10)
# Musik
AM=[(45,[57,60,64]),(41,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])]
drive(0,LS(1)-.1,1.1,150);bouncy(LS(1)-.05,LS(4)-.12,1.1,126);sneaky(LS(4)-.05,LS(5)-.12,1.1,122);low(LS(5)-.1,LS(6)-.1,DM,1.0);drive(w(5,4)-.1,LS(6)-.12,.8,140);sneaky(LS(6)-.08,LS(7)-.12,1.2,132)
bouncy(LS(7)-.1,LS(8)+.75,1.05,120);bouncy(LS(9)-.08,LE(10)-.02,1.15,134);drive(LS(11)-.05,LS(12)-.1,1.0,152);soft(LS(12)-.08,LS(13)-.1,AM,1.1,.32);sneaky(LS(13)-.06,LS(16)-.14,1.15,118)
low(LS(16)-.1,LS(17)-.12,DM,1.3);drive(w(16,8)-.05,w(16,11)-.08,.8,156);soft(LS(17)-.1,X19-.03,MAJ,1.25,.36);low(LS(21)-.1,w(21,10)-.08,NT,1.0);sneaky(w(21,5),w(21,10)-.08,.9,120);drive(w(21,10)-.06,LS(22)-.15,.9,150)
soft(LS(22)-.1,LS(23)-.12,AM,1.3,.42);drive(LS(23)-.08,w(23,3)-.08,.9,150);soft(w(23,3),LS(24)-.05,AM,1.45,.45);low(w(23,3),LS(24),[[45,57,60,64],[41,53,57,60],[38,50,57,62],[43,50,55,59]],.7)
epic(w(24,3)-.02,LS(25)-.12,1.0,[[48,55,60,64,67],[53,57,60,65,69]],138);drive(LS(25)-.05,LS(26)-.1,.95,146);soft(LS(26)-.05,LE(26),MAJ,1.2,.3);epic(LE(26)+.03,LS(27)-.05,1.0,MJ,140);bouncy(LS(27)-.05,LS(28)-.12,1.15,128);bouncy(LS(28)-.08,w(28,4)-.08,1.1,122);sneaky(w(28,4)-.05,D-.05,1.2,116)
exec(open('audio_z.py').read())
