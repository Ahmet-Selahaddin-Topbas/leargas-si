<p align="center">
  <a href="https://ahmet-selahaddin-topbas.github.io/leargas-si/"><img src="docs/img/leargas-si-banner.png" alt="Léargas SI · Find the broken link, not the symptom." width="880"></a>
</p>

<p align="center">
  <a href="https://ahmet-selahaddin-topbas.github.io/leargas-si/"><b>Read online</b></a> &nbsp;·&nbsp;
  <a href="https://ahmet-selahaddin-topbas.github.io/leargas-si/TOPBASCH_Lab001_Thermal_Infrastructure.html">001 · Thermal Infrastructure</a> &nbsp;·&nbsp;
  <a href="https://ahmet-selahaddin-topbas.github.io/leargas-si/TOPBASCH_Lab002_Hornsea3_BA_Enhanced.html">002 · Stranded Watts</a> &nbsp;·&nbsp;
  <a href="https://ahmet-selahaddin-topbas.github.io/leargas-si/TOPBASCH_Lab003_SNSP_Paradox.html">003 · Switched Off by Design</a> &nbsp;·&nbsp;
  <a href="METHOD.md">Approach note</a>
</p>

# Léargas SI

[![DOI](https://zenodo.org/badge/github/1239102963.svg)](https://doi.org/10.5281/zenodo.25661516)

> **Find the broken link, not the symptom.**

*Léargas* is Irish for "insight". Léargas SI is how we analyse energy systems. It is not a product, a scoring model or a fixed template: it is a way of looking, applied here in three working papers on Ireland and Britain: the **Energy Transition Value Chain Research Series**.

## The approach

1. **Look through every lens.** Read the case through all six lenses (Technical, Financial, Political, Environmental, Social, Exergetic) before deciding which one matters, because we cannot know in advance which discipline the broken link belongs to.
2. **Find the broken link.** Go deep where the chain leads, stop at the one link that fails, and ask why it stays broken: the root cause, not the symptom.
3. **Fix it without breaking something else.** Point to a lever that already exists, and name what the fix could change elsewhere in the system.

The Exergetic lens is what makes this about energy: it asks not only how much energy is involved, but what *quality* of energy is lost, stranded or recoverable. Energy that is produced and not kept is lost work.

## The three working papers

The series follows value along the energy chain: available, captured (001), able to enter the system (002), used once there (003). The papers are separate cases, not stages of one study.

| # | Paper | Case | Where the value breaks | PDF |
|---|---|---|---|---|
| **001** | [Thermal Infrastructure as Settlement Policy](https://ahmet-selahaddin-topbas.github.io/leargas-si/TOPBASCH_Lab001_Thermal_Infrastructure.html) | Ireland: data-centre waste heat and district heating | **Not captured.** EU law already requires data centres to use waste heat where feasible; no actor in Ireland is yet both obliged and equipped to connect it | [v2.3](docs/pdf/Leargas-SI-WP001-Thermal-Infrastructure-v2.3.pdf) |
| **002** | [Stranded Watts](https://ahmet-selahaddin-topbas.github.io/leargas-si/TOPBASCH_Lab002_Hornsea3_BA_Enhanced.html) | Great Britain: Hornsea 3 and its delayed onshore connection | **Can't enter.** The cost of a late connection falls on the generator; transmission owners' delay damages are mostly £0 a day | [v2.3](docs/pdf/Leargas-SI-WP002-Stranded-Watts-v2.3.pdf) |
| **003** | [Switched Off by Design](https://ahmet-selahaddin-topbas.github.io/leargas-si/TOPBASCH_Lab003_SNSP_Paradox.html) (first published as "The €700M Paradox") | Ireland: renewable dispatch-down and system operating rules | **Destroyed by design.** Most curtailment falls in the category driven by minimum-generation requirements, not the SNSP limit itself | [v2.3](docs/pdf/Leargas-SI-WP003-Switched-Off-by-Design-v2.3.pdf) |

Read together, the three cases form the **Léargas SI Triangle**: three ways an energy system loses value it already has. In a new case, the first question is *which of the three is this?*

## Status and revisions

These are **working papers**: desk-based case analyses from public sources, not peer reviewed. Version 2.0 (December 2026) rewrote all three after a claim-by-claim audit against primary sources; every change is recorded in [`research/AUDIT.md`](research/AUDIT.md), and each paper ends with a revision note. Versions 2.1–2.3 added system maps, two corrections, the author's ORCID iD and the publisher's current name. Earlier versions are kept: May 2026 in [`archive/2026-05-published/`](archive/2026-05-published/), the interim December correction notes in [`archive/2026-12-corrected/`](archive/2026-12-corrected/).

## What this is not

- Not a scoring model: the lenses produce no numbers and are not combined into an index. The figures come from each paper's own illustrative calculation, with every assumption visible and tested by `tools/check_models.py`.
- Not validated: the approach has been applied in three desk analyses, not tested against other methods.
- Not engineering design or project finance; the levers named in the papers have not been tested.

Earlier experiments under the Léargas name (a DEA + Malmquist pilot, a live-data browser tool, a platform design) are kept in [`archive/`](archive/README.md). They are not part of the approach.

## Repository

| Path | Contents |
|---|---|
| `index.html` | The series page (GitHub Pages) |
| `TOPBASCH_Lab00*.html` | The three papers, built pages with interactive calculations (URLs kept from May 2026) |
| `src/` | Paper sources (`src/papers/00X.html`), shared style and chart code, and the build script |
| `docs/pdf/` | PDF versions for download and citation |
| `assets/figures/` | System maps as SVG (inlined into the papers) and PNG; drawn by `tools/figures.py` |
| `tools/` | `check_models.py` (tests every calculation against an independent implementation), `make_pdfs.py` (PDF export), `figures.py` and `figkit.py` (system maps), `make_banner.py` (this banner) |
| `LICENSE`, `CITATION.cff`, `.zenodo.json` | Licence (CC BY 4.0) and citation metadata, also used by Zenodo for the DOI |
| `research/AUDIT.md` | Claim register, model audit, change log and readiness assessment |
| `METHOD.md` | Approach note: steps, lenses, history, open questions |
| `archive/` | May 2026 versions, December correction notes and earlier experiments |
| `assets/` | Self-hosted fonts (SIL OFL 1.1), the Léargas SI mark (shamrock) and favicon |

## Cite

The series: Topbaş, A. S. (2026). *Léargas SI: Energy transition value chain research series* (Working Papers 001–003, version 2.3). TOPBASCH | Systems Intelligence. https://doi.org/10.5281/zenodo.25661516

DOI for all versions (resolves to the latest): [https://doi.org/10.5281/zenodo.25661516](https://doi.org/10.5281/zenodo.25661516). Version 2.3: [https://doi.org/10.5281/zenodo.25786027](https://doi.org/10.5281/zenodo.25786027).

The three papers are also on [ResearchGate](https://www.researchgate.net/profile/Ahmet-Topbas-3/research).

Each paper has its own suggested citation on its first page.

To rebuild: `python3 tools/figures.py && python3 src/build_papers.py && python3 tools/check_models.py && python3 tools/make_pdfs.py` (needs Playwright and Chrome).

## AI use and licence

The questions, cases and judgement are the author's; the papers were produced and revised with substantial help from an AI assistant. See [AI_USE.md](AI_USE.md).

**Licence:** [CC BY 4.0](LICENSE). You may share and adapt the papers, figures and code with attribution; cite as above or use [`CITATION.cff`](CITATION.cff). The fonts in `assets/fonts/` are under the SIL Open Font License 1.1.

---

Ahmet Selahaddin Topbaş ([ORCID 0009-0000-9903-5243](https://orcid.org/0009-0000-9903-5243)) · TOPBASCH | Systems Intelligence, TB-R01 · Management Information Systems, Adana Alparslan Türkeş Science and Technology University
