"""Build the three Léargas SI working papers from src/papers/*.html into the repository root.

Usage: python3 src/build_papers.py   (run from the repository root)
Each content file holds front matter between <!--META ... META--> (JSON) followed by the body HTML.
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'src'
CSS = (SRC / 'paper.css').read_text(encoding='utf-8')
CHART = (SRC / 'chart.js').read_text(encoding='utf-8')
MARK = re.sub(r'<title>.*?</title>', '', (ROOT / 'assets/brand/leargas-si-mark.svg').read_text(encoding='utf-8')).strip()
MARK = MARK.replace('role="img" aria-label="Léargas SI"', 'aria-hidden="true" focusable="false"').replace('fill="currentColor"', 'fill="#245B46"')

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title_tag}</title>
<meta name="description" content="{description}">
<meta name="citation_title" content="{title}">
<meta name="citation_author" content="Topbaş, Ahmet Selahaddin">
<meta name="citation_author_orcid" content="https://orcid.org/0009-0000-9903-5243">
<meta name="citation_publication_date" content="{cite_date}">
<meta name="citation_technical_report_institution" content="TOPBASCH | Systems Intelligence">
<meta name="citation_technical_report_number" content="{report_no}">
<meta name="citation_doi" content="10.5281/zenodo.25661516">
<link rel="icon" href="assets/brand/favicon.svg" type="image/svg+xml">
<style>{css}</style>
</head>
<body>
<div class="topbar"><div class="in"><a href="./">← Léargas SI · series overview</a><span>{nav}</span></div></div>
<div class="page">
<header class="masthead">
  <a class="lsi-corner" href="./" aria-label="Léargas SI, working paper {no}">{mark}<span class="w">Léargas<b>SI</b></span><span class="no">{no}</span></a>
  <p class="series">Léargas SI · Energy Transition Value Chain Research Series · Working Paper {no}</p>
  <h1>{title}</h1>
  <p class="subtitle">{subtitle}</p>
  <div class="meta">
    <div><span>Author</span>Ahmet Selahaddin Topbaş (ORCID <a href="https://orcid.org/0009-0000-9903-5243">0009-0000-9903-5243</a>) · TOPBASCH | Systems Intelligence · Management Information Systems, Adana Alparslan Türkeş Science and Technology University</div>
    <div><span>Version</span>{version}</div>
    <div><span>Status</span>Working paper. Desk-based case analysis from public sources. Not peer reviewed.</div>
    <div><span>DOI</span><a href="https://doi.org/10.5281/zenodo.25661516">10.5281/zenodo.25661516</a> (all versions)</div>
    <div><span>Online version and data</span><a href="https://ahmet-selahaddin-topbas.github.io/leargas-si/{file}">Interactive model</a> · <a href="https://github.com/Ahmet-Selahaddin-Topbas/leargas-si">Repository</a></div>
  </div>
</header>
{body}
<div class="foot"><span>Léargas SI · Working Paper {no} · {version_short}</span><span>© 2026 Ahmet Selahaddin Topbaş · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> · TOPBASCH | Systems Intelligence · TB-R01</span></div>
</div>
<script>{chart}</script>
<script>{js}</script>
</body>
</html>
"""

for f in sorted((SRC / 'papers').glob('*.html')):
    raw = f.read_text(encoding='utf-8')
    meta = json.loads(re.search(r'<!--META(.*?)META-->', raw, re.S).group(1))
    body = raw.split('META-->', 1)[1]
    js = ''
    m = re.search(r'<script>(.*?)</script>\s*$', body, re.S)
    if m:
        js, body = m.group(1), body[:m.start()]
    # Wrap each top-level section (an <h2> and what follows it) so that, in print,
    # a section that fits on one page is moved whole to the next page instead of being split.
    head, sep, rest = body.partition('</section>')
    if sep:
        parts = re.split(r'\n(?=<h2[ >])', rest)
        rest = parts[0] + ''.join(f'\n<section class="sec">\n{x}\n</section>' for x in parts[1:])
        body = head + sep + rest
    body = re.sub(r'<!--SVG:([a-z0-9-]+)-->', lambda m: (ROOT / 'assets' / 'figures' / f'{m.group(1)}.svg').read_text(encoding='utf-8').strip(), body)
    out = SHELL.format(css=CSS, chart=CHART, js=js, body=body, mark=MARK, **meta)
    (ROOT / meta['file']).write_text(out, encoding='utf-8')
    print('built', meta['file'], len(out))
