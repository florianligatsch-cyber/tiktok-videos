import json,glob,re,difflib,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=48000
D=glob.glob('/tmp/claude-tool-results/*/')[0]
TR={'z':'c03b0267','f':'dc4e437b','i':'6da9758f','s':'ab2dbdea','r':'41163945','k':'2a875b78'}
S={}
S['z']="""Du bist im Supermarkt eingeschlossen.|Und draußen stehen Zombies.|Du hast drei Dinge:|eine Taschenlampe,|eine Gurke|und vier Prozent Akku.|Minute eins.|Sie drücken gegen die Scheibe.|Die Scheibe bekommt Risse.|Du schiebst alle Einkaufswagen vor die Tür.|Es hält.|Noch.|Minute fünf.|Hinter dir knackt es.|In Gang drei steht einer.|Er kommt näher.|Du wirfst die Gurke.|Er fängt sie.|Und beißt rein.|Moment mal.|Zombies essen Gurken?|Du gibst ihm eine Tomate.|Er lächelt.|Du gibst ihm Brokkoli.|Er weint vor Glück.|Da verstehst du es.|Die wollten nie dein Gehirn.|Die wollten Gemüse.|Und keiner hat sie je gefragt.|Also machst du die Tür auf.|Zweihundert Zombies stürmen rein.|Direkt an dir vorbei.|In die Gemüseabteilung.|Tag dreißig.|Du bist jetzt Filialleiter.|Deine Kunden sind tot, aber sehr höflich.|Nur einer steht noch draußen und starrt dich an.|Er mag kein Gemüse.|Hättest du die Tür aufgemacht?"""
S['f']="""Stoppt die Hochzeit!|Denn die Braut hat ein Geheimnis.|Das ist Ava, die Avocado.|Heute heiratet sie Kiwi Kevin.|Alle sind da.|Sogar die Zwiebel,|und die weint schon seit gestern.|Der Pfarrer fragt, ob jemand etwas dagegen hat.|Da fliegt die Tür auf.|Es ist Ben, die Banane.|Ihr Ex.|@f_ben:Ben:Kevin! Frag sie, was sie in sich trägt!|Alle drehen sich um.|Ava wird noch grüner als sonst.|@f_kev1:Kevin:Ava? Was meint er damit?|@f_ava1:Ava:Ich wollte es dir sagen. Ich habe einen Kern.|Die Trauben fallen in Ohnmacht.|Alle auf einmal.|Kevin geht einen Schritt zurück.|Er schaut auf den Boden.|Dann nimmt er ihre Hand.|@f_kev2:Kevin:Ava, ich habe ungefähr fünfhundert. Ich hab mich nur nie getraut, es dir zu sagen.|Stille.|Dann weint die ganze Kirche.|Und die Zwiebel weint sowieso.|@f_ava2:Ava:Ja, ich will!|Und Ben?|Der rutscht auf seiner eigenen Schale aus.|Und landet genau in den Armen der Ananas.|Die beiden heiraten im Juni.|Ein Jahr später steht ein kleiner Topf auf der Fensterbank.|Und daraus wächst ein winziges, grünes Blatt.|Bist du Team Kevin oder Team Ben?"""
S['i']="""Jede Nacht um drei Uhr zwölf verschwindet ein Schuh von meiner Terrasse.|Also habe ich eine Kamera aufgehängt.|Nacht eins.|Nichts.|Nur Schnee.|Und dann ist der Schuh weg.|Nacht zwei.|Ich lege einen Keks daneben.|Der Keks bleibt liegen.|Der Schuh ist weg.|Nacht drei.|Da!|Zwei leuchtende Augen hinter der Mülltonne.|Nacht vier.|Jetzt sehe ich ihn.|Es ist ein Igel.|Ein winziger Igel zieht meinen riesigen Winterstiefel durch den Schnee.|Er rutscht aus.|Er steht auf.|Er zieht weiter.|Nacht fünf.|Ich folge der Spur bis hinter den Schuppen.|Und da stehen sie.|Alle meine Schuhe, ordentlich in einer Reihe.|Und in jedem Schuh schläft jemand.|Eine Maus.|Ein Frosch.|Zwei Spatzen.|Und im Winterstiefel drei Igelbabys.|Er hat keine Schuhe geklaut.|Er hat ein Hotel gebaut.|Nacht sechs.|Ich stelle alle Schuhe raus, die ich noch habe.|Am nächsten Morgen liegt etwas vor meiner Tür.|Eine einzige Haselnuss.|Ich glaube, das war die Miete.|Welchen Schuh hättest du gegeben?"""
S['s']="""Dieser kleine Roboter wartet seit neuntausend Tagen.|Tag eins.|Die Menschen verlassen die Raumstation.|Sie sagen: Bibo, wir sind gleich zurück.|Tag zwei.|Bibo deckt den Tisch.|Für sechs Personen.|Tag hundert.|Das Essen ist kalt.|Bibo deckt trotzdem neu.|Tag tausend.|Die Lampen gehen aus.|Eine nach der anderen.|Bibo hat noch einen letzten Akku.|Er kann sich selbst retten.|Oder das Licht im Fenster.|Damit sie den Weg finden.|Bibo wählt das Licht.|Drei Prozent.|Zwei Prozent.|Ein Prozent.|Dann ist es still.|Tag neuntausend.|Irgendwo da draußen ist ein Schiff verloren.|Kein Funk.|Keine Karte.|Nur Dunkelheit.|Und ein winziges Licht.|Die Tür geht auf.|Eine Frau steht da.|In der Hand hält sie eine alte Kinderzeichnung.|Sie war sechs, als sie ging.|Sie steckt ihren eigenen Akku in seine Brust.|Ein Prozent.|Zwei Prozent.|Drei.|@s_bibo:Bibo:Ihr seid spät. Das Essen ist fertig.|Hättest du auch das Licht gewählt?"""
S['r']="""Du bist Nachtwächter in einer Roboterfabrik.|Es gibt fünf Regeln.|Brich keine davon.|Regel eins.|In Halle A stehen sieben Roboter.|Zähl sie jede Stunde.|Es müssen immer sieben sein.|Regel zwei.|Wenn einer den Kopf dreht, schau nicht hin.|Geh einfach weiter.|Regel drei.|Um drei Uhr klingelt das Telefon.|Geh nicht ran.|Es gibt hier kein Telefon.|Regel vier.|Wenn du acht Roboter zählst,|mach sofort das Licht aus.|Und bleib ganz still stehen.|Ein Uhr.|Du zählst.|Sieben.|Alles gut.|Zwei Uhr.|Sieben.|Aber einer hat den Kopf gedreht.|Du gehst weiter.|Drei Uhr.|Ein Telefon klingelt.|Du gehst nicht ran.|Vier Uhr.|Du zählst.|Sieben.|Acht.|Licht aus.|Du stehst still.|Ganz still.|Viel zu still.|Du merkst, dass du gar nicht atmest.|Da fällt dein Blick auf das Blatt mit den Regeln.|Auf der Rückseite steht Regel fünf.|Wenn du das liest, geh zurück an deinen Platz, Nummer acht.|Hast du es vorher gemerkt?"""
S['k']="""Nach elf Jahren wird der Toaster ersetzt.|Und er erfährt es als Letzter.|Das ist Tobi.|Jeden Morgen macht er Toast.|Nie hat er sich beschwert.|Na ja, manchmal qualmt er ein bisschen.|Doch heute steht ein Karton in der Küche.|Groß.|Glänzend.|Neu.|Und darin ist Frida, die Heißluftfritteuse.|@k_fr1:Frida:Hallo zusammen! Ich kann backen, grillen und rösten. Und ihr so?|Die Mikrowelle dreht durch.|Der Wasserkocher kocht vor Wut.|Nur Tobi ist ganz leise.|@k_tobi:Tobi:Ich kann nur Toast.|In der Nacht packt er sein Kabel und schiebt sich zur Kante.|Da hört er ein leises Weinen.|Es ist Frida.|@k_fr2:Frida:Ich habe hundert Programme. Aber keiner hat mich je gefragt, wie es mir geht.|Tobi rückt ein Stück näher.|Dann macht er das Einzige, was er kann.|Er macht ihr einen Toast.|Goldbraun.|Mit einem kleinen Herz in der Mitte.|Am nächsten Morgen soll Tobi in den Müll.|Der Mensch drückt auf Frida.|Nichts.|Er drückt nochmal.|Auf dem Display steht nur ein Satz.|Nicht ohne Tobi.|Seitdem stehen die beiden nebeneinander.|Er macht Toast.|Sie macht alles andere.|Und die Mikrowelle erzählt es jedem.|Welches Gerät würdest du niemals hergeben?"""
GAP={'z':{1:.3,5:.3,11:.6,13:.3,18:.7,20:.5,24:.5,32:.5,35:.4,36:.3,37:.5},'f':{0:.2,10:.2,11:.2,15:.7,22:.8,25:.5,29:.4},'i':{},'s':{21:.8,27:.5,35:.7,36:.7},'r':{32:.6,36:.3,40:.8},'k':{1:.2,15:.4,30:.6}}
norm=lambda w:re.sub(r'[^a-zäöüß0-9]','',w.lower())
rng=np.random.default_rng(3)
def rd(n):
    r,x=wavfile.read(f'a/{n}.wav');x=x.astype(float)/32768;return x
def trim(x):
    e=np.where(np.abs(x)>.012)[0];return x[max(0,e[0]-1500):e[-1]+4000]
def fade(x,n=300):
    x=x.copy();n=min(n,len(x)//2);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);return x
def lvl(x):
    a=np.abs(x);return x*(.13/np.sqrt(np.mean(x[a>.02]**2)))
def lp(x,f):return sosfilt(butter(2,f,fs=SR,output='sos'),x)
def hp(x,f):return sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
# ---- SFX
def T(d):return np.arange(int(d*SR))/SR
def sfx(k):
    if k=='thud':t=T(.5);return np.sin(2*np.pi*(55*t+20*(1-np.exp(-t*18))))*np.exp(-t*9)*.9
    if k=='pop':t=T(.12);return np.sin(2*np.pi*(420*t+1800*t*t))*np.exp(-t*30)*.4
    if k=='whoosh':t=T(.5);return hp(lp(rng.normal(size=len(t)),1800),300)*np.sin(np.pi*t/.5)**2*.35
    if k=='crack':t=T(.35);return hp(rng.normal(size=len(t)),2500)*np.exp(-t*22)*(rng.random(len(t))>.7)*.5
    if k=='crunch':t=T(.4);return lp(hp(rng.normal(size=len(t)),700),4500)*np.exp(-((t*9)%1)*6)*np.exp(-t*4)*.4
    if k=='ding':t=T(1.4);return sum(np.sin(2*np.pi*f*t)*a for f,a in[(1318,.5),(2637,.25),(3951,.1)])*np.exp(-t*3.5)*.4
    if k=='beep':t=T(.14);return np.sin(2*np.pi*980*t)*np.minimum(1,(.14-t)*60)*.25
    if k=='low':t=T(.3);return np.sin(2*np.pi*330*t)*np.exp(-t*8)*.35
    if k=='ring':t=T(1.0);return (np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*(np.sin(2*np.pi*22*t)>0)*.13*np.minimum(1,(1-t)*20)
    if k=='boom':t=T(2.2);return (np.sin(2*np.pi*(38*t+12*(1-np.exp(-t*6))))*np.exp(-t*1.8)+lp(rng.normal(size=len(t)),200)*np.exp(-t*3)*.8)*.8
    if k=='sting':t=T(1.6);return sum(np.sign(np.sin(2*np.pi*f*t))*.12 for f in(147,175,208,294))*np.exp(-t*2.2)*.8
    if k=='off':t=T(.25);return lp(rng.normal(size=len(t)),900)*np.exp(-t*30)*.9
    if k=='toast':t=T(.6);return (np.sin(2*np.pi*220*t*(1+t))*np.exp(-t*16)+np.sin(2*np.pi*1760*t)*np.exp(-t*9)*.4)*.5
    if k=='squeak':t=T(.25);return np.sin(2*np.pi*(1500*t+2500*t*t))*np.exp(-t*10)*.2
    if k=='boo':t=T(.8);return np.sin(2*np.pi*(300*t-90*t*t)+3*np.sin(2*np.pi*6*t))*np.exp(-t*3)*.25
# (sfx, line, offset)
FX={'z':[('thud',0,0),('thud',1,.2),('thud',1,.7),('pop',3,0),('pop',4,0),('beep',5,0),('thud',7,.2),('thud',7,.7),('thud',7,1.2),('crack',8,.3),('crack',8,.8),('whoosh',9,.3),('thud',9,1.6),('crack',13,.5),('sting',14,.1),('thud',15,.1),('thud',15,.6),('whoosh',16,.1),('pop',17,.1),('crunch',18,.2),('crunch',18,.7),('pop',21,.4),('ding',22,0),('pop',23,.4),('ding',24,0),('ding',25,.2),('whoosh',29,.4),('thud',30,0),('thud',30,.3),('thud',30,.6),('whoosh',31,0),('crunch',32,.2),('crunch',32,.7),('ding',34,.2),('sting',36,.4),('boom',37,.9)],
'f':[('sting',0,0),('pop',2,.2),('pop',3,.2),('boo',6,.2),('thud',8,.3),('whoosh',8,.1),('sting',9,.1),('whoosh',12,0),('pop',13,.3),('thud',15,3.6),('thud',16,1.0),('thud',16,1.25),('thud',16,1.5),('low',18,.4),('ding',20,.5),('boo',23,.2),('ding',25,.4),('squeak',27,.6),('whoosh',27,.8),('pop',28,.8),('ding',29,.3),('pop',31,1),('ding',31,1.6)],
'i':[('beep',0,0),('beep',2,0),('off',5,.2),('beep',6,0),('pop',7,.8),('off',9,.2),('beep',10,0),('sting',11,0),('beep',13,0),('ding',15,.1),('squeak',16,1),('squeak',16,2.4),('thud',17,.4),('pop',18,.3),('squeak',19,.3),('beep',20,0),('ding',22,.3),('pop',25,0),('pop',26,0),('pop',27,0),('ding',28,.9),('ding',30,.6),('beep',31,0),('pop',32,.4),('pop',32,.8),('pop',32,1.2),('ding',34,.2),('ding',35,.6)],
's':[('beep',0,0),('whoosh',2,.3),('pop',5,.5),('pop',6,.2),('low',7,0),('off',11,.3),('off',11,.9),('off',12,.3),('off',12,.9),('beep',13,.4),('ding',17,.4),('low',18,0),('low',19,0),('low',20,0),('boom',21,.1),('whoosh',23,.3),('ding',27,.3),('whoosh',28,.2),('pop',32,1.5),('beep',33,0),('beep',34,0),('ding',35,0),('ding',36,1.2)],
'r':[('boom',0,0),('low',3,0),('low',7,0),('low',10,0),('ring',11,.8),('low',14,0),('beep',18,0),('beep',22,0),('sting',24,.2),('beep',26,0),('ring',27,0),('ring',28,0),('beep',29,0),('boom',32,0),('off',33,.1),('boom',37,.5),('whoosh',38,.2),('sting',40,2.0),('boom',40,2.4)],
'k':[('sting',0,.2),('ding',2,0),('toast',3,.8),('boo',5,.5),('thud',6,.6),('ding',8,0),('ding',9,0),('whoosh',10,0),('pop',10,.7),('squeak',12,.4),('boo',13,.2),('low',14,.3),('whoosh',16,1.2),('boo',17,.4),('squeak',20,.4),('toast',22,.6),('ding',24,.4),('thud',25,.3),('beep',26,.6),('low',27,0),('beep',28,.4),('ding',30,.1),('toast',32,.3),('pop',33,.3)]}
def music(k,L,lines):
    n=int(L*SR);out=np.zeros(n)
    cfg={'z':([[45,52,57],[41,48,57],[43,50,55],[40,47,56]],112,'pluck'),'f':([[48,55,64],[43,55,59],[45,52,60],[41,53,57]],96,'pluck'),'i':([[45,52,60],[41,48,57],[48,55,64],[43,50,59]],76,'soft'),'s':([[41,48,60],[43,50,59],[45,52,60],[36,48,55]],60,'soft'),'r':([[33,45,52],[33,45,51],[32,44,51],[33,45,52]],60,'dark'),'k':([[48,55,64],[50,57,65],[43,55,62],[48,55,64]],108,'pluck')}[k]
    ch,bpm,mode=cfg;b=60/bpm;bar=4*b;hz=lambda m:440*2**((m-69)/12)
    i=0
    while i*bar<L:
        c=ch[i%4];t=T(bar+.6);env=np.minimum(1,t/.5)*np.minimum(1,(bar+.6-t)/.6)
        x=sum(np.sin(2*np.pi*hz(m)*t+np.sin(2*np.pi*.3*t)*.4)+.3*np.sin(4*np.pi*hz(m)*t) for m in c)*env*.05
        if mode=='dark':x=x*1.3+lp(rng.normal(size=len(t)),160)*env*.12
        s=int(i*bar*SR);e=min(n,s+len(x));out[s:e]+=x[:e-s]
        if mode!='dark':
            pat=[0,1,2,1,0,2,1,2] if mode=='pluck' else [0,2,1,2]
            for j,q in enumerate(pat):
                t=T(.9);y=np.sin(2*np.pi*hz(c[q]+12)*t)*np.exp(-t*(7 if mode=='pluck' else 3.2))*.07
                y+=np.sin(4*np.pi*hz(c[q]+12)*t)*np.exp(-t*11)*.025
                s=int((i*bar+j*bar/len(pat))*SR);e=min(n,s+len(y))
                if e>s:out[s:e]+=y[:e-s]
        else:
            for j in(0,.35):
                t=T(.4);y=np.sin(2*np.pi*48*t)*np.exp(-t*12)*.3;s=int((i*bar+j)*SR);e=min(n,s+len(y))
                if e>s:out[s:e]+=y[:e-s]
        i+=1
    return out
for k in S:
    j=json.load(open(glob.glob(D+f'*{TR[k]}.txt')[0]));tw=j['words'];src=lvl(rd(k+'_n'))
    raw=S[k].split('|');W=[]
    for li,l in enumerate(raw):
        if l[0]!='@':W+=[(li,w) for w in l.split()]
    A=[norm(w) for _,w in W];B=[norm(w['text']) for w in tw]
    st=[None]*len(A);en=[None]*len(A)
    for op,a0,a1,b0,b1 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if a1==a0:continue
        if op=='equal' or (op=='replace' and a1-a0==b1-b0):
            for q in range(a1-a0):st[a0+q]=tw[b0+q]['start_ms']/1e3;en[a0+q]=tw[b0+q]['end_ms']/1e3
        else:
            s=tw[b0]['start_ms']/1e3 if b1>b0 else tw[b0-1]['end_ms']/1e3
            e=tw[b1-1]['end_ms']/1e3 if b1>b0 else (tw[b0]['start_ms']/1e3 if b0<len(tw) else s+.4)
            for q in range(a1-a0):st[a0+q]=s+(e-s)*q/(a1-a0);en[a0+q]=s+(e-s)*(q+1)/(a1-a0)
    env=np.convolve(np.abs(src),np.ones(480)/480,'same')
    # line boundaries in narrator time: quietest point between last/first word
    nl=[i for i,l in enumerate(raw) if l[0]!='@'];cut={}
    for a,b in zip(nl,nl[1:]):
        ea=max(en[q] for q in range(len(W)) if W[q][0]==a);sb=min(st[q] for q in range(len(W)) if W[q][0]==b)
        lo=int(max(0,min(ea,sb)-.12)*SR);hi=int((max(ea,sb)+.12)*SR);cut[a]=lo+int(np.argmin(env[lo:hi]))
    out=[];pos=.0;lines=[];buf=[];prev=0
    for i,l in enumerate(raw):
        if l[0]=='@':
            f,who,txt=l[1:].split(':',2);x=fade(lvl(trim(rd(f))))
            if f=='s_bibo':
                m=T(len(x)/SR)[:len(x)];x=.65*x+.5*x*np.sin(2*np.pi*70*m)
            pos+=.12;d=len(x)/SR;ws=txt.split();tot=sum(len(w)+2 for w in ws);c=pos+.03;wl=[]
            for w in ws:e=c+(d-.1)*(len(w)+2)/tot;wl.append([w,c,e]);c=e
        else:
            who='';txt=l;a=prev;b=cut.get(i,len(src));prev=b;x=fade(src[a:b],120);d=len(x)/SR
            wl=[[W[q][1],pos+st[q]-a/SR,pos+en[q]-a/SR] for q in range(len(W)) if W[q][0]==i]
        lines.append(dict(who=who,text=txt,s=round(wl[0][1],3),e=round(wl[-1][2],3),w=[[w,round(max(0,a),3),round(b,3)] for w,a,b in wl]))
        buf.append((pos,x));pos+=d+GAP[k].get(i,0)+(.15 if who else 0)
    L=max(pos+1.0,62.5);L=np.ceil(L*30)/30
    v=np.zeros(int(L*SR)+SR)
    for p,x in buf:s=int(p*SR);v[s:s+len(x)]+=x
    v=v[:int(L*SR)];m=music(k,L,lines)[:len(v)];g=np.convolve(np.abs(v)[::480],np.ones(40)/40,'same');g=np.interp(np.arange(len(v)),np.arange(len(g))*480,g)
    if k=='s':
        a=int(lines[21]['s']*SR);b=int(lines[27]['s']*SR);m[a:b]*=.25
    if k=='r':
        a=int(lines[33]['s']*SR);b=int(lines[37]['e']*SR);m[a:b]*=.15
    m*=.8/(1+g*9);fxs=np.zeros(len(v))
    for n,i,o in FX[k]:
        x=sfx(n);s=int((lines[i]['s']+o)*SR);e=min(len(v),s+len(x));fxs[s:e]+=x[:e-s]*.55
    mix=v+m+fxs;mix[-SR//2:]*=np.linspace(1,0,SR//2);mix=np.tanh(mix*1.25);mix*=.9/np.abs(mix).max()
    wavfile.write(f'a/{k}_mix.wav',SR,(mix*32767).astype(np.int16))
    F=int(L*30);ev=[float(np.sqrt(np.mean(v[int(q*SR/30):int((q+1)*SR/30)]**2))) for q in range(F)];mx=np.percentile(ev,96)
    json.dump(dict(k=k,F=F,L=L,lines=lines,env=[round(min(1,q/mx),2) for q in ev]),open(f'a/{k}.json','w'),ensure_ascii=False)
    print(k,round(L,1));
    if k in'zs':print([(i,l['s'],l['text'][:14]) for i,l in enumerate(lines)][:14])
