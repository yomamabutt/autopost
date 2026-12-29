// The Tiny Genius, moving with real recorded motion (made by tools/mocap.py). f is the frame number and may be fractional.
const UNIT=150;
function pose(m,f){const n=m.frames.length;f=m.loop?wrap(f,n):cl(f,0,n-1);const i=floor(f),k=f-i,a=m.frames[i],b=m.frames[m.loop?(i+1)%n:min(i+1,n-1)],p={};m.joints.forEach((j,q)=>p[j]=[mix(a[q][0],b[q][0],k)*UNIT,mix(a[q][1],b[q][1],k)*UNIT]);return p}
const upOf=p=>{const x=p.neck[0]-p.hip[0],y=p.neck[1]-p.hip[1],d=Math.hypot(x,y)||1;return[x/d,y/d]};
// His head is bigger than a real person's, so lift him when it would go through the floor.
function lift(m,f){if(!m.lift){const n=m.frames.length,r=m.frames.map((_,i)=>{const p=pose(m,i),u=upOf(p);return max(0,p.hip[1]+264*u[1]+112)+75*max(0,u[1])}),w=r.map((_,i)=>max(...r.slice(max(0,i-3),i+4)));m.lift=w.map((_,i)=>{const s=w.slice(max(0,i-4),i+5);return s.reduce((a,b)=>a+b)/s.length})}
 const n=m.lift.length,i=cl(floor(f),0,n-1);return mix(m.lift[i],m.lift[min(i+1,n-1)],cl(f-i))}
function genius(x,y,s,m,f,o={}){const p=pose(m,f),u=upOf(p),a=Math.atan2(u[0],-u[1])*180/PI,dy=m.loop?0:-lift(m,f),H=[p.hip[0],p.hip[1]+dy],N=[H[0]+u[0]*170,H[1]+u[1]*170];
 const mid=[(p.sl[0]+p.sr[0])/2,(p.sl[1]+p.sr[1])/2],D=[p.sl[0]-p.sr[0],p.sl[1]-p.sr[1]],dl=Math.hypot(...D)||1,hw=min(60,dl*.95)/dl;
 const arm=(q,sh,e,h)=>{const x1=N[0]-u[0]*28+q*D[0]*hw,y1=N[1]-u[1]*28+q*D[1]*hw,x2=x1+(p[e][0]-p[sh][0])*1.75,y2=y1+(p[e][1]-p[sh][1])*1.75,x3=x2+(p[h][0]-p[e][0])*1.75,y3=y2+(p[h][1]-p[e][1])*1.75;return P(`M${x1} ${y1}L${x2} ${y2}L${x3} ${y3}`,"none",st(17))+C(x3,y3,18,SKIN,st(7))};
 const leg=(h,k,t)=>{const x1=H[0]+(p[h][0]-p.hip[0])*1.4,sx=p[t][0]-p[k][0],sy=p[t][1]-p[k][1],d=Math.hypot(sx,sy)||1;return P(`M${x1} ${H[1]}L${p[k][0]} ${p[k][1]+dy}L${p[t][0]} ${p[t][1]+dy}l${30*sy/d} ${-30*sx/d}`,"none",st(17))};
 const e=d=>C(d*31+(o.side?14:0),-8,25,WHITE,st(6))+(o.blink?P(`M${d*31-10} -8h48`,"none",st(8)):C(d*31+(o.side?14:0)+(o.look||[.6,0])[0]*10,-8+(o.look||[.6,0])[1]*10,11,INK,""));
 return EL(x+H[0]*s,y+8,105*s*cl(1+(H[1]+160)/420,.45,1),15*s,"#00000022","")+g(`translate(${x} ${y}) scale(${s})`,leg("tl","kl","fl"),o.side?arm(.5,"sl","el","hl"):"",leg("tr","kr","fr"),
  g(`translate(${H[0]} ${H[1]}) rotate(${a})`,P("M-62 -172H62L50 8H-50Z",BLUE)),o.side?"":arm(.5,"sl","el","hl"),arm(-.5,"sr","er","hr"),
  g(`translate(${N[0]+u[0]*90} ${N[1]+u[1]*90}) rotate(${a})`,C(0,0,98,SKIN),P("M-100 -28C-100 -132 100 -132 100 -28Z",NAVY)+R(20,-46,150,28,14,NAVY),e(-1),e(1),
   o.talk>.05?EL(o.side?14:0,50,19,7+21*o.talk,"#8c1f2b",st(6)):P("M-14 46Q12 66 38 46","none",st(7))))}
