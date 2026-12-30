import glob,subprocess,json,numpy as np,scipy.io.wavfile as W,re
fs=sorted(glob.glob('/tmp/claude-tool-results/*/mcp-Speko-blob-*.wav'))[-24:]
T=['I have sixty seconds left to exist.', 'In this town, if nobody says your name for a whole day, you vanish.', 'Like Kevin. Everybody forgot Kevin.', 'So people here never stop talking.', 'Hi Linda! Bye Linda! Love you Linda!', 'But me? Nobody knows my name. They just call me: hey you!', 'Forty seconds. I need a plan!', 'Plan one. I order a coffee, so the baker has to shout my name.', 'One coffee for... Storyboat?', "Storyboat?! That doesn't count!", 'Plan two. I wear a giant name tag.', 'Aww, what a cute toaster!', 'A toaster? Really? My arm is already gone!', 'Plan three. I climb the highest roof, and scream my own name!', "But saying it yourself doesn't count. I knew that. I just panicked.", 'Ten seconds left. And then, I see her.', "A little girl. All alone. And she's fading too.", 'Everybody forgot me.', "I could ask her to say my name. But there's only time for one of us.", 'So I read the name on her backpack. Hi Emma.', "Wait! What's your name?", "Huh? Wait. I'm still here?", "Somebody just read my name. It's right there, under this video. It was you!", 'Thank you. Now quick, tell me yours. Before you vanish.']
gap={0:.1,2:.35,8:.25,9:.2,11:.3,13:.55,14:.35,15:.25,16:.2,17:.35,18:.25,19:1.3,20:1.7,21:.35,22:.3,23:1.3}
SR=48000;t=.05;out=[];tot=[]
for i,(f,tx) in enumerate(zip(fs,T)):
    fr=i in(7,13,16,22)
    af={4:"rubberband=pitch=1.06",11:"rubberband=pitch=1.0",8:"rubberband=pitch=0.88",17:"rubberband=pitch=1.22:tempo=0.95",20:"rubberband=pitch=1.22"}.get(i,"rubberband=pitch=1.05:tempo=1.07")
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
