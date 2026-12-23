from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome",args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1400,"height":850}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.route("**/fonts.googleapis.com/**",lambda r:r.abort())
    pg.goto("file:///home/claude/out/OT_HTML_3.html"); pg.wait_for_timeout(600)
    pg.click("[data-nav=zones]"); pg.wait_for_timeout(1200); pg.screenshot(path="z1.png")
    pg.fill("#zq","AST-00008"); pg.press("#zq","Enter"); pg.wait_for_timeout(600); pg.screenshot(path="z2.png")
    print(pg.inner_text("#zinfo")[:120]); pg.click("#zopen"); pg.wait_for_timeout(500); print("detail back:",pg.locator("[data-back]").count())
    pg.click("[data-back]"); pg.wait_for_timeout(500); print("canvas:",pg.locator("#zc").count())
    pg.click("#zfit"); pg.click("#zprob"); pg.wait_for_timeout(500); pg.screenshot(path="z3.png")
    pg.click("#zlist"); print("rows",pg.locator(".zlist tbody tr").count())
    pg.set_viewport_size({"width":390,"height":800}); pg.click("#zlist"); pg.wait_for_timeout(600); pg.screenshot(path="z4.png")
    pg.set_viewport_size({"width":1400,"height":850})
    for u in ["U3","U1","U4","U2"]:
        pg.select_option("#activeUser",u); pg.wait_for_timeout(300); print(u,"zones menu:",pg.locator("[data-nav=zones]").count())
    print("errors",errs); b.close()
