"""Render the README banner (docs/img/leargas-si-banner.png, 1280x440) and the
GitHub social preview card (docs/img/leargas-si-social.png, 1280x640) from HTML.

Usage: python3 tools/make_banner.py   (needs Playwright and Chrome)
"""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = (ROOT / 'assets' / 'fonts').as_uri()
MARK = (ROOT / 'assets' / 'brand' / 'leargas-si-mark.svg').read_text(encoding='utf-8')

PAGE = f"""<!doctype html><html><head><meta charset="utf-8"><style>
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
.social {{ height: 640px; padding-top: 92px; }}
.social h1 {{ font-size: 68px; margin-top: 96px; }}
.social .sub {{ font-family: Manrope; font-size: 19px; color: #A9ADA6; margin-top: 26px; letter-spacing: 0.2px; }}
.social .foot {{ bottom: 64px; }}
</style></head><body><div class="b @CLS@">
<div class="lock">{MARK}<div class="name">Léargas</div><div class="rule"></div><div class="si"><b>SI</b><span>Systems Intelligence</span></div></div>
<h1>Find the broken link, <em>not the symptom.</em></h1>@SUB@
<div class="foot"><span class="l">An approach, applied in three working papers · Ireland &amp; Britain</span><span class="r">TOPBASCH · TB-R01</span></div>
</div></body></html>"""


SUB = ('<div class="sub">Working Papers 001–003 · '
       'Ahmet Selahaddin Topbaş · DOI 10.5281/zenodo.25661516</div>')
CARDS = [('leargas-si-banner.png', 440, '', ''), ('leargas-si-social.png', 640, 'social', SUB)]


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        tmp = ROOT / '.banner.tmp.html'
        for name, h, cls, sub in CARDS:
            scale = 2 if cls == '' else 1
            pg = b.new_page(viewport={'width': 1280, 'height': h}, device_scale_factor=scale)
            tmp.write_text(PAGE.replace('@CLS@', cls).replace('@SUB@', sub), encoding='utf-8')
            try:
                pg.goto(tmp.as_uri())
                pg.evaluate('document.fonts.ready')
                pg.wait_for_timeout(400)
                pg.locator('.b').screenshot(path=str(ROOT / 'docs' / 'img' / name))
            finally:
                tmp.unlink()
            pg.close()
        b.close()


if __name__ == '__main__':
    main()
