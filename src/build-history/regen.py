import re
src = open('/mnt/user-data/uploads/80afae8c-OT_HTML_1.html', encoding='utf-8').read()

def rep(old, new):
    global src
    n = src.count(old)
    assert n == 1, (n, old[:80])
    src = src.replace(old, new)

# 1. No Generate Report button anywhere
rep("function genBtns(){return permissions('Reports','Export')?B(ic('document-add')+' Generate Report','exportReport','primary'):''}",
    "function genBtns(){return ''}")
# 2. Generate action no longer wired
rep("editAsset,exportReport,submitReview", "editAsset,submitReview")
# 3. Empty-state copy
rep("No reports yet. Use Export Report to generate one.", "No reports yet.")

# 4. Seed: one report, V2 only, generated nine months back
start = src.index("function seedDemo(){")
end = src.index("function render(){seedDemo();")
new_seed = r"""function seedDemo(){
if(!db||!Array.isArray(db.reports))return;
if(db.reports.length===1&&db.reports[0].id==='RPT-DEMO01'&&db.reports[0].versions.length===1)return;
const site=db.sites[0];if(!site)return;
const bl=db.buildings.filter(b=>b.siteId===site.id).slice(0,6);const allZ=db.zones.filter(z=>bl.some(b=>b.id===z.buildingId));if(!allZ.length)return;
const z2=allZ.map(z=>z.id),a2=db.assets.filter(a=>z2.includes(a.zoneId)).map(a=>a.id).slice(0,200),bIds=bl.map(b=>b.id);
const gen=new Date();gen.setMonth(gen.getMonth()-9);const T=d=>d.toISOString(),period=T(gen).slice(0,7);
const cfg={sites:[site.id],buildings:bIds,zones:z2,assets:a2,type:assessmentTypes[0],period};
const answers={},evidence={};const noIdx={3:'Baseline document exists but was not reviewed in the last 12 months.',11:'Access log reviews are not evidenced for the last two quarters.',19:'Firmware records are incomplete for the historian servers.'};
questionBank.forEach((q,i)=>{if(noIdx[i]!==undefined){answers[q.id]='No';evidence[q.id]=noIdx[i]}else answers[q.id]='Yes'});
const user=role=>(db.users.find(u=>u.role===role)||{}).name||role;
const am=user('Asset Manager'),rev=user('Reviewer'),apr=user('Approver');
const ev=[{version:'V2',at:T(gen),status:'Pending Review',note:'Generated and submitted for review',user:am,config:cfg,assetCount:a2.length}];
const hist=ev.map(e=>({action:e.note,detail:e.note,previous:'',status:e.status,version:e.version,user:e.user,at:e.at}));
const r={id:'RPT-DEMO01',name:'OT Risk Assessment · '+site.name+' Q4',assessmentType:assessmentTypes[0],reviewer:rev,approver:apr,answers,evidence,reviews:{},approvals:{},questionSource:'Illustrative demo question bank',siteIds:[site.id],buildingIds:bIds,zoneIds:z2,assetIds:a2,status:'Pending Review',version:'V2',major:2,minor:0,period,config:cfg,created:T(gen),updated:T(gen),createdBy:am,history:hist,versions:ev,comments:[],sendAt:null};
db.reports=[r];save();
}
"""
src = src[:start] + new_seed + src[end:]
open('/home/claude/out/OT_HTML_2.html', 'w', encoding='utf-8').write(src)
print('written', len(src))
