#!/usr/bin/env python3
"""Open a built page in a headless browser, confirm it works, and print its results.
Exit codes: 0 passed, 1 failed, 2 skipped because no browser is available."""
import argparse, json, sys
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("page")
ap.add_argument("--config")
a = ap.parse_args()
page_path = Path(a.page).resolve()
if not page_path.is_file():
    sys.exit(f"FAILED: no file at {page_path}")
cfg = json.loads(Path(a.config).read_text(encoding="utf-8")) if a.config else {}
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("SKIPPED: Playwright is not installed, so the page was not tested in a browser")
    sys.exit(2)

fail = []


def compare(want, got, path):
    if isinstance(want, dict):
        for k, v in want.items():
            compare(v, got.get(k) if isinstance(got, dict) else None, f"{path}.{k}")
    elif want != got:
        fail.append(f"{path}: wanted {want!r}, page has {got!r}")


with sync_playwright() as p:
    try:
        b = p.chromium.launch()
    except Exception:
        try:
            b = p.chromium.launch(channel="chrome")
        except Exception as e:
            print(f"SKIPPED: no browser could start, so the page was not tested: {str(e).splitlines()[0]}")
            sys.exit(2)
    pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.on("pageerror", lambda e: fail.append(f"script error: {e}"))

    def route(r):
        if r.request.url.startswith(("file:", "data:", "blob:")):
            return r.continue_()
        fail.append(f"the page tried to load {r.request.url[:90]}, but it must have no dependencies")
        r.abort()

    pg.route("**/*", route)
    pg.goto(page_path.as_uri(), wait_until="domcontentloaded")
    pg.wait_for_timeout(300)
    text = lambda s: " ".join((pg.locator(s).text_content() or "").split())
    state = pg.evaluate("""()=>{const k=Object.keys(localStorage).find(k=>k.startsWith('ghb1'));
        return k?JSON.parse(localStorage.getItem(k)):null}""")
    if not state:
        fail.append("the page did not start")
    else:
        want = dict(cfg.get("design", {}))
        walls = {k: want.pop(k) for k in ("wall", "wallc", "walll", "wallh", "wallp") if k in want}
        compare(want, state["S"], "design")
        for w, got in state["S"]["wl"].items():  # wall keys apply to every wall that wl does not change
            own = want.get("wl", {}).get(w, {}).get("a", {})
            for k, v in walls.items():
                f = k[4:] or "k"
                if f not in own and got["a"][f] != v:
                    fail.append(f"design.{k}: wanted {v!r}, wall {w} has {got['a'][f]!r}")
        compare(cfg.get("prices", {}), state["price"], "prices")
    for sel, what in [("#view polygon", "3D drawing"), ("#parts tr", "parts list"), ("#cuts tr", "cut list")]:
        if not pg.locator(sel).count():
            fail.append(f"{what} is empty")
    if any(x in pg.locator("body").inner_text() for x in ("NaN", "undefined", "Infinity")):
        fail.append("the page shows a broken number")
    for t in ("cost", "buy", "cut", "site", "photo", "mine", "price"):
        pg.click(f"#t-{t}")
        if not pg.locator(f"#{t}").is_visible():
            fail.append(f"tab {t} did not open")
    html = pg.content()
    for s, what in [("MIT License", "MIT licence"), ("not affiliated with or endorsed by", "trademark notice"),
                    ("What this tool does not prove", "safety section")]:
        if s not in html:
            fail.append(f"{what} is missing")
    print("Size:", text("#size"))
    print("Cost:", text("#total"))
    pg.click("#t-site")
    print("Wind:", " ".join(pg.locator("#wc").inner_text().split()))
    warn = pg.evaluate("""()=>[...document.querySelectorAll('#alarm .w')].flatMap(w=>{
        const kind=w.querySelector('h2').textContent.startsWith('Bracing')?'BRACING: ':'TIMBER: ';
        return [...w.querySelectorAll('li')].map(l=>kind+l.textContent.replace(/\\s+/g,' ').trim())})""")
    warn += [" ".join(x.split()) for x in pg.locator("#note .bad").all_text_contents()]
    print("Warnings:" if warn else "Warnings: none")
    for w in warn:
        print("-", w)
    names = {"H": "high side", "S": "low side", "A": "end A", "B": "end B", "R": "roof"}
    left = [names[k] for k, t in (state or {}).get("S", {}).get("brace", {}).items() if t == "eng"]
    if left:
        unpriced = "" if state["price"].get("eng") else ", and not included in the cost"
        print(f"Left to an engineer: bracing for {', '.join(left)}. Not checked by the page{unpriced}")
    try:  # The PDF writer is part of the page
        pg.click("#pdfb")
        with pg.expect_download(timeout=60000) as d:
            pg.click("#pdfgo")
        if not Path(d.value.path()).read_bytes().startswith(b"%PDF-"):
            fail.append("the exported file is not a PDF")
        pg.click("#pdfd button[value=close]")
    except Exception as e:
        fail.append(f"PDF export did not work: {str(e).splitlines()[0]}")
    before = text("#size")
    pg.evaluate("()=>{const e=document.getElementById('L');e.value=e.value>7?4:9;e.dispatchEvent(new Event('input',{bubbles:true}))}")
    if text("#size") == before:
        fail.append("the length slider does nothing")
    b.close()
if fail:
    print("FAILED:\n- " + "\n- ".join(dict.fromkeys(fail)))
    sys.exit(1)
print("PASSED")
