import glob,subprocess,json,numpy as np,scipy.io.wavfile as W,re
fs=sorted(glob.glob('/tmp/claude-tool-results/*/mcp-Speko-blob-*.wav'))[-18:]
T=['I am worth exactly zero dollars.', 'In this town, everybody has a price tag over their head.', 'The more good you do, the higher your number. The baker? Nine hundred. The mayor? Oh boy.', 'Nine hundred ninety-nine thousand! There is no higher number!', 'And me? Zero. Since yesterday. And nobody knows why.', 'So I need a better number. Plan one. Cool sunglasses!', 'Ew. Still a zero.', 'Plan two. A gold chain. And a dance!', 'Nothing. Not even one dollar.', "On my way home, I fix Emma's scooter. I carry Grandpa's bags. Same as every day.", 'My tag makes a little ding. But it still says zero.', 'So that night, I pack my bag. Nobody needs a robot who is worth nothing.', 'Storybot, wait! Your tag is not broken!', 'What happens after the highest number in the world?', 'It... it starts again. At zero.', 'I was never worth nothing. My tag just ran out of numbers!', "So if somebody ever calls you a zero, maybe they just can't count that high.", 'Now tag someone who is priceless.']
gap={0:.12,1:.2,3:.3,4:.25,6:.25,7:1.0,8:.3,10:.4,11:.55,12:.3,13:.5,14:.5,15:.9,16:.35,17:1.0}
SR=48000;t=.05;out=[];tot=[]
for i,(f,tx) in enumerate(zip(fs,T)):
    fr=i in(7,13,16,22)
    af={3:"rubberband=pitch=0.86",6:"rubberband=pitch=1.0",12:"rubberband=pitch=1.22",13:"rubberband=pitch=1.22"}.get(i,"rubberband=pitch=1.05:tempo=1.07")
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
    parts=re.findall(r'[^,.:!?]+[,.:!?]+',tx);D=len(e)/100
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
