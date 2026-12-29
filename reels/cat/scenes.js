// Tiny Genius, HyperFrames edition. draw(t) returns the whole picture as SVG.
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

// ---------------------------------------------------------------- the cat
function face(o={}){const lid=o.lid??.45,lk=o.look||[0,0],bl=o.blink||0;
 const eye=s=>{const x=s*38;const h=24*(1-bl);return `<clipPath id="e${s}${o.id||""}"><ellipse cx="${x}" cy="-8" rx="25" ry="${max(2,h)}"/></clipPath>`+
  EL(x,-8,25,max(2,h),"#e9f7a8",st(6))+`<g clip-path="url(#e${s}${o.id||""})">`+EL(x+lk[0]*9,-6+lk[1]*8,8,17,INK,"")+C(x+lk[0]*9-3,-12+lk[1]*8,4,WHITE,"")+R(x-30,-40,60,8+48*lid,0,ORD,st(6))+`</g>`};
 return P("M-88 -30 L-86 -112 L-30 -78Z",OR)+P("M88 -30 L86 -112 L30 -78Z",OR)+P("M-74 -55 L-74 -90 L-48 -74Z","#ffb3a7","")+P("M74 -55 L74 -90 L48 -74Z","#ffb3a7","")
 +EL(0,0,102,86,OR)+P("M0 -80V-50M-24 -76L-20 -52M24 -76L20 -52","none",st(10,ORD))+EL(-24,38,34,25,BEL,"")+EL(24,38,34,25,BEL,"")
 +eye(-1)+eye(1)+P("M-13 20H13L0 34Z","#f2788a",st(5))
 +(o.open?EL(0,54,16,10+14*o.open,"#8c1f2b",st(6)):P(o.smile?"M-26 44Q-12 58 0 42Q12 58 26 44":"M-24 54Q0 40 24 54","none",st(7)))
 +P("M-60 32L-128 20M-60 44L-128 50M60 32L128 20M60 44L128 50","none",st(4))
 +(o.shades!==undefined?g(`translate(0 ${o.shades})`,R(-78,-34,70,50,14,INK),R(8,-34,70,50,14,INK),P("M-10 -24H10","none",st(12)),P("M-66 -22L-48 -4M20 -22L38 -4","none",st(6,WHITE))):"")}
// One half of the cat. roll 0 = feet down, 180 = feet up; belly and stripes slide round the body to sell the turn.
function half(d,roll,ext,col,dk,o={}){const c=cos(rad(roll)),s=sin(rad(roll)),id=(d<0?"f":"b")+(o.id||"");
 const leg=x=>{const y0=c*42,len=44+78*ext,y1=c*(48+len)+s*14,wob=(o.wob||0)*sin((o.t||0)*17+x)*16;
  return P(`M${d*x} ${y0}L${d*x+wob} ${y1}`,"none",st(46))+P(`M${d*x} ${y0}L${d*x+wob} ${y1}`,"none",st(29,col))+EL(d*x+wob-6,y1,27,20,BEL,st(7))};
 const legs=leg(78)+leg(148), B=`x="${d<0?-205:-20}" y="-74" width="225" height="148" rx="66"`;
 return (d>0?P(`M190 0C270 ${-c*20} 250 ${-c*130+20*sin((o.t||0)*6)} 330 ${-c*120}`,"none",st(42))+P(`M190 0C270 ${-c*20} 250 ${-c*130+20*sin((o.t||0)*6)} 330 ${-c*120}`,"none",st(25,col)):"")
 +(s<=.25?legs:"")+`<clipPath id="h${id}"><rect ${B}/></clipPath><rect ${B} fill="${col}" ${st()}/><g clip-path="url(#h${id})">`
 +(s>-.3?EL(d*100,c*66,100,22+34*max(0,s),BEL,""):"")+(s<.6?[50,95,140].map(x=>P(`M${d*x} ${-c*74-26*(1-abs(c))}V${-c*26+20*(1-abs(c))}`,"none",st(13,dk))).join(""):"")
 +`<rect x="-230" y="34" width="460" height="60" fill="#000" opacity=".08"/></g>`+(s>.25?legs:"")
 +(d<0&&!o.nohead?g(`translate(-222 ${-14*c}) rotate(${-roll}) scale(.95)`,face({...(o.face||{}),id})):"")
 +(d>0&&o.twin?g(`translate(222 ${-14*c}) rotate(${roll}) scale(.95)`,face({lid:.1,open:.6,id:"tw"})):"")}
function cat(x,y,s,o){const b=o.bend||0,gap=o.gap||0;const c2=o.two?["#5bb8f5","#2c86c9"]:[OR,ORD];
 return g(`translate(${x} ${y}) rotate(${o.rot||0}) scale(${s})`,
  g(`translate(${gap} 0) rotate(${-b})`,half(1,o.rb??180,o.lb??.6,c2[0],c2[1],o)),g(`translate(${-gap} 0) rotate(${b})`,half(-1,o.rf??180,o.lf??.6,OR,ORD,o)))}
function sit(x,y,s,o={}){return g(`translate(${x} ${y}) scale(${s*(o.sx||1)} ${s*(o.sy||1)})`,
 P(`M70 150C190 160 190 40 ${150+16*sin((o.t||0)*3)} 0`,"none",st(42)),P(`M70 150C190 160 190 40 ${150+16*sin((o.t||0)*3)} 0`,"none",st(25,OR)),
 P("M-100 170C-120 20 -70 -40 0 -40S120 20 100 170Z",OR),EL(0,90,48,68,BEL,""),P("M-78 60L-50 66M-86 95L-56 98M78 60L50 66M86 95L56 98","none",st(11,ORD)),
 EL(-38,170,34,21,BEL,st(7)),EL(38,170,34,21,BEL,st(7)),g(`translate(0 -80) rotate(${o.tilt||0})`,face(o.face||{})))}

// ---------------------------------------------------------------- backgrounds (scene area is y 0 to 1190)
const sky=(a,b)=>`<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient><rect width="1080" height="1200" fill="url(#sk)"/>`;
const cloud=(x,y,s,o=.95)=>g(`translate(${x} ${y}) scale(${s})`,op(o,P("M-110 40a46 46 0 0 1 8-90a70 70 0 0 1 128-18a52 52 0 0 1 84 48a34 34 0 0 1-6 60Z",WHITE,"")));
const wrap=(v,m)=>((v%m)+m)%m;
function falling(t){let s=sky("#4db4f5","#c9efff");
 for(const [x,o,z,v] of [[160,0,.7,380],[880,500,.8,430],[420,900,.55,330],[700,250,.5,300]])s+=cloud(x,1350-wrap(t*v+o,1600),z,.8);
 s+=R(-90,-40,190,1300,0,"#c96b4a");for(let i=0;i<6;i++){const y=1300-wrap(t*900+i*260,1560);s+=R(8,y,64,110,8,"#ffe9a8",st(7))}
 for(const [x,o] of [[230,0],[330,700],[770,300],[900,900],[1010,500],[560,1200]]){const y=1300-wrap(t*2100+o,1700);s+=P(`M${x} ${y}v150`,"none",st(7,"#ffffffaa"))}
 return s}
function burst(t,a,b,cx=540,cy=690){let s=`<rect width="1080" height="1200" fill="${a}"/>`;let d="";for(let i=0;i<14;i++){const q=i*PI/7+t*.25;d+=`M${cx} ${cy}L${cx+1400*cos(q)} ${cy+1400*sin(q)}L${cx+1400*cos(q+PI/14)} ${cy+1400*sin(q+PI/14)}Z`}return s+P(d,b,"")}
const head=(s,bg=INK,f=YEL,z=52)=>g("translate(540 292)",tag(s,z,bg,f));
const banner=(a,b,k=1)=>g(`translate(540 335) scale(${k})`,R(-406,-108,836,236,34,INK),R(-418,-120,836,236,34,YEL),T(0,-55,a,65),T(0,42,b,81,RED));

// ---------------------------------------------------------------- scenes: f(lt, t)
const V={
hook(lt,t){return falling(t)+cat(555,800+26*sin(t*5),1.12,{rf:180+9*sin(t*6),rb:180-9*sin(t*6),lf:.7,lb:.7,wob:1,t,bend:7*sin(t*4),rot:7*sin(t*3),face:{lid:lt>fr("hook")?.45:.02,open:lt>fr("hook")?0:.8}})
 +banner("WHY DO CATS LAND","ON THEIR FEET?")},
air(lt,t){const a=wt("air","air");return falling(t)+cat(555,740+20*sin(t*5),1.12,{rf:180,rb:180,lf:1,lb:1,wob:2.2,t,rot:10*sin(t*4),face:{lid:.02,look:[sin(t*9),0],open:.4}})
 +head("NOTHING TO PUSH ON")+["AIR","MORE AIR","STILL AIR"].map((s,i)=>popAt(lt,a+i*.13,[270,790,520][i],[480,560,1010][i],TO(0,0,s,[70,58,64][i],WHITE,16))).join("")},
ear(lt,t){const a=wt("ear","down"),k=ramp(lt,a-.35,.35),ang=k>=1?0:(1-k)*(lt*620%360);const sh=lt>a&&lt<a+.3?8*sin(lt*90):0;
 return burst(t,"#7b4fd6","#8d63e6")+g(`translate(${400+sh} 760) scale(2.7)`,face({lid:.2,look:[.8,-.8]}))
 +P("M590 520L735 560","none",st(12,YEL))+g(`translate(780 690)`,C(0,0,172,INK,""),C(-6,-8,166,"#ffe1ea"),
  P("M-70 40C-120 -60 -30 -130 20 -60C70 -140 130 -30 60 20","none",st(30,"#f28ba8")),P("M20 60c50-20 70 40 25 55s-70-20-40-50","none",st(18,"#f28ba8")),
  g(`rotate(${ang})`,P("M0 -96V50","none",st(40)),P("M-52 30H52L0 116Z",RED,st(9)),P("M0 -96V44","none",st(22,RED))),C(0,-20,17,YEL,st(7)))
 +head("BUILT-IN BALANCE SENSOR",INK,YEL,44)+popAt(lt,a,780,945,TO(0,0,"DOWN!",84,YEL))},
bend(lt,t){const a=wt("bend","bends"),f=fr("bend"),k=back((lt-a)/.4)*(lt>a),q=ramp(lt,f-.05,.2);
 return burst(t,"#ffd84d","#ffe37a")+cat(545,740+12*sin(t*4),1.22-.12*q,{rf:180,rb:180,lf:.6,lb:.6,t,bend:34*k,two:lt>a+.5,gap:60*q,twin:q>.3,face:{lid:q>.3?.05:.45,look:[q,0]}})
 +head(q>.3?"TWO CATS?!":"STEP 1: BEND")+(q<.3?popAt(lt,wt("bend","front"),250,1050,tag("FRONT",48,OR,INK,-5))+popAt(lt,wt("bend","back"),830,1050,tag("BACK",48,BLUE,WHITE,5)):"")},
front(lt,t){const a=wt("front","tucks"),b=wt("front","spins"),c=wt("front","figure")-.1;
 if(lt<c){const k=ramp(lt,a,.18),r=180+180*ramp(lt,b-.05,.5),on=lt>b-.05&&lt<b+.5;
  return burst(t,"#ff8fb8","#ffa6c8")+cat(545,730,1.2,{rf:r,rb:180-12*ramp(lt,b,.5),lf:mix(.8,-.25,k),lb:.95,two:1,t,bend:20*(1-ramp(lt,b,.5)),face:{lid:.45}})
  +(on||lt>b?op(on?1:.35,P("M210 560A190 190 0 0 1 420 560M420 560l-8-50M420 560l-50 4M420 930A190 190 0 0 1 210 930M210 930l8 50M210 930l50-4","none",st(16,WHITE))):"")+head("FRONT LEGS IN = FAST SPIN",INK,YEL,42)}
 const l=lt-c,w=cos(l*17),y=700-14*abs(sin(l*5));
 return sky("#27418f","#7fb4ee")+P("M540 -60L200 1050H880Z","#ffffff33","")+EL(540,1040,470,110,"#e8f8ff")+P("M330 1035C450 1080 640 1080 750 1030M420 1070C500 1010 600 1010 690 1066","none",st(6,"#a9d8f0"))
 +g(`translate(540 ${y}) scale(${(abs(w)*.75+.25)*1.25} 1.25)`,P("M-22 90V235M22 90V235","none",st(40)),P("M-22 90V235M22 90V235","none",st(24,OR)),P("M-52 262H4M-6 262H52","none",st(9,"#b9c7d6")),R(-54,-30,108,150,50,OR),P("M-60 80L-150 130L-90 142L-50 162L0 146L50 162L90 142L150 130L60 80Z","#ff6fae"),P("M-40 -10L-15 -130M40 -10L15 -130","none",st(36)),P("M-40 -10L-15 -130M40 -10L15 -130","none",st(21,OR)),g("translate(0 -80)",face({lid:.5})),P("M0 -172l-34 -24v46zM0 -172l34 -24v46z","#ff6fae",st(7)))
 +[0,1,2].map(i=>op(.7,EL(540,560+i*170,250+20*sin(l*20+i),26,"none",st(7,WHITE)))).join("")+head("GRACEFUL. SORT OF.")
 +[[200,480],[880,520],[240,860],[850,850]].map(([x,q],i)=>g(`translate(${x} ${q}) scale(${.6+.5*abs(sin(l*5+i))})`,P("M0 -40L9 -9L40 0L9 9L0 40L-9 9L-40 0L-9 -9Z",YEL,st(6)))).join("")},
back(lt,t){const a=wt("back","stick");return burst(t,"#6ccbf5","#86d8fb")+cat(545,740,1.2,{rf:0,rb:168-6*sin(t*2),lf:-.25,lb:mix(.5,1.25,back((lt-a)/.3)*(lt>a)),two:1,t})
 +head("BACK LEGS OUT = SLOW",INK,YEL,48)+popAt(lt,wt("back","barely"),820,1050,tag("zzz...",50,WHITE,INK,-6))},
swap(lt,t){const a=wt("swap","out"),b=wt("swap","in"),c=wt("swap","catches")-.05,k=ramp(lt,c,.55);
 return burst(t,"#3fc796","#5bd6a9")+cat(550,740+(lt>c+.55?-18*abs(sin((lt-c-.55)*9))*max(0,1-(lt-c-.55)*1.5):0),1.2,{rf:-10*k*(1-k)*4,rb:168+192*k,lf:mix(-.25,1,ramp(lt,a,.18)),lb:mix(1.25,k>=1?1:-.25,k>=1?1:ramp(lt,b,.18)),two:k<1,t,face:{lid:.45}})
 +head(k>=1?"FEET: DOWN.":"NOW SWAP!")+(k<1?popAt(lt,a,250,1050,tag("LEGS OUT",44,OR,INK,-4))+popAt(lt,b,810,1050,tag("LEGS IN",44,BLUE,WHITE,4)):popAt(lt,c+.55,550,1030,tag("TA-DA",62,YEL,INK,-4)))},
spine(lt,t){const c=wt("spine","and")-.05;
 if(lt<c){const A=70*back((lt-.35)/.5)*(lt>.35);let d="",s="";for(let i=0;i<=40;i++){const x=250+i*15,y=740+A*sin(i*.32+t*6);d+=(i?"L":"M")+x+" "+y;if(i%3===1)s+=C(x,y,13,WHITE,st(5))}
  const yb=740+A*sin(40*.32+t*6),ya=740+A*sin(t*6);
  return burst(t,"#a4dc55","#b6e76c")+P(`M850 ${yb}C930 ${yb} 900 ${yb-140} 970 ${yb-170}`,"none",st(40))+P(`M850 ${yb}C930 ${yb} 900 ${yb-140} 970 ${yb-170}`,"none",st(24,OR))
  +P(`M330 ${ya+40}V960M400 ${ya+40}V960M730 ${yb+40}V960M800 ${yb+40}V960`,"none",st(44))+P(`M330 ${ya+40}V960M400 ${ya+40}V960M730 ${yb+40}V960M800 ${yb+40}V960`,"none",st(27,OR))
  +P(d,"none",st(150))+P(d,"none",st(132,OR))+P(d,"none",st(7,"#ffffff"))+s+g(`translate(230 ${ya-60}) scale(1.05) rotate(${8*sin(t*6)})`,face({lid:.45}))+head("BASICALLY A NOODLE")}
 const q=sin(t*3.2)*10,bone=(x,r)=>g(`translate(${x} ${870+q}) rotate(${r})`,P("M-52 0H52","none",st(44)),C(-52,-14,17,WHITE),C(-52,14,17,WHITE),C(52,-14,17,WHITE),C(52,14,17,WHITE),P("M-50 0H50","none",st(26,WHITE)));
 return burst(t,"#17324f","#1c3d60",540,760)+op(.92,sit(540,740,1.8,{t,face:{lid:.45,look:[0,.7]}}))+EL(540,870,235,104,"#0d2238ee",st(8,"#7fd6ff"))+bone(420,-14)+bone(660,14)+head("TINY FLOATING COLLARBONES",YEL,INK,42)},
film(lt,t){const off=(lt*260)%360,one=(i)=>{const k=cl((i%6)/5);return g(`translate(${i*360-off} 0)`,R(12,520,336,380,16,"#f0dfb8",st(6)),cat(180,560+i%6*50+20,.42,{rf:180+180*sm(k*1.8),rb:180+180*sm(k*1.8-.7),lf:.5,lb:.5,bend:24*sin(PI*k),id:"m"+i}))};
 let holes="";for(let i=-1;i<15;i++)holes+=R(i*90-(lt*260)%90,456,46,34,8,"#f0dfb8","")+R(i*90-(lt*260)%90,930,46,34,8,"#f0dfb8","");
 const base=floor(lt*260/360);let f="";for(let i=0;i<5;i++)f+=g(`translate(${i*360-off} 0)`,one2(i+base));
 return `<rect width="1080" height="1200" fill="#cbb084"/>`+`<g>${R(-40,430,1160,560,0,"#2a211a")}${holes}${f}</g><rect width="1080" height="1200" fill="#a8783022"/>`+popAt(lt,.15,540,330,TO(0,0,"1894",150,YEL,24))+popAt(lt,wt("film","filmed"),540,1070,tag("CAT CAM",50,INK,YEL,-3));
 function one2(n){const k=(n%6)/5;return R(12,520,336,380,16,"#f0dfb8",st(6))+cat(185,610+(n%6)*32,.4,{rf:180+180*sm(k*1.8),rb:180+180*sm(k*1.8-.7),lf:.5,lb:.5,bend:24*sin(PI*k),id:"m"+n})}},
cheat(lt,t){const a=wt("cheat","cheating"),b=wt("cheat","pushing"),y=690+14*sin(t*4);
 const hand=(x,d)=>g(`translate(${x} ${470+(lt>b?10*sin(lt*22):0)}) scale(${d} 1)`,P("M0 -170V10","none",st(96)),P("M0 -170V10","none",st(78,"#4a5a70")),R(-46,-50,92,36,10,WHITE,st(7)),P("M-34 0V80M-6 0V98M22 0V92M46 -10V62","none",st(36)),P("M-34 0V80M-6 0V98M22 0V92M46 -10V62","none",st(22,SKIN)));
 const guy=(x,h,m,i)=>g(`translate(${x} ${1075+8*sin(t*9+i*2)})`,R(-88,70,176,130,40,["#5b4636","#3b4a63","#6a3f4a"][i]),C(0,0,80,SKIN),P("M-80 -20C-80 -100 80 -100 80 -20C40 -52 -40 -52 -80 -20Z",h),C(-28,-6,13,WHITE,st(5)),C(28,-6,13,WHITE,st(5)),C(-26,-8,5,INK,""),C(30,-8,5,INK,""),P("M-46 -34L-14 -24M46 -34L14 -24","none",st(8)),m?P("M0 28C-20 12 -54 22 -60 40C-36 48 -10 44 0 34C10 44 36 48 60 40C54 22 20 12 0 28Z",h,st(5)):P("M-52 24Q0 100 52 24Q0 50 -52 24Z",h,st(5)),EL(0,50,14,6+10*abs(sin(t*14+i)),"#8c1f2b",st(5)));
 return burst(t,"#ffb347","#ffc56b")+cat(560,y,.82,{rf:180,rb:180,lf:.9,lb:.9,t,wob:.4,face:{lid:.55}})+hand(430,1)+hand(700,-1)+guy(190,"#8b8b8b",1,0)+guy(540,"#4b3425",0,1)+guy(880,"#d9d9d9",1,2)
 +head("PHYSICISTS, VERY UPSET")+stamp(lt,a,550,885,"CHEATER!",92,RED)},
math(lt,t){const b=wt("math","but")-.05,c=wt("math","1969"),q=fr("math",0);
 const eq=[["TOTAL SPIN = 0",300,480],["LEGS IN = FASTER",780,480],["FRONT + BACK = 0",310,590],["CAT: NOT A BRICK",780,590]];
 return `<rect width="1080" height="1200" fill="#245c46"/>`+R(24,190,1032,960,20,"#2c6b52",st(26,"#9c6a3c"))+(lt>=b?eq.map(([s,x,y],i)=>op(cl((lt-b-i*.16)*6),T(x,y,s,38,"#e8f5ec"))).join(""):"")
 +sit(540,870,1.22,{t,tilt:lt>q?6*sin(lt*3):0,face:{lid:.45,look:[lt>q?-.6:0,lt>q?.5:0],blink:abs(sin(t*1.3))>.995?1:0}})+(lt<b?g(`translate(540 ${590+6*sin(t*4)})`,EL(0,0,90,22,"none",st(26)),EL(0,0,90,22,"none",st(13,YEL)))+stamp(lt,.15,540,470,"NOT GUILTY",92,GRN,-5):"")
 +popAt(lt,c,540,330,TO(0,0,"1969",130,YEL,24))},
stare(lt,t){return `<rect width="1080" height="1200" fill="${ORD}"/>`+g(`translate(540 700) scale(${5.2+lt*.8})`,face({lid:.5}))+R(-20,-20,1120,190,0,INK,"")+R(-20,1080,1120,140,0,INK,"")},
kitten(lt,t){const per=1.5,u=(lt%per)/per,n=floor(lt/per),k=cl(u/.45),x=mix(270,640,k),y=u<.45?mix(560,900,k)-190*sin(PI*k):900,sq=u>.45?1-.28*max(0,1-(u-.45)*7):1;
 return sky("#8fd9ff","#fff2c4")+C(850,430,90,"#ffe066","")+P("M0 1010C300 940 700 950 1080 1000V1210H0Z","#7ccf5b",st(9))+R(120,760,250,260,46,"#e9698a")+R(100,700,290,110,50,"#ff86a6")
 +(u<.45?g(`translate(${x} ${y-60}) rotate(${360*sm(k)})`,sit(0,0,.72,{t,face:{lid:.02,open:.5}})):sit(x+12*sin(lt*26)*max(0,1-(u-.45)*3),y,.72,{t,sy:sq,sx:2-sq,tilt:16*sin(lt*14)*max(0,1-(u-.45)*2),face:{lid:.02,open:.2,look:[sin(lt*16),cos(lt*16)]}}))
 +(u>.45?[0,1,2].map(i=>{const q=lt*5+i*2.1;return g(`translate(${x+110*cos(q)} ${y-205+26*sin(q)}) scale(.5)`,P("M0 -40L9 -9L40 0L9 9L0 40L-9 9L-40 0L-9 -9Z",YEL,st(10)))}).join(""):"")+head("KITTEN TRAINING CAMP",INK,YEL,48)},
window(lt,t){const b=wt("window","hurt"),c=wt("window","screened");let m="";for(let i=1;i<18;i++)m+=`M${250+i*33} 420V1040M250 ${420+i*35}H830`;
 const k=lt>c-.3;return `<rect width="1080" height="1200" fill="#e9c9a0"/>`+[0,1,2,3,4,5].map(i=>R(i*200-20,-20,90,1240,0,"#e2bd8f","")).join("")+R(222,392,636,676,18,WHITE)+`<clipPath id="wn"><rect x="250" y="420" width="580" height="620"/></clipPath><g clip-path="url(#wn)"><rect x="250" y="420" width="580" height="620" fill="#26356e"/>`
 +C(720,520,46,"#fff3c0","")+R(270,800,130,300,0,"#1a2550","")+R(430,870,170,200,0,"#1a2550","")+R(650,760,150,300,0,"#1a2550","")+[[300,840],[350,900],[470,910],[690,810],[740,880]].map(([x,y])=>R(x,y,22,30,3,YEL,"")).join("")+`</g>`+R(250,420,580,620,4,"none")
 +g(`translate(0 ${k?0:0})`,sit(540,840,1.3*(k&&lt<c+.2?1.05:1),{t,face:{lid:.25,look:[.6,-.3],blink:abs(sin(t*1.7))>.99?1:0}}))+(k?op(ramp(lt,c-.3,.25),P(m,"none",st(3,"#e6eef8bb"))+R(250,420,580,620,4,"none",st(16,GRN))):"")+R(190,1050,700,50,14,WHITE)
 +head(lt<b-.4?"NOT ACTUALLY MAGIC":"FALLS CAN HURT CATS",lt<b-.4?INK:RED,lt<b-.4?YEL:WHITE,48)+popAt(lt,c,540,985,tag("SCREEN: ON",54,GRN,WHITE,-3))},
cool(lt,t){const a=wt("cool","better");const y=lt<a-.45?-420:mix(-420,-8,1-(1-cl((lt-a+.45)/.45))**3);
 return burst(t*2.2,"#ff5e62","#ff9966",540,760)+sit(540,850,1.75,{t,face:{lid:.45,shades:y}})+head(lt<a-.45?"LAWS OF PHYSICS: OBEYED":"PHYSICS EXPERT",INK,YEL,44)+(lt>a?[[190,560],[880,600],[210,980],[890,960]].map(([x,q],i)=>g(`translate(${x} ${q}) scale(${.8+.5*abs(sin(lt*6+i))}) rotate(${lt*60})`,P("M0 -40L9 -9L40 0L9 9L0 40L-9 9L-40 0L-9 -9Z",YEL,st(6)))).join(""):"")},
ask(lt,t){const m=wt("ask","miss"),k=ramp(lt,m-.25,.45);
 return burst(t,"#38b6e8","#55c6f1",540,800)+banner("WHY DO CATS LAND","ON THEIR FEET?",.96+.04*back(lt/.3))
 +popAt(lt,.25,540,595,P("M-330 -100H330a40 40 0 0 1 40 40V60a40 40 0 0 1-40 40H-160L-215 150L-225 100H-330a40 40 0 0 1-40-40V-60a40 40 0 0 1 40-40Z",WHITE),T(0,-42,"LANDS IT, OR",56,BLUE),T(0,40,"MISSES THE COUCH?",56,BLUE))
 +popAt(lt,.6,540,815,g(`scale(${1+.025*sin(t*7)})`,R(-342,-58,700,132,66,INK),R(-350,-66,700,132,66,RED),T(0,2,"FOLLOW FOR MORE",60,WHITE)))
 +R(110,930,330,130,40,"#8c5bd6")+R(100,1040,350,90,24,"#a273ea")+R(60,985,80,150,36,"#a273ea")+R(410,985,80,150,36,"#a273ea")+g(`translate(${mix(280,620,k)} ${mix(960,1090,k*k)-150*sin(PI*k)}) rotate(${190*k})`,sit(0,-20,.5,{t,face:{lid:k>0?.05:.45,open:k>0&&k<1?.7:0,id:"z"}}))}
};
// ---------------------------------------------------------------- hosts
function host(x,feet,s,t,o){const bob=o.talk?8*abs(sin(t*9)):4*sin(t*2.4),col=o.friend?RED:BLUE;const arm=(d,a,b)=>{const x1=d*62,y1=-250,x2=x1+d*78*cos(a),y2=y1-78*sin(a),x3=x2+d*70*cos(b),y3=y2-70*sin(b);return P(`M${x1} ${y1}L${x2} ${y2}L${x3} ${y3}`,"none",st(17))+C(x3,y3,18,SKIN,st(7))};
 const w=.18*sin(t*8);const a=o.up?arm(-1,.2,1.1+w)+arm(1,.2,1.1-w):o.wave?arm(-1,-.9,-1.4)+arm(1,.6,1.25+w*2):o.friend?arm(-1,-1,-1.5)+arm(1,-1,-1.5):arm(-1,-.9,-1.3)+arm(1,.35,.8+w);
 const E=d=>C(d*31,-8,25,WHITE,st(6))+(o.blink?P(`M${d*31-24} -8h48`,"none",st(8)):C(d*31+o.look[0]*10,-8+o.look[1]*10,11,INK,""));
 return EL(x,feet+6,110*s,18*s,"#00000022","")+g(`translate(${x} ${feet}) scale(${s})`,P("M-26 -110L-32 -4H-58M26 -110L32 -4H58","none",st(17)),g(`translate(0 ${-bob})`,P("M-70 -278H70L54 -104H-54Z",col),a,g(`translate(0 -372) rotate(${3*sin(t*2+(o.friend?1:0))})`,C(0,0,98,SKIN),
  o.friend?P("M-100 -8L-122 -58L-92 -60L-96 -108L-56 -92L-34 -134L-4 -100L34 -132L52 -94L94 -106L90 -60L122 -54L100 -8C80 -52 -80 -52 -100 -8Z","#7a4a26"):P("M-100 -28C-100 -132 100 -132 100 -28Z",NAVY)+R(20,-46,150,28,14,NAVY),
  E(-1),E(1),o.talk>.05?EL(0,50,19,7+21*o.talk,"#8c1f2b",st(6)):P("M-26 46Q0 64 26 46","none",st(7)))))}
// ---------------------------------------------------------------- captions
const G=[];L.forEach(l=>{if(l.scene==="ask"||(l.scene==="hook"&&!l.who))return;let cur=[];const push=()=>{if(cur.length)G.push({w:cur,who:l.who});cur=[]};
 l.words.forEach(w=>{if(cur.length&&(cur.length>=3||cur.map(x=>x.w).join(" ").length+w.w.length>15))push();cur.push(w);if(/[.?!,]$/.test(w.w))push()});push()});
G.forEach((q,i)=>{q.s=q.w[0].s-.06;q.e=i+1<G.length?min(G[i+1].w[0].s-.06,q.w[q.w.length-1].e+.35):q.w[q.w.length-1].e+.3});
function caption(t){const q=G.find(q=>t>=q.s&&t<q.e);if(!q)return"";const k=.8+.2*back((t-q.s)/.18);let on=0;q.w.forEach((w,i)=>{if(t>=w.s-.04)on=i});const n=q.w.map(w=>w.w).join(" ").length,z=min(92,880/(n*.72));
 return g(`translate(530 1196) scale(${k})`,`<text text-anchor="middle" dominant-baseline="central" font-size="${z}" stroke="${INK}" stroke-width="22" stroke-linejoin="round" paint-order="stroke" xml:space="preserve">`+q.w.map((w,i)=>`<tspan fill="${i===on?(q.who?"#ff9d92":YEL):WHITE}">${w.w.toUpperCase()}${i<q.w.length-1?" ":""}</tspan>`).join("")+`</text>`)}

function draw(t){let i=SC.length-1;while(i>0&&t<SC[i].s)i--;const s=SC[i],lt=t-s.s,ft=mouth(t,"friend"),nt=mouth(t,null),ask=s.k==="ask";
 const cut=floor(lt/2.6),z=ask||s.k==="stare"?1:(cut%2?1.06:1)+.025*cl((lt-cut*2.6)/2.6);
 const hit=DATA.hits.reduce((m,h)=>t>=h&&t<h+.35?max(m,1-(t-h)/.35):m,0),sx=14*hit*sin(t*95),sy=12*hit*cos(t*83);
 const bl=wrap(t,3.7)<.12;
 let o=`<clipPath id="pan"><rect width="1080" height="1190"/></clipPath><g clip-path="url(#pan)">`+g(`translate(${540+sx} ${240+sy}) scale(${z}) translate(-540 -240)`,V[s.k](lt,t))+`</g>`
 +`<rect y="1190" width="1080" height="730" fill="${CREAM}"/><rect y="1650" width="1080" height="270" fill="#e8d2b0"/><path d="M-10 1190H1090" ${st(12)}/><path d="M-10 1650H1090" ${st(8)}/>`
 +host(300,1700,.95,t,{talk:nt,up:!!ft,wave:ask,look:ft?[.9,0]:[.5,-.8],blink:bl})+host(765,1700,.88,t,{friend:1,talk:ft,up:!!ft,wave:ask&&lt>1,look:ft?[-.2,-.3]:[-.4,-.8],blink:wrap(t+1.4,4.3)<.12});
 // wipe between scenes: two stripes that cross the picture
 for(const c of SC.slice(1)){const u=(t-c.s+.15)/.3;if(u>0&&u<1){const x=mix(-1500,1300,u);o+=`<g clip-path="url(#pan)">`+P(`M${x} -20h900l-260 1240h-900Z`,YEL,"")+P(`M${x+150} -20h560l-260 1240h-560Z`,INK,"")+`</g><path d="M-10 1190H1090" ${st(12)}/>`}}
 return o+R(375,120,330,74,37,INK,st(6,YEL))+T(540,158,"TINY GENIUS",36,YEL)+caption(t)}
