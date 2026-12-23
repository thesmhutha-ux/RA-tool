import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome", args=["--no-sandbox"])
    pg = b.new_page()
    pg.goto("file:///home/claude/work/OT_HTML_V27.html")
    pg.wait_for_timeout(800)
    data = pg.evaluate("() => JSON.parse(localStorage.getItem('ot_carbon_v1'))")
    rep = [r for r in data["reports"] if r["id"] == "RPT-DEMO01"][0]
    json.dump(rep, open("/home/claude/report/demo.json","w"), indent=1, default=str)
    print(list(rep.keys()))
    print("questions:", len(rep.get("answers",{})), "evidence:", len(rep.get("evidence",{})))
    print("assetErrors:", len(rep.get("assetErrors",[])), "assets:", len(rep.get("assetIds",[])))
    b.close()
