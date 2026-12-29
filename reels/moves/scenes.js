// Test: the Tiny Genius leaves his spot and moves with real recorded motion.
const FL=1010,ball=(x,y,r,q)=>g(`translate(${x} ${y}) rotate(${q}) scale(${r/50})`,C(0,0,50,WHITE),P("M0 -20L19 -6L12 16H-12L-19 -6Z",INK,""),P("M0 -20V-48M19 -6L45 -15M12 16L28 40M-12 16L-28 40M-19 -6L-45 -15","none",st(6)));
const say=t=>({talk:mouth(t,null),blink:wrap(t,3.1)<.1});
const kS=SC.find(s=>s.k==="kick").s,kT=wt("kick","ball")+.12,KF=MV.kick.peak+2,kx=170;
const foot=pose(MV.kick,KF).fr,hit=[kx+foot[0]*1.25+45,FL+foot[1]*1.25-10],ow=fr("kick")-.02;
const V={
run(lt,t){const m=lt*760,tree=(x,s)=>g(`translate(${x} ${FL-40}) scale(${s})`,R(-14,-120,28,120,4,"#8a5a33"),C(0,-190,95,GRN));
 return sky("#7cc8f5","#d9f1ff")+cloud(wrap(900-m*.08,1500)-200,430,1)+cloud(wrap(300-m*.08,1500)-200,560,.7)+[0,1,2,3].map(i=>tree(wrap(i*430-m*.55,1720)-300,1.15)).join("")+R(-40,FL-40,1160,300,0,"#565a66")+[0,1,2,3,4].map(i=>R(wrap(i*300-m,1500)-250,FL+70,150,16,6,YEL,"")).join("")
 +[0,1,2].map(i=>{const q=wrap(lt*2.6+i/3,1);return C(420-190*q,FL-8-30*q,26*(1-q)*sin(q*PI)+2,"#ffffffaa","")}).join("")+[0,1,2].map(i=>P(`M${120-30*i} ${600+110*i}h${150}`,"none",st(12,"#ffffffcc"))).join("")
 +genius(mix(-250,560,sm(lt/.55)),FL,1.25,MV.run,lt*30,{side:1,...say(t)})+head("HE CAN RUN")},
kick(lt,t){const f=KF+(lt-kT)*30;return sky("#8fdc8a","#d6f5c0")+R(-40,FL-60,1160,300,0,"#4fb25a")+P(`M-10 ${FL-60}H1090`)
 +genius(kx,FL,1.25,MV.kick,f,{side:1,...say(t),look:lt>ow?[.6,1]:[.7,.4]})+(lt<kT?ball(...hit,44,0):"")+(lt>=kT&&lt<kT+.3?g(`translate(${hit[0]+30} ${hit[1]-20}) scale(${back((lt-kT)/.15)})`,P("M0 -90L22 -32L82 -50L42 0L82 50L22 32L0 90L-22 32L-82 50L-42 0L-82 -50L-22 -32Z",YEL)):"")+head("HE CAN KICK")},
flip(lt,t){const a=wt("flip","backflip")-.05,f=(lt-a)*26,land=a+38/26;return burst(t,"#7d4bd6","#9266e0")+R(-40,FL,1160,300,0,"#4a2a8f")
 +genius(735,FL,1.2,MV.backflip,f,{side:1,...say(t)})+popAt(lt,land+.1,265,640,g(`rotate(${-6})`,tag("10/10",68,WHITE,RED)))+head("HE CAN BACKFLIP")},
dance(lt,t){const c=["#ff4fa0","#ffd60a","#35c7f0","#5fd36a"];return`<rect width="1080" height="1200" fill="#1b1440"/>`+[-1,0,1].map(i=>P(`M${540+i*330} -20L${540+i*330+260*sin(t*2+i)-150} ${FL}h300Z`,c[wrap(floor(t*2)+i,4)]+"55","")).join("")
 +[0,1,2,3,4,5].map(i=>[0,1].map(j=>R(i*180,FL-20+j*90,180,90,0,c[wrap(i+j+floor(t*3.7),4)],st(6))).join("")).join("")+C(210,480,58,"#d9dcef")+P(`M210 422V-20M155 465H265M155 495H265M190 425V535M230 425V535`,"none",st(4))
 +genius(600,FL+40,1.2,MV.twist,8+lt*30,say(t))+head("OH NO, HE DANCES")}};
// the ball flies out of the picture and bonks the friend
function OVER(t){const lt=t-kS;if(lt<kT||lt>ow+1.1)return"";const F=[790,1330],u=(lt-kT)/(ow-kT);if(u<1)return ball(mix(hit[0],F[0],u),mix(hit[1],F[1],u)-520*u*(1-u),44,u*620);
 const v=lt-ow;return ball(F[0]+430*v,F[1]-420*v+1500*v*v,44,v*900)+(v<.45?[0,1,2,3].map(i=>g(`translate(${F[0]+130*cos(i*1.57+v*7)} ${F[1]-130+40*sin(i*1.57+v*7)})`,P("M0 -24L6 -6L24 0L6 6L0 24L-6 6L-24 0L-6 -6Z",YEL,st(5)))).join(""):"")}
