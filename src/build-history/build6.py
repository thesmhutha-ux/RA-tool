s=open('ent.js').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("page:0,k:1};","page:0,k:1,x:0,y:0,fit:true};")
rep('x="0" y="${y}" width="960"','x="-4000" y="${y}" width="9000"')
# canvas markup
a=s.index('<div class="seg"><button id="zout"'); b=s.index('<aside class="zinsp"')
s=s[:a]+'''<div class="seg"><button id="zout" aria-label="Zoom out">−</button><button id="zpct" aria-label="Reset to 100%">100%</button><button id="zin" aria-label="Zoom in">+</button><button id="zfit">Fit</button><button id="zfull" aria-pressed="${!!V.full}">${V.full?'Exit full screen':'Full screen'}</button></div></div><div class="zview" id="zview" tabindex="0" aria-label="Diagram canvas. Drag or use arrow keys to move, plus and minus to zoom, 0 to fit."><svg id="zsvg" role="group" aria-label="Zone and conduit diagram"><g id="zw">${lanes}${edges}${nodes}</g></svg><div class="zmini" id="zmini" aria-hidden="true"><svg viewBox="0 0 960 520">${ZP.map(p=>`<path d="${p[0]}"/>`).join('')}${Z.map(z=>`<rect class="${worst(z)}" x="${ZL[z.k][0]}" y="${ZL[z.k][1]}" width="200" height="72"/>`).join('')}<rect id="zwin"/></svg></div><p class="zhint">Scroll to zoom · Drag to move</p></div></section>
'''+s[b:]
rep('class="zwork"','class="zwork ${V.full?\'full\':\'\'}"')
# keep view state across redraws
rep("c=document.querySelector('.zscroll'),cx=c.scrollLeft,cy=c.scrollTop;zonesPage()","c=0;zonesPage()")
rep("const n=document.querySelector('.zscroll');n.scrollLeft=cx;n.scrollTop=cy;","")
# canvas behaviour
a=s.index("const zoom=k=>"); b=s.index("$('zsite').onchange")
s=s[:a]+'''const view=$('zview'),world=$('zw'),labels=[...world.querySelectorAll('.ll,.ls')],size=()=>[view.clientWidth,view.clientHeight],lim=k=>Math.max(.4,Math.min(4,k));
const apply=()=>{const[w,h]=size();V.x=Math.min(w-120,Math.max(120-960*V.k,V.x));V.y=Math.min(h-80,Math.max(80-520*V.k,V.y));world.setAttribute('transform',`translate(${V.x} ${V.y}) scale(${V.k})`);labels.forEach(t=>t.setAttribute('x',Math.max(14,-V.x/V.k+14/V.k)));const m=$('zwin');m.setAttribute('x',-V.x/V.k);m.setAttribute('y',-V.y/V.k);m.setAttribute('width',w/V.k);m.setAttribute('height',h/V.k);$('zpct').textContent=Math.round(V.k*100)+'%'};
const fit=()=>{const[w,h]=size();V.k=lim(Math.min((w-40)/960,(h-130)/520));V.x=(w-960*V.k)/2;V.y=Math.max(0,(h-90-520*V.k)/2);V.fit=true;apply()};
const at=(k,px,py)=>{k=lim(k);V.x=px-(px-V.x)*k/V.k;V.y=py-(py-V.y)*k/V.k;V.k=k;V.fit=false;apply()};
const smooth=f=>{world.classList.add('anim');f();setTimeout(()=>world.classList.remove('anim'),220)};
const step=m=>smooth(()=>{const[w,h]=size();at(V.k*m,w/2,h/2)});
$('zin').onclick=()=>step(1.25);$('zout').onclick=()=>step(.8);$('zpct').onclick=()=>step(1/V.k);$('zfit').onclick=()=>smooth(fit);
$('zfull').onclick=()=>{V.full=!V.full;V.fit=true;redraw('#zfull')};
const local=e=>{const r=view.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
view.addEventListener('wheel',e=>{e.preventDefault();at(V.k*Math.exp(-e.deltaY*(e.deltaMode?.05:.0015)),...local(e))},{passive:false});
const P=new Map();let moved=0;
view.onpointerdown=e=>{if(e.button||e.target.closest('.zmini'))return;if(!P.size)moved=0;P.set(e.pointerId,local(e))};
view.onpointermove=e=>{const o=P.get(e.pointerId);if(!o)return;const n=local(e),dx=n[0]-o[0],dy=n[1]-o[1];if(moved<5&&Math.hypot(dx,dy)<5&&P.size<2)return;moved=9;try{view.setPointerCapture(e.pointerId)}catch(_){}view.classList.add('drag');
if(P.size===2){const q=[...P].find(([id])=>id!==e.pointerId)[1],d0=Math.hypot(o[0]-q[0],o[1]-q[1]),d1=Math.hypot(n[0]-q[0],n[1]-q[1]);if(d0)at(V.k*d1/d0,(n[0]+q[0])/2,(n[1]+q[1])/2)}else{V.x+=dx;V.y+=dy;V.fit=false;apply()}P.set(e.pointerId,n)};
view.onpointerup=view.onpointercancel=view.onlostpointercapture=e=>{if(e.type==='lostpointercapture'&&e.target!==view)return;P.delete(e.pointerId);if(!P.size)view.classList.remove('drag')};
view.addEventListener('click',e=>{if(moved>=5){e.stopPropagation();e.preventDefault();moved=0}},true);
view.onkeydown=e=>{const k=e.key,a={ArrowLeft:[60,0],ArrowRight:[-60,0],ArrowUp:[0,60],ArrowDown:[0,-60]}[k];if(a){V.x+=a[0];V.y+=a[1];V.fit=false;apply()}else if(k==='+'||k==='=')step(1.25);else if(k==='-')step(.8);else if(k==='0')smooth(fit);else return;e.preventDefault()};
$('zmini').onclick=e=>{const r=e.currentTarget.firstElementChild.getBoundingClientRect(),[w,h]=size();smooth(()=>{V.x=w/2-(e.clientX-r.left)/r.width*960*V.k;V.y=h/2-(e.clientY-r.top)/r.height*520*V.k;V.fit=false;apply()})};
V.fit?fit():apply();
if(V.go){const[x,y]=ZL[V.go],[w,h]=size();V.go=null;smooth(()=>{V.k=Math.max(V.k,1.6);V.x=w/2-(x+100)*V.k;V.y=h/2-(y+36)*V.k;V.fit=false;apply()})}
new ResizeObserver(()=>view.isConnected&&(V.fit?fit():apply())).observe(view);
'''+s[b:]
rep("V.sel={z:z.k};V.q=q;","V.sel={z:z.k};V.go=z.k;V.q=q;")
rep("V.site=e.target.value;V.sel=null;","V.site=e.target.value;V.fit=true;V.sel=null;")
rep("if(e.key==='Escape'&&V.sel)pick(null)","if(e.key!=='Escape')return;if(V.sel)pick(null);else if(V.full){V.full=false;V.fit=true;redraw('#zfull')}")
rep("if(V.sel)pick(null);else if","if(V.sel)pick(null,'#zview');else if")
open('can.js','w').write(s)
b=open('build5.py').read().replace("ent.js","can.js").replace("OT_HTML_5","OT_HTML_6")
b=b.replace("@media(max-width:1100px){","""
.zview{position:relative;flex:1;min-height:360px;overflow:hidden;cursor:grab;touch-action:none;user-select:none;background:#fff}.zview.drag,.zview.drag *{cursor:grabbing}.zview:focus-visible{outline:2px solid #0f62fe;outline-offset:-2px}#zsvg{position:absolute;inset:0;width:100%;height:100%;min-width:0}#zw.anim{transition:transform .2s ease-out}
.zmini{position:absolute;right:12px;bottom:12px;width:168px;background:#fff;border:1px solid #c6c6c6;cursor:pointer}.zmini svg{display:block;width:100%}.zmini path{fill:none;stroke:#a8a8a8;stroke-width:6}.zmini rect{fill:#8d8d8d}.zmini rect.warn{fill:#c25e00}.zmini rect.bad{fill:#da1e28}.zmini #zwin{fill:rgba(15,98,254,.08);stroke:#0f62fe;stroke-width:8}
.zhint{position:absolute;left:12px;bottom:8px;margin:0;font-size:11px;color:#525252;background:#fff;border:1px solid #e0e0e0;padding:2px 8px;pointer-events:none}
.zwork.full{position:fixed;inset:0;z-index:40;height:auto}@media(prefers-reduced-motion:reduce){#zw.anim{transition:none}}
@media(max-width:600px){.zmini,.zhint{display:none}}
@media(max-width:1100px){.zwork.full{overflow:auto}""",1)
exec(compile(b,'b6','exec'))
