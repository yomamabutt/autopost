// Tiny Genius shared engine for HyperFrames reels. A reel's scenes.js adds V = {scene: (lt, t) => svg}.
const INK="#1c1c22",YEL="#ffd60a",RED="#e83434",BLUE="#2f7de1",NAVY="#1f3a93",GRN="#28aa5a",SKIN="#f2c9a0",CREAM="#fff4e0",
 OR="#f7952e",ORD="#d96f12",BEL="#ffe3bd",WHITE="#fff";
const {sin,cos,PI,abs,min,max,floor}=Math;
const cl=(x,a=0,b=1)=>min(b,max(a,x)), mix=(a,b,k)=>a+(b-a)*k;
const sm=x=>{x=cl(x);return x*x*(3-2*x)}, back=x=>{x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2};
const ramp=(t,a,d)=>sm((t-a)/d);
const rad=d=>d*PI/180;
const g=(tr,...c)=>`<g transform="${tr}">${c.join("")}</g>`;
const op=(o,...c)=>`<g opacity="${o}">${c.join("")}</g>`;
const st=(w=9,c=INK)=>`stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
const C=(x,y,r,f,s=st())=>`<circle cx="${x}" cy="${y}" r="${max(0,r)}" fill="${f}" ${s}/>`;
const EL=(x,y,a,b,f,s=st())=>`<ellipse cx="${x}" cy="${y}" rx="${max(0,a)}" ry="${max(0,b)}" fill="${f}" ${s}/>`;
const R=(x,y,w,h,r,f,s=st())=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${s}/>`;
const P=(d,f="none",s=st())=>`<path d="${d}" fill="${f}" ${s}/>`;
const T=(x,y,s,z,f=INK,o="")=>`<text x="${x}" y="${y}" font-size="${z}" fill="${f}" text-anchor="middle" dominant-baseline="central" ${o}>${s}</text>`;
const TO=(x,y,s,z,f=WHITE,w=18)=>T(x,y,s,z,f,`stroke="${INK}" stroke-width="${w}" stroke-linejoin="round" paint-order="stroke"`);
const popAt=(lt,a,x,y,...c)=>lt<a?"":g(`translate(${x} ${y}) scale(${max(.01,back((lt-a)/.28))})`,...c);
const tag=(s,z,bg,f=WHITE,rot=0)=>{const w=s.length*z*.74+56;return g(`rotate(${rot})`,R(-w/2+8,-z*.8+9,w,z*1.6,24,INK),R(-w/2,-z*.8,w,z*1.6,24,bg),T(0,2,s,z,f))};
const stamp=(lt,a,x,y,s,z,col,rot=-9)=>{if(lt<a)return"";const k=mix(2.4,1,sm((lt-a)/.13)),w=s.length*z*.74+60;
 return g(`translate(${x} ${y}) rotate(${rot}) scale(${k})`,R(-w/2,-z*.85,w,z*1.7,18,WHITE,st(14,col)),T(0,2,s,z,col))};

// ---------------------------------------------------------------- timings
const L=DATA.lines; const by={};
L.forEach((l,i)=>{(by[l.scene]=by[l.scene]||[]).push(l)});
const SC=[];L.forEach(l=>{const p=SC[SC.length-1];if(p&&p.k===l.scene)return;SC.push({k:l.scene,s:SC.length?l.s-.1:0})});
SC.forEach((s,i)=>s.e=i+1<SC.length?SC[i+1].s:DATA.total);
const clean=w=>w.toLowerCase().replace(/[^a-z0-9]/g,"");
const wt=(scene,word)=>{for(const l of by[scene])for(const w of l.words)if(clean(w.w)===clean(word))return w.s-SC.find(s=>s.k===scene).s;throw Error(scene+" "+word)};
const fr=(scene,n=0)=>by[scene].filter(l=>l.who)[n].s-SC.find(s=>s.k===scene).s;
const mouth=(t,who)=>{for(const l of L){if((l.who||null)!==who)continue;if(who&&t>=l.s&&t<l.e)return .35+.65*abs(sin((t-l.s)*20));
 for(const w of l.words)if(t>=w.s&&t<w.e)return .45+.55*abs(sin((t-w.s)*22))}return 0};

// ---------------------------------------------------------------- backgrounds (scene area is y 0 to 1190)
const sky=(a,b)=>`<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient><rect width="1080" height="1200" fill="url(#sk)"/>`;
const cloud=(x,y,s,o=.95)=>g(`translate(${x} ${y}) scale(${s})`,op(o,P("M-110 40a46 46 0 0 1 8-90a70 70 0 0 1 128-18a52 52 0 0 1 84 48a34 34 0 0 1-6 60Z",WHITE,"")));
const wrap=(v,m)=>((v%m)+m)%m;
function burst(t,a,b,cx=540,cy=690){let s=`<rect width="1080" height="1200" fill="${a}"/>`;let d="";for(let i=0;i<14;i++){const q=i*PI/7+t*.25;d+=`M${cx} ${cy}L${cx+1400*cos(q)} ${cy+1400*sin(q)}L${cx+1400*cos(q+PI/14)} ${cy+1400*sin(q+PI/14)}Z`}return s+P(d,b,"")}
const head=(s,bg=INK,f=(window.LOOK||{}).hi||YEL,z=52)=>g("translate(540 292)",tag(s,z,bg,f));
const banner=(a,b,k=1)=>g(`translate(540 335) scale(${k})`,R(-406,-108,836,236,34,INK),R(-418,-120,836,236,34,(window.LOOK||{}).paper||YEL),T(0,-55,a,min(65,770/(a.length*.74))),T(0,42,b,min(81,770/(b.length*.74)),(window.LOOK||{}).ink||RED));

const bubble=(lt,a,b,y=595)=>popAt(lt,.2,540,y,P("M-370 -100H370a40 40 0 0 1 40 40V60a40 40 0 0 1-40 40H-160L-215 150L-225 100H-370a40 40 0 0 1-40-40V-60a40 40 0 0 1 40-40Z",WHITE),T(0,-42,a,min(52,740/(a.length*.74)),BLUE),T(0,40,b,min(60,740/(b.length*.74)),BLUE));
const follow=(lt,t,y=815)=>popAt(lt,.5,540,y,g(`scale(${1+.025*sin(t*7)})`,R(-342,-58,700,132,66,INK),R(-350,-66,700,132,66,RED),T(0,2,"FOLLOW FOR MORE",60,WHITE)));
// ---------------------------------------------------------------- hosts
function host(x,feet,s,t,o){const bob=o.talk?8*abs(sin(t*9)):4*sin(t*2.4),col=o.friend?RED:BLUE;const arm=(d,a,b)=>{const x1=d*62,y1=-250,x2=x1+d*78*cos(a),y2=y1-78*sin(a),x3=x2+d*70*cos(b),y3=y2-70*sin(b);return P(`M${x1} ${y1}L${x2} ${y2}L${x3} ${y3}`,"none",st(17))+C(x3,y3,18,SKIN,st(7))};
 const w=.18*sin(t*8);const a=o.up?arm(-1,.2,1.1+w)+arm(1,.2,1.1-w):o.wave?arm(-1,-.9,-1.4)+arm(1,.6,1.25+w*2):o.friend?arm(-1,-1,-1.5)+arm(1,-1,-1.5):arm(-1,-.9,-1.3)+arm(1,.35,.8+w);
 const E=d=>C(d*31,-8,25,WHITE,st(6))+(o.blink?P(`M${d*31-24} -8h48`,"none",st(8)):C(d*31+o.look[0]*10,-8+o.look[1]*10,11,INK,""));
 return EL(x,feet+6,110*s,18*s,"#00000022","")+g(`translate(${x} ${feet}) scale(${s})`,P("M-26 -110L-32 -4H-58M26 -110L32 -4H58","none",st(17)),g(`translate(0 ${-bob})`,P("M-70 -278H70L54 -104H-54Z",col),a,g(`translate(0 -372) rotate(${3*sin(t*2+(o.friend?1:0))})`,C(0,0,98,SKIN),
  o.friend?P("M-100 -8L-122 -58L-92 -60L-96 -108L-56 -92L-34 -134L-4 -100L34 -132L52 -94L94 -106L90 -60L122 -54L100 -8C80 -52 -80 -52 -100 -8Z","#7a4a26"):P("M-100 -28C-100 -132 100 -132 100 -28Z",NAVY)+R(20,-46,150,28,14,NAVY),
  E(-1),E(1),o.talk>.05?EL(0,50,19,7+21*o.talk,"#8c1f2b",st(6)):P("M-26 46Q0 64 26 46","none",st(7)))))}
// ---------------------------------------------------------------- reusable faces and people
function face(x,y,s,o={}){const lk=o.look||[0,0],lid=o.lid||0,e=d=>EL(d*30,0,24,26,WHITE,st(6))+C(d*30+lk[0]*9,lk[1]*9,11,INK,"")+(lid?P(`M${d*30-26} ${-26+30*lid}h52`,"none",st(9)):"");
 return g(`translate(${x} ${y}) scale(${s})`,e(-1),e(1),o.open?EL(0,58,18,8+18*o.open,"#8c1f2b",st(6)):P(o.sad?"M-22 66Q0 44 22 66":"M-24 52Q0 76 24 52","none",st(8)))}
// guy: head and body, neck at (0,0). o: coat, hair, skin, specs, arms [left,right] angles in degrees (90 = up), top (svg on the head)
function guy(x,y,s,o={}){const sk=o.skin||SKIN,arm=(d,a)=>{const q=rad(a),x1=d*98,y1=96,x2=x1+d*150*cos(q),y2=y1-150*sin(q);return P(`M${x1} ${y1}L${x2} ${y2}`,"none",st(36))+P(`M${x1} ${y1}L${x2} ${y2}`,"none",st(20,o.coat||WHITE))+C(x2,y2,24,sk,st(7))},A=o.arms||[-60,-60];
 return g(`translate(${x} ${y}) rotate(${o.rot||0}) scale(${s})`,arm(-1,A[0]),arm(1,A[1]),P("M-110 330V80C-110 10 110 10 110 80V330Z",o.coat||WHITE),P("M-30 30L0 92L30 30",o.shirt||"#7fb7d8"),C(0,-70,112,sk),P("M-114 -90C-122 -212 122 -212 114 -90C62 -142 -62 -142 -114 -90Z",o.hair||"#7a4a26"),face(0,-68,1.15,o),
  o.specs?C(-35,-68,38,"none",st(8))+C(35,-68,38,"none",st(8)):"",o.top||"")}
// ---------------------------------------------------------------- captions
const G=[];L.forEach(l=>{if(l.scene==="ask"||(l.scene==="hook"&&!l.who))return;let cur=[];const push=()=>{if(cur.length)G.push({w:cur,who:l.who});cur=[]};
 l.words.forEach(w=>{if(cur.length&&(cur.length>=3||cur.map(x=>x.w).join(" ").length+w.w.length>15))push();cur.push(w);if(/[.?!,]$/.test(w.w))push()});push()});
G.forEach((q,i)=>{q.s=q.w[0].s-.06;q.e=i+1<G.length?min(G[i+1].w[0].s-.06,q.w[q.w.length-1].e+.35):q.w[q.w.length-1].e+.3});
function caption(t){const q=G.find(q=>t>=q.s&&t<q.e);if(!q)return"";const k=.8+.2*back((t-q.s)/.18);let on=0;q.w.forEach((w,i)=>{if(t>=w.s-.04)on=i});const n=q.w.map(w=>w.w).join(" ").length,z=min(92,880/(n*.72));
 return g(`translate(530 1196) scale(${k})`,`<text text-anchor="middle" dominant-baseline="central" font-size="${z}" stroke="${INK}" stroke-width="22" stroke-linejoin="round" paint-order="stroke" xml:space="preserve">`+q.w.map((w,i)=>`<tspan fill="${i===on?(q.who?"#ff9d92":HI):WHITE}">${w.w.toUpperCase()}${i<q.w.length-1?" ":""}</tspan>`).join("")+`</text>`)}

const LK=window.LOOK||{},HI=LK.hi||YEL,GF=LK.gray?'filter="url(#gray)"':"";
function draw(t){let i=SC.length-1;while(i>0&&t<SC[i].s)i--;const s=SC[i],lt=t-s.s,ft=mouth(t,"friend"),nt=mouth(t,null),ask=s.k==="ask";
 const cut=floor(lt/2.6),z=ask||s.k==="stare"?1:(cut%2?1.06:1)+.025*cl((lt-cut*2.6)/2.6);
 const hit=DATA.hits.reduce((m,h)=>t>=h&&t<h+.35?max(m,1-(t-h)/.35):m,0),sx=14*hit*sin(t*95),sy=12*hit*cos(t*83);
 const bl=wrap(t,3.7)<.12;
 let o=(LK.gray?`<filter id="gray" x="0" y="0" width="1" height="1" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/></filter>`:"")+`<clipPath id="pan"><rect width="1080" height="1190"/></clipPath><g clip-path="url(#pan)">`+g(`translate(${540+sx} ${240+sy}) scale(${z}) translate(-540 -240)`,V[s.k](lt,t))+`</g>`
 +`<g ${GF}>`+`<rect y="1190" width="1080" height="730" fill="${CREAM}"/><rect y="1650" width="1080" height="270" fill="#e8d2b0"/><path d="M-10 1190H1090" ${st(12)}/><path d="M-10 1650H1090" ${st(8)}/>`
 +(LK.away&&LK.away(t)?"":host(300,1700,.95,t,{talk:nt,up:!!ft,wave:ask,look:ft?[.9,0]:[.5,-.8],blink:bl}))+host(765,1700,.88,t,{friend:1,talk:ft,up:!!ft,wave:ask&&lt>1,look:ft?[-.2,-.3]:[-.4,-.8],blink:wrap(t+1.4,4.3)<.12})+`</g>`;
 // wipe between scenes: two stripes that cross the picture
 for(const c of SC.slice(1)){const u=(t-c.s+.15)/.3;if(u>0&&u<1){const x=mix(-1500,1300,u);o+=`<g clip-path="url(#pan)">`+P(`M${x} -20h900l-260 1240h-900Z`,LK.gray?WHITE:YEL,"")+P(`M${x+150} -20h560l-260 1240h-560Z`,INK,"")+`</g><path d="M-10 1190H1090" ${st(12)}/>`}}
 return o+R(375,120,330,74,37,INK,st(6,HI))+T(540,158,"TINY GENIUS",36,HI)+(LK.over?LK.over(t):"")+caption(t)}
