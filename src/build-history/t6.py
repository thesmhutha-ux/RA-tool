from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome",args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1100}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.route("**/fonts.googleapis.com/**",lambda r:r.abort())
    pg.goto("file:///home/claude/out/OT_HTML_6.html"); pg.wait_for_timeout(500)
    pg.click("[data-nav=zones]"); pg.wait_for_timeout(700); pc=lambda:pg.inner_text("#zpct"); t=lambda:pg.get_attribute("#zw","transform")
    print("fit",pc()); pg.click("#zin"); print("in",pc()); pg.click("#zout"); pg.click("#zout"); print("out",pc())
    r=pg.locator("#zview").bounding_box(); cx,cy=r["x"]+r["width"]/2,r["y"]+r["height"]/2
    pg.mouse.move(cx,cy); pg.mouse.wheel(0,-600); print("wheel",pc()); a=t()
    pg.mouse.down(); pg.mouse.move(cx+150,cy+40,steps=8); pg.mouse.up(); print("panned",a!=t(),"inspector",pg.inner_text("#insp header"))
    pg.click("#zfit"); pg.wait_for_timeout(300); pg.screenshot(path="f1.png")
    z=pg.locator('[data-zone=ctl]').bounding_box(); pg.mouse.move(z["x"]+40,z["y"]+30); pg.mouse.down(); pg.mouse.move(z["x"]+140,z["y"]+30,steps=6); pg.mouse.up()
    print("drag on node keeps",pg.inner_text("#insp header")); pg.click('[data-zone=ctl]'); print("click node",pg.inner_text("#insp header"))
    pg.click('.edge[data-link="4"] rect'); print("click edge",pg.inner_text("#insp header"))
    pg.fill("#zq","AST-00008"); pg.press("#zq","Enter"); pg.wait_for_timeout(400); print("search",pc(),pg.inner_text("#insp header"))
    pg.click("#zfull"); pg.wait_for_timeout(400); pg.screenshot(path="f2.png"); pg.keyboard.press("Escape"); print("after1",pg.evaluate("document.activeElement.id"),pg.locator("#iclose").count()); pg.keyboard.press("Escape"); print("after2",pg.evaluate("document.activeElement.id")); print("full left",pg.locator(".zwork.full").count())
    pg.set_viewport_size({"width":390,"height":844}); pg.wait_for_timeout(400); print("phone",pc(),"errors",errs); b.close()
