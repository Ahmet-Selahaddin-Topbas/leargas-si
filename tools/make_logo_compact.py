"""Render compact Léargas logos (shamrock + 'Léargas', no SI line), white on the
dark brand background: a horizontal 3:2 version and a stacked square version.
Usage: python3 tools/make_logo_compact.py"""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = (ROOT / 'assets' / 'fonts').as_uri()
MARK = (ROOT / 'assets' / 'brand' / 'leargas-si-mark.svg').read_text(encoding='utf-8')
CARDS = {
    'leargas-logo-compact-on-dark.png': (1200, 800, 'row', 230, 176),
    'leargas-logo-square-on-dark.png':  (1000, 1000, 'column', 250, 156),
}

def page(w, h, direction, mark, font):
    gap = '34px' if direction == 'row' else '30px'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:'Source Serif 4'; font-style:italic; font-weight:200 900; src:url({FONTS}/source-serif-4-latin-opsz-italic.woff2); }}
html,body{{margin:0}}
.c{{width:{w}px;height:{h}px;background:#0B100E;display:flex;flex-direction:{direction};align-items:center;justify-content:center;gap:{gap}}}
.c svg{{width:{mark}px;height:{mark}px;color:#6FA98A}}
.n{{font-family:'Source Serif 4';font-style:italic;font-weight:400;font-size:{font}px;letter-spacing:-.8px;color:#FFFFFF;line-height:1;padding-bottom:{'14px' if direction == 'row' else '0'}}}
</style></head><body><div class="c">{MARK}<div class="n">Léargas</div></div></body></html>"""

def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        tmp = ROOT / '.logo.tmp.html'
        for name, (w, h, d, m, f) in CARDS.items():
            pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2)
            tmp.write_text(page(w, h, d, m, f), encoding='utf-8')
            try:
                pg.goto(tmp.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
                pg.locator('.c').screenshot(path=str(ROOT / 'assets' / 'brand' / name))
            finally:
                tmp.unlink()
            pg.close()
        b.close()

if __name__ == '__main__':
    main()
