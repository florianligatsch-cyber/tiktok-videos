const W=1080,H=1920;let c,t=0,V,SC={};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,E=x=>(x=cl(x),x*x*(3-2*x)),Eo=x=>1-(1-cl(x))**3,Bk=x=>{x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2};
const S=Math.sin,C=Math.cos,PI=Math.PI,h=n=>{const x=S(n*127.1+31.7)*43758.5453;return x-Math.floor(x)};
const at=i=>V.lines[i]?V.lines[i].s-.06:V.L;const P=(i,d=.5,o=0)=>cl((t-at(i)-o)/d);
const bt=(i,j)=>t>=at(i)&&t<(j===undefined?1e9:at(j));
const cur=()=>{let k=0;V.lines.forEach((l,i)=>{if(t>=l.s-.06)k=i});return k};
const talk=w=>{const l=V.lines[cur()];return l.who===w&&t<l.e+.05?V.env[Math.min(V.F-1,Math.round(t*30))]||0:0};
const blink=(s=0)=>{const x=(t+s*1.7)%3.3;return x<.14?.1:1};
function sv(f,x=0,y=0,s=1,r=0,sy){c.save();c.translate(x,y);r&&c.rotate(r);c.scale(s,sy===undefined?Math.abs(s):sy);f();c.restore()}
function fs(f,s,w){if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=w||8;c.stroke()}}
function el(x,y,a,b,f,s,w,r=0){c.beginPath();c.ellipse(x,y,Math.max(0,a),Math.max(0,b),r,0,7);fs(f,s,w)}
function rr(x,y,w,hh,r,f,s,lw){c.beginPath();c.roundRect(x,y,w,hh,r);fs(f,s,lw)}
function pl(p,f,s,w,close=1){c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));close&&c.closePath();fs(f,s,w)}
function pa(d,f,s,w){const p=new Path2D(d);if(f){c.fillStyle=f;c.fill(p)}if(s){c.strokeStyle=s;c.lineWidth=w||8;c.stroke(p)}}
function qd(a,b,d,s,w){c.beginPath();c.moveTo(...a);c.quadraticCurveTo(...b,...d);fs(0,s,w)}
function lg(x0,y0,x1,y1,...st){const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach((q,i)=>g.addColorStop(st.length>1?i/(st.length-1):0,q));return g}
function rg(x,y,r,...st){const g=c.createRadialGradient(x,y,0,x,y,Math.max(1,r));st.forEach((q,i)=>g.addColorStop(i/(st.length-1),q));return g}
function glow(x,y,r,col,a=1){c.save();c.globalAlpha*=a;c.fillStyle=rg(x,y,r,col,col.startsWith('#')?col+'00':col);c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
function tx(s,x,y,size,col,o={}){c.save();c.translate(x,y);o.r&&c.rotate(o.r);c.font=`${o.w||900} ${size}px "${o.f||'Montserrat'}"`;c.textAlign=o.al||'center';c.textBaseline='middle';if(o.s){c.lineJoin='round';c.strokeStyle=o.s;c.lineWidth=o.sw||size*.2;c.strokeText(s,0,0)}c.fillStyle=col;c.fillText(s,0,0);c.restore()}
function pop(i,f,x,y,s=1,o=0){const k=Bk(P(i,.35,o));if(k>0.01)sv(f,x,y,s*k)}
function cam(x,y,z,f){if(z>=1){x=cl(x,540/z,1080-540/z);y=cl(y,960/z,1920-960/z)}c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-x,-y);f();c.restore()}
const shake=(i,d=.4,a=18,o=0)=>{const k=P(i,d,o);return k>0&&k<1?[(h(Math.floor(t*30))-.5)*a*(1-k)*2,(h(Math.floor(t*30)+9)-.5)*a*(1-k)*2]:[0,0]};
function eye(x,y,r,lx=0,ly=0,o=1,pr=.55,col='#1a1020'){sv(()=>{el(0,0,r,r*1.12*o,'#fff');c.save();c.beginPath();c.ellipse(0,0,r,Math.max(.1,r*1.12*o),0,0,7);c.clip();el(lx*r*.4,ly*r*.4,r*pr,r*pr,col);el(lx*r*.4-r*.18,ly*r*.4-r*.22,r*.17,r*.17,'#fff');c.restore()},x,y)}
function mouth(x,y,w,m,sm=1,col='#4a1024'){if(m>.12){const hh=w*(.2+m*.6);c.save();c.beginPath();c.ellipse(x,y,w*.55,hh*.6,0,0,7);c.fillStyle=col;c.fill();c.clip();el(x,y+hh*.5,w*.4,hh*.35,'#ff7b8f');c.restore()}else qd([x-w*.5,y-sm*w*.08],[x,y+sm*w*.45],[x+w*.5,y-sm*w*.08],col,w*.13)}
function tear(x,y,k,s=1){const q=(t*1.3+k)%1;sv(()=>pa('M0-16C8-3 11 3 11 9A11 11 0 0 1-11 9C-11 3-8-3 0-16Z','#7fd3ff'),x,y+q*90*s,s*(1-q*.4))}
function conf(i,n=60){const k=t-at(i);if(k<0||k>4)return;for(let j=0;j<n;j++){const x=540+(h(j)-.5)*1200*Eo(k*1.2),y=700-900*h(j+50)*Eo(k*2)+k*k*260;c.fillStyle=['#ffd83d','#ff4d7d','#6fd0e8','#9be07f','#fff'][j%5];sv(()=>c.fillRect(-12,-7,24,14),x,y,1,k*5+j);}}
function caps(o){const i=cur(),l=V.lines[i];if(t>l.e+.5)return;const g=[];let b=[],n=0;l.w.forEach(w=>{if(b.length&&(n+w[0].length>13||b.length>=3)){g.push(b);b=[];n=0}b.push(w);n+=w[0].length+1});g.push(b);
 let gi=0;g.forEach((q,k)=>{if(t>=q[0][1]-.06)gi=k});const q=g[gi],k=Eo((t-q[0][1]+.06)/.14);
 const F=o.f||'Montserrat',up=o.up!==0,Tt=w=>up?w.toUpperCase().replace(/SS(?=EN|E )/g,'SS'):w;let sz=o.sz||88;const ms=()=>{c.font=`${o.w||900} ${sz}px "${F}"`;const sp=c.measureText(' ').width*1.1;const ws=q.map(w=>c.measureText(Tt(w[0])).width);return[ws,sp,ws.reduce((a,b)=>a+b,0)+sp*(q.length-1)]};let m=ms();if(m[2]>900){sz*=900/m[2];m=ms()}
 c.save();c.translate(540,o.y||1420);c.scale(.85+.15*k,.85+.15*k);c.textBaseline='middle';c.lineJoin='round';let x=-m[2]/2;
 q.forEach((w,j)=>{const on=t>=w[1]-.05&&(t<(q[j+1]?q[j+1][1]-.05:9e9));c.strokeStyle=o.st||'#0b0b12';c.lineWidth=sz*.24;c.strokeText(Tt(w[0]),x,0);c.fillStyle=on?(l.who&&o.who&&o.who[l.who]||o.hi||'#ffd83d'):'#fff';c.fillText(Tt(w[0]),x,0);x+=m[0][j]+m[1]});c.restore()}
function hook(a,b,col='#ffd83d',bg='#e5243b',end=2.6){if(t>end)return;const k=1-E((t-end+.25)/.25);c.save();c.globalAlpha=k;sv(()=>{c.font='900 74px Montserrat';const w=Math.min(960,Math.max(c.measureText(a).width,c.measureText(b).width)+90);rr(-w/2,-110,w,220,34,bg);tx(a,0,-44,Math.min(74,74*870/(c.measureText(a).width||1)),'#fff');c.font='900 74px Montserrat';tx(b,0,46,Math.min(74,74*870/(c.measureText(b).width||1)),col)},540,262,1,-.02);c.restore()}
function vig(a=.5){c.fillStyle=(()=>{const g=c.createRadialGradient(540,900,500,540,900,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(0,0,0,${a})`);return g})();c.fillRect(0,0,W,H)}
function bg(f){c.fillStyle=f;c.fillRect(-60,-300,W+120,H+700)}
function flash(i,o=0,col='#fff'){const k=P(i,.3,o);if(k>0&&k<1){c.save();c.globalAlpha=1-k;bg(col);c.restore()}}
window.init=async v=>{V=v;const cv=document.getElementById('c');c=cv.getContext('2d',{alpha:false});c.lineCap='round';c.lineJoin='round';await Promise.all(['900 50px Montserrat','700 50px Montserrat'].map(f=>document.fonts.load(f)));SC[V.k].init&&SC[V.k].init()};
window.frame=(n,q)=>{t=n/30;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.lineCap='round';c.lineJoin='round';c.save();SC[V.k].draw();c.restore();SC[V.k].over&&SC[V.k].over();return q?document.getElementById('c').toDataURL('image/jpeg',.93).slice(23):0};
