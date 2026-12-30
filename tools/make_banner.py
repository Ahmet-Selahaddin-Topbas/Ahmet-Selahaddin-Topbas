"""Render assets/profile-banner.png. Fonts come from a local clone of leargas-si (assets/fonts); adjust F if needed."""
import pathlib
from playwright.sync_api import sync_playwright
OUT = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'profile-banner.png'
F = pathlib.Path('/home/claude/leargas-si/assets/fonts').as_uri()
HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:'Source Serif 4'; font-style:normal; font-weight:200 900; src:url({F}/source-serif-4-latin-opsz-normal.woff2); }}
@font-face {{ font-family:'Source Serif 4'; font-style:italic; font-weight:200 900; src:url({F}/source-serif-4-latin-opsz-italic.woff2); }}
@font-face {{ font-family:'Manrope'; font-weight:200 800; src:url({F}/manrope-latin-wght-normal.woff2); }}
html,body{{margin:0}}
.b{{width:1280px;height:400px;background:#0B100E;color:#F4F0E6;box-sizing:border-box;padding:60px 80px 0;position:relative}}
.top{{font-family:Manrope;font-size:15px;letter-spacing:6px;font-weight:600;display:flex;align-items:center;gap:18px}}
.top i{{width:1px;height:18px;background:#3A3D39;display:block}}
.top span{{color:#A9ADA6;font-weight:500;letter-spacing:4px}}
h1{{font-family:'Source Serif 4';font-weight:400;font-size:66px;margin:54px 0 0;letter-spacing:-.6px}}
.role{{font-family:Manrope;font-size:17px;color:#6FA98A;letter-spacing:2.6px;text-transform:uppercase;margin-top:16px;font-weight:500}}
.foot{{position:absolute;left:80px;right:80px;bottom:52px;border-top:1px solid #2B302D;padding-top:20px;font-family:'Source Serif 4';font-size:22px;color:#D9D5CB}}
.foot em{{color:#F4F0E6}}
</style></head><body><div class="b">
<div class="top">TOPBASCH<i></i><span>SYSTEMS INTELLIGENCE</span></div>
<h1>Ahmet Selahaddin Topbaş</h1>
<div class="role">Energy systems &amp; policy analysis · Adana, Türkiye</div>
<div class="foot">Before building more, <em>find what holds back what is already there.</em></div>
</div></body></html>"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':1280,'height':400},device_scale_factor=2)
    tmp=pathlib.Path('/home/claude/leargas-si/.banner.tmp.html'); tmp.write_text(HTML)
    try:
        pg.goto(tmp.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
        pg.locator('.b').screenshot(path=str(OUT))
    finally: tmp.unlink()
    b.close()
