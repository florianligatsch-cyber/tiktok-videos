// ---- face atlas: id = row*8 + (0|4) + variant(0 closed,1 open,2 blink)
const CE=512,at=document.createElement('canvas');at.width=at.height=CE*8;const A=at.getContext('2d');
function face(n,o){for(let c=0;c<3;c++){const id=Math.floor(n/2)*8+(n%2)*4+c;const g=A;g.save();g.translate((id%8)*CE,Math.floor(id/8)*CE);g.beginPath();g.rect(0,0,CE,CE);g.clip();g.clearRect(0,0,CE,CE);g.lineCap='round';g.lineJoin='round';const ey=232;
 for(const s of[-1,1]){const x=256+s*98,w=o.w||46,h=o.h||44;
  if(c==2||o.shut==1||(o.wink&&s==o.wink)){g.strokeStyle='#120d0c';g.lineWidth=15;g.beginPath();if(o.wink&&s==o.wink){g.moveTo(x-s*34,ey-18);g.lineTo(x+s*28,ey+2);g.lineTo(x-s*34,ey+20)}else if(o.shut==1&&o.happy)g.arc(x,ey+16,34,PI*1.12,PI*1.88);else g.arc(x,ey-14,36,.16*PI,.84*PI);g.stroke()}
  else{const b=o.b||0;g.save();g.beginPath();const top=(d)=>ey-h*.62+(-d*s)*b*-24*1;g.moveTo(x-w,ey-h*.55-b*s*-13);g.lineTo(x+w,ey-h*.55-b*s*13);g.quadraticCurveTo(x+w+5,ey+h*.75,x+w*.45,ey+h);g.lineTo(x-w*.45,ey+h);g.quadraticCurveTo(x-w-5,ey+h*.75,x-w,ey-h*.55-b*s*-13);g.closePath();g.fillStyle=o.glow||'#ffffff';g.fill();g.clip();if(!o.glow){g.fillStyle=o.iris||'#3a2010';g.beginPath();g.ellipse(x-s*6+(o.lx||0),ey+6,o.pu||23,o.pu||32,0,0,7);g.fill();g.fillStyle='#080404';g.beginPath();g.ellipse(x-s*6+(o.lx||0),ey+8,(o.pu||23)*.5,(o.pu||32)*.5,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+4+(o.lx||0),ey-8,8,0,7);g.fill()}g.restore();g.strokeStyle='#120d0c';g.lineWidth=11;g.beginPath();g.moveTo(x-w-3,ey-h*.55-b*s*-13);g.lineTo(x+w+3,ey-h*.55-b*s*13);g.stroke();g.lineWidth=6;g.beginPath();g.moveTo(x+s*w,ey-h*.4);g.quadraticCurveTo(x+s*(w+4),ey+h*.7,x+s*w*.45,ey+h);g.lineTo(x-s*w*.45,ey+h);g.stroke()}
  const b=o.b||0,by=ey-h_(o)-34+(o.by||0);g.fillStyle=o.brow||'#23130c';g.beginPath();const xi=x-s*52,xo=x+s*56;const yi=by+b*26,yo=by-b*16;g.moveTo(xi,yi-13);g.lineTo(xo,yo-4);g.lineTo(xo-s*4,yo+7);g.lineTo(xi,yi+15);g.closePath();g.fill();
  if(o.tear){g.fillStyle='#8fd4ff';g.beginPath();g.ellipse(x+s*14,ey+82,10,18,0,0,7);g.fill()}}
 const my=386,m=o.m||0;const op=c==1||o.open;if(o.mask){}
 else if(op){g.fillStyle='#3c0c14';g.strokeStyle='#160807';g.lineWidth=8;g.beginPath();if(o.teeth||m>=0){g.moveTo(256-58,my-20-m*6);g.quadraticCurveTo(256,my-8,256+62,my-24-m*6);g.quadraticCurveTo(256+46,my+40,256,my+42);g.quadraticCurveTo(256-46,my+40,256-58,my-20-m*6)}else g.ellipse(256,my+6,36,32,0,0,7);g.closePath();g.fill();g.stroke();g.save();g.clip();g.fillStyle='#fff';g.fillRect(180,my-34,152,24);g.fillStyle='#c84a58';g.beginPath();g.ellipse(256,my+46,36,20,0,0,7);g.fill();g.restore()}
 else if(o.teeth){g.fillStyle='#fff';g.strokeStyle='#160807';g.lineWidth=9;g.beginPath();g.moveTo(256-56,my-6+m*10);g.quadraticCurveTo(256,my-22+m*10,256+56,my-6+m*10);g.quadraticCurveTo(256,my+32,256-56,my-6+m*10);g.closePath();g.fill();g.stroke();g.lineWidth=5;g.beginPath();g.moveTo(256-48,my+3+m*4);g.lineTo(256+48,my+3+m*4);for(const q of[-24,0,24]){g.moveTo(256+q,my-12);g.lineTo(256+q,my+18)}g.stroke()}
 else{g.strokeStyle='#2a100c';g.lineWidth=12;g.beginPath();g.moveTo(256-46,my-m*7);g.quadraticCurveTo(256+(o.sm||0)*10,my+m*28,256+48,my-m*7-(o.sm||0)*20);g.stroke()}
 if(o.scar){g.strokeStyle='#b4584a';g.lineWidth=9;g.beginPath();g.moveTo(368,250);g.lineTo(398,338);g.stroke()}
 if(o.plas){g.save();g.translate(372,330);g.rotate(-.4);g.fillStyle='#f3e2c6';g.strokeStyle='#b99b76';g.lineWidth=4;g.beginPath();g.roundRect(-38,-14,76,28,9);g.fill();g.stroke();g.restore()}
 if(o.dirt){g.fillStyle='rgba(90,40,30,.55)';for(const[x,y,w]of[[130,330,30],[150,350,18],[330,140,24],[390,180,14]]){g.beginPath();g.ellipse(x,y,w,8,-.5,0,7);g.fill()}g.strokeStyle='#a83a30';g.lineWidth=8;g.beginPath();g.moveTo(150,130);g.lineTo(190,172);g.stroke()}
 g.restore()}}
const h_=o=>(o.h||44)*.55;
const KB='#8d8f9c';
const FA={k:0,kGlow:1,kHurt:2,kSmile:3,kSad:4,kShout:5,f:6,fGlow:7,fShock:8,b:9,bShock:10,v:11,vShock:12,mGlow:13,mHappy:14,mSad:15};
face(0,{b:.9,m:.15,iris:'#c8781a',brow:KB,plas:1});face(1,{b:1,m:.6,sm:1,glow:'#fff3c4',brow:KB,plas:1});face(2,{wink:-1,b:.5,teeth:1,m:-.5,iris:'#c8781a',brow:KB,plas:1,dirt:1});face(3,{b:.25,m:1.0,sm:1,iris:'#e08a1e',brow:KB,plas:1,dirt:1,h:38});
face(4,{b:-.6,m:-.5,iris:'#c8781a',brow:KB,plas:1});face(5,{b:1.1,teeth:1,open:1,iris:'#e08a1e',brow:KB,plas:1});face(6,{b:.9,m:.7,sm:1.4,iris:'#4fb8f0',brow:'#3b5f86',scar:1,h:36});face(7,{b:1.1,m:.7,teeth:1,glow:'#dff4ff',brow:'#3b5f86',scar:1,h:40});
face(8,{b:-.9,by:-14,h:56,w:48,pu:12,open:1,m:-1,iris:'#4fb8f0',brow:'#3b5f86',scar:1});face(9,{b:1.2,teeth:1,m:-.4,iris:'#b0541a',brow:'#1c0f0a',h:36});face(10,{b:-.9,by:-14,h:56,w:48,pu:12,open:1,m:-1,iris:'#b0541a',brow:'#1c0f0a'});
face(11,{b:1.2,glow:'#f0d0ff',mask:1,brow:'#120c1c',h:32});face(12,{b:-.8,by:-10,h:52,pu:12,iris:'#b060ff',mask:1,brow:'#120c1c'});face(13,{b:1,teeth:1,glow:'#fff3c4',brow:'#6a3416',m:0});face(14,{b:-.2,m:1.2,iris:'#e0951e',brow:'#6a3416'});face(15,{b:-1,m:-.7,iris:'#8a5a2a',brow:'#6a3416',tear:1});
face(3,{b:.55,m:1,sm:1.6,iris:'#2fae6a',brow:'#1a100c',h:50,w:50,pu:26});face(0,{b:-.35,by:-8,h:58,w:52,pu:20,open:1,m:-1,iris:'#2fae6a',brow:'#1a100c'});face(5,{b:.75,m:1,sm:1.8,iris:'#ffb020',brow:'#1a0f0c',h:54,w:54,pu:28});for(let k=0;k<3;k++){const g=A,id=Math.floor(9/2)*8+4+k;g.save();g.translate((id%8)*CE,Math.floor(id/8)*CE);g.beginPath();g.rect(0,0,CE,CE);g.clip();g.clearRect(0,0,CE,CE);g.fillStyle='#59f2ff';g.strokeStyle='#59f2ff';g.lineCap='round';for(const s of[-1,1]){const x=256+s*92;g.beginPath();g.moveTo(x-38,214+(s>0?20:-2));g.lineTo(x+38,214+(s>0?-2:20));g.lineTo(x+38,286);g.quadraticCurveTo(x+36,306,x+16,306);g.lineTo(x-16,306);g.quadraticCurveTo(x-36,306,x-38,286);g.closePath();g.fill()}g.lineWidth=19;g.beginPath();g.moveTo(196,364);g.quadraticCurveTo(270,412,324,350);g.stroke();g.restore()}function vis(n,f){for(let k=0;k<3;k++){const g=A,id=Math.floor(n/2)*8+(n%2)*4+k;g.save();g.translate((id%8)*CE,Math.floor(id/8)*CE);g.beginPath();g.rect(0,0,CE,CE);g.clip();g.clearRect(0,0,CE,CE);g.fillStyle=g.strokeStyle='#59f2ff';g.lineCap='round';g.lineWidth=19;f(g,k);g.restore()}}
vis(14,(g,k)=>{for(const s of[-1,1]){g.beginPath();g.ellipse(256+s*92,256,37,k==2?6:52,0,0,7);g.fill()}g.beginPath();if(k==1){g.ellipse(256,376,30,26,0,0,7);g.fill()}else{g.ellipse(256,374,19,15,0,0,7);g.stroke()}});
vis(12,(g,k)=>{for(const s of[-1,1]){const x=256+s*92;g.beginPath();g.moveTo(x-38,s>0?222:252);g.lineTo(x+38,s>0?252:222);g.lineTo(x+34,300);g.lineTo(x-34,300);g.fill()}g.beginPath();g.moveTo(200,388);g.quadraticCurveTo(256,k==1?330:350,312,388);g.stroke()});
vis(10,(g,k)=>{for(const s of[-1,1]){g.beginPath();g.arc(256+s*92,272,38,PI*1.08,PI*1.92);g.stroke()}g.beginPath();g.arc(256,340,46,.12*PI,.88*PI);if(k==1)g.fill();else g.stroke()});
face(1,{shut:1,happy:1,m:1.2,open:1,by:-8,brow:'#6a3416'});face(2,{m:.9,b:-.1,iris:'#5a3418',brow:'#2a1810'});
vis(9,(g,k)=>{for(const s of[-1,1]){const x=256+s*92;g.beginPath();g.moveTo(x-38,214+(s>0?20:-2));g.lineTo(x+38,214+(s>0?-2:20));g.lineTo(x+36,k==2?250:304);g.lineTo(x-36,k==2?250:304);g.fill()}g.beginPath();if(k==1){g.moveTo(196,356);g.lineTo(320,350);g.quadraticCurveTo(300,416,256,414);g.quadraticCurveTo(210,412,196,356);g.fill()}else{g.moveTo(196,364);g.quadraticCurveTo(270,412,324,350);g.stroke()}});
const sgn=(id,t,bg,fg,fs,w=3)=>{A.save();A.translate((id%8)*CE,Math.floor(id/8)*CE);A.beginPath();A.rect(0,0,CE,CE);A.clip();A.clearRect(0,0,CE,CE);A.scale(1/w,1);A.fillStyle=bg;A.fillRect(0,0,CE*w,CE);A.fillStyle=fg;A.font=`800 ${fs}px Poppins`;A.textAlign='center';A.textBaseline='middle';A.fillText(t,CE*w/2,CE/2+14);A.restore()};
sgn(3,'STORYBOAT','#ff8a3a','#fff',230);sgn(7,'STORYBOT','#ffffff','#e0321a',260);sgn(11,'EMMA','#ffffff','#e0321a',330,2.4);sgn(15,'CAFE','#7a3b1c','#ffe7bd',340);sgn(19,'MY NAME IS','#e0321a','#fff',250);
setAtlas(at);
// ---- voice
const TL=window.TL,L=TL.lines,a=(l,s=0)=>L[l].segs[s][0],b=(l,s)=>L[l].segs[s??L[l].segs.length-1][1];
const vo=l=>{const x=L[l],k=Math.floor((T-x.s)*100);return k>=0&&k<x.env.length?x.env[k]:0};const talk=l=>vo(l)>.32&&Math.floor(T*11)%5!=4;
// ---- hair
const hairStyle=(fn,n)=>Array.from({length:n},(_,i)=>fn(i));
const onHead=(az,el,r=.62)=>[S(az)*C(el)*r*1.12,.78+S(el)*r*1.12,C(az)*C(el)*r*1.08];
const HAIR={k:hairStyle(i=>{const ring=i<13?0:i<27?1:i<37?2:3;if(ring==0){const q=(i/12-.5)*2;return{p:[q*.66,1.36,.5+.1*(1-q*q)],d:[q*.9+(rnd(i)-.5)*.5,-.55+rnd(i+3)*.75,.95],l:.62+rnd(i)*.3,w:.42,r:rnd(i)*2}}const n=[0,14,10,8][ring],az=(i%n)/n*2*PI+ring*.4,el=[0,.45,.85,-.05][ring];if(ring==3&&C(az)>.25)return null;const p=onHead(az,el);return{p,d:[S(az)*(1.1-el*.6)+(rnd(i)-.5)*.5,ring==3?-.1:.75+el*.6,C(az)*.8-.35],l:.75+rnd(i+7)*.55,w:.5,r:rnd(i)*6}},45).filter(Boolean),
 f:hairStyle(i=>{const row=i%5,k=Math.floor(i/5);const q=(row-2)/2;return{p:[q*.66,1.42-Math.abs(q)*.08-(k>3?.35*(k-3):0),.62-k*.3],d:[q*.35+(rnd(i)-.5)*.2,.75-k*.2,-1.1],l:1.0+rnd(i)*.45,w:.5,r:.5*rnd(i)}},30),
 m:hairStyle(i=>{if(i<11){const q=(i/10-.5)*2;return{p:[q*.68,1.34,.56],d:[q*.5+(rnd(i)-.5)*.3,-.75,.65],l:.5+rnd(i)*.16,w:.4,r:rnd(i)*2}}if(i<25){const az=(i-11)/14*2*PI;return{p:onHead(az,.55),d:[S(az),.35,C(az)*.7-.2],l:.5,w:.5,r:i}}const s=i%2?1:-1,j=(i-25)>>1;return{p:[s*.86,1.18,-.25],d:[s*(1+.4*rnd(i)),-.9+j*.32,-.35+rnd(i+2)*.7],l:1.0+rnd(i)*.35,w:.52,r:i}},41)};
// ---- designs
const D={kian:{s:1,skin:'#e8b48c',top:'#a81826',rib:'#7d0f1b',pant:'#191c28',shoe:'#e9ecf2',sole:'#b01c2a',hair:'#dfe4f0',hs:'k',str:1,glove:'#16181f',face:0,trim:'#f0f0f4'},
 frost:{s:1.06,skin:'#a8b9d0',top:'#16315e',rib:'#0e2144',pant:'#0f1626',shoe:'#1a2438',sole:'#5ab4e8',hair:'#8fd0f5',hs:'f',coat:'#16315e',fur:'#dbe8f5',face:6,hand:'#bfe6ff'},
 brock:{s:1.36,skin:'#a8744e',top:'#4b3a30',rib:'#2f2520',pant:'#2b2622',shoe:'#1c1917',sole:'#0e0d0c',bald:1,rocky:1,face:9,bare:1},
 vex:{s:1,skin:'#c9b2c6',top:'#1c1230',rib:'#120b20',pant:'#120d1c',shoe:'#0e0a16',sole:'#6a30c0',hoodUp:1,mask:'#0d0916',face:11,glove:'#0d0916'},
 mila:{s:.74,skin:'#dcae88',top:'#e6a51e',rib:'#b87a10',pant:'#2c3350',shoe:'#f2f2f5',sole:'#c98a14',hair:'#7a3d1a',hs:'m',str:1,face:14,scarf:'#b01c2a',glove:'#f2ead8',trim:'#fff'}};
// ---- poses: aR/aL [rx,rz,elbow], lR/lL [rx,rz,knee]; right = +x (char's left visually when facing camera)
const PZ={idle:{lean:0,tw:0,sd:0,hd:[0,0,0],aR:[0,.16,.18],aL:[0,.16,.18],lR:[0,.07,0],lL:[0,.07,0],y:0},
 guard:{lean:.16,tw:-.35,sd:0,hd:[-.08,.3,0],aR:[-1.0,.12,1.35],aL:[-1.25,.05,1.0],lR:[.45,.14,.5],lL:[-.55,.12,.55],y:0},
 power:{lean:-.06,tw:.12,sd:.04,hd:[.05,-.1,0],aR:[.1,.55,.35],aL:[-.55,.75,1.05],lR:[0,.24,.04],lL:[-.05,.24,.04],y:0},
 wind:{lean:.05,tw:.85,sd:0,hd:[0,-.6,0],aR:[.9,.5,1.7],aL:[-1.2,.1,.7],lR:[.55,.15,.6],lL:[-.6,.12,.65],y:0},
 punch:{lean:.3,tw:-.75,sd:0,hd:[-.1,.6,0],aR:[-1.62,-.05,.02],aL:[.5,.35,1.7],lR:[.75,.12,.35],lL:[-.85,.1,.9],y:0},
 kick:{lean:-.5,tw:-.3,sd:-.25,hd:[.35,.2,0],aR:[.5,.8,.8],aL:[-.7,.7,1.2],lR:[-1.75,.15,.05],lL:[.12,.06,.18],y:0},
 smash:{lean:.55,tw:0,sd:0,hd:[-.4,0,0],aR:[-1.25,.02,.25],aL:[-1.25,.02,.25],lR:[-.7,.25,1.1],lL:[.5,.25,.8],y:0},
 raise:{lean:-.2,tw:0,sd:0,hd:[.15,0,0],aR:[-2.85,.12,.5],aL:[-2.85,.12,.5],lR:[.25,.22,.2],lL:[-.25,.22,.3],y:0},
 cast:{lean:.1,tw:-.45,sd:0,hd:[0,.4,0],aR:[-1.55,.08,.05],aL:[.25,.4,.5],lR:[.4,.16,.3],lL:[-.4,.14,.4],y:0},
 hit:{lean:-.55,tw:.35,sd:.1,hd:[-.45,.2,.2],aR:[-.7,.9,.4],aL:[-.9,.8,.5],lR:[-.35,.2,.3],lL:[.2,.1,.5],y:0},
 fly:{lean:.35,tw:0,sd:0,hd:[.35,0,0],aR:[-1.5,.45,.15],aL:[-1.6,.5,.15],lR:[-1.0,.2,.35],lL:[-.75,.15,.25],y:0},
 dodge:{lean:-.95,tw:.25,sd:.3,hd:[.7,0,0],aR:[.3,1.1,.4],aL:[.2,1.2,.3],lR:[-.55,.2,1.25],lL:[-.2,.2,1.1],y:0},
 kneel:{lean:.42,tw:.08,sd:.05,hd:[.3,.1,0],aR:[-.75,.1,.3],aL:[-.35,.25,.35],lR:[-1.45,.1,1.6],lL:[.12,.12,1.75],y:0},
 knees:{lean:.25,tw:0,sd:0,hd:[.2,0,0],aR:[-.15,.18,.3],aL:[-.15,.18,.3],lR:[.05,.12,1.75],lL:[.05,.12,1.75],y:0},
 fours:{lean:1.15,tw:0,sd:0,hd:[-.5,0,0],aR:[-1.2,.1,.05],aL:[-1.2,.1,.05],lR:[-.25,.12,1.5],lL:[-.25,.12,1.5],y:0},
 slash:{lean:.2,tw:-.9,sd:0,hd:[0,.7,0],aR:[-1.35,-.35,.1],aL:[.4,.6,.4],lR:[.6,.2,.4],lL:[-.7,.14,.7],y:0},
 stab:{lean:-.15,tw:.3,sd:0,hd:[.3,-.2,0],aR:[-2.9,.05,.45],aL:[-1.1,.3,.4],lR:[.4,.18,.3],lL:[-.45,.15,.45],y:0},
 huddle:{lean:.6,tw:0,sd:0,hd:[.35,0,0],aR:[-.95,-.12,.9],aL:[-.95,-.12,.9],lR:[-1.75,.03,2.2],lL:[-1.75,.03,2.2],y:0},
 give:{lean:.3,tw:0,sd:0,hd:[.2,0,0],aR:[-1.3,-.18,.25],aL:[-1.3,-.18,.25],lR:[-1.45,.1,1.6],lL:[.12,.12,1.75],y:0},
 hold:{lean:0,tw:0,sd:0,hd:[0,0,0],aR:[-.15,.42,.1],aL:[-.35,.3,.7],lR:[0,.14,.02],lL:[0,.14,.02],y:0}};
const px=(p,o)=>({...PZ[p],...o});const mx=(p,q,t)=>{if(typeof p=='string')p=PZ[p];if(typeof q=='string')q=PZ[q];const o={};for(const k in p)o[k]=Array.isArray(p[k])?V.l(p[k],q[k],t):lerp(p[k],q[k]??0,t);return o};
const run=(f,k=1)=>({lean:.38,tw:.25*S(f)*k,sd:0,hd:[-.3,0,0],aR:[.95*S(f)*k,.12,1.35],aL:[-.95*S(f)*k,.12,1.35],lR:[-1.05*S(f)*k,.05,.55+.6*Math.max(0,-C(f))],lL:[1.05*S(f)*k,.05,.55+.6*Math.max(0,C(f))],y:0});
let JJ=[];
// ---- character
function ch(d,pos,ry,pose,o={}){if(typeof d=='string')d=D[d];if(typeof pose=='string')pose=PZ[pose];const s=d.s*(o.s||1),id=d.top.charCodeAt(2);const br=S(T*2.4+id)*.02;
 const legLow=l=>{const[x,,k]=l;return C(x)*1.0+Math.max(C(x+k)*1.08,C(x+k)*.9)};const gy=o.air!=null?2.1+o.air/s:Math.max(legLow(pose.lR),legLow(pose.lL),(o.min||0));
 let R=M(Tm(pos[0],pos[1]+(gy+pose.y)*s,pos[2]),RY(ry),o.root||I,Sm(s,s,s));
 const J={};const sl=o.top||d.top;
 for(const[k,sg]of[['lR',1],['lL',-1]]){const l=pose[k];const h=M(R,Tm(sg*.5,.02,0),RZ(sg*l[1]),RX(l[0]));bx(h,'pant',0,-.5,0,1.0,1.3,1.04,d.pant,CL);const kn=M(h,Tm(0,-1,0),RX(l[2]));bx(kn,'pant',0,-.36,0,1.02,1.12,1.06,d.pant,CL);bx(kn,'rib',0,-.74,0,.9,.2,.96,d.pant,CL);bx(kn,'hand',0,-.86,.14,.98,.46,1.36,d.shoe,PL);bx(kn,'soft',0,-1.02,.14,1.04,.18,1.44,d.sole,PL);J[k]=xp(kn,[0,-.9,.1])}
 const B=M(R,RX(pose.lean),RY(pose.tw),RZ(pose.sd));
 bx(B,'torso',0,1.08,0,2.1,1.98+br,1.16,sl,CL);bx(B,'rib',0,.12,0,2.0,.3,1.1,d.rib,CL);
 if(d.bare){for(const q of[-1,1])bx(B,'box',q*.5,1.1,.6,.18,1.75,.12,'#8a5a34',CL)}
 if(d.trim){bx(B,'torso',0,1.3,0,2.17,.16,1.25,d.trim,CL)}
 if(d.str||d.hoodUp){bx(B,'soft',0,1.98,-.12,1.9,.62,1.36,d.rib,CL);bx(B,'soft',0,1.75,-.66,1.5,.95,.62,sl,CL);if(d.str){bx(B,'box',0,.66,.6,1.25,.6,.14,d.rib,CL);for(const q of[-1,1]){const w=S(T*5+q)*.06;const m=M(B,Tm(q*.32,1.9,.62),RZ(w),RX(-.08));bx(m,'cyl',0,-.33,0,.085,.66,.085,'#f2f4f8',CL);bx(m,'cyl',0,-.7,0,.1,.14,.1,'#aeb6c4',ME)}}}
 if(d.coat){for(const q of[-1,1])bx(B,'box',q*.24,1.0,.61,.05,1.7,.08,'#6cc4ff',ME,{em:.6});for(let i=0;i<16;i++){const g=i/16*2*PI;put('soft',M(B,Tm(S(g)*.95,2.08+.06*S(i*4),C(g)*.6),Sm(.55,.5,.5)),d.fur,CL)}for(let i=0;i<6;i++){const q=(i-2.5)/2.5;const wv=S(T*4+i)*.08+.12+pose.lean*.4;bx(M(R,Tm(q*.92,.15,-.42),RX(wv+.1*Math.abs(q)),RZ(q*.08)),'box',0,-.8,0,.44,1.75,.1,sl,CL)}}
 if(d.rocky){for(const q of[-1,1]){for(let i=0;i<3;i++)put('rock',M(B,Tm(q*(1.25+.2*i),2.05-.22*i,(i-1)*.25),RZ(q*-.4),RY(i),Sm(.95-.15*i,.62,1.1)),'#6b6f7c',ST,{sd:i*.3})}bx(B,'box',0,.22,0,2.16,.4,1.24,'#17110d',CL);bx(B,'box',0,.22,.64,.5,.42,.1,'#c9862a',ME)}
 // arms
 for(const[k,sg]of[['aR',1],['aL',-1]]){const l=pose[k];const h=M(B,Tm(sg*1.36,1.72,0),RZ(sg*l[1]),RX(l[0]));const ac=d.bare?d.skin:sl,am=d.bare?PL:CL,ms=d.bare?'soft':'sleeve';bx(h,ms,0,-.38,0,1.0,1.42,1.0,ac,am);const e=M(h,Tm(0,-.95,0),RX(-l[2]));bx(e,d.bare?'soft':'fore',0,-.32,0,1.04,1.12,1.04,ac,am);if(!d.bare)bx(e,'rib',0,-.84,0,.84,.24,.84,d.rib,CL);
  if(d.rocky){put('rock',M(e,Tm(0,-1.0,0),RY(sg),Sm(1.5,1.35,1.5)),'#5d616e',ST);for(let i=0;i<5;i++)put('rock',M(e,Tm(S(i*1.3)*.62,-.7-.22*(i%3),C(i*1.3)*.62),RY(i),Sm(.62)),'#747986',ST,{sd:i*.2})}else{bx(e,'hand',0,-1.18,0,.84,.74,.86,d.glove||d.hand||d.skin,d.hand?IC:PL);if(!d.hand)bx(e,'hand',-sg*.34,-1.12,.3,.32,.52,.36,d.glove||d.skin,PL)}
  if(d===D.kian&&sg>0)bx(e,'cyl',0,-.99,0,.9,.1,.9,'#ffb52e',ME,{em:o.glow?1.5:.25});
  J['h'+k[1]]=xp(e,[0,-1.25,0]);J['m'+k[1]]=e}
 // head
 const N=M(B,Tm(0,2.06,.02),RY(pose.hd[1]),RX(pose.hd[0]),RZ(pose.hd[2]));bx(N,'cyl',0,.02,0,.8,.3,.8,d.skin,PL);bx(N,'head',0,.78,0,1.52,1.46,1.46,d.skin,PL);J.head=xp(N,[0,.8,0]);J.chest=xp(B,[0,1.2,0]);J.B=B;J.N=N;J.R=R;
 const f=o.face!=null?(FA[o.face]??o.face):d.face;const bl=((T+id*.37)%2.9)<.1;put('quad',M(N,Tm(0,.76,d===D.bot?.775:.742),Sm(1.34,1.34,1)),'#ffffff',PL,{tex:Math.floor(f/2)*8+(f%2)*4+(o.talk?1:bl&&!o.glow?2:0),em:o.glow||(d.mask?1.3:0)});
 if(d.hs){const hc=o.hair||d.hair;bx(N,'head',0,.95,-.1,1.62,1.36,1.5,d===D.kian?'#6c7286':hc,HA);const w=o.wind||.1;HAIR[d.hs].forEach((h,i)=>{const dr=[h.d[0]+S(T*7+i)*w*.6+(o.hx||0),h.d[1]+C(T*6+i*2)*w*.4+(o.hy||0),h.d[2]];const m=orient(h.p,dr,h.r);put(d.hs=='f'?'spikeS':'spike',M(N,m,Tm(0,h.l*.42,0),Sm(h.w*1.15,h.l*1.12,h.w)),hc,HA)})}
 if(d.bald){for(let i=0;i<5;i++)put('rock',M(N,Tm(0,1.55-.03*i*i*.4,.45-i*.28),RY(i),Sm(.4,.42,.4)),'#6b6f7c',ST,{sd:i*.2});bx(N,'head',0,.12,.1,1.36,.46,1.36,'#2a1a14',CL);for(let i=0;i<7;i++)put('spike',M(N,orient([(i-3)*.2,.12,.62],[(i-3)*.12,-1,.35],i),Tm(0,.18,0),Sm(.3,.55,.3)),'#3a241a',HA)}
 if(d.hoodUp){bx(N,'head',0,.95,-.24,1.96,1.86,1.5,sl,CL);for(const q of[-1,1])bx(N,'soft',q*.86,.8,.2,.34,1.7,1.1,sl,CL);bx(N,'soft',0,1.66,.22,1.9,.34,1.15,sl,CL);bx(N,'soft',0,.0,.25,1.6,.4,1.1,sl,CL);bx(N,'box',0,.36,.62,1.3,.62,.42,d.mask,CL)}
 if(d.scarf||o.scarf){const c=d.scarf||o.scarf;bx(N,'soft',0,.06,.02,1.9,.52,1.7,c,CL);let m=M(B,Tm(.45,2.0,-.7));for(let i=0;i<6;i++){m=M(m,RX((i?.12:1.9)+S(T*6-i*.8)*.2),RZ(S(T*5-i*.7)*.14+.06));bx(m,'soft',0,-.3,0,.62,.74,.16,c,CL);m=M(m,Tm(0,-.55,0))}}
 JJ.push(J);return J}
// ---- fx helpers
const GO='#ffb02e',IB='#4fb4ff',PU='#9a3cff',OR='#ff6a1e';
function bolt(p,q,w,c,sd,k=3,n=9,am=.16){let pr=p;const L0=V.len(V.s(q,p));const fr=Math.floor(T*22);for(let i=1;i<=n;i++){const t=i/n;const j=i<n?L0*am:0;const x=V.a(V.l(p,q,t),[(rnd(sd+i*3+fr*7)-.5)*j,(rnd(sd+i*5+fr*11)-.5)*j,(rnd(sd+i*7+fr*13)-.5)*j]);ln(pr,x,w*3.2,c,6,k*.16);ln(pr,x,w,'#ffffff',6,k*1.1);if(rnd(sd+i+fr)>.72&&L0>2)bolt1(x,V.a(x,V.k([rnd(i+fr)-.5,rnd(i+fr+4)-.5,rnd(i+fr+8)-.5],L0*.45)),w*.55,c,sd+i,k);pr=x}}
function bolt1(p,q,w,c,sd,k){let pr=p;const fr=Math.floor(T*22);for(let i=1;i<=4;i++){const x=V.a(V.l(p,q,i/4),[(rnd(sd+i+fr)-.5)*.5,(rnd(sd+i*2+fr)-.5)*.5,0]);ln(pr,x,w*2.4,c,6,k*.2);ln(pr,x,w*.7,'#ffffff',6,k*.7);pr=x}}
function orb(p,r,c,k=1){bb(p,r*4.2,c,0,.5*k);bb(p,r*1.9,c,0,1.6*k);bb(p,r*.9,'#ffffff',0,3.2*k)}
function zap(p,r,c,n=5,sd=0,k=2.5){const fr=Math.floor(T*20);for(let i=0;i<n;i++){const g=rnd(i+fr+sd)*2*PI,e=rnd(i*3+fr+sd)*PI-PI/2;bolt(p,V.a(p,[C(g)*C(e)*r,S(e)*r,S(g)*C(e)*r]),.022*Math.max(1,r*.5),c,sd+i*9,k,5,.3)}}
function sparks(p,q,n,sp,c,k=3,gr=9){if(q<0||q>1.2)return;for(let i=0;i<n;i++){const g=rnd(i+3)*2*PI,e=rnd(i*7+1)*1.5-.35,v=V.k([C(g)*C(e),S(e),S(g)*C(e)],sp*(.4+rnd(i*5)));const P=t=>[p[0]+v[0]*t,Math.max(.05,p[1]+v[1]*t-gr*t*t*.5),p[2]+v[2]*t];const f=clamp(1.2-q*(1+rnd(i)))*k;if(f>0)ln(P(Math.max(0,q-.05)),P(q),.035,c,6,f)}}
function ring(p,q,r,c,k=2,m=RX(PI/2)){if(q<0||q>1)return;const s=r*eo(q);mq(M(Tm(...p),m,Sm(s,s,s)),c,2,k*(1-q)*(1-q))}
function shards(p,q,n,sp,c,mat=IC,size=.5,gr=12,o={}){if(q<0)return;for(let i=0;i<n;i++){const g=rnd(i+30)*2*PI,e=rnd(i*7+11)*1.4-.15,v=V.k([C(g)*C(e),S(e),S(g)*C(e)],sp*(.35+.9*rnd(i*5+2)));let y=p[1]+v[1]*q-gr*q*q*.5;const fl=Math.max(.1,y);const k=size*(.3+rnd(i*9))*(o.fade?clamp(1.3-q):1);if(k<=0)continue;put(mat==IC?'crys':'rock',M(Tm(p[0]+v[0]*q,fl,p[2]+v[2]*q),RY(i+q*5*(y>.1)),RX(i*2+q*7*(y>.1)),Sm(k*(mat==IC?.4:1),k,k*(mat==IC?.4:1))),c,mat,{em:o.em||0,sd:rnd(i)})}}
function puff(p,q,n,r,c='#8fa6cc',k=.7,up=1.5){if(q<0||q>1)return;for(let i=0;i<n;i++){const g=i/n*2*PI+rnd(i)*2,d=r*(.25+.9*eo(q))*(.5+.6*rnd(i*3));bb([p[0]+C(g)*d,p[1]+.3+up*q*(.3+rnd(i*5)),p[2]+S(g)*d],r*(.35+.45*q)*(.7+.5*rnd(i*8)),c,4,1,k*(1-q)*Math.min(1,q*9),i+q,1)}}
function aura(p,h,w,c,k=1,n=16){for(let i=0;i<n;i++){const t=(T*1.7+rnd(i))%1,g=rnd(i*3)*2*PI,r=w*(.5+.5*rnd(i*7));const x=[p[0]+C(g)*r,p[1]+t*h*.7,p[2]+S(g)*r];ln(x,V.a(x,[0,h*(.3+.3*rnd(i)),0]),.13*w,c,1,k*S(t*PI))}bb(V.a(p,[0,h*.45,0]),h*.75,c,0,.28*k)}
function snow(k=1,dir=[-1.5,-2,0],n=150){const fw=V.n(V.s(CAM.t,CAM.p));for(let i=0;i<n;i++){const B=26,w=(x,c)=>((x-c+B/2)%B+B)%B+c-B/2;const c=V.a(CAM.p,V.k(fw,14));const p=[w(rnd(i)*B+dir[0]*T*(.6+rnd(i*4))+S(T+i)*.5,c[0]),w(rnd(i*2+1)*B+dir[1]*T*(.6+rnd(i*4)),c[1]),w(rnd(i*3+2)*B+dir[2]*T,c[2])];const d=V.d(V.s(p,CAM.p),fw);if(d<.8)continue;if(d<4){bb(p,.05+.03*(4-d),'#bcd6ff',7,.5*k,.2*k,i,1+rnd(i))}else bb(p,.045+.06*rnd(i*6),'#d6e7ff',3,.85*k,.8*k,i+T*2,1+rnd(i)*1.6)}}
function motes(c,k=1,n=40,p=null){for(let i=0;i<n;i++){const o=p||V.a(CAM.p,V.k(V.n(V.s(CAM.t,CAM.p)),7));const t=(T*.35+rnd(i))%1;bb([o[0]+(rnd(i*3)-.5)*9+S(T*2+i)*.3,o[1]-3+t*8,o[2]+(rnd(i*7)-.5)*9],.045+.05*rnd(i*2),c,0,3.5*k*S(t*PI))}}
function rays(c='#3f7cff',k=.10){for(let i=0;i<7;i++){const x=-18+i*6+S(T*.3+i)*.6;ln([x-9,34,-22-3*(i%3)],[x+3,-3,-14-3*(i%3)],1.4+rnd(i)*1.7,c,1,k*(.6+.5*S(T*.7+i*2)))}}
// ---- arena
function hid(x,z,near,cor,gap){const p=CAM.p,t=CAM.t,dx=t[0]-p[0],dz=t[2]-p[2],l=Math.hypot(dx,dz)||1,ax=x-p[0],az=z-p[2];if(Math.hypot(ax,az)<near)return true;const k=(ax*dx+az*dz)/l,o=Math.abs(ax*dz-az*dx)/l;return k>-2&&k<l+gap&&o<cor}
function idol(x,z,ry,s=1,em=1){if(hid(x,z,18,9,6))return;const m=M(Tm(x,-1,z),RY(ry),RX(-.05),Sm(s));const c='#56617c';const b2=(x,y,z,a,b,c0,r=0,o={})=>put(o.m||'box',M(m,Tm(x,y,z),RZ(r),Sm(a,b,c0)),o.c||c,o.mt??ST,{sd:o.sd||rnd(x*3+y),em:o.em||0});
 b2(0,9,0,15,20,8,0,{m:'head'});b2(0,14.2,3.8,15.5,2.6,3.2);b2(-3.9,13.2,4.4,6.6,1.7,2.2,-.24);b2(3.9,13.2,4.4,6.6,1.7,2.2,.24);b2(0,9.8,4.4,2.6,5.6,2.6);b2(-5.6,7.6,3.6,3.6,6,2);b2(5.6,7.6,3.6,3.6,6,2);b2(0,3.8,4.0,9.6,3.2,1.8);for(const q of[-1,1]){b2(q*3.7,11.0,3.9,3.3,1.2,.7,q*.2,{c:'#4fb4ff',mt:PL,em:2.2*em});b2(q*8.6,18.5,0,2.6,9,2.8,q*-.5,{m:'spikeS',c:'#6d7893'});b2(q*7.4,16,0,3,4,4,q*-.3)}
 for(let i=0;i<6;i++)b2((i-2.5)*1.5,6.05,4.3,.95,1.5,1.0,0,{c:'#7a86a2'});b2(0,6.0,3.9,8.6,1.7,.6,0,{c:'#1a4c86',mt:PL,em:.9*em})}
function pillar(x,z,h,tl=0,ta=0,br=0){if(hid(x,z,6,3.4,1))return;const m=M(Tm(x,0,z),RY(ta),RZ(tl));put('box',M(m,Tm(0,.5,0),Sm(4.6,1.4,4.6)),'#6a7690',ST);put('col',M(m,Tm(0,1+h/2,0),Sm(3.1,h,3.1)),'#76829c',ST,{sd:rnd(x)});if(!br){put('box',M(m,Tm(0,h+1.4,0),Sm(4.8,1.2,4.8)),'#6a7690',ST)}else for(let i=0;i<4;i++)put('rock',M(m,Tm(C(i*1.6)*.9,h+1+.3*(i%2),S(i*1.6)*.9),RY(i),Sm(1.7,1.4,1.6)),'#6d7993',ST,{sd:i*.2})}
function cluster(x,z,s,n=7,sd=0,grow=1,c='#3f8ee0',cull=true){if(cull&&hid(x,z,5+s*1.5,2.4+s*1.1,1.5))return;for(let i=0;i<n;i++){const g=i/n*2*PI+rnd(i+sd)*.8,l=i?.35+.5*rnd(i*3+sd):.06,h=s*(i?.7+1.1*rnd(i*5+sd):2.1)*eo(grow*1.4-i*.05);if(h<=.02)continue;const w=s*(.22+.22*rnd(i*7+sd));put('crys',M(Tm(x+S(g)*s*.42*(i?1:0),0,z+C(g)*s*.42*(i?1:0)),RY(g),RX(l),Tm(0,h*.42,0),Sm(w*1.6,h,w*1.6)),c,IC)}}
function arena(o={}){put('slab',M(Tm(0,-.5,0),Sm(300,1,300)),'#48629a',SN);
 for(let i=0;i<26;i++){const r=3+rnd(i)*13,g=i*2.4;put('box',M(Tm(C(g)*r,-.16+.1*rnd(i*3),S(g)*r),RY(rnd(i*5)*3),RX((rnd(i)-.5)*.05),Sm(3+rnd(i*2)*2.6,.5,2.6+rnd(i*4)*2)),'#5f6c88',ST,{sd:rnd(i*9)})}
 for(let i=0;i<34;i++){const r=13+rnd(i*3)*30,g=i*2.39+1;put('sph',M(Tm(C(g)*r,-.5,S(g)*r),Sm(7+rnd(i)*9,2+rnd(i*2)*2.4,6+rnd(i*7)*8)),'#5674ad',SN)}
 idol(0,-40,0,1.9,o.eye??1);idol(-33,-34,.75,1.5,o.eye??1);idol(33,-34,-.75,1.5,o.eye??1);idol(-42,4,PI/2,1.7,o.eye??1);idol(42,4,-PI/2,1.7,o.eye??1);idol(0,44,PI,1.8,o.eye??1);idol(-34,36,2.4,1.5,o.eye??1);idol(34,36,-2.4,1.5,o.eye??1);
 [[-13,-19,19,.12,0],[13,-20,22,-.03,1],[-21,-9,12,.3,2,1],[22,-7,18,.05,0],[-23,14,20,-.05,0],[22,16,9,.1,1,1],[-11,24,18,.05,2],[12,25,20,-.13,0],[-33,-16,24,.02,0],[33,-18,24,.03,0]].forEach((p,i)=>{if(o.noP!==i)pillar(...p)});
 for(let i=0;i<26;i++){const r=11.5+rnd(i*4+2)*17,g=i*2.4+.5;cluster(C(g)*r,S(g)*r,1.1+rnd(i*6)*2.1,6+(i%3),i*13)}
 for(let i=0;i<30;i++){const r=7+rnd(i*8)*20,g=i*1.9;const x=C(g)*r,z=S(g)*r;if(!hid(x,z,4,1.5,0))put('rock',M(Tm(x,.1,z),RY(i),Sm(.5+rnd(i)*1.2)),'#66728e',ST,{sd:rnd(i)})}}
function snowfield(){put('slab',M(Tm(0,-.5,0),Sm(300,1,300)),'#a9bfe0',SN);for(let i=0;i<50;i++){const r=9+rnd(i*3)*50,g=i*2.39+1;put('sph',M(Tm(C(g)*r,-.6,S(g)*r),Sm(9+rnd(i)*12,2+rnd(i*2)*3,8+rnd(i*7)*8)),'#b4c8e6',SN)}
 for(let i=0;i<44;i++){const r=13+rnd(i*5)*40,g=i*2.4,x=C(g)*r,z=S(g)*r;if(hid(x,z,8,4,0))continue;const h=8+rnd(i)*9;put('cyl',M(Tm(x,1.5,z),Sm(.7,4,.7)),'#3a3038',CL);for(let k=0;k<4;k++)put('spikeS',M(Tm(x,2.4+k*h*.19+h*.16,z),RY(k+i),Sm(h*(.5-k*.09),h*.36,h*(.8-k*.144))),k%2?'#5f7da0':'#8aa6c8',SN)}}
