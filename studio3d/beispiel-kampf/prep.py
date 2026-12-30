import glob,subprocess,json,numpy as np,scipy.io.wavfile as W,re
fs=sorted(glob.glob('/tmp/claude-tool-results/*/mcp-Speko-blob-*.wav'))[-24:]
T=['In dieser Welt wird jeder mit einer Kraft geboren.', 'Frost kann alles einfrieren.', 'Brock zerschlägt Felsen mit einer Faust.', 'Und Vex macht Klingen aus Schatten.', 'Und ich? Ich hab nur einen winzigen Funken.', 'Früher war ich der Stärkste von allen. Dann war meine Kraft plötzlich weg. Und warum, das hab ich nie jemandem verraten.', 'Heute Nacht haben die drei mich gefunden.', 'Drei gegen einen. Lauf lieber weg!', 'Aber ich laufe nicht weg.', 'Brock schlägt zu. Ich weiche aus! Treffer! Und noch einer!', 'Doch dann friert Frost meine Beine ein.', 'Vex trifft mich von hinten. Und Brock schleudert mich durch eine Säule.', 'Ich stehe auf. Sie schlagen mich runter. Ich stehe wieder auf.', 'Bleib endlich liegen!', 'Und dann geht mein Funke aus.', 'Frost holt aus zum letzten Schlag. Und ich? Ich lächle.', 'Warum grinst du so?', 'Weil ich meine Kraft nie verloren habe. Ich hab sie verschenkt.', 'Vor drei Jahren fand ich ein Mädchen im Schnee. Fast erfroren. Und ganz ohne Kraft. Also gab ich ihr meine.', 'Hey! Lasst meinen großen Bruder in Ruhe!', 'Mila nimmt meine Hand. Und aus dem Funken wird ein Sturm!', 'Ein Schlag! Drei Gegner.', 'Wie ist das möglich?', 'Kraft wird nicht kleiner, wenn man sie teilt. Sie wird doppelt so groß.']
gap={0:.2,3:.2,4:.35,5:.35,6:.45,7:.25,8:.4,9:1.5,10:.55,11:1.4,12:.25,13:.35,14:1.0,15:.35,16:.35,17:.45,18:1.1,19:.55,20:1.4,21:1.5,22:.6,23:1.7}
SR=48000;t=.15;out=[];tot=[]
for i,(f,tx) in enumerate(zip(fs,T)):
    fr=i in(7,13,16,22)
    af="rubberband=pitch=0.88:tempo=0.97" if fr else "rubberband=pitch=1.1:tempo=0.97" if i==19 else "atempo=1.03"
    r=subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af',af+',highpass=f=70,loudnorm=I=-16:TP=-2:LRA=7','-ar',str(SR),'-ac','1',f'v/{i:02}.wav'],capture_output=True,text=True)
    if r.returncode: print(r.stderr)
    a=W.read(f'v/{i:02}.wav')[1]/32768.
    h=480;n=len(a)//h;e=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1));th=max(e.max()*.035,.004);on=np.where(e>th)[0]
    a0=max(on[0]-3,0);a1=min(on[-1]+8,n);a=a[a0*h:a1*h];e=e[a0:a1]
    W.write(f'v/{i:02}.wav',SR,(a*32767).astype('int16'))
    sil=[];s=None
    for k,x in enumerate(list(e>th)+[True]):
        if not x and s is None:s=k
        if x and s is not None:
            if k-s>=4 and s>4 and k<len(e)-3:sil.append((k-s,s,k))
            s=None
    parts=re.findall(r'[^,.:!?]+[,.:!?]',tx);D=len(e)/100
    wt=[len(p)+1 for p in parts];cum=np.cumsum(wt)/sum(wt)*D
    # pick silences near expected punctuation via DP-free greedy
    cuts=[];used=-1
    for c in cum[:-1]:
        cand=[(q[0]/100-1.1*abs((q[1]+q[2])/200-c),q) for q in sil if q[1]>used]
        if cand and max(cand)[0]>-.45: q=max(cand)[1];cuts.append((q[1]/100,q[2]/100));used=q[2]
        else: 
            c=max(c,used/100+.1);cuts.append((c,c));used=int(c*100)
    st=[0]+[c[1] for c in cuts];en=[c[0] for c in cuts]+[D]
    segs=[];words=[]
    for p,s,x in zip(parts,st,en):
        segs.append([round(t+s,3),round(t+x,3),p.strip()]);ws=p.split();L=sum(len(w)+1.5 for w in ws);c=s
        for w in ws:
            d=(len(w)+1.5)/L*(x-s);words.append([w,round(t+c,3),round(t+c+d,3)]);c+=d
    env=[round(float(v),3) for v in e/e.max()]
    out.append(dict(i=i,s=round(t,3),e=round(t+D,3),segs=segs,words=words,env=env));print(i,round(t,2),round(D,2),[(s[2][:14],round(s[0]-t,2),round(s[1]-t,2)) for s in segs])
    t+=D+gap.get(i,.14)
json.dump(dict(dur=round(t,2),lines=out),open('tl.json','w'));print('DUR',t)
