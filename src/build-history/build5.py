s=open('OT_HTML_2.html',encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old[:60]); s=s.replace(old,new)
rep("detail:'Asset Repository',data:'Data'","zones:'Asset Repository',detail:'Asset Repository',data:'Data'",2)
rep("['data','data-table','Data'],","['data','data-table','Data'],['zones','security','Zones & Conduits'],")
rep("function render(){seedDemo();switch(ui.page){",open('ent.js',encoding='utf-8').read()+"function render(){seedDemo();switch(ui.page){case'zones':zonesPage();break;")
css="""
.zx{display:flex;flex-direction:column;gap:12px;font-size:13px}.zx h2{margin:0;font-size:20px;font-weight:600}.zx h3{margin:0;font-size:14px}.zx h4{margin:16px 0 4px;font-size:12px;color:#525252}
.ztop{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;flex-wrap:wrap}.ztop p{margin:0;color:#525252}.ztools{display:flex;gap:8px;flex-wrap:wrap}.ztools select,.ztools input{min-height:34px;padding:6px 10px;background:#fff;border:1px solid #c6c6c6}.ztools input{width:220px}
.kpis{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));background:#fff;border:1px solid #d9d9d9}.kpi{padding:10px 16px;border-right:1px solid #e0e0e0}.kpi:last-child{border:0}.kpi span,.kpi small{display:block;color:#525252;font-size:12px}.kpi b{font-size:22px;font-weight:600;font-variant-numeric:tabular-nums}.kpi.alert b{color:#da1e28}
.zwork{display:grid;grid-template-columns:minmax(0,1fr) 320px;border:1px solid #d9d9d9;background:#fff;height:580px}.zcanvas{display:flex;flex-direction:column;min-width:0;min-height:0;border-right:1px solid #d9d9d9}
.zch{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:8px 12px;border-bottom:1px solid #e0e0e0;flex-wrap:wrap}.seg{display:inline-flex;border:1px solid #c6c6c6}.seg button{border:0;border-right:1px solid #c6c6c6;background:#fff;padding:4px 12px;min-height:30px;cursor:pointer}.seg button:last-child{border:0}.seg button[aria-pressed=true]{background:#161616;color:#fff}
.legend2{display:flex;gap:14px;color:#525252;font-size:12px}.legend2 i{display:inline-block;width:18px;border-top:2px solid #8d8d8d;margin-right:6px;vertical-align:middle}.legend2 .warn{border-color:#c25e00;border-top-style:dashed}.legend2 .bad{border-color:#da1e28;border-top-width:3px}
.zscroll{flex:1;overflow:auto;cursor:grab}#zsvg{display:block;height:auto;min-width:680px;font-family:Inter,Helvetica,Arial,sans-serif;transition:width .25s}
.lane{fill:#fff}.lane.alt{fill:#f7f7f7}.ll{font-size:12px;font-weight:600;fill:#161616}.ls{font-size:11px;fill:#6f6f6f}
.zn,.edge{cursor:pointer;outline:none;transition:opacity .2s}.zn .box{fill:#fff;stroke:#a8a8a8}.zn .bar{fill:#525252}.zn circle{fill:#8d8d8d}.zn.ok circle{fill:#198038}.zn.warn circle,.zn.warn .bar{fill:#c25e00}.zn.bad circle,.zn.bad .bar{fill:#da1e28}.nt{font-size:13px;font-weight:600;fill:#161616}.nv{font-size:20px;font-weight:600;fill:#161616}.nm{font-size:11px;fill:#525252}
.zn:hover .box{stroke:#161616}.zn.sel .box,.zn:focus-visible .box{stroke:#0f62fe;stroke-width:2.5}
.edge .ln{fill:none;stroke:#8d8d8d;stroke-width:1.5}.edge .hit{fill:none;stroke:transparent;stroke-width:14}.edge rect{fill:#fff;stroke:#c6c6c6}.edge text{font-size:11px;fill:#161616;text-anchor:middle}.edge.warn .ln{stroke:#c25e00;stroke-width:2;stroke-dasharray:2 1.5}.edge.warn rect{stroke:#c25e00}.edge.bad .ln{stroke:#da1e28;stroke-width:2.5}.edge.bad rect{fill:#fff1f1;stroke:#da1e28}.edge:hover .ln,.edge.sel .ln,.edge:focus-visible .ln{stroke-width:4}.edge.sel rect,.edge:focus-visible rect{stroke:#0f62fe;stroke-width:2}.zn.dim,.edge.dim{opacity:.2}
.zinsp{display:flex;flex-direction:column;min-height:0;overflow:auto}.zinsp header{position:sticky;top:0;background:#fff;flex-shrink:0;display:flex;justify-content:space-between;align-items:center;padding:10px 14px;border-bottom:1px solid #e0e0e0;min-height:47px}.ib{padding:12px 14px}.pr{display:flex;justify-content:space-between;gap:12px;padding:7px 0;border-bottom:1px solid #eee}.pr span{color:#525252}.pr b{font-weight:500;text-align:right}
.tag{display:inline-flex;align-items:center;gap:6px;font-size:12px;white-space:nowrap}.tag i{width:8px;height:8px;border-radius:50%;background:#198038}.tag.warn i{background:#c25e00}.tag.bad i{background:#da1e28;border-radius:0}
.irow{display:flex;justify-content:space-between;align-items:center;gap:8px;width:100%;text-align:left;background:none;border:0;border-bottom:1px solid #eee;padding:8px 0;cursor:pointer}.irow:hover{background:#f4f4f4}.irow small{display:block;color:#525252}.irow b{display:block;font-weight:500}#iq{width:100%;min-height:32px;padding:4px 8px;border:1px solid #c6c6c6;background:#fff}.pg{display:flex;justify-content:space-between;align-items:center;margin-top:10px;font-size:12px}
.zreg{background:#fff;border:1px solid #d9d9d9}.zreg h3{padding:10px 14px;border-bottom:1px solid #e0e0e0}.zreg th{background:#f4f4f4;font-size:12px}.zreg th,.zreg td{padding:8px 14px}.zreg tr.sel{background:#edf5ff}
@media(max-width:1100px){.zwork{grid-template-columns:1fr;height:auto}.zcanvas{border-right:0;border-bottom:1px solid #d9d9d9}.zinsp{max-height:420px}.kpis{grid-template-columns:repeat(2,1fr)}.kpi{border-bottom:1px solid #e0e0e0}}
"""
i=s.rfind('</style>',0,s.find('<body'))
s=s[:i]+css+s[i:]
open('OT_HTML_5.html','w',encoding='utf-8').write(s)
