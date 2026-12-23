import json, re, html
from datetime import datetime
r = json.load(open('demo.json'))
src = open('/home/claude/work/OT_HTML_V27.html', encoding='utf-8').read()
qb = [{'id':m[0],'text':m[1],'domain':m[2]} for m in re.findall(r'\{id:"(OT-\d+)",text:"([^"]+)",domain:"([^"]+)"', src)]
E = lambda s: html.escape(str(s if s is not None else ''))
def dt(s):
    try: return datetime.fromisoformat(s.replace('Z','+00:00')).strftime('%d %b %Y, %H:%M')
    except Exception: return s or ''
ans, ev = r['answers'], r['evidence']
yes = sum(1 for v in ans.values() if v=='Yes'); no = sum(1 for v in ans.values() if v=='No')
total = len(qb)
domains = []
for q in qb:
    if q['domain'] not in domains: domains.append(q['domain'])
rows = ''
for d in domains:
    items = [q for q in qb if q['domain']==d]
    rows += f'<h3 class="dom">{E(d)} <span class="muted">{len(items)} questions</span></h3><div class="qlist">'
    for q in items:
        a = ans.get(q['id'],'—')
        cls = 'yes' if a=='Yes' else 'no' if a=='No' else ''
        note = f'<div class="note">{E(ev[q["id"]])}</div>' if q['id'] in ev else ''
        rows += f'<div class="q"><div class="qid">{E(q["id"])}</div><div class="qtext"><div>{E(q["text"])}</div>{note}</div><span class="pill {cls}">{E(a)}</span></div>'
    rows += '</div>'
vers = ''
for v in r['versions']:
    cfg = v.get("config") or {}
    vers += f'<tr><td><b>{E(v["version"])}</b></td><td>{E(v["status"])}</td><td>{E(v.get("note",""))}</td><td>{E(v.get("user",""))}</td><td>{dt(v.get("at"))}</td><td>{len(cfg.get("assets",[]))}</td></tr>'
hist = ''.join(f'<li><span class="time">{dt(h["at"])}</span><b>{E(h["action"])}</b> <span class="muted">{E(h.get("version",""))} · {E(h.get("user",""))}</span>{("<div class=muted>"+E(h["detail"])+"</div>") if h.get("detail") and h.get("detail")!=h.get("action") else ""}</li>' for h in r['history'])
coms = ''.join(f'<div class="com"><div class="comhead"><b>{E(c["user"])}</b> <span class="muted">{E(c.get("version",""))} · {E(c.get("type",""))} · {dt(c["at"])}</span></div><div>{E(c["text"])}</div></div>' for c in r['comments'])
doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(r["name"])}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:Arial,Helvetica,sans-serif;color:#161616;background:#f4f4f4;font-size:14px;line-height:1.45}}
header{{background:#161616;color:#fff;padding:20px 32px;border-bottom:4px solid #EE3124}}
header h1{{margin:0 0 4px;font-size:22px;font-weight:600}}header .sub{{color:#c6c6c6}}
main{{max-width:1100px;margin:0 auto;padding:24px 32px 48px}}
section{{background:#fff;border:1px solid #e0e0e0;padding:20px 24px;margin-bottom:20px}}
h2{{font-size:16px;margin:0 0 14px;font-weight:600}}
h3.dom{{font-size:14px;margin:18px 0 8px;font-weight:600;border-bottom:1px solid #e0e0e0;padding-bottom:6px}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}}
.card{{border:1px solid #e0e0e0;padding:14px}}.card .n{{font-size:24px;font-weight:600}}.card .l{{color:#525252;font-size:12px}}
.kv{{display:grid;grid-template-columns:200px 1fr;gap:8px 16px}}.kv div:nth-child(odd){{color:#525252}}
.status{{display:inline-block;padding:3px 10px;background:#fff1f1;color:#a2191f;border:1px solid #EE3124;font-weight:600;font-size:12px}}
.q{{display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-bottom:1px solid #f0f0f0}}
.qid{{width:64px;color:#525252;font-size:12px;padding-top:2px}}.qtext{{flex:1}}
.note{{margin-top:6px;padding:8px 10px;background:#fff8e1;border-left:3px solid #f1c21b;font-size:13px}}
.pill{{min-width:56px;text-align:center;padding:3px 8px;border:1px solid #8d8d8d;font-size:12px;font-weight:600}}
.pill.yes{{background:#defbe6;border-color:#24a148;color:#0e6027}}.pill.no{{background:#fff1f1;border-color:#EE3124;color:#a2191f}}
table{{width:100%;border-collapse:collapse}}th,td{{text-align:left;padding:8px 10px;border-bottom:1px solid #e0e0e0;vertical-align:top}}th{{background:#f4f4f4;font-weight:600;font-size:12px;color:#525252}}
ul.hist{{list-style:none;margin:0;padding:0}}ul.hist li{{padding:8px 0 8px 14px;border-left:2px solid #e0e0e0;margin-left:6px}}
.time{{display:block;color:#525252;font-size:12px}}.muted{{color:#525252;font-size:12px}}
.com{{padding:10px 12px;border:1px solid #e0e0e0;margin-bottom:8px}}.comhead{{margin-bottom:4px}}
footer{{color:#525252;font-size:12px;text-align:center;padding:12px}}
@media(max-width:700px){{.grid{{grid-template-columns:repeat(2,1fr)}}.kv{{grid-template-columns:1fr}}main{{padding:16px}}}}
@media print{{body{{background:#fff}}section{{break-inside:avoid;border:none;padding:0 0 12px}}}}
</style></head><body>
<header><h1>{E(r["name"])}</h1><div class="sub">Report {E(r["id"])} · Version {E(r["version"])} · {E(r["status"])}</div></header>
<main>
<section><h2>Summary</h2>
<div class="grid">
<div class="card"><div class="n">{total}</div><div class="l">Assessment questions</div></div>
<div class="card"><div class="n">{yes}</div><div class="l">Answered Yes</div></div>
<div class="card"><div class="n">{no}</div><div class="l">Answered No</div></div>
<div class="card"><div class="n">{len(ev)}</div><div class="l">No responses with evidence</div></div>
</div></section>
<section><h2>Report details</h2><div class="kv">
<div>Status</div><div><span class="status">{E(r["status"])}</span></div>
<div>Site</div><div>{E(", ".join(r["siteIds"]))}</div>
<div>Buildings</div><div>{len(r["buildingIds"])}</div>
<div>Zones</div><div>{len(r["zoneIds"])}</div>
<div>Assets in scope</div><div>{len(r["assetIds"])}</div>
<div>Reporting period</div><div>{E(r["period"])}</div>
<div>Created by</div><div>{E(r["createdBy"])} · {dt(r["created"])}</div>
<div>Reviewer</div><div>{E(r["reviewer"])}</div>
<div>Approver</div><div>{E(r["approver"])}</div>
<div>Question source</div><div>{E(r["questionSource"])}</div>
</div></section>
<section><h2>Assessment responses</h2>{rows}</section>
<section><h2>Version history</h2><table><thead><tr><th>Version</th><th>Status</th><th>Note</th><th>User</th><th>Date</th><th>Assets</th></tr></thead><tbody>{vers}</tbody></table></section>
<section><h2>Comments</h2>{coms}</section>
<section><h2>Activity</h2><ul class="hist">{hist}</ul></section>
</main><footer>OT cybersecurity assessment report · generated from RPT-DEMO01</footer>
</body></html>'''
open('/home/claude/report/OT_Demo_Report.html','w',encoding='utf-8').write(doc)
print('ok', len(doc))
