# Aufruf: python3 prep.py story1.json   -> v/*.wav + tl.json (Wortzeiten aus audio_transcribe, siehe README)
import subprocess,json,numpy as np,scipy.io.wavfile as W,re,sys,difflib,glob
cfg=json.load(open(sys.argv[1]));SR=48000;H=480
norm=lambda s:re.sub('[^a-z]','',{'10':'ten','1':'one','9':'nine','8':'eight','3':'three','2':'two'}.get(re.sub(r'\W','',s),s).lower())
cl={}
for ck in dict.fromkeys(l['f'] for l in cfg['lines']):
    tr=json.load(open(f"raw/{ck}.json"))['words'];ls=[l for l in cfg['lines'] if l['f']==ck]
    A='';At=[]
    for w in tr:
        n=norm(w['text']);m=max(len(n),1)
        for k,c in enumerate(n):A+=c;At.append((w['start_ms']+(w['end_ms']-w['start_ms'])*k/m,w['start_ms']+(w['end_ms']-w['start_ms'])*(k+1)/m))
    B='';ow=[]
    for l in ls:
        for j,x in enumerate(l['t'].replace('*','').split()):
            n=norm(x);ow.append((l['i'],j,len(B),len(n)));B+=n
    mp={}
    for i,j,n in difflib.SequenceMatcher(None,B,A,False).get_matching_blocks():
        for k in range(n):mp[i+k]=j+k
    xs=sorted(mp);
    if len(xs)/len(B)<.9:print('ALIGN?',ck,len(xs)/len(B))
    S=lambda i:np.interp(i,xs,[At[mp[x]][0] for x in xs])/1000;E=lambda i:np.interp(i,xs,[At[mp[x]][1] for x in xs])/1000
    sr,a=None,None
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'raw/{ck}.wav','-ar',str(SR),'-ac','1','-af','highpass=f=70',f'raw/{ck}_48.wav'],check=True)
    a=W.read(f'raw/{ck}_48.wav')[1]/32768.;n=len(a)//H;e=np.sqrt((a[:n*H].reshape(n,H)**2).mean(1))
    ws={l['i']:[] for l in ls}
    for i,j,p,n_ in ow:ws[i].append([S(p),E(p+max(n_-1,0))])
    # Schnittpunkte = leiseste Stelle zwischen zwei Zeilen
    cut=[0.]
    for x,y in zip(ls,ls[1:]):
        t0=ws[x['i']][-1][1]-.15;t1=ws[y['i']][0][0]+.15;k0=int(t0*100);k1=max(int(t1*100),k0+3);sm=np.convolve(e,np.ones(5)/5,'same');cut.append((k0+int(np.argmin(sm[k0:k1])))/100)
    cut.append(n/100)
    for l,c0,c1 in zip(ls,cut,cut[1:]):cl[l['i']]=(a[int(c0*SR):int(c1*SR)],[[s-c0,x-c0] for s,x in ws[l['i']]])
t=.0;out=[]
for l in cfg['lines']:
    i=l['i'];a,ws=cl[i];tp=l.get('tempo',cfg['tempo'].get(l['f'],1.07));pi=l.get('pitch',cfg['pitch'].get(l['f'],1.05))
    W.write('v/_t.wav',SR,(np.clip(a,-1,1)*32767).astype('int16'))
    r=subprocess.run(['ffmpeg','-y','-v','error','-i','v/_t.wav','-af',f"apad=pad_dur=0.3,rubberband=pitch={pi}:tempo={tp},loudnorm=I=-16:TP=-2:LRA=7"+l.get('af',''),'-ar',str(SR),'-ac','1',f'v/{i:02}.wav'],capture_output=True,text=True)
    if r.returncode:print(r.stderr)
    a=W.read(f'v/{i:02}.wav')[1]/32768.;ws=[[s/tp,x/tp] for s,x in ws]
    n=len(a)//H;e=np.sqrt((a[:n*H].reshape(n,H)**2).mean(1));th=max(e.max()*.035,.004);on=np.where(e>th)[0];k0=max(on[0]-3,0);k1=min(on[-1]+8,n)
    # Leerstellen in der Zeile kuerzen
    keep=np.ones(n,bool);keep[:k0]=0;keep[k1:]=0;mxs=int(l.get('sil',.26)*100);s=None
    for k in range(k0,k1+1):
        q=k<k1 and e[k]<=th
        if q and s is None:s=k
        if not q and s is not None:
            if k-s>mxs:h=mxs//2;keep[s+h:k-(mxs-h)]=0
            s=None
    pos=np.concatenate([[0],np.cumsum(keep)])/100;f=lambda x:float(np.interp(x*100,range(n+1),pos))
    fr=[a[k*H:(k+1)*H] for k in range(n) if keep[k]];
    # weiche Naht
    b=np.concatenate(fr);idx=np.where(keep)[0];
    for q in np.where(np.diff(idx)>1)[0]:
        p=(q+1)*H;z=np.linspace(1,0,120);b[p-120:p]*=z;b[p:p+120]*=z[::-1]
    W.write(f'v/{i:02}.wav',SR,(b*32767).astype('int16'));D=len(b)/SR;e=e[keep]
    T=l['t'].split();words=[]
    for x,(s,q) in zip(T,ws):words.append([x,round(t+f(s),3),round(t+max(f(q),f(s)+.06),3)])
    segs=[];c=None
    for x in words:
        if c is None:c=[x[1],x[2],'']
        c[1]=x[2];c[2]+=x[0]+' '
        if re.search(r'[,.:!?]\*?$',x[0]):segs.append(c);c=None
    if c:segs.append(c)
    segs[0][0]=t;segs[-1][1]=round(t+D,3)
    out.append(dict(i=i,s=round(t,3),e=round(t+D,3),segs=segs,words=words,env=[round(float(v),3) for v in e/e.max()],sp=l['f']))
    print(i,round(t,2),round(D,2),' '.join(f'{x[0]}@{x[1]-t:.2f}' for x in words));t+=D+l.get('gap',.12)
json.dump(dict(dur=round(t,2),lines=out),open('tl.json','w'));print('DUR',t)
