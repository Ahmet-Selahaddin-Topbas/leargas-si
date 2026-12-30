"""Render docs/img/leargas-si-banner.png (README and social preview) from HTML.

Usage: python3 tools/make_banner.py   (needs Playwright and Chrome)
"""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = (ROOT / 'assets' / 'fonts').as_uri()
MARK = (ROOT / 'assets' / 'brand' / 'leargas-si-mark.svg').read_text(encoding='utf-8')

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'Source Serif 4'; font-style: normal; font-weight: 200 900; src: url({FONTS}/source-serif-4-latin-opsz-normal.woff2); }}
@font-face {{ font-family: 'Source Serif 4'; font-style: italic; font-weight: 200 900; src: url({FONTS}/source-serif-4-latin-opsz-italic.woff2); }}
@font-face {{ font-family: 'Manrope'; font-style: normal; font-weight: 200 800; src: url({FONTS}/manrope-latin-wght-normal.woff2); }}
html, body {{ margin: 0; }}
.b {{ width: 1280px; height: 440px; background: #0B100E; color: #F4F0E6; box-sizing: border-box; padding: 64px 80px 0; position: relative; }}
.lock {{ display: flex; align-items: center; gap: 22px; }}
.lock svg {{ width: 66px; height: 66px; color: #6FA98A; }}
.name {{ font-family: 'Source Serif 4'; font-style: italic; font-size: 64px; font-weight: 400; letter-spacing: -0.5px; }}
.rule {{ width: 1px; height: 58px; background: #3A3D39; }}
.si {{ font-family: Manrope; }}
.si b {{ display: block; font-size: 22px; font-weight: 600; letter-spacing: 6px; }}
.si span {{ display: block; text-transform: uppercase; font-size: 14px; font-weight: 500; letter-spacing: 2.6px; color: #A9ADA6; margin-top: 8px; }}
h1 {{ font-family: 'Source Serif 4'; font-weight: 400; font-size: 60px; margin: 78px 0 0; letter-spacing: -0.5px; }}
h1 em {{ font-style: italic; }}
.foot {{ position: absolute; left: 80px; right: 80px; bottom: 56px; border-top: 1px solid #2B302D; padding-top: 22px;
         display: flex; justify-content: space-between; font-family: Manrope; font-size: 12.5px; letter-spacing: 2.4px; text-transform: uppercase; }}
.foot .l {{ color: #6FA98A; }} .foot .r {{ color: #8C918A; }}
</style></head><body><div class="b">
<div class="lock">{MARK}<div class="name">Léargas</div><div class="rule"></div><div class="si"><b>SI</b><span>Systems Intelligence</span></div></div>
<h1>Find the broken link, <em>not the symptom.</em></h1>
<div class="foot"><span class="l">An approach, applied in three working papers · Ireland &amp; Britain</span><span class="r">TOPBASCH · TB-R01</span></div>
</div></body></html>"""


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page(viewport={'width': 1280, 'height': 440}, device_scale_factor=2)
        tmp = ROOT / '.banner.tmp.html'
        tmp.write_text(HTML, encoding='utf-8')
        try:
            pg.goto(tmp.as_uri())
            pg.evaluate('document.fonts.ready')
            pg.wait_for_timeout(400)
            pg.locator('.b').screenshot(path=str(ROOT / 'docs' / 'img' / 'leargas-si-banner.png'))
        finally:
            tmp.unlink()
        b.close()


if __name__ == '__main__':
    main()
