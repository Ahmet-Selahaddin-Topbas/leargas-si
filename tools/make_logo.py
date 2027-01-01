"""Render the Léargas SI logo (shamrock mark + wordmark) as transparent PNGs
in assets/brand/: a dark-text version for light backgrounds, a light-text
version for dark backgrounds (both transparent) and white text on the dark brand background.  Usage: python3 tools/make_logo.py"""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = (ROOT / 'assets' / 'fonts').as_uri()
MARK = (ROOT / 'assets' / 'brand' / 'leargas-si-mark.svg').read_text(encoding='utf-8')
VARIANTS = {
    'leargas-si-logo-dark.png':  dict(text='#0B100E', sub='#5C615B', rule='#C9CCC5', mark='#3F7A5C'),
    'leargas-si-logo-light.png': dict(text='#F4F0E6', sub='#A9ADA6', rule='#3A3D39', mark='#6FA98A'),
    'leargas-si-logo-on-dark.png': dict(text='#FFFFFF', sub='#B4B8B1', rule='#3A3D39', mark='#6FA98A', bg='#0B100E'),
}

def page(c):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:'Source Serif 4'; font-style:italic; font-weight:200 900; src:url({FONTS}/source-serif-4-latin-opsz-italic.woff2); }}
@font-face {{ font-family:'Manrope'; font-weight:200 800; src:url({FONTS}/manrope-latin-wght-normal.woff2); }}
html,body{{margin:0;background:transparent}}
.lock{{display:inline-flex;align-items:center;gap:26px;padding:{'72px 96px' if c.get('bg') else '28px 36px'};background:{c.get('bg','transparent')}}}
.lock svg{{width:84px;height:84px;color:{c['mark']}}}
.name{{font-family:'Source Serif 4';font-style:italic;font-size:82px;font-weight:400;letter-spacing:-.6px;color:{c['text']};line-height:1}}
.rule{{width:1.5px;height:72px;background:{c['rule']}}}
.si b{{display:block;font-family:Manrope;font-size:28px;font-weight:600;letter-spacing:8px;color:{c['text']}}}
.si span{{display:block;font-family:Manrope;text-transform:uppercase;font-size:16px;font-weight:500;letter-spacing:3.2px;color:{c['sub']};margin-top:10px}}
</style></head><body><div class="lock">{MARK}<div class="name">Léargas</div><div class="rule"></div>
<div class="si"><b>SI</b><span>Systems Intelligence</span></div></div></body></html>"""

def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        tmp = ROOT / '.logo.tmp.html'
        for name, c in VARIANTS.items():
            pg = b.new_page(viewport={'width': 1000, 'height': 300}, device_scale_factor=4)
            tmp.write_text(page(c), encoding='utf-8')
            try:
                pg.goto(tmp.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
                pg.locator('.lock').screenshot(path=str(ROOT / 'assets' / 'brand' / name), omit_background='bg' not in c)
            finally:
                tmp.unlink()
            pg.close()
        b.close()

if __name__ == '__main__':
    main()
