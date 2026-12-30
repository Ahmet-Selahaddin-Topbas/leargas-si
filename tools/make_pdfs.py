"""Export the three working papers to A4 PDFs with a Léargas SI header on every page.
Usage: python3 tools/make_pdfs.py  (needs playwright + Chrome; run from the repository root)"""
import asyncio, pathlib, re
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = re.sub(r'<title>.*?</title>', '', (ROOT/'assets/brand/leargas-si-mark.svg').read_text()).replace('fill="currentColor"', 'fill="#245B46"').replace('<svg ', '<svg width="15" height="15" ')
PAPERS = [('001', 'TOPBASCH_Lab001_Thermal_Infrastructure.html', 'Leargas-SI-WP001-Thermal-Infrastructure-v2.3.pdf'),
          ('002', 'TOPBASCH_Lab002_Hornsea3_BA_Enhanced.html', 'Leargas-SI-WP002-Stranded-Watts-v2.3.pdf'),
          ('003', 'TOPBASCH_Lab003_SNSP_Paradox.html', 'Leargas-SI-WP003-Switched-Off-by-Design-v2.3.pdf')]
def header(no):
    return (f'<div style="width:100%;font-family:Georgia,serif;font-size:8.5px;color:#3A3D39;padding:0 18mm;display:flex;justify-content:space-between;align-items:center">'
            f'<span style="display:inline-flex;align-items:center;gap:5px">{MARK}<i style="font-size:11px;color:#0B100E">Léargas</i><b style="font-family:Arial,sans-serif;font-size:7px;letter-spacing:2px">SI</b>'
            f'<span style="font-family:Arial,sans-serif;font-size:7px;letter-spacing:1.5px;color:#5F615C;border-left:1px solid #bbb;padding-left:5px">WORKING PAPER {no}</span></span>'
            f'<span style="font-family:Arial,sans-serif;font-size:7px;letter-spacing:1.5px;color:#5F615C">ENERGY TRANSITION VALUE CHAIN RESEARCH SERIES</span></div>')
FOOTER = ('<div style="width:100%;font-family:Arial,sans-serif;font-size:7.5px;color:#5F615C;padding:0 18mm;display:flex;justify-content:space-between">'
          '<span>Topbaş, A. S. (2026). TOPBASCH | Systems Intelligence · Working paper, not peer reviewed · doi.org/10.5281/zenodo.25661516 · CC BY 4.0</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
async def main():
    out = ROOT/'docs/pdf'; out.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for no, html, pdf in PAPERS:
            pg = await b.new_page()
            await pg.goto((ROOT/html).as_uri()); await pg.wait_for_timeout(600)
            await pg.pdf(path=str(out/pdf), format='A4', print_background=True, display_header_footer=True,
                         header_template=header(no), footer_template=FOOTER, prefer_css_page_size=True)
            print('wrote', pdf)
        await b.close()
asyncio.run(main())
