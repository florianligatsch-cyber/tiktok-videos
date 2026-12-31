const PI=Math.PI,S=Math.sin,C=Math.cos;
const mul=(a,b)=>{const o=new Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++)o[c*4+r]=a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3];return o};
const I=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1];
const Tm=(x,y,z)=>[1,0,0,0,0,1,0,0,0,0,1,0,x,y,z,1],Sm=(x,y=x,z=x)=>[x,0,0,0,0,y,0,0,0,0,z,0,0,0,0,1];
const RX=a=>[1,0,0,0,0,C(a),S(a),0,0,-S(a),C(a),0,0,0,0,1],RY=a=>[C(a),0,-S(a),0,0,1,0,0,S(a),0,C(a),0,0,0,0,1],RZ=a=>[C(a),S(a),0,0,-S(a),C(a),0,0,0,0,1,0,0,0,0,1];
const M=(...m)=>m.reduce(mul);
const V={s:(a,b)=>a.map((x,i)=>x-b[i]),a:(a,b)=>a.map((x,i)=>x+b[i]),k:(a,k)=>a.map(x=>x*k),c:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],n:a=>{const l=Math.hypot(...a)||1;return a.map(x=>x/l)},d:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],l:(a,b,t)=>a.map((x,i)=>x+(b[i]-x)*t),len:a=>Math.hypot(...a)};
const look=(e,t)=>{const z=V.n(V.s(e,t)),x=V.n(V.c([0,1,0],z)),y=V.c(z,x);return[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-V.d(x,e),-V.d(y,e),-V.d(z,e),1]};
const persp=(f,a,n,r)=>{const t=1/Math.tan(f/2);return[t/a,0,0,0,0,t,0,0,0,0,(r+n)/(n-r),-1,0,0,2*r*n/(n-r),0]};
const orth=(w,n,f)=>[1/w,0,0,0,0,1/w,0,0,0,0,-2/(f-n),0,0,0,-(f+n)/(f-n),1];
const xp=(m,p)=>[0,1,2].map(r=>m[r]*p[0]+m[4+r]*p[1]+m[8+r]*p[2]+m[12+r]);
const orient=(p,d,roll=0)=>{const y=V.n(d);let x=V.n(V.c(Math.abs(y[1])>.95?[0,0,1]:[0,1,0],y));const z=V.c(x,y);return mul([x[0],x[1],x[2],0,y[0],y[1],y[2],0,z[0],z[1],z[2],0,p[0],p[1],p[2],1],RY(roll))};
const HX={},hex=h=>{if(typeof h!=='string')return h;if(HX[h])return HX[h];let q=h;if(q.length==4)q='#'+q[1]+q[1]+q[2]+q[2]+q[3]+q[3];return HX[h]=[1,3,5].map(i=>Math.pow(parseInt(q.substr(i,2),16)/255,2.2))};
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=x=>{x=clamp(x);return x*x*(3-2*x)},lerp=(a,b,t)=>a+(b-a)*t,eo=x=>1-Math.pow(1-clamp(x),3),ei=x=>Math.pow(clamp(x),3);
const rnd=i=>{const x=S(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const W=900,H=1600,cv=document.createElement('canvas');cv.width=W;cv.height=H;
const gl=cv.getContext('webgl2',{antialias:false,preserveDrawingBuffer:true,alpha:false});if(!gl.getExtension('EXT_color_buffer_float'))console.log('NOFLOAT');gl.getExtension('OES_texture_float_linear');
const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));return o};
const prog=(v,f)=>{const p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,'#version 300 es\nprecision highp float;'+v));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,'#version 300 es\nprecision highp float;precision highp sampler2DShadow;'+f));gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const n=gl.getActiveUniform(p,i).name;u[n.replace('[0]','')]=gl.getUniformLocation(p,n)}return{p,u}};
const ATT='layout(location=0)in vec3 P;layout(location=1)in vec3 N;layout(location=2)in vec4 a;layout(location=3)in vec4 b;layout(location=4)in vec4 c;layout(location=5)in vec4 col;layout(location=6)in vec4 ex;';
// ex: emissive, tex, material, aux
const MAIN=prog(ATT+`uniform mat4 vp,lp;out vec3 w,n,lpos,op;out vec4 k;flat out vec4 e;
void main(){vec4 p=vec4(P,1.);w=vec3(dot(a,p),dot(b,p),dot(c,p));mat3 m=mat3(a.x,b.x,c.x,a.y,b.y,c.y,a.z,b.z,c.z);vec3 s=vec3(dot(m[0],m[0]),dot(m[1],m[1]),dot(m[2],m[2]));n=m*(N/max(s,1e-6));op=P*sqrt(s);k=col;e=ex;if(ex.y>=0.||ex.z>1.5&&ex.z<2.5)op=P;lpos=(lp*vec4(w+normalize(n)*.05,1.)).xyz*.5+.5;gl_Position=vp*vec4(w,1.);}`,
`in vec3 w,n,lpos,op;in vec4 k;flat in vec4 e;out vec4 o;uniform vec3 eye,sun,sunC,skyC,gndC,fogC,rim,rimC;uniform vec3 fog;uniform sampler2DShadow sm;uniform sampler2D at,dt,d2;uniform vec4 pl[4];uniform vec3 plC[4];uniform vec4 dp;uniform float dw;float hh(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}
void main(){float dg=0.;if(e.w>.5){float d=clamp((dot(w,dp.xyz)-dp.w)/dw,0.,1.);float q=hh(floor(w*5.5+.01));if(q<d)discard;dg=smoothstep(.22,.0,q-d)*step(.001,d);}vec3 N=normalize(n),v=normalize(eye-w);vec3 al=k.rgb;float sp=.18,sh=28.,m=e.z,em=e.x;vec3 add=vec3(0.);
if(e.y>=0.){vec2 uv=vec2(op.x+.5,.5-op.y);vec2 g=vec2(mod(e.y,8.),floor(e.y/8.));vec4 t=texture(at,(g+clamp(uv,.01,.99))/8.);if(t.a<.4)discard;al=pow(t.rgb/max(t.a,.01),vec3(2.2));add=al*em*smoothstep(.35,.7,dot(al,vec3(.33)));em=0.;}
else{vec3 an=abs(N);vec3 q=m<2.5?op:w;vec2 tv=an.y>.6?q.xz:an.x>an.z?q.zy:q.xy;
if(m>.5&&m<1.5){vec4 d=texture(d2,tv*.5),f=texture(d2,tv*2.6);vec2 t=(d.gb-.5)*.5+(f.gb-.5)*.8;N=normalize(N+(an.y>.6?vec3(t.x,0.,t.y):an.x>an.z?vec3(0.,t.y,t.x):vec3(t.x,t.y,0.)));al*=.78+.34*f.r+.12*d.r;sp=.04;sh=8.;add+=al*skyC*pow(1.-max(dot(N,v),0.),2.5)*.9;}
else if(m>1.5&&m<2.5){al*=mix(.42,1.35,smoothstep(-.5,.45,op.y));sp=.28;sh=14.;}
else if(m>2.5&&m<3.5){vec4 d=texture(dt,tv*.055+k.a*.37),f=texture(dt,tv*.27);vec2 t=(d.gb-.5)*1.5+(f.gb-.5)*.9;N=normalize(N+(an.y>.6?vec3(t.x,0.,t.y):an.x>an.z?vec3(0.,t.y,t.x):vec3(t.x,t.y,0.)));al*=(.45+.75*d.r)*(.75+.5*f.r)*(1.-.8*d.a);al=mix(al,vec3(.62,.74,.95),smoothstep(.55,.95,N.y+(f.r-.5)*.4)*.75);sp=.12;sh=14.;}
else if(m>3.5&&m<4.5){vec4 d=texture(dt,tv*.16+v.xy*.12),f=texture(dt,tv*.5);N=normalize(N+vec3(d.g-.5,d.b-.5,f.g-.5)*.55);float fr=pow(1.-max(dot(N,v),0.),2.2);al=mix(al*.35,al*1.1,d.r)+d.a*.35;add+=al*(.10+.9*fr)*.8+vec3(.75,.9,1.)*fr*.35;sp=1.6;sh=90.;}
else if(m>4.5&&m<5.5){vec4 d=texture(d2,w.xz*.045),f=texture(d2,w.xz*.33);vec2 t=(d.gb-.5)*.9+(f.gb-.5)*.7;N=normalize(N+vec3(t.x,0.,t.y));al*=.75+.35*d.r;sp=.3*f.r;sh=40.;}
else if(m>5.5){sp=1.;sh=46.;}}
float nl=dot(N,sun),sd=1.;if(nl>0.&&all(lessThan(abs(lpos.xy-.5),vec2(.495)))){sd=0.;for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)sd+=texture(sm,vec3(lpos.xy+vec2(i,j)*1.3/2048.,lpos.z-.0011));sd/=9.;}
vec3 h=normalize(v+sun);float ao=mix(.55,1.,smoothstep(0.,1.6,w.y+(N.y>.8?4.:0.)));
vec3 c=al*(mix(gndC,skyC,N.y*.5+.5)*ao+sunC*max(nl,0.)*sd);
c+=sunC*pow(max(dot(N,h),0.),sh)*sp*sd;
float fz=1.-max(dot(N,v),0.);c+=rimC*(pow(fz,2.8)*smoothstep(-.25,.6,dot(N,rim))*(m>2.5&&m<3.5?.12:.55)+al*max(dot(N,rim),0.)*.5);
for(int i=0;i<4;i++){vec3 L=pl[i].xyz-w;float d=length(L);L/=d;float at=1./(1.+d*d*pl[i].w);c+=plC[i]*at*(al*(max(dot(N,L),0.)*.85+.15)+sp*.8*pow(max(dot(N,normalize(L+v)),0.),sh));}
c+=add+al*em+vec3(.25,1.5,2.0)*dg*1.3;if(e.w>.35&&e.w<.45)c=vec3(.010,.007,.026);float ds=distance(eye,w);float f=1.-exp(-pow(max(ds-fog.x,0.)*fog.y,1.4));f*=mix(1.,.45,smoothstep(0.,26.,w.y));c=mix(c,fogC,clamp(f,0.,.96)*(1.-min(1.,e.x*.15)));o=vec4(min(c,vec3(40.)),1.);}`);
const DEP=prog(ATT+`uniform mat4 lp;void main(){vec4 p=vec4(P,1.);gl_Position=ex.x>.9||ex.y>=0.||ex.w>.2?vec4(2.,2.,2.,1.):lp*vec4(dot(a,p),dot(b,p),dot(c,p),1.);}`,'void main(){}');
const FST='out vec2 u;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);u=p;gl_Position=vec4(p*2.-1.,0.,1.);}';
const FX=prog('layout(location=0)in vec3 P;layout(location=1)in vec3 q;layout(location=2)in vec4 c;uniform mat4 vp;out vec3 u;out vec4 k;void main(){u=q;k=c;gl_Position=vp*vec4(P,1.);}',
`in vec3 u;in vec4 k;out vec4 o;uniform sampler2D dt;void main(){vec2 p=u.xy*2.-1.;float r=length(p),a=0.;int t=int(u.z+.5);
if(t==0){a=pow(max(1.-r,0.),2.2);}
else if(t==1){a=pow(max(1.-abs(p.y),0.),1.6)*smoothstep(0.,.25,u.x)*smoothstep(1.,.55,u.x);}
else if(t==2){a=smoothstep(.62,.9,r)*smoothstep(1.,.93,r);}
else if(t==3){a=smoothstep(1.,.45,r);}
else if(t==4){float n=texture(dt,u.xy*.42+k.b*3.).r*.7+texture(dt,u.xy*.9+k.r).r*.5;a=smoothstep(1.,.15,r+(.55-n)*.75);}
else if(t==5){float d=length(p-vec2(0.,-.42));float g=smoothstep(1.02,.94,r)*smoothstep(1.0,1.12,d);a=g*1.5*smoothstep(-.95,-.1,p.x)*smoothstep(.98,.7,p.x);}
else if(t==6){a=pow(max(1.-abs(p.y),0.),.8);}
else if(t==7){a=smoothstep(1.,.82,r)*(.55+.45*smoothstep(.5,.95,r));}
o=vec4(k.rgb*a,(t==4)?k.a*a:(t==3||t==7)?k.a*a:0.);if(t==4)o.rgb*=k.a;}`);
const DOWN=prog(FST,'in vec2 u;out vec4 o;uniform sampler2D t;uniform float th;uniform vec2 px;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 d=vec2(i&1,i>>1)*2.-1.;c+=min(texture(t,u+d*px).rgb,vec3(12.));}c*=.25;if(th>0.){float l=max(c.r,max(c.g,c.b));c*=smoothstep(th,th*2.2,l);}o=vec4(c,1.);}');
const BLUR=prog(FST,'in vec2 u;out vec4 o;uniform sampler2D t;uniform vec2 d;void main(){vec3 c=texture(t,u).rgb*.227;c+=(texture(t,u+d*1.385).rgb+texture(t,u-d*1.385).rgb)*.316;c+=(texture(t,u+d*3.231).rgb+texture(t,u-d*3.231).rgb)*.0703;o=vec4(c,1.);}');
const COMP=prog(FST,`in vec2 u;out vec4 o;uniform sampler2D t,b0,b1,b2,dz;uniform vec4 fc;uniform float rb,ca,imp,bl,gs,T,sat;uniform vec3 fl;
float ld(float z){return 2.*.25*500./(500.25-(z*2.-1.)*499.75);}
void main(){vec2 q=u-.5;float z=ld(texture(dz,u).r);float coc=clamp((z-fc.x)/fc.y,0.,1.)*fc.z;vec3 c=texture(t,u).rgb;
if(ca>0.){c.r=texture(t,u-q*ca).r;c.b=texture(t,u+q*ca).b;}
if(rb>0.){vec3 s=c;for(int i=1;i<8;i++)s+=texture(t,u-q*rb*float(i)/8.).rgb;c=mix(c,s/8.,smoothstep(.12,.45,length(q)));}
c=mix(c,texture(b0,u).rgb,coc);vec3 g=texture(b1,u).rgb*.55+texture(b2,u).rgb*.6;c+=g*bl*.62;c*=.66;
c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);c=clamp(c,0.,1.);float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,sat);c=pow(c,vec3(1./2.2));
c=mix(c,c*c*(3.-2.*c),.45);c+=vec3(-.012,.0,.03)*(1.-l);c*=1.-.42*smoothstep(.32,.82,length(q*vec2(.85,1.)));
if(imp>0.){float k=smoothstep(.36,.42,dot(c,vec3(.3,.59,.11)));k=imp>1.5?1.-k:k;c=vec3(k)*vec3(1.,.98,.95);}
c=mix(c,vec3(dot(c,vec3(.33))),gs);c+=fl;float n=fract(sin(dot(floor(u*vec2(540.,960.)),vec2(12.9898,78.233))+T)*43758.5);c+=(n-.5)*.028;o=vec4(c,1.);}`);
// ---- mesh builders
function geo(P,F){// indexed -> smooth normals, merged by position
 const key=p=>p.map(x=>Math.round(x*2e4)).join(),mp={},N=[];for(const f of F){const a=P[f[0]],b=P[f[1]],c=P[f[2]];const n=V.c(V.s(b,a),V.s(c,a));if(!(V.len(n)>1e-12))continue;for(const i of f){const k=key(P[i]);mp[k]=mp[k]?V.a(mp[k],n):n}}
 const p=[],n=[];for(const f of F)for(const i of f){p.push(...P[i]);n.push(...V.n(mp[key(P[i])]||[0,1,0]))}return[p,n]}
function rbox(r,n=8,def){const P=[],F=[],i=.5-r;for(let ax=0;ax<3;ax++)for(const s of[-1,1]){const u=(ax+1)%3,v=(ax+2)%3,o=P.length;const g=[];for(let k=0;k<=n;k++){const t=k/n;g.push(t)}
 const m=x=>{const e=r*1.0;return x<.3?-.5+x/.3*e:x>.7?.5-(1-x)/.3*e:-.5+e+(x-.3)/.4*(1-2*e)};
 for(let a=0;a<=n;a++)for(let b=0;b<=n;b++){const p=[0,0,0];p[ax]=s*.5;p[u]=m(g[a]);p[v]=m(g[b]);const q=p.map(x=>clamp(x,-i,i)),d=V.n(V.s(p,q));let w=V.a(q,V.k(d,r));if(def)w=def(w);P.push(w)}
 for(let a=0;a<n;a++)for(let b=0;b<n;b++){const A=o+a*(n+1)+b,B=A+n+1;const q=[[A,B,B+1],[A,B+1,A+1]];for(const f of q)F.push(s>0?f:[f[0],f[2],f[1]])}}return geo(P,F)}
function loft(M0,K,f,caps=true){const P=[],F=[];for(let j=0;j<=K;j++)for(let i=0;i<M0;i++){const t=i/M0*2*PI;P.push(f(t,j/K-.5))}for(let j=0;j<K;j++)for(let i=0;i<M0;i++){const a=j*M0+i,b=j*M0+(i+1)%M0,c=a+M0,d=b+M0;F.push([a,c,b],[b,c,d])}
 if(caps){const c0=P.length;P.push([0,P[0][1],0]);P.push([0,P[K*M0][1],0]);for(let i=0;i<M0;i++){F.push([c0,i,(i+1)%M0]);F.push([c0+1,K*M0+(i+1)%M0,K*M0+i])}}return geo(P,F)}
const sq=(t,p)=>{const c=C(t),s=S(t),r=Math.pow(Math.pow(Math.abs(c),p)+Math.pow(Math.abs(s),p),-1/p);return[c*r*.5,s*r*.5]};
const cap=(y,r)=>{const d=.5-Math.abs(y);return d<r?Math.sqrt(1-Math.pow(1-d/r,2))*.45+.55:1};
const cloth=(M0,K,pw,amp,fr,shape)=>loft(M0,K,(t,y)=>{const[x,z]=sq(t,pw);const w=amp*(S(y*fr+2.1*S(t*2+.6)+1.3*S(t*3+y*4))*.6+.4*S(y*fr*1.9+t*2+2*S(t+1)));const k=(shape?shape(y):1)*cap(y,.1)*(1+w);return[x*k,y,z*k]});
const spike=(b=.35)=>loft(8,7,(t,y)=>{const q=y+.5,r=.5*Math.pow(1-q*.985,.75)*(q<.12?.75+q*2:1);return[C(t)*r+b*q*q,y,S(t)*r*.62]});
const crys=(k=6)=>{const P=[],F=[];const R=[[-.5,.42],[.12,.5],[.5,.02]];const p=[],n=[];for(let i=0;i<k;i++){const a=i/k*2*PI,b=(i+1)/k*2*PI,ja=.8+.4*rnd(i),jb=.8+.4*rnd((i+1)%k);for(let j=0;j<2;j++){const[y0,r0]=R[j],[y1,r1]=R[j+1];const y0a=j?y0+.12*(rnd(i+9)-.5):y0,y0b=j?y0+.12*(rnd((i+1)%k+9)-.5):y0,y1a=j?y1:y1+.12*(rnd(i+9)-.5),y1b=j?y1:y1+.12*(rnd((i+1)%k+9)-.5);const A=[C(a)*r0*ja,y0a,S(a)*r0*ja],B=[C(b)*r0*jb,y0b,S(b)*r0*jb],D=[C(a)*r1*ja,y1a,S(a)*r1*ja],E=[C(b)*r1*jb,y1b,S(b)*r1*jb];for(const f of[[A,D,B],[B,D,E]]){const nn=V.n(V.c(V.s(f[1],f[0]),V.s(f[2],f[0])));for(const x of f){p.push(...x);n.push(...nn)}}}}return[p,n]};
const rock=()=>{const[p,n]=rbox(.3,3,w=>{const k=1+.35*(rnd(Math.round(w[0]*40)*3+Math.round(w[1]*40)*7+Math.round(w[2]*40)*13)-.5);return V.k(w,k)});const N=[];for(let i=0;i<p.length;i+=9){const nn=V.n(V.c([p[i+3]-p[i],p[i+4]-p[i+1],p[i+5]-p[i+2]],[p[i+6]-p[i],p[i+7]-p[i+1],p[i+8]-p[i+2]]));N.push(...nn,...nn,...nn)}return[p,N]};
const MESH={box:rbox(.05,6),head:rbox(.21,14),hand:rbox(.24,10),soft:rbox(.34,10),slab:rbox(.02,3),rock:rock(),hb:rbox(.03,3),
 torso:cloth(56,26,5.5,.028,13,y=>1+.05*S((y+.5)*3.1)-.03*(y>.3?(y-.3)*3:0)),sleeve:cloth(40,20,4.2,.05,17,y=>.97+.05*S((.5-y)*3)),fore:cloth(40,22,4.2,.075,24,y=>1.06-.10*(y+.5)),pant:cloth(40,20,4.6,.032,14),
 rib:loft(112,6,(t,y)=>{const[x,z]=sq(t,5);const k=(1+.022*S(t*56))*(1+.05*C(y*PI))*cap(y,.25);return[x*k,y,z*k]}),
 col:loft(80,8,(t,y)=>{const k=.5*(1-.055*Math.pow(Math.abs(C(t*8)),.6));return[C(t)*k,y,S(t)*k]}),cyl:loft(20,4,(t,y)=>{const k=.5*cap(y,.06);return[C(t)*k,y,S(t)*k]}),sph:loft(20,14,(t,y)=>{const k=Math.sqrt(Math.max(0,.25-y*y));return[C(t)*k,y,S(t)*k]}),
 spike:spike(),spikeS:spike(.05),crys:crys(),quad:[[-.5,-.5,0,.5,-.5,0,.5,.5,0,-.5,-.5,0,.5,.5,0,-.5,.5,0],Array(6).fill([0,0,1]).flat()]};
const F=20,G={};for(const k in MESH){const[p,n]=MESH[k],o={n:p.length/3,cnt:0,d:new Float32Array(F*300)};o.vao=gl.createVertexArray();gl.bindVertexArray(o.vao);[p,n].forEach((d,i)=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STATIC_DRAW);gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,3,gl.FLOAT,false,0,0)});o.b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,o.b);for(let i=0;i<5;i++){gl.enableVertexAttribArray(2+i);gl.vertexAttribPointer(2+i,4,gl.FLOAT,false,F*4,i*16);gl.vertexAttribDivisor(2+i,1)}G[k]=o}
const PL=0,CL=1,HA=2,ST=3,IC=4,SN=5,ME=6;
let DISF=0,DP=[1,0,0,99],DW=1;
function put(mesh,m,c='#ffffff',mat=0,o={}){const g=G[mesh];if((g.cnt+1)*F>g.d.length){const d=new Float32Array(g.d.length*2);d.set(g.d);g.d=d}const k=hex(c);g.d.set([m[0],m[4],m[8],m[12],m[1],m[5],m[9],m[13],m[2],m[6],m[10],m[14],k[0],k[1],k[2],o.sd||0,o.em||0,o.tex??-1,mat,DISF],g.cnt++*F)}
const bx=(m,mesh,x,y,z,sx,sy,sz,c,mat,o)=>put(mesh,M(m,Tm(x,y,z),Sm(sx,sy,sz)),c,mat,o);
// fx buffer
let fx=new Float32Array(10*6*3000),fn=0,CAM,camR=[1,0,0],camU=[0,1,0];
function fq(a,b,c,d,col,t,al=0){if(fn*60+60>fx.length){const n=new Float32Array(fx.length*2);n.set(fx);fx=n}const v=(p,u,w,i)=>fx.set([p[0],p[1],p[2],u,w,t,col[0],col[1],col[2],al],fn*60+i*10);v(a,0,0,0);v(b,1,0,1);v(c,1,1,2);v(a,0,0,3);v(c,1,1,4);v(d,0,1,5);fn++}
function bb(p,s,c,t=0,k=1,al=0,rot=0,asp=1){if(t==4||t==0&&s>1.2){const d=V.len(V.s(p,CAM.p)),f=sm((d-s*.7)/(s*1.3+1));k*=t==4?1:f;al*=t==4?f:1;if(f<=.01)return}c=hex(c).map(x=>x*k);const cr=C(rot),sr=S(rot),x=V.a(V.k(camR,cr*s*asp),V.k(camU,sr*s*asp)),y=V.a(V.k(camR,-sr*s),V.k(camU,cr*s));fq(V.s(V.s(p,x),y),V.s(V.a(p,x),y),V.a(V.a(p,x),y),V.a(V.s(p,x),y),c,t,al)}
function ln(a,b,w,c,t=6,k=1){c=hex(c).map(x=>x*k);const d=V.s(b,a),n=V.k(V.n(V.c(d,V.s(CAM.p,a))),w);fq(V.s(a,n),V.s(b,n),V.a(b,n),V.a(a,n),c,t)}
function mq(m,c,t,k=1){c=hex(c).map(x=>x*k);fq(xp(m,[-1,-1,0]),xp(m,[1,-1,0]),xp(m,[1,1,0]),xp(m,[-1,1,0]),c,t)}
const fvao=gl.createVertexArray(),fb=gl.createBuffer();gl.bindVertexArray(fvao);gl.bindBuffer(gl.ARRAY_BUFFER,fb);[[0,3,0],[1,3,12],[2,4,24]].forEach(([i,n,o])=>{gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,40,o)});
// targets
const SMR=2048;const tex=(w,h,f,filt=gl.LINEAR)=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texStorage2D(gl.TEXTURE_2D,1,f,w,h);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,filt],[gl.TEXTURE_MAG_FILTER,filt],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);return t};
const fbo=(c,d)=>{const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);if(c)gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,c,0);if(d)gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,d,0);return f};
const stx=tex(SMR,SMR,gl.DEPTH_COMPONENT24);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE);const sfb=fbo(null,stx);gl.drawBuffers([gl.NONE]);
const HF=gl.R11F_G11F_B10F;const msf=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,msf);const rb=f=>{const r=gl.createRenderbuffer();gl.bindRenderbuffer(gl.RENDERBUFFER,r);gl.renderbufferStorageMultisample(gl.RENDERBUFFER,4,f,W,H);return r};gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.RENDERBUFFER,rb(HF));gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,rb(gl.DEPTH_COMPONENT24));
const ct=tex(W,H,HF),dz=tex(W,H,gl.DEPTH_COMPONENT24,gl.NEAREST),cf=fbo(ct,dz);const L2=[[4],[4],[8],[16]].map(([s])=>{const w=W/s|0,h=H/s|0,a=tex(w,h,HF),b=tex(w,h,HF);return{w,h,a,b,fa:fbo(a),fb:fbo(b)}});
let atx,dtx,dty;const bindT=(u,t)=>{gl.activeTexture(gl.TEXTURE0+u);gl.bindTexture(gl.TEXTURE_2D,t)};
function upTex(c,rep,u){const t=gl.createTexture();bindT(u,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);if(rep){gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.REPEAT)}return t}
(()=>{const n=512,h=new Float32Array(n*n),cr=new Float32Array(n*n);const hs=(x,y,s)=>rnd(x*7.13+y*157.31+s*31.7);for(const[p,a]of[[4,.42],[8,.26],[16,.16],[32,.1],[64,.08]])for(let y=0;y<n;y++)for(let x=0;x<n;x++){const X=x/n*p,Y=y/n*p,i=X|0,j=Y|0,u=sm(X-i),v=sm(Y-j),q=(a,b)=>hs((i+a)%p,(j+b)%p,p);h[y*n+x]+=a*lerp(lerp(q(0,0),q(1,0),u),lerp(q(0,1),q(1,1),u),v)}
 const p=5,pt=[];for(let j=0;j<p;j++)for(let i=0;i<p;i++)pt.push([(i+.15+.7*rnd(i*3+j*17+1)),(j+.15+.7*rnd(i*5+j*29+2))]);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const wx=(h[y*n+x]-.5)*.9,X=x/n*p+wx,Y=y/n*p+wx;let a=9,b=9;for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++){const gi=Math.floor(X)+i,gj=Math.floor(Y)+j,q=pt[((gj+p)%p)*p+(gi+p)%p];const d=Math.hypot(gi-((gi+p)%p)+q[0]-X,gj-((gj+p)%p)+q[1]-Y);if(d<a){b=a;a=d}else if(d<b)b=d}const m=h[((y+190)%n)*n+(x+77)%n];cr[y*n+x]=(1-sm((b-a)/.045))*sm((m-.46)*9)}
 const mk=K=>{const o=new ImageData(n,n);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const H=(a,b)=>{const k=((y+b+n)%n)*n+(x+a+n)%n;return h[k]-cr[k]*.13*K},i=(y*n+x)*4;o.data[i]=clamp((h[y*n+x]-.25)*2)*255;o.data[i+1]=clamp(.5+(H(-1,0)-H(1,0))*5)*255;o.data[i+2]=clamp(.5+(H(0,-1)-H(0,1))*5)*255;o.data[i+3]=K?cr[y*n+x]*255:255}return o};
 gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);dtx=upTex(mk(1),true,3);dty=upTex(mk(0),true,2)})();
const setAtlas=c=>{atx=upTex(c,false,1)};
const ENV={ice:{sunC:[1.35,1.55,2.05],skyC:[.17,.26,.5],gndC:[.06,.09,.18],fogC:[.02,.055,.17],fog:[16,.017],rimC:[.7,1.25,2.3]},
 dark:{sunC:[.28,.36,.62],skyC:[.05,.075,.17],gndC:[.02,.03,.06],fogC:[.006,.014,.045],fog:[10,.028],rimC:[.3,.55,1.15]},
 gold:{sunC:[2.1,1.65,1.05],skyC:[.32,.28,.38],gndC:[.18,.12,.08],fogC:[.10,.06,.045],fog:[18,.015],rimC:[2.0,1.25,.5]},
 flash:{sunC:[.95,1.05,1.35],skyC:[.3,.36,.52],gndC:[.12,.13,.2],fogC:[.13,.17,.27],fog:[8,.035],rimC:[.8,.95,1.3]}};
let VP=I;const mixE=(a,b,t)=>{const o={};for(const k in a)o[k]=V.l(a[k],b[k],t);return o};
function setCam(cam){CAM=cam;const L=look(cam.p,cam.t);const R=mul(RZ(cam.roll||0),L);VP=mul(persp((cam.f||50)*PI/180,W/H,.25,500),R);camR=[R[0],R[4],R[8]];camU=[R[1],R[5],R[9]]}
function render(cam,E,lights,o={}){const fw=V.n(V.s(cam.t,cam.p)),rt=V.n(V.c(fw,[0,1,0]));const rel=(a)=>V.n([rt[0]*a[0]-fw[0]*a[2],a[1],rt[2]*a[0]-fw[2]*a[2]]);const sun=rel(o.sun||[-.55,.72,.42]),rim=rel(o.rim||[.62,.38,-.7]);
 const ce=o.sc||cam.t,R=o.sr||16,lp=mul(orth(R,-90,90),look(V.a(ce,sun),ce));
 for(const k in G){const g=G[k];if(g.cnt){gl.bindBuffer(gl.ARRAY_BUFFER,g.b);gl.bufferData(gl.ARRAY_BUFFER,g.d.subarray(0,g.cnt*F),gl.DYNAMIC_DRAW)}}
 const all=()=>{for(const k in G){const g=G[k];if(g.cnt){gl.bindVertexArray(g.vao);gl.drawArraysInstanced(gl.TRIANGLES,0,g.n,g.cnt)}}};
 gl.enable(gl.DEPTH_TEST);gl.depthMask(true);gl.disable(gl.BLEND);gl.bindFramebuffer(gl.FRAMEBUFFER,sfb);gl.viewport(0,0,SMR,SMR);gl.clear(gl.DEPTH_BUFFER_BIT);gl.useProgram(DEP.p);gl.uniformMatrix4fv(DEP.u.lp,false,lp);gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(2,3);all();gl.disable(gl.POLYGON_OFFSET_FILL);
 gl.bindFramebuffer(gl.FRAMEBUFFER,msf);gl.viewport(0,0,W,H);gl.clearColor(...E.fogC,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);const u=MAIN.u;gl.useProgram(MAIN.p);gl.uniformMatrix4fv(u.vp,false,VP);gl.uniformMatrix4fv(u.lp,false,lp);gl.uniform3fv(u.eye,cam.p);gl.uniform3fv(u.sun,sun);gl.uniform3fv(u.rim,rim);for(const k of['sunC','skyC','gndC','fogC','rimC'])gl.uniform3fv(u[k],E[k]);gl.uniform3f(u.fog,E.fog[0],E.fog[1],0);bindT(0,stx);bindT(1,atx);bindT(3,dtx);bindT(2,dty);gl.uniform1i(u.d2,2);gl.uniform1i(u.sm,0);gl.uniform1i(u.at,1);gl.uniform1i(u.dt,3);
 gl.uniform4fv(u.dp,DP);gl.uniform1f(u.dw,DW);const P=[],Q=[];for(let i=0;i<4;i++){const l=lights[i];P.push(...(l?[...l.p,l.k||.08]:[0,-99,0,1]));Q.push(...(l?hex(l.c).map(x=>x*l.i):[0,0,0]))}gl.uniform4fv(u.pl,P);gl.uniform3fv(u.plC,Q);all();
 gl.bindFramebuffer(gl.READ_FRAMEBUFFER,msf);gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,cf);gl.blitFramebuffer(0,0,W,H,0,0,W,H,gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT,gl.NEAREST);
 gl.bindFramebuffer(gl.FRAMEBUFFER,cf);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);gl.useProgram(FX.p);gl.uniformMatrix4fv(FX.u.vp,false,VP);gl.uniform1i(FX.u.dt,3);gl.bindVertexArray(fvao);gl.bindBuffer(gl.ARRAY_BUFFER,fb);gl.bufferData(gl.ARRAY_BUFFER,fx.subarray(0,fn*60),gl.DYNAMIC_DRAW);if(fn)gl.drawArrays(gl.TRIANGLES,0,fn*6);
 gl.disable(gl.BLEND);gl.disable(gl.DEPTH_TEST);gl.depthMask(true);gl.bindVertexArray(null);const pass=(p,f,w,h,t,set)=>{gl.useProgram(p.p);gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.viewport(0,0,w,h);bindT(4,t);gl.uniform1i(p.u.t,4);set&&set(p.u);gl.drawArrays(gl.TRIANGLES,0,3)};
 const blur=(l,k=1)=>{pass(BLUR,l.fb,l.w,l.h,l.a,u=>gl.uniform2f(u.d,k/l.w,0));pass(BLUR,l.fa,l.w,l.h,l.b,u=>gl.uniform2f(u.d,0,k/l.h))};const[D,b0,b1,b2]=L2;const dn=(l,t,th,w,h)=>pass(DOWN,l.fa,l.w,l.h,t,u=>{gl.uniform1f(u.th,th);gl.uniform2f(u.px,1/w,1/h)});
 dn(D,ct,0,W,H);dn(b0,ct,1.25,W,H);blur(D,1.5);blur(b0);dn(b1,b0.a,0,b0.w,b0.h);blur(b1);dn(b2,b1.a,0,b1.w,b1.h);blur(b2);blur(b2,2);
 pass(COMP,null,W,H,ct,u=>{bindT(5,D.a);bindT(6,b0.a);bindT(7,b2.a);bindT(8,dz);gl.uniform1i(u.b0,5);gl.uniform1i(u.b1,6);gl.uniform1i(u.b2,7);gl.uniform1i(u.dz,8);const d=o.focus??V.len(V.s(cam.t,cam.p));gl.uniform4f(u.fc,d+(o.dn??3),o.df??22,o.dof??.85,0);gl.uniform1f(u.rb,o.rb||0);gl.uniform1f(u.ca,o.ca??.0035);gl.uniform1f(u.imp,o.imp||0);gl.uniform1f(u.bl,o.bl??1);gl.uniform1f(u.gs,o.gs||0);gl.uniform1f(u.T,(T*30%97));gl.uniform1f(u.sat,o.sat??1.18);const f=o.fl||0;gl.uniform3f(u.fl,...(Array.isArray(f)?f:[f,f,f]))});
 for(const k in G)G[k].cnt=0;fn=0}
let T=0;
