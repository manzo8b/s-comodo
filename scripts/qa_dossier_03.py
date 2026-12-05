#!/usr/bin/env python3
"""Dossier 03 release preview QA. Never deploys or modifies the remote branch."""
from pathlib import Path
import json
import re
import sys
import subprocess
import time
from urllib.request import urlopen
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765/s-comodo"
ROUTES = {
    "it": "/chi-ci-ha-veramente-dato-i-nostri-diritti/",
    "es": "/es/quien-nos-dio-realmente-nuestros-derechos/",
}
HOMES = {"it": "/", "es": "/es/"}
ARCHIVES = {"it": "/archivio/", "es": "/es/archivo/"}
WIDTHS = (320, 375, 768, 1024, 1440)
ORIGIN = "https://marcelojfc.github.io/s-comodo"
OUT = Path("qa-dossier-03")
OUT.mkdir(exist_ok=True)
results, errors = [], []

def check(condition, label):
    if not condition:
        errors.append(label)

root = OUT / "server"
root.mkdir(exist_ok=True)
mount = root / "s-comodo"
if not mount.exists():
    mount.symlink_to(Path("_site").resolve(), target_is_directory=True)
server = subprocess.Popen([sys.executable, "-m", "http.server", "8765",
                           "--bind", "127.0.0.1", "--directory", str(root)],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try:
            urlopen(BASE + "/", timeout=1).close()
            break
        except Exception:
            time.sleep(.2)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        for width in WIDTHS:
            context = browser.new_context(viewport={"width": width, "height": 900},
                                          device_scale_factor=1, locale="it-IT")
            # External providers are deliberately not contacted during rendering.
            context.route("**/*", lambda route: route.continue_()
                          if route.request.url.startswith(BASE + "/") else route.abort())
            for lang, path in ROUTES.items():
                label = f"{lang}-{width}"
                page = context.new_page()
                try:
                    response = page.goto(BASE + path, wait_until="networkidle", timeout=25000)
                    check(response is not None and response.ok, label + ": article HTTP")
                    page.locator("article.article").wait_for(timeout=10000)
                    report = page.evaluate("""() => {
                      const figures = [...document.querySelectorAll('.article-body .d03-figure')];
                      const anchors = [...document.querySelectorAll('.article-body a[href^="#fonte-"]')];
                      const cover = document.querySelector('.article-image img');
                      const headings = [...document.querySelectorAll('.article-body h2')];
                      return {
                        lang: document.documentElement.lang,
                        width: innerWidth,
                        scrollWidth: document.documentElement.scrollWidth,
                        figureCount: figures.length,
                        figureOverflow: figures.filter(f => f.scrollWidth > f.clientWidth + 2).length,
                        sections: headings.length,
                        sourceCount: document.querySelectorAll('.sources li').length,
                        invalidAnchors: anchors.filter(a => !document.getElementById(a.hash.slice(1))).map(a=>a.hash),
                        canonical: document.querySelector('link[rel=canonical]')?.href,
                        alternate: Object.fromEntries([...document.querySelectorAll('link[hreflang]')].map(a=>[a.hreflang,a.href])),
                        cover: cover ? {loaded: cover.complete && cover.naturalWidth > 0, width:cover.naturalWidth,
                          height:cover.naturalHeight, alt:cover.alt, src:cover.getAttribute('src')} : null,
                        noindex: document.querySelector('meta[name=robots]')?.content?.includes('noindex') || false
                      };
                    }""")
                    results.append({"page": label, **report})
                    check(report["lang"] == lang, label + ": document language")
                    check(report["scrollWidth"] <= width + 2, label + ": horizontal page overflow")
                    check(report["figureCount"] == 7, label + ": seven figures")
                    check(report["figureOverflow"] == 0, label + ": figure overflow")
                    check(report["sections"] == 5, label + ": five sections")
                    check(report["sourceCount"] == 35, label + ": 35 bibliography entries")
                    check(not report["invalidAnchors"], label + ": unresolved source anchors")
                    check(report["canonical"] == ORIGIN + path, label + ": canonical")
                    check(all(report["alternate"].get(k)==ORIGIN+v for k,v in ROUTES.items()),
                          label + ": reciprocal hreflang")
                    check(not report["noindex"], label + ": indexable release preview")
                    cover = report["cover"]
                    check(bool(cover and cover["loaded"] and cover["alt"].strip()
                               and cover["width"] == 1280 and cover["height"] == 720),
                          label + ": missing or invalid cover (expected 1280x720)")
                    page.screenshot(path=str(OUT / (label + ".png")), full_page=False)
                    if width in (375, 1440):
                        for i, figure in enumerate(page.locator(".d03-figure").all(), 1):
                            figure.screenshot(path=str(OUT / f"{label}-figure-{i}.png"))
                    for kind, landing in (("home", HOMES[lang]), ("archive", ARCHIVES[lang])):
                        response = page.goto(BASE + landing, wait_until="domcontentloaded")
                        check(response is not None and response.ok, label + ": " + kind + " HTTP")
                        target = "/s-comodo" + path
                        check(page.locator(f'a[href="{target}"]').count() > 0,
                              label + ": article missing from " + kind)
                        check(page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2"),
                              label + ": overflow on " + kind)
                except Exception as exc:
                    errors.append(label + ": " + str(exc))
                finally:
                    page.close()
            context.close()
        browser.close()
finally:
    server.terminate()
    server.wait(timeout=10)
    report = {"scope": "local Jekyll preview only", "widths": WIDTHS,
              "results": results, "errors": errors}
    (OUT / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
sys.exit(bool(errors))
