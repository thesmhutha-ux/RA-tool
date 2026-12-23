s=open('OT_HTML_2.html',encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old[:60]); s=s.replace(old,new)
rep("detail:'Asset Repository',data:'Data'","zones:'Asset Repository',detail:'Asset Repository',data:'Data'",2)
rep("['data','data-table','Data'],","['data','data-table','Data'],['zones','security','Zones & Conduits'],")
rep("function render(){seedDemo();switch(ui.page){",open('flow.js',encoding='utf-8').read()+"function render(){seedDemo();switch(ui.page){case'zones':zonesPage();break;")
css="""
.zhead h2{margin:0}.zhead p{margin:2px 0 12px;color:#525252}.st-ok{color:#0e6027}.st-warn{color:#8a4300}.st-bad{color:#b5131f}
.zbar{display:flex;gap:8px;flex-wrap:wrap;align-items:flex-end;margin-bottom:12px}.zbar label{display:flex;flex-direction:column;font-size:12px;color:#525252}.zbar .btn[aria-pressed=true]{background:#161616;color:#fff}
.zguide{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;list-style:none;padding:0;margin:0 0 12px}.zguide li{background:#fff;border:1px solid #e0e0e0;border-left:3px solid #ee3124;padding:8px 12px}.zguide span{display:block;font-size:12px;color:#525252}
.zlayout{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;align-items:start}.zlayout.open{grid-template-columns:minmax(0,1fr) 300px}
.zlayout [hidden]{display:none!important}
.zstage{position:relative;height:640px;overflow:hidden;border:1px solid #e0e0e0;background:#fafafa radial-gradient(#d0d0d0 1px,transparent 1px) 0 0/16px 16px;touch-action:none;cursor:grab}
#world{position:absolute;left:0;top:0;width:1100px;height:620px;transform-origin:0 0}#wires{position:absolute;left:0;top:0;overflow:visible}
.w path{fill:none;stroke-width:2}.w circle{stroke:none}.w.ok{stroke:#0066cc;fill:#0066cc}.w.warn{stroke:#b85c00;fill:#b85c00}.w.bad{stroke:#da1e28;fill:#da1e28}.w.warn path,.w.bad path{stroke-dasharray:.03 .02}.w.on path{stroke-width:4}.w.dim,.node2.dim,.pill.dim{opacity:.25}
.node2{position:absolute;width:260px;height:132px;background:#fff;border:1px solid #dcdcdc;border-radius:2px;box-shadow:0 1px 3px #0000000f;transition:box-shadow .2s,border-color .2s,opacity .25s}.node2:hover{box-shadow:0 8px 20px #0000001a}.node2.sel{border-color:#0066cc;box-shadow:0 0 0 2px #0066cc}
.nbody{all:unset;box-sizing:border-box;width:100%;height:100%;padding:12px;display:grid;grid-template-columns:36px 1fr;grid-template-rows:36px auto;gap:10px;cursor:pointer}.nbody:focus-visible,.grip:focus-visible,.pill:focus-visible,.arow:focus-visible{outline:3px solid #0f62fe;outline-offset:2px}
.nico{display:grid;place-items:center;border:1px solid #e0e0e0;background:#f4f4f4}.ntitle{display:flex;flex-direction:column;line-height:1.25;padding-right:18px}.ntitle small{color:#525252;font-size:11px}
.chips{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;gap:6px}.chip{display:flex;justify-content:space-between;border:1px solid #e0e0e0;padding:2px 8px;font-size:12px}.chip.g{background:#defbe6;border-color:#a7f0ba;color:#0e6027}.chip.r{background:#fff1f1;border-color:#ffd7d9;color:#a2191f}
.grip{position:absolute;top:8px;right:6px;border:0;background:none;color:#525252;font-size:18px;cursor:move;touch-action:none}
.pill{position:absolute;transform:translate(-50%,-50%);white-space:nowrap;background:#fff;border:1px solid #0066cc;color:#0052a3;border-radius:999px;padding:4px 12px;font-size:12px;cursor:pointer;transition:box-shadow .2s,opacity .25s}.pill:hover{box-shadow:0 4px 12px #0000002e}.pill.warn{border-color:#b85c00;color:#8a4300}.pill.bad{border-color:#da1e28;color:#a2191f}.pill.sel{box-shadow:0 0 0 2px currentColor}
.zzoom{position:absolute;left:8px;bottom:8px;display:flex;gap:6px}
#side2{padding:14px;margin:0;max-height:640px;overflow:auto}.dhead{display:flex;justify-content:space-between;align-items:center;gap:8px}.dhead h3{margin:0}.drow{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px solid #e0e0e0;font-size:13px}.drow b{text-align:right}
.next{padding:10px;border-left:3px solid #0066cc;background:#edf5ff}.next.warn{border-color:#b85c00;background:#fff8e1}.next.bad{border-color:#da1e28;background:#fff1f1}
#dq{width:100%}.arow{display:block;width:100%;text-align:left;background:none;border:0;border-bottom:1px solid #e0e0e0;padding:7px 2px;cursor:pointer}.arow:hover{background:#f4f4f4}.arow small{display:block;color:#525252}.pager{display:flex;justify-content:space-between;align-items:center;margin-top:10px;font-size:12px}.zlist caption{text-align:left;font-weight:600;padding:12px}
@keyframes nodeIn{from{opacity:0;transform:translateY(12px)}}@keyframes draw{from{stroke-dasharray:1;stroke-dashoffset:1}to{stroke-dasharray:1;stroke-dashoffset:0}}@keyframes slide{from{opacity:0;transform:translateX(16px)}}
#world.intro .node2{animation:nodeIn .45s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d)}#world.intro .pill{animation:backIn .4s .5s both}#side2{animation:slide .3s cubic-bezier(.2,.8,.2,1)}
@media(max-width:1000px){.zlayout.open{grid-template-columns:1fr}.zguide{grid-template-columns:1fr}.zstage{height:460px}}
"""
i=s.rfind('</style>',0,s.find('<body'))
s=s[:i]+css+s[i:]
open('OT_HTML_4.html','w',encoding='utf-8').write(s)
