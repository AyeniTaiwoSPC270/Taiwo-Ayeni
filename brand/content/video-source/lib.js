export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t;
export const P=(t,a,d)=>cl((t-a)/d);
export const out=x=>1-Math.pow(1-x,4),inn=x=>x*x*x,io=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2;
export const back=(x,s=2.2)=>x<=0?0:x>=1?1:1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2);
export const spring=(t,f=3.2,d=7)=>t<=0?0:1-Math.exp(-d*t)*Math.cos(f*Math.PI*t);
export const key=(t,ks,e=io)=>{if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<ks[i][0]){const[a,x]=ks[i-1],[b,y,h]=ks[i];const s=h?b-h:a;return lerp(x,y,e(cl((t-s)/(b-s))))}return ks.at(-1)[1]};
export const $=i=>document.getElementById(i);
export const css=(e,o)=>Object.assign(e.style,o);
/* a line of type: words arrive one after another, small shift */
export const line=(el,t,a,b,o={})=>{const y=o.y??26;if(!el._w){el._w=1;el.innerHTML=el.innerHTML.split("<br>").map(r=>r.split(" ").map(w=>`<span class="wd">${w}</span>`).join(" ")).join("<br>")}const on=t>=a&&t<b;el.style.visibility=on?"visible":"hidden";if(!on)return;const ex=P(t,b-.16,.16);[...el.querySelectorAll(".wd")].forEach((w,i)=>{const p=out(P(t,a+i*(o.s??.06),.32));css(w,{transform:`translateY(${(1-p)*y-ex*ex*22}px)`,opacity:o.solid&&t<a+.02?1:Math.min(p*1.6,1)*(1-ex)})})};

/* one real demo page, shown as movable crops */
export const site=async(src,hide)=>{const f=document.createElement("iframe");f.src=src;f.style.cssText="position:absolute;left:0;top:0;width:412px;height:5200px;border:0;transform-origin:0 0";const c=document.createElement("div");c.style.cssText="position:absolute;overflow:hidden;visibility:hidden";c.append(f);document.body.append(c);await new Promise(r=>f.onload=r);const d=f.contentDocument;const s=d.createElement("style");s.textContent="*{transition:none!important;animation:none!important;scroll-behavior:auto!important}[data-sc-in],[data-sc-in]>*{opacity:1!important;transform:none!important;clip-path:none!important}.note{display:none!important}"+hide;d.head.append(s);await d.fonts.ready;await new Promise(r=>setTimeout(r,2500));
 return{c,d,rect:q=>{const e=typeof q=="string"?d.querySelector(q):q;const b=e.getBoundingClientRect();return{x:b.left,y:b.top,w:b.width,h:b.height}},
 show(on,box,sx,sy,k){css(c,{visibility:on?"visible":"hidden"});if(!on)return;css(c,{left:box[0]+"px",top:box[1]+"px",width:box[2]+"px",height:box[3]+"px",borderRadius:(box[4]||0)+"px"});f.style.transform=`scale(${k}) translate(${-sx}px,${-sy}px)`}}};
export const finger=(el,x,y,down,on)=>css(el,{visibility:on?"visible":"hidden",transform:`translate(${x-60}px,${y-60}px) scale(${1-.22*down})`,boxShadow:`0 14px 40px #0005,0 0 0 ${down*22}px #ffffff66`});
export const endcard=(t,a)=>{const E=$("end"),on=t>=a;E.style.visibility=on?"visible":"hidden";if(!on)return;const g=io(P(t,a,.4));E.style.clipPath=`circle(${g*1400}px at 540px 1200px)`;[[".t",.25],[".lg",.45],[".u",.6],[".d",.75]].forEach(([q,o])=>{const e=E.querySelector(q);if(!e)return;const b=out(P(t,a+o,.4));css(e,{opacity:b,transform:`translateY(${(1-b)*50}px)`})})};
