#!/usr/bin/env python3
"""Screenshot built pages with Playwright + system Chrome. Usage: shoot.py <site> <path> [<path>...] [--mobile] [--full]"""
import http.server
import socketserver
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
site = sys.argv[1]
paths = [a for a in sys.argv[2:] if not a.startswith("--")]
mobile = "--mobile" in sys.argv
full = "--full" in sys.argv
PORT = 8765 + (sum(map(ord, site)) % 100)


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT / "dist" / site), **k)

    def log_message(self, *a):
        pass


socketserver.TCPServer.allow_reuse_address = True
httpd = socketserver.TCPServer(("127.0.0.1", PORT), H)
threading.Thread(target=httpd.serve_forever, daemon=True).start()
out = Path("/tmp/shots"); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 390, "height": 844} if mobile else {"width": 1366, "height": 900})
    pg.route("**/fonts.g*", lambda r: r.abort())
    for path in paths:
        name = (site + path.replace("/", "_")).strip("_") + ("-m" if mobile else "") + ".png"
        pg.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="load")
        pg.wait_for_timeout(300)
        if full:
            h = pg.evaluate("document.body.scrollHeight")
            for y in range(0, h, 600):
                pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(60)
            pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(900)
        pg.screenshot(path=str(out / name), full_page=full)
        print(out / name)
    b.close()
httpd.shutdown()
