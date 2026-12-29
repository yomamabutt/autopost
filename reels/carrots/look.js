// Old war-movie look: everything is black and white except the carrot color.
window.LOOK={gray:true,hi:"#ff9a2e",paper:"#e9e6df",ink:"#e07a14",over:t=>{const k=Math.floor(t*12),r=n=>{const v=Math.sin((k+1)*12.9898+n*78.233)*43758.5453;return v-Math.floor(v)};
 let s=`<g clip-path="url(#pan)">`;
 for(let i=0;i<3;i++)if(r(i)>.45){const x=1080*r(i+10);s+=`<path d="M${x} 0L${x+8*r(i+3)} 1190" stroke="#fff" stroke-opacity=".35" stroke-width="${2+3*r(i+5)}"/>`}
 for(let i=0;i<9;i++)s+=`<circle cx="${1080*r(i+20)}" cy="${1190*r(i+40)}" r="${2+5*r(i+60)}" fill="${r(i+80)>.5?"#fff":"#000"}" fill-opacity=".45"/>`;
 return s+`<rect width="1080" height="1190" fill="#000" fill-opacity="${.02+.07*r(99)}"/><radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient><rect width="1080" height="1190" fill="url(#vg)"/></g>`}};
