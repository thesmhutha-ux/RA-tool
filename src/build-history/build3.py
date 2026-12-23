s=open('OT_HTML_2.html',encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old[:60]); s=s.replace(old,new)
rep("detail:'Asset Repository',data:'Data'","zones:'Asset Repository',detail:'Asset Repository',data:'Data'",2)
rep("['data','data-table','Data'],","['data','data-table','Data'],['zones','security','Zones & Conduits'],")
rep("function render(){seedDemo();switch(ui.page){",open('zones.js',encoding='utf-8').read()+"function render(){seedDemo();switch(ui.page){case'zones':zonesPage();break;")
css="""
.zbar{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}.zbar .btn[aria-pressed=true]{background:#161616;color:#fff}
.zwrap{position:relative;height:calc(100dvh - 250px);min-height:420px;background:#10141c;overflow:hidden}.zwrap[hidden],.zlist[hidden]{display:none}
#zc{width:100%;height:100%;display:block;touch-action:none;cursor:grab}#zc:active{cursor:grabbing}
.zzoom{position:absolute;left:12px;top:12px;display:flex;gap:6px}#zmini{position:absolute;left:12px;bottom:12px;width:200px;height:60px;border:1px solid #4c566a;background:#10141c;cursor:pointer}
#zinfo{position:absolute;right:12px;top:12px;width:260px;max-height:calc(100% - 24px);overflow:auto;background:#fff;padding:14px;font-size:13px}#zinfo h3{margin:0 0 8px}#zinfo div{display:flex;justify-content:space-between;gap:10px;padding:5px 0;border-bottom:1px solid #e0e0e0}#zinfo span{color:#525252}#zinfo b{font-weight:600;text-align:right}#zinfo .btn{margin-top:10px}
@media(max-width:700px){#zinfo{top:auto;bottom:0;right:0;width:100%;max-height:40%}#zmini,#zinfo.help{display:none}}
"""
i=s.rfind('</style>',0,s.find('<body'))
s=s[:i]+css+s[i:]
open('OT_HTML_3.html','w',encoding='utf-8').write(s)
