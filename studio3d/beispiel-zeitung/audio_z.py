ir=rng.standard_normal((2,int(1.1*SR)))*np.exp(-tt(1.1)*5.5);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
def st(x,w):x=x[:N];return np.stack([x+w*fftconvolve(x,ir[c])[:N] for c in(0,1)])
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same');duck=1-.68*np.clip(env/.05,0,1)
m=st(mu,.3)*duck*.52+st(fx,.16)*(.15+.85*duck)*.6+np.stack([vo,vo])*1.15
m*=np.minimum(1,(D-np.arange(N)/SR)/.25)
m=np.tanh(m*1.0)/np.tanh(1.0)
W.write('mix.wav',SR,(np.clip(m,-1,1).T*32000).astype('int16'))
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voice',r(vo),'music',r(mu[:N]*duck),'fx',r(fx[:N]))
bed=st(mu,.3)*duck*.52+st(fx,.16)*(.15+.85*duck)*.6
for l in L:
    for x in l['words']:
        i,j=int(x[1]*SR),int(x[2]*SR);sv=vo[i:j]*1.15;sb=bed[0][i:j];q=r(sv)-r(sb)
        if q<5:print('leise:',l['i'],x[0],round(q,1),'mu',round(r(mu[i:j]*.4),1),'fx',round(r(fx[i:j]*.4),1))
bg=[r(bed[0][int(q*SR):int((q+1)*SR)]) for q in range(int(D)-1)];print('Bett dB je s',[int(x) for x in bg])
