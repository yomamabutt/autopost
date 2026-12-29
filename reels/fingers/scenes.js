// Why do your fingers get wrinkly in water?
const PNK="#ff9fb0",SKD="#d79a6b",WAT="#4db4f5";
function eyes(x,y,s,o={}){const lk=o.look||[0,0],lid=o.lid||0,e=d=>EL(d*30,0,24,26,WHITE,st(6))+C(d*30+lk[0]*9,lk[1]*9,11,INK,"")+(lid?P(`M${d*30-26} ${-26+30*lid}h52`,"none",st(9)):"");
 return g(`translate(${x} ${y}) scale(${s})`,e(-1),e(1),o.open?EL(0,58,18,8+18*o.open,"#8c1f2b",st(6)):P(o.sad?"M-22 66Q0 44 22 66":"M-24 52Q0 76 24 52","none",st(8)))}
// The star: an open hand with a face on the palm. wr = how wrinkly the fingertips are, 0 to 1.
function hand(x,y,s,o={}){const wr=o.wr||0;
 const fg=(fx,top,rot=0,len=230)=>{const n=8,w=27,q=k=>wr*4.5*sin(k*2.2);let l="",rr="";for(let i=0;i<=n;i++){const yy=30+i*13;l+=`L${-w+q(i)} ${yy}`;rr=`L${w-q(i+1)} ${yy}`+rr}
  let z="";for(let i=0;i<4;i++)z+=P(`M-17 ${22+i*24}q9 ${-13} 17 0t17 0`,"none",st(6,SKD));
  return g(`translate(${fx} ${top}) rotate(${rot})`,P(`M${-w} 30${l}V${len}H${w}V134${rr}C${w} -10 ${-w} -10 ${-w} 30Z`,SKIN),op(wr,z))};
 return g(`translate(${x} ${y}) rotate(${o.rot||0}) scale(${s})`,R(-62,170,124,84,24,SKIN),fg(-158,-20,-38,210),fg(-84,-158,-7),fg(-28,-196,-2,260),fg(28,-184,3,250),fg(84,-140,9,220),
  `<path d="M-112 60C-112 10 112 10 112 60V150C112 240 -112 240 -112 150Z" fill="${SKIN}"/>`,P("M-112 78V150C-112 240 112 240 112 150V60","none",st(10)),o.noface?"":eyes(0,78,1,o))}
const raisin=(x,y,s,o={})=>g(`translate(${x} ${y}) rotate(${o.rot||0}) scale(${s})`,P("M-120 10C-150 -70 -80 -130 -20 -112C40 -140 130 -90 122 -10C150 60 80 120 10 108C-60 130 -130 90 -120 10Z","#6d3f63"),P("M-86 -50Q-50 -84 -14 -62M20 -88Q62 -84 84 -46M-94 34Q-70 74 -30 80M96 24Q84 70 36 84","none",st(9,"#4b2744")),eyes(0,-14,1,o));
const drops=(t,xs,v=700)=>xs.map(([x,o])=>{const y=wrap(t*v+o,1300)-60;return P(`M${x} ${y}c-16 26 -20 44 0 46c20 -2 16 -20 0 -46Z`,"#bfe6ff",st(5))}).join("");
const water=(y,t,h=700,f=WAT)=>{let d=`M-40 ${y}`;for(let i=0;i<=14;i++)d+=`Q${i*90-0} ${y+(i%2?20:-20)*sin(t*3)} ${i*90+45} ${y}`;return P(d+`V${y+h}H-40Z`,f)};
const bub=(t,xs,top=560)=>xs.map(([x,o,r])=>{const u=wrap(t*170+o,560);return op(cl((560-u)/120)*.9,C(x+10*sin(t*3+o),top+560-u,r,"#ffffff66",st(5,WHITE)))}).join("");
const brain=(x,y,s,t,o)=>g(`translate(${x} ${y+8*sin(t*5)}) scale(${s})`,P("M-130 40C-180 10 -160 -70 -104 -72C-96 -130 -20 -140 2 -106C40 -146 122 -124 116 -66C172 -56 172 30 126 44C110 96 40 104 6 76C-40 104 -112 92 -130 40Z",PNK),P("M0 -104V-60M-92 -66Q-60 -54 -62 -28M100 -60Q70 -52 72 -26M-120 34Q-96 20 -80 36M118 38Q98 22 82 38","none",st(8,"#d9607a")),eyes(0,-8,1,o));
const V={
hook(lt,t){const f=by.hook.find(l=>l.who).s-SC[0].s,k=ramp(lt,f-.1,.2),wr=.25+.75*ramp(lt,.2,1.3);
 return sky("#8be0ff","#dff7ff")+water(860,t)+bub(t,[[180,0,20],[330,300,13],[800,120,24],[900,420,14]],620)
 +(k<1?op(1-k,hand(540,800+10*sin(t*4),1.2,{wr,open:.8,look:[sin(t*5)*.4,.3],rot:4*sin(t*7)})):"")+(k>0?raisin(540,800,1.7*back(k),{open:.9,rot:8*sin(t*16)}):"")+banner("WHY DO YOUR FINGERS","GET WRINKLY?")},
sponge(lt,t){const a=wt("sponge","soaks"),n=wt("sponge","nope"),k=1+.22*ramp(lt,a,.9)*(1+.04*sin(t*9));let h="";[[-150,-60,24],[-60,-90,16],[70,-70,26],[160,-20,17],[-170,50,17],[-20,96,22],[120,86,24],[-90,110,15],[180,90,12]].forEach(([x,y,r])=>h+=EL(x,y,r,r*.8,"#3aa876",st(6)));
 return burst(t,"#6ccbf5","#86d8fb")+drops(t,[[180,0],[330,500],[540,200],[740,800],[910,350]])+g(`translate(540 760) scale(${k})`,R(-240,-150,480,320,60,"#56cf98"),h,eyes(0,-20,1.35,{lid:lt>n?.5:0,sad:lt>n}))
 +head("THE SPONGE THEORY")+stamp(lt,n,540,985,"NOPE",120,RED)},
nerve(lt,t){const a=wt("nerve","order"),f=fr("nerve"),wr=ramp(lt,a-.1,.7);let sp="";const p=u=>[mix(330,700,u),720+90*sin(u*PI*2)];let d="M330 720";for(let i=1;i<=30;i++){const q=p(i/30);d+=`L${q[0]} ${q[1]}`}
 for(let i=0;i<4;i++){const u=wrap(t*.9+i/4,1),q=p(u);sp+=g(`translate(${q[0]} ${q[1]}) scale(.8) rotate(${t*200})`,P("M0 -40L9 -9L40 0L9 9L0 40L-9 9L-40 0L-9 -9Z",YEL,st(7)))}
 return burst(t,"#7b4fd6","#8d63e6")+P(d,"none",st(34))+P(d,"none",st(18,YEL))+sp+brain(270,700,1.15,t,{open:lt>a-1?.35+.6*abs(sin(t*14)):0,look:[.8,0]})+hand(800,790,1.1,{wr,open:lt>f?.8:0,look:[-.8,0],rot:lt>f?5*sin(t*20):0})
 +head(lt>f?"BETRAYED BY YOUR NERVES":"NOT AN ACCIDENT",INK,YEL,46)+popAt(lt,a-.1,300,500,tag("WRINKLE!",56,WHITE,INK,-6))},
proof(lt,t){const a=wt("proof","smooth");const bowl=(x,c)=>P(`M${x-190} 880H${x+190}C${x+180} 1040 ${x+90} 1070 ${x} 1070S${x-180} 1040 ${x-190} 880Z`,c)+R(x-206,860,412,40,18,WHITE);
 return `<rect width="1080" height="1200" fill="#d8c096"/>`+[0,1,2,3,4].map(i=>P(`M0 ${470+i*150}H1080`,"none",st(4,"#c7ac7e"))+P(`M${120+i*220} 200V1200`,"none",st(4,"#c7ac7e"))).join("")
 +hand(300,715,.85,{wr:ramp(lt,.4,1.6),sad:1,look:[.7,0]})+hand(780,715,.85,{wr:0,look:[-.5,.2],lid:lt>a?.35:0})+bowl(300,"#7fb7d8")+bowl(780,"#7fb7d8")+bub(t,[[230,0,12],[380,250,16],[720,150,14],[850,400,11]],420)
 +popAt(lt,.25,540,335,TO(0,0,"1930s",130,YEL,24))+popAt(lt,.7,300,975,tag("NORMAL",42,INK,YEL))+popAt(lt,wt("proof","damaged"),780,975,tag("DAMAGED NERVES",34,RED))+popAt(lt,a,770,480,tag("STILL SMOOTH",44,GRN,WHITE,5))},
vessels(lt,t){const a=wt("vessels","squeeze"),m=wt("vessels","minutes"),k=back((lt-a)/.35)*(lt>a),w=mix(46,16,cl(k,0,1.2));
 const tube=d=>P(d,"none",st(w+18))+P(d,"none",st(w,RED))+`<path d="${d}" fill="none" stroke="#ffb0b0" stroke-width="${w*.35}" stroke-dasharray="6 46" stroke-linecap="round" stroke-dashoffset="${-t*(lt>a?40:170)}"/>`;
 return burst(t,"#ff8f8f","#ffa3a0")+g("translate(540 800) scale(1.55)",P("M-120 250V-60C-120 -230 120 -230 120 -60V250Z",SKIN),P("M-92 250V-56C-92 -190 92 -190 92 -56V250Z","#ffd9c9",st(5,SKD)))
 +tube("M470 1180V800C470 690 440 660 440 610")+tube("M540 1180V600")+tube("M610 1180V800C610 690 640 660 640 610")
 +(lt>a?P("M250 780H345M345 780l-34 -28M345 780l-34 28M830 780H735M735 780l34 -28M735 780l34 28","none",st(20)):"")+head("INSIDE YOUR FINGERTIP",INK,YEL,48)
 +(lt>m-.3&&lt<a?g("translate(870 520)",C(0,0,84,WHITE),P(`M0 0L${60*sin(lt*9)} ${-60*cos(lt*9)}`,"none",st(11,RED)),P("M0 -14V0","none",st(11)),C(0,0,9,INK,"")):"")+popAt(lt,a,540,985,TO(0,0,"SQUEEZE!",88,YEL,20))},
sheet(lt,t){const a=wt("sheet","shrinks"),b=wt("sheet","folds"),c=wt("sheet","bed")-.15;
 if(lt<c){const k=ramp(lt,a,.5),wr=ramp(lt,b-.05,.5);return burst(t,"#ffb347","#ffc56b")+(()=>{const q=(yy,sd)=>wr*16*sin(yy*.045+sd),W=230;let l="",rr="";for(let yy=720;yy<=1200;yy+=16){l+=`L${540-W+q(yy,0)} ${yy}`;rr=`L${540+W-q(yy,1)} ${yy}`+rr}
   let z="";for(let i=0;i<4;i++)z+=P(`M${400-i*8} ${585+i*34}q${35+i*2} ${-26} ${70+i*4} 0t${70+i*4} 0t${70+i*4} 0t${70+i*4} 0`,"none",st(9,SKD));const v=175-60*k;
   return P(`M${540-W} 720${l}H${540+W}${rr}C${540+W} 400 ${540-W} 400 ${540-W} 720`,SKIN)+op(wr,z)+P(`M${540-v} 1210V${800+20*k}C${540-v} ${690+60*k} ${540+v} ${690+60*k} ${540+v} ${800+20*k}V1210Z`,"#ff8d7a",st(8,"#c9513f"))+eyes(540,880,1.3,{look:[0,-.3],open:lt>b?.5:0})})()
  +head(lt>b?"SO IT FOLDS":"INSIDE SHRINKS, SKIN DOESN'T",INK,YEL,lt>b?52:40)}
 const l=lt-c,k=ramp(l,.1,.5),w=mix(380,250,k);let f="";for(let i=0;i<7;i++){const x=mix(-w+20,w-20,i/6);f+=P(`M${540+x} 800C${540+x-26} 850 ${540+x+30} 890 ${540+x-6} 950`,"none",st(8,"#8fb4e8"))}
 return sky("#2a3a78","#5a6fc0")+C(880,470,54,"#fff3c0","")+R(540-w,860,2*w,190,40,"#e9698a")+R(540-w-6,1040,40,90,10,"#8a5a34")+R(540+w-34,1040,40,90,10,"#8a5a34")
 +P(`M130 ${800+10*sin(t*3)}C240 ${740+30*k} 330 ${830-20*k} 440 780S700 ${830+10*k} 800 770S930 ${800} 950 ${810+10*sin(t*3)}L960 960C860 1000 800 930 700 970S500 1000 400 960S200 1000 120 960Z`,"#d8e8ff")+f+raisin(540,690,.85,{lid:.6,rot:4*sin(t*2)})+head("SHEET: WAY TOO BIG")},
same(lt,t){const a=wt("same","soaked"),b=wt("same","same"),f=fr("same");
 return burst(t,"#3fbf9b","#58cfae")+hand(290,770,1.05,{wr:1,look:[.7,0],rot:-3+2*sin(t*3)})+hand(790,770,1.05,{wr:ramp(lt,a,.8),look:[-.7,0],open:lt>f?.8:0,rot:3-2*sin(t*3)})+bub(t,[[620,0,14],[930,300,18],[480,200,12]],600)
 +popAt(lt,.4,290,1040,tag("SOAK 1",46,WHITE,INK))+popAt(lt,a,790,1040,tag("SOAK 2",46,WHITE,INK))+popAt(lt,b,540,470,tag("SAME PATTERN!",60,YEL,INK,-4))+head(lt>f?"RAISIN, BUT RELIABLE":"SAME WRINKLES, AGAIN",INK,YEL,48)},
tire(lt,t){const a=wt("tire","treads"),w=wt("tire","push");let tr="";for(let i=0;i<12;i++)tr+=g(`rotate(${i*30+t*260})`,R(-20,-236,40,46,8,INK,""));
 const sp=lt>w-.2;return sky("#7f93ad","#b9c7d8")+drops(t,[[120,0],[300,600],[520,250],[720,900],[930,450]],1500)+R(-20,1010,1120,200,0,"#4a4e5c")+P("M60 1100H240M400 1100H580M740 1100H920","none",st(16,YEL))
 +(lt>a-1.2?g("translate(310 800)",C(0,0,212,"#33343d"),tr,C(0,0,120,"#c9d0da"),C(0,0,40,"#8a94a3"),[0,1,2,3,4].map(i=>g(`rotate(${i*72+t*260})`,P("M0 -46V-106","none",st(18,"#8a94a3")))).join("")):hand(290,830,1.1,{wr:1,look:[.6,0]}))
 +hand(790,830,1.1,{wr:1,look:[-.6,0],lid:.3})+(sp?[0,1,2,3,4,5].map(i=>{const u=wrap(t*2.2+i/6,1);return op(1-u,C(540+(i%2?1:-1)*(40+260*u),1010-190*sin(PI*u)-10*i,17,"#bfe6ff",st(5)))}).join(""):"")
 +head(lt<wt("tire","grip")-.2?"BUT WHY THOUGH?":"IDEA: BETTER GRIP")+popAt(lt,a,540,475,tag("SAME VIBE",50,YEL,INK,-3))},
race(lt,t){const a=wt("race","faster"),f=fr("race");
 if(lt>f-.1){const l=lt-f+.1,x=mix(-300,600,back(l/.6))+(l>1.1?(l-1.1)*2600:0);return sky("#ff7a59","#ffd27a")+R(-20,960,1120,260,0,"#4a4e5c")+[0,1,2,3,4,5].map(i=>P(`M${1200-wrap(t*2600+i*230,1500)} ${520+i*70}h170`,"none",st(9,"#ffffffcc"))+P(`M${1200-wrap(t*2200+i*260,1560)} 1090h130`,"none",st(15,YEL))).join("")
  +g(`translate(${x} ${880+6*sin(t*50)})`,hand(0,-150,.62,{wr:1,open:.7,look:[.8,0]}),P("M-270 70C-280 -20 -170 -30 -130 -40H120C190 -30 270 0 270 70Z",RED),R(-330,-110,120,30,8,RED),P("M-270 -80V-10","none",st(16)),P("M-160 20H190","none",st(20,WHITE)),[-160,170].map(q=>C(q,80,64,INK)+C(q,80,28,"#c9d0da")+g(`translate(${q} 80) rotate(${t*900})`,P("M-24 0H24M0 -24V24","none",st(7)))).join(""))+head("VROOM")}
 const lane=(y,n,v,wr,col)=>{const u=cl(lt*v/(a+.2)),x=mix(230,820,u);return R(90,y-30,840,190,40,col)+P(`M150 ${y+130}H880`,"none",st(8,"#ffffff99"))+[0,1,2].map(i=>C(x+80+i*46,y+92-10*abs(sin(t*9+i)),24,["#ff5e62","#ffd60a","#8d63e6"][i])).join("")+hand(x,y+20,.42,{wr,look:[.8,0],rot:78,noface:1})+g(`translate(190 ${y-52})`,tag(n,34,INK,WHITE))};
 return burst(t,"#38b6e8","#55c6f1")+lane(500,"WRINKLY",1,1,"#2f9ccd")+lane(750,"SMOOTH",.88,0,"#2f9ccd")+head("WET MARBLE RACE")+popAt(lt,wt("race","12")-.05,540,1010,tag("ABOUT 12% FASTER",56,YEL,INK,-3))},
argue(lt,t){const n=wt("argue","no"),a=wt("argue","arguing"),b=wt("argue","bath");
 const sci=(x,d,h,s,c,talk)=>g(`translate(${x} ${840+(lt>a?10*abs(sin(t*11+x)):0)})`,P("M-110 330V60C-110 0 110 0 110 60V330Z",WHITE),P("M-30 20L0 90L30 20","#7fb7d8"),C(0,-70,110,SKIN),P("M-112 -90C-120 -210 120 -210 112 -90C60 -140 -60 -140 -112 -90Z",h),EL(-38,-66,34,34,"#ffffffcc",st(8)),EL(38,-66,34,34,"#ffffffcc",st(8)),P("M-4 -66h8","none",st(8)),C(-38+d*10,-66,10,INK,""),C(38+d*10,-66,10,INK,""),P("M-70 -122L-20 -106M70 -122L20 -106","none",st(9)),EL(0,-4,24,talk?8+20*abs(sin(t*15+x)):8,"#8c1f2b",st(6)),P(`M${d*96} 110L${d*170} 0V-170`,"none",st(18)),g(`translate(${d*150} -260) rotate(${6*sin(t*8+x)})`,R(-118,-66,236,132,20,c),T(0,3,s,50,WHITE)));
 return burst(t*1.6,"#ffd84d","#ffe37a")+sci(270,1,"#7a4a26","HELPS!",GRN,1)+(lt>n-.6?sci(810,-1,"#8b8b8b","NOPE!",RED,1):"")
 +(lt>b-.15?g(`translate(540 ${1075-60*back((lt-b+.15)/.3)}) scale(.95)`,hand(0,-165,.56,{wr:1,look:[sin(t*6),0],sad:1}),P("M-170 -20H170C160 90 110 110 0 110S-160 90 -170 -20Z",WHITE),R(-190,-44,380,44,20,WHITE)):"")
 +head(lt>b-.15?"ABOUT. BATH. FINGERS.":"SCIENCE: STILL ARGUING",INK,YEL,48)},
mode(lt,t){const a=wt("mode","switching"),k=ramp(lt,a,.22),on=k>.5;
 return (on?sky("#1f8fd6","#0f4f9e"):burst(t,"#c9a0dc","#d4b1e4"))+(on?bub(t,[[150,0,22],[290,300,14],[800,150,26],[930,420,16],[660,520,12]],620):"")
 +(on?hand(540,770+14*sin(t*3),1.15,{wr:1})+g(`translate(540 ${858+14*sin(t*3)}) scale(.92)`,R(-124,-54,248,104,48,"#8fe3ff",st(16,YEL)),C(-52,-2,13,INK,""),C(52,-2,13,INK,""),P("M-90 -34L-60 -4","none",st(8,WHITE)),P("M0 112C120 130 178 90 178 -20V-190","none",st(40)),P("M0 112C120 130 178 90 178 -20V-190","none",st(22,"#ff7a59")))
 :raisin(540,700,1.4,{sad:1,rot:5*sin(t*4)})+stamp(lt,wt("mode","not"),540,860,"NOT YOU",92,RED))
 +g("translate(540 1030)",R(-300,-56,600,112,56,on?GRN:"#8a8f9c"),T(on?-50:50,2,"WATER MODE",48,WHITE),C(mix(-244,244,k),0,44,WHITE))+head(on?"UPGRADE COMPLETE":"STATUS: NOT A RAISIN",INK,YEL,48)},
ask(lt,t){const r=ramp(lt,wt("ask","full"),.25);return burst(t,"#ff8fb8","#ffa6c8",540,800)+banner("WHY DO YOUR FINGERS","GET WRINKLY?",.96+.04*back(lt/.3))
 +popAt(lt,.25,540,595,P("M-330 -100H330a40 40 0 0 1 40 40V60a40 40 0 0 1-40 40H-160L-215 150L-225 100H-330a40 40 0 0 1-40-40V-60a40 40 0 0 1 40-40Z",WHITE),T(0,-42,"HOW LONG UNTIL YOU'RE",48,BLUE),T(0,40,"A FULL RAISIN?",60,BLUE))
 +popAt(lt,.6,540,815,g(`scale(${1+.025*sin(t*7)})`,R(-342,-58,700,132,66,INK),R(-350,-66,700,132,66,RED),T(0,2,"FOLLOW FOR MORE",60,WHITE)))
 +(r<1?op(1-r,hand(540,975,.5,{wr:.6,look:[0,-.5]})):"")+(r>0?raisin(540,1010,.72*back(r),{open:.6,rot:8*sin(t*8)}):"")+R(250,1080,580,150,50,WHITE)+R(225,1050,630,50,24,WHITE)+bub(t,[[330,0,15],[430,250,20],[690,120,17],[780,400,13]],560)}
};
