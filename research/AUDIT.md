# Léargas SI — Academic audit of the three whitepapers

**Audit, change log and readiness record · 26 December 2026**
Branch: `research/academic-whitepaper-revision`. The published papers on `main` are unchanged by this document.

This file holds the audit of the three May 2026 whitepapers (as corrected in December 2026): the claim and evidence register, the model audit, how each finding was resolved in version 2.0, the change log, and the readiness assessment. It is kept as one file on purpose, so that the evidence trail is in one place. Sections 1–4 are the audit as carried out; sections 5–8 record what was done with it.

---

## 1. How the audit was done

Each paper was read in full (main text, tables, statistic cards, model, assumptions, limitations, bibliography). Every material claim was listed and checked, where possible against a primary source (regulator, system operator, statistics office, government, company disclosure). Secondary sources were used for context or where no primary source could be reached, and are marked as such.

**Status labels**

| Label | Meaning |
|---|---|
| Verified | The source supports the claim and its interpretation |
| Partially verified | The source supports part of the claim, not its full interpretation |
| Outdated | Was valid, no longer describes the current situation |
| Inconsistent | Conflicts with another figure, statement or source |
| Unsupported | No sufficient evidence found |
| Assumption | A modelling or scenario assumption, not an observed fact |
| Unresolved | Needs a source that could not be accessed, data, or expert confirmation |

"Treatment" says what the revised paper will do with the claim.

---

## 2. Overall assessment

The central argument of each paper survives the audit: in all three cases an energy system loses value it already has, and the decisive failure is institutional or rule-based rather than a lack of resource. That is the series' real contribution, and it is well supported.

The evidence base around that argument is weaker than the papers present it:

- **Secondary sources carry primary claims.** Several headline figures came from market newsletters, data aggregators or advocacy sites. In most cases a primary source exists and now replaces them.
- **Three headline numbers were misread.** The €700M in 003 is the system operators' forecast of total network imperfections costs, not the value of wind lost. The 288 MW of "IT capacity" in 001 could not be traced to any primary source. The "turbines ready, cables laid" picture in 002 did not match the project's state in May 2026 (about a quarter complete).
- **Causal claims run ahead of evidence.** The link between Hornsea 3's grid delay and Hornsea 4's cancellation, and the claim that district heating creates a grid-stability benefit, are not supported.
- **The exergetic lens is used loosely.** Wind that is dispatched down is never generated, so it is not "destroyed"; and a grid delay is not an exergy loss in the thermodynamic sense.
- **The models are illustrative calculations,** presented with more certainty than they carry.
- **Important existing levers were missed.** In 001, the EU Energy Efficiency Directive already obliges data centres above 1 MW to use their waste heat where technically and economically feasible.

Readiness today: **not yet ready for formal academic submission.** After the revision, the target is a working-paper series that is ready for internal review and suitable as a ResearchGate preprint.

---

## 3. Claim and evidence register

### 3.1 Paper 001 — Thermal Infrastructure as Settlement Policy

| # | Section | Claim as published | Evidence | Status | Issue → treatment |
|---|---|---|---|---|---|
| 001-01 | §1, card | Data centres 20.1% of Irish electricity demand, 2023 | CSO, *Data Centres Metered Electricity Consumption 2024* and *2025*: 21% (2023), 22% (2024), 23% (2025) of metered consumption | Inconsistent | Use CSO series; cite the 2025 release (published July 2026) |
| 001-02 | §1 | "up from an estimated 14% in 2020" | CSO table (2015–2025) holds the series; 2020 value not yet read | Unresolved | Read CSO Table 1 and replace with the exact value |
| 001-03 | §1, card | EirGrid projects 31% by 2034 | EirGrid, *All-Island Resource Adequacy Assessment 2025–2034*: data centres **and new technologies** 27% (2025) → 31% (2034), median scenario | Partially verified | Cite AIRAA, keep "and new technologies"; it is a forecast, not a trajectory |
| 001-04 | §1, card | 1,070 MW upcoming data-centre pipeline | ResearchAndMarkets/Arizton commercial database (paywalled) | Unresolved | Remove, or replace with an official figure (EirGrid/CRU) if one exists |
| 001-05 | §1 | Waste heat = 17–33% of electricity at PUE 1.2–1.5 | Thermodynamics: almost all electricity used ends as heat; 17–33% is the non-IT share | Inconsistent (already noted Dec 2026) | Rewrite with the correct heat balance |
| 001-06 | §1, Technical | Liquid-cooled heat at 60–80 °C, usable "without additional upgrade" | Literature: air-cooled sites recover ~25–35 °C; direct liquid cooling typically 25–45 °C, 60–72 °C only in high-temperature designs; most schemes need a heat pump stage. Tallaght uses heat pumps on AWS low-grade heat | Partially verified | Make temperature a design variable; add heat-pump upgrade and its electricity to the model |
| 001-07 | §1 | "National Development Plan targets >50% of growth outside the Dublin core"; "National Development Framework (NDF)" designates Kildare, Meath, Wicklow | Ireland's spatial plan is the **National Planning Framework (NPF)**; "NDF" is a Welsh instrument. Growth-share wording not checked against NPF text | Inconsistent | Correct to NPF / NDP; quote the NPF growth objectives accurately |
| 001-08 | §2 | DH unviable beyond ~15–40 km | No source; feasibility depends on heat density, temperature, demand profile, capital cost | Unsupported | Remove the threshold; discuss the factors instead |
| 001-09 | §2 | Data centres migrating outward because of EirGrid's Dublin moratorium | EirGrid's de facto Dublin constraint (2022); CRU *Large Energy Users Connection Policy* decision, 12 Dec 2025, now requires new data centres to bring dispatchable on-site/proximate generation or storage matching their import capacity | Partially verified / Outdated | Update to the CRU 2025 decision |
| 001-10 | §2 | DH creates a "demand-side GFM mechanism" / flexibility asset | No evidence; a constant heat offtake does not by itself provide inertia or demand response | Unsupported | Remove; at most list as an open research question |
| 001-11 | §2, model | Meta Clonee 288 MW IT capacity | Only source is "AI Data Center Index" (aggregator). Original planning for the first two buildings cited up to 72 MW; Meta does not publish site capacity | Unsupported | Do not anchor the model on an unverified figure; use a generic, clearly labelled facility size with a range |
| 001-12 | §2 | Echelon DUB20, Arklow: planning approved, €3.5bn campus | 100 MW DUB20 permitted 2019 (An Bord Pleanála); EirGrid grid connection 2024; €3.5bn is Echelon's figure for its wider Arklow investment | Partially verified | Correct the description |
| 001-13 | Technical | SEAI National Heat Study: cost per MWh plateaus above 1,000 MWh/km | SEAI NHS Report 2 and Appendix B exist; the specific figure not yet read in the PDF | Unresolved | Read Appendix B and quote exactly, with units |
| 001-14 | Technical / model | Pipeline ≈ €2M/km (SEAI NHS Appendix B) | As above | Unresolved | As above; distinguish trunk from distribution |
| 001-15 | Technical | Tallaght DH operational since April 2023 | SDCC; SEAI case study | Verified | Keep, cite SDCC/SEAI |
| 001-16 | Tallaght box | 133 apartments, 32,800 m², 1,265 t CO₂ saved in 2024; AWS heat at no cost | SDCC: 1,264.98 t (2024), 1,421.84 t (2025); 32,800 m² initial public buildings; apartments connected 2024–25; RTÉ/SDCC: AWS donates the heat; network uses heat pumps | Verified (with additions) | Keep; add 2025 figure and the heat-pump fact; cite SDCC, not Enable Research |
| 001-17 | Tallaght box | Funding ~€4.9M; Clonee scenario "~40× thermal scale" | Network cost €8M reported (Irish Times, 2023); funding split not verified; 40× depends on 001-11 | Unresolved | Remove the multiplier; cite cost from a primary source if found |
| 001-18 | Financial | Gas heating cost €660–€1,320 a year; gas ~€120/MWh; tariff €50–80/MWh | No source given | Unsupported | Replace with SEAI domestic fuel cost comparison or remove |
| 001-19 | Financial | 4–12 year payback at commercial rates | No source; model's own "payback" is not comparable (noted Dec 2026) | Unsupported | Remove; state that no investment appraisal is made |
| 001-20 | Ecological | Oil 36% of household energy, highest in EU except Cyprus | SEAI *Energy in the Residential Sector* (data year 2016) | Outdated | Use current SEAI residential data, dated |
| 001-21 | Ecological | "SEAI Climate Action Plan 2024 targets 2.7 TWh DH by 2030; current <0.1 TWh" | Government CAP23, confirmed in CAP24: up to 2.7 TWh by 2030 (and 0.8 TWh by 2025). Climate Change Advisory Council: existing and planned schemes ≈2.8% of the target. CAP is a Government (DECC) plan, not SEAI's | Partially verified | Correct attribution; cite CCAC for progress |
| 001-22 | Political | DH Steering Group 2023 recommendations | Government press release (Aug 2023) and CAP23 commit to implementing them | Partially verified | Cite the report itself |
| 001-23 | Political / §4 | No legal hook exists; "CRU has precedent for demand-side conditions" | **EU Energy Efficiency Directive (EU) 2023/1791, Art. 26(6):** data centres with total rated energy input above 1 MW must use waste heat or other recovery applications unless not technically or economically feasible; transposition due 11 Oct 2025. CRU 2025 LEU decision sets connection conditions (generation/storage, renewable sourcing) | Inconsistent (key omission) | Make the EED obligation the central existing lever; check Irish transposition |
| 001-24 | Exergetic | "Total Factor Productivity contribution is measurable" | Leftover from the DEA pilot; no TFP analysis in the paper | Unsupported | Remove |
| 001-25 | Social | Peripheral counties show lower completions, yields, higher fuel poverty | No source | Unsupported | Source (CSO/ESRI) or remove |

### 3.2 Paper 002 — Stranded Watts (Hornsea 3)

| # | Section | Claim as published | Evidence | Status | Issue → treatment |
|---|---|---|---|---|---|
| 002-01 | Title, §1 | "World's largest wind farm", 2.9 GW | Ørsted: "world's single largest offshore wind farm", 2,955 MW (2024); 2.9 GW in later releases | Verified (wording) | Use Ørsted's wording and capacity |
| 002-02 | Summary, panel | Farm "complete", "turbines ready, cables laid, substations installed" | Ørsted Q1 2026 call (6 May 2026): export cable landed, first of two offshore converter stations installed, project ~25% complete; main offshore installation began early 2026 | Inconsistent | Rewrite: in May 2026 the project was under construction |
| 002-03 | §1, §2 | Delay "up to two months", National Grid, Q1 2026 | Ørsted Q1 2026 call; reporting: National Grid delayed the onshore connection by two months; COD moved from 2H 2027 to Q4 2027/Q1 2028; Ørsted expected no material EBITDA impact | Verified | Keep; add Ørsted's own impact statement |
| 002-04 | §2, Technical | Delay is at "National Grid's Swardeston onshore converter station" | The onshore HVDC converter station at Swardeston is part of the **project's** transmission assets (Hitachi Energy, Ørsted; subject to an Ofgem OFTO tender launched Oct 2026). National Grid's responsibility is the onshore grid connection | Inconsistent | Correct the location of the bottleneck |
| 002-05 | Technical | 120 km off the Yorkshire coast | Ørsted: 120 km off Norfolk, 160 km off Yorkshire | Inconsistent | Correct |
| 002-06 | Technical | Delay is "binary"; no partial revenue | First power 17 Dec 2026, ramping up "as more turbines come online" (Ørsted); four converter stations, two links | Partially verified | Replace with an accurate description of staged commissioning |
| 002-07 | §1 | "Clean Power 2030 Action Plan commits to 50 GW" | CP2030 (Dec 2024): **43–50 GW** offshore wind by 2030 | Inconsistent | Use the range |
| 002-08 | card | £8.5bn total project value | Project newsletter / trade press; not an Ørsted financial disclosure | Partially verified | Cite as reported, with source |
| 002-09 | §1, Financial | Apollo bought 50% for ~€5.2bn as a "forced sale" driven by delayed revenue | Divestment for DKK 39bn agreed 2025, completed Dec 2025 (Ørsted). "Forced" and the causal link are not supported | Partially verified / Unsupported | Keep the fact; remove the causal claim |
| 002-10 | Financial | CfD: AR4 1,820 MW at £37.35; AR6 1,080 MW at £54.23 (2012 prices) | AR4 (July 2022): **2,852 MW** at £37.35. AR6 (Sept 2024): 1,080 MW at £54.23, after part of the AR4 contract was handed back and re-bid. The remaining AR4 capacity is not confirmed by a primary source | Partially verified | State AR4 as awarded; treat the post-AR6 split as unresolved and model the price as a range |
| 002-11 | Financial | ~60% UK CPI 2012→2026; weighted nominal strike ~£70/MWh | Not computed from ONS index | Unresolved | Compute from ONS CPI index (D7BT) with the exact base |
| 002-12 | Financial | Delay = "foregone" revenue of ~£62M a month | Under a CfD the revenue of a delayed project may be **deferred** rather than lost, depending on contract terms; the economic loss is time value and any shortened earning period | Unresolved (interpretation) | Present as gross revenue shifted in time; check CfD term rules before claiming a loss |
| 002-13 | §2 | NESO reform "six months late"; "238 GW retained from 700 GW+ (March 2026)"; offshore "fully subscribed to 2035" | NESO, 8 Dec 2025: 283 GW of generation and storage and 99 GW of demand in the new pipeline; queue had exceeded 700 GW; offshore wind 4.5 GW in the results summary ("more ready projects took priority") | Inconsistent / Unresolved | Replace with NESO's primary figures; drop the six-month claim unless a primary source is found |
| 002-14 | §2, Political | Hornsea 4 discontinuation linked to grid-connection uncertainty | Ørsted (7 May 2025) cited supply-chain costs, higher interest rates and execution risk; Ørsted kept the grid connection agreement | Unsupported | Remove the causal link; Hornsea 4 becomes context only |
| 002-15 | Ecological | 2.4 GW Hornsea 4 = 8.4 TWh/yr lost | Arithmetic at 40% CF | Assumption | Label as an illustrative capacity-factor calculation |
| 002-16 | Political | "Middle East fossil fuel price shock of 2026" | Effective closure of the Strait of Hormuz from 28 Feb 2026; European gas prices rose sharply (Intereconomics; Bruegel; IEA statements) | Verified | Name the event accurately; date it |
| 002-17 | Social | SeAH Wind monopile contract ended; production failures and disputes | Joint statement Feb 2026: production "mutually" discontinued; earlier strike ballot (2025); Ørsted said the schedule was protected | Verified | Keep, with Ørsted's statement |
| 002-18 | Social | Ørsted ~2,000 redundancies by end-2027 | Secondary (Offshore Wind Biz) | Unresolved | Cite Ørsted's announcement |
| 002-19 | Exergetic | Grid delay "converts energy to zero exergetic value"; "exergetic destruction" | Energy that is not generated is not destroyed; this is an analogy | Unsupported (as stated) | Reframe as forgone high-quality generation; mark as analogy |
| 002-20 | Exergetic / §4 | "No compensation framework exists for grid-side delays" | Delay liquidated damages exist in CUSC construction agreements and STC Schedule 9 but are predominantly £0/day; Ofgem (Sept 2026) is minded to require values above zero; RIIO-ET3 connections incentive under development | Inconsistent | Correct; this strengthens the paper's point with primary evidence |
| 002-21 | §4, REQ-01–05 | Four levers "within existing authority, no new legislation" | Not verified for any lever; Crown Estate lease linkage and a CfD "Grid Readiness Certificate" are proposals, not existing instruments | Unsupported | Separate existing mechanisms (Ofgem LD reform, NESO reporting) from proposed changes; drop the requirements register from the paper or move it to an appendix |
| 002-22 | §1, card | 3.3 million homes once operational | Ørsted | Verified | Keep as Ørsted's figure |
| 002-23 | Since publication | First power 17 Dec 2026 | Ørsted press release, 17 Dec 2026 | Verified | Add as current status |
| 002-24 | Ecological | 0.4 tCO₂/MWh gas backup (DESNZ) | DESNZ source not identified; CCGT is ~0.35–0.37 t/MWh; marginal displacement varies | Assumption | Label as assumption with range; cite DESNZ factor if found |

### 3.3 Paper 003 — The €700M Paradox (SNSP)

| # | Section | Claim as published | Evidence | Status | Issue → treatment |
|---|---|---|---|---|---|
| 003-01 | Title, card | €700M projected curtailment cost 2025/26 (Modo Energy) | **Origin found:** the TSOs forecast total Network Imperfections Costs of **€699.81M** for 2025/26 (SEM-25-028/-053). The SEM Committee approved **€790.24M** including a K-factor. 2024/25 approved: **€567.21M** (SEM-24-064); TSO submission €592.02M. 2026/27 approved: €793.23M | Inconsistent (scope) | Imperfections costs cover constraints and other items; they are not the value of wind lost. Retitle; present imperfections costs separately and accurately |
| 003-02 | Correction note | "€592M for 2024/25" | €592.02M was the TSOs' submission; the approved figure was €567.21M | Inconsistent (our Dec 2026 note) | Fix in the revision |
| 003-03 | card | 11.3% wind dispatch-down ROI 2025 ("EirGrid Annual Report") | EirGrid *Annual Renewable Energy Constraint and Curtailment Report 2025*: 13.4% all-island; 11.4% Ireland | Inconsistent (secondary source) | Cite the primary report |
| 003-04 | §1, §3 | 96% of ROI curtailment in 2024 from minimum conventional units | EirGrid constraint and curtailment report 2024 (as cited; figure confirmed in secondary reporting) | Partially verified | Re-read in the primary report and quote exactly; note curtailment ≠ total dispatch-down |
| 003-05 | §1 | SNSP limit 75%; non-synchronous includes HVDC imports | EirGrid; trial towards 80% (2024 Annual Report, Operational Policy Roadmap 2025–2035); target 95% by 2030 | Verified | Add current status of the 80% trial |
| 003-06 | §2, §3, Lever 3 | "minimum of seven large units across the island"; "trials 8→7"; "7→5" | ROI: 5→4 units from **7 April 2024** (EirGrid, 11 Apr 2024). All-island: 8→7 confirmed as enduring in 2024 (TSO RES-E Multi-Year Plan; Op. Policy Roadmap). NI: SONI later demonstrated operation with two units under defined conditions | Inconsistent | Present the dated history; our Dec 2026 note ("end of 2024") is also wrong and is corrected |
| 003-07 | §1 | CAP: 80% renewable electricity by 2030, ~42% in 2023 | CAP target up to 80% RES-E; SEAI RES-E 2023 ≈ 38.9–40.7% (depending on release), 2024 41.3% | Inconsistent | Use SEAI figures with the release named |
| 003-08 | Financial | Curtailment cost €450M (2024) → €700M (+56%); >€3.5bn over five years | Mixes scopes and years (see 003-01) | Inconsistent | Remove |
| 003-09 | Financial | GFM + synchronous condensers cost "hundreds of millions"; €500M GFM capex in model | No source in the GFM Strategy found for a single capex figure; LCIS procurement exists | Unsupported | Remove the figure and the "payback" output |
| 003-10 | Financial | CRM cleared at €150,000/MW for 2028/29 | SEMO PCAR 2028/29 T-4: €149,960/MW/yr; 2029/30 T-4: €135,499.99/MW/yr | Verified | Keep, cite SEMO; add 2029/30 |
| 003-11 | Political, Ecological | IIEA/Newbery: curtailment could reach 50% by 2030 | IIEA summary of Newbery (June 2023): SNSP must reach 95% by 2030 to avoid serious curtailment. Newbery (2021, *Energy Policy*): 75%→85% SNSP cuts curtailment from 13.3% to 8.1% (2026 targets). An SEAI-funded study found curtailment could reach 45% at 70% RES-E without mitigation. No source for "50%" | Unsupported | Replace with Newbery (2021) and the SEAI study, accurately |
| 003-12 | Ecological | Each GWh curtailed is replaced by fossil generation; double ecological cost | Counterfactual is not one-for-one: much dispatch-down occurs when synchronous units run anyway or at surplus | Unsupported (as stated) | Treat CO₂ as an upper bound with explicit counterfactual |
| 003-13 | Social | CRM adds >€7bn to bills 2018–2037; bills up >€600/yr since 2020 | Beyond Fossil Fuels (NGO); bill figure unsourced | Unresolved / Unsupported | Use regulator data or remove |
| 003-14 | Exergetic | Curtailed wind's exergy "destroyed entirely" | Dispatched-down wind is not converted; no exergy is destroyed. What is lost is the opportunity to generate high-quality electricity; additional exergy destruction occurs only in fuel burned to replace it, where replacement actually happens | Unsupported (as stated) | Rewrite with precise thermodynamic language |
| 003-15 | Lever 4 | Celtic Interconnector 700 MW, operational 2027 | EirGrid: commissioning **Q4 2028**; Irish converter station energised Dec 2026 | Outdated | Update |
| 003-16 | Next step | "DESNZ and DECC" for Northern Ireland | NI energy policy sits with the **Department for the Economy (DfE)**; DESNZ is GB | Inconsistent | Correct |
| 003-17 | Lever 2 | CRM "derating during high renewables" as a CRU lever | Proposal; CRM design is SEM Committee (CRU + UR), subject to state-aid approval | Unsupported (as existing lever) | Label as proposal; correct the institution |
| 003-18 | Model | 4,200 kWh/yr per home (SEAI) | CSO 2024: median residential consumption 3,246 kWh; CRU typical domestic value 4,200 kWh not yet confirmed | Unresolved | Cite CRU/CSO explicitly |
| 003-19 | Recent status | Dispatch-down H1 2026 | EirGrid statement (28 Jul 2026): 13.2% of wind dispatched down in Ireland in H1 2026 | Verified | Add as latest data |

---

## 4. Model audit

All three models are **illustrative calculations**: transparent arithmetic on stated assumptions, not calibrated or validated models. Each was recomputed independently in December 2026; the outputs match the stated formulas.

### 4.1 Model 001 — recoverable heat

- Equation: heat (MWh/yr) = IT capacity × PUE × recovery share × 8,760 h × 0.90 availability; household equivalents = heat ÷ 11,000 kWh.
- Issues:
  - The base (288 MW IT) is unverified (001-11).
  - Nameplate IT capacity is treated as average load; average IT utilisation is lower.
  - The recovery share mixes "technically recoverable" with "used"; heat-pump upgrade, network losses (~10% mentioned, not applied) and the seasonal mismatch (flat supply, winter-peaking demand) are not modelled. The result is an **annual ceiling**, far above usable heat.
  - 11,000 kWh/yr is an existing-stock figure; new homes need much less, so the household equivalent is not "homes heated".
  - "Simple payback" compares trunk-pipe capex to gross heat value; it is not an investment measure.
- Treatment: generic facility with an explicit range; add utilisation, heat-pump stage (with electricity use), losses and a seasonal utilisation factor; rename outputs to "annual heat available" and "household-equivalent heat demand"; remove payback.

### 4.2 Model 002 — delay impact

- Equation: energy = 2,900 MW × CF × 730 h × months; revenue = energy × strike; CO₂ = energy × 0.4 t/MWh; home-months = energy ÷ (2,700/12 kWh).
- Issues:
  - "Foregone" may be "deferred" under the CfD (002-12).
  - The AR4/AR6 split is unconfirmed (002-10).
  - The CPI uplift is approximated (002-11).
  - The full-output assumption fits only a completed farm; it is an upper bound during commissioning.
  - The CO₂ factor is an assumption (002-24).
- Treatment: present output and gross revenue **shifted** by the delay, with a price range; add a time-value estimate as the economic loss; label CO₂ as an upper-bound assumption.

### 4.3 Model 003 — value of wind dispatched down

- Equation: dispatched-down energy = available wind × rate; value = energy × €/MWh; CO₂ = energy × 400 g/kWh; "GFM payback" = €500M ÷ annual value; 2025–2030 paths from linear scenarios.
- Issues:
  - The CO₂ counterfactual is not one-for-one (003-12).
  - The €500M capex is unsourced (003-09).
  - The 20% / 5% paths are the paper's own scenarios, not EirGrid projections.
- Treatment: keep the value calculation as the core; remove the payback output; label scenarios as scenarios; CO₂ as an upper bound.

### 4.4 Tests

`tools/check_models.py` opens each built page in a headless browser, sets three input combinations per paper (the defaults and two far from them), reads every displayed output, and compares it with an independent Python implementation of the equations in the paper's Appendix A, allowing only for the rounding shown on the page. It also fails on any JavaScript error and checks that each chart is drawn.

Result on 26 December 2026: **42 checks passed, 0 failed.** Default outputs: 001 — 307 GWh captured, 123 GWh heat-pump electricity, 174 GWh used, ≈29,000 household-equivalents, 6.4% of the 2030 target; 002 — 1,778 GWh shifted, £117M gross revenue shifted, £1.3M time-value cost, 658 kt CO₂ upper bound; 003 — 2.12 TWh, €127M, ≈652,000 household-equivalents, 783 kt CO₂ upper bound.

---

## 5. What the audit changed in the series

1. **The Triangle holds.** Each case still illustrates its failure mode once the facts are corrected:
   - 001: heat is not captured because no actor is yet both obliged and equipped to connect it, although an EU obligation exists.
   - 002: generation cannot enter on time, and the cost of the late connection falls on the generator.
   - 003: wind is discarded by operating rules, mainly the minimum-generation requirements rather than the SNSP limit itself.
2. **Headlines changed.** 003 has a new, accurate title. 001's scale is a generic campus with heat pumps and seasonal use. 002's figure is revenue shifted, with the time-value cost beside it.
3. **Levers are separated from proposals** in every paper, and each paper names second-order effects.
4. **The exergetic lens uses precise language** and states where it is an analogy.
5. **Series identity.** The three papers form the *Léargas SI — Energy Transition Value Chain Research Series*: availability, capture (001), access (002), utilisation (003). The chain is a reading aid, not a claim that the cases are sequential.

## 6. Resolution of open items

| Item | Resolution in version 2.0 |
|---|---|
| 001-02 (2020 share) | Dropped. The paper uses the verified CSO series 2023–2025 and the 2015 value only. |
| 001-04 (1,070 MW pipeline, commercial database) | Removed. Forward demand is taken from EirGrid's adequacy assessment instead. |
| 001-13, 001-14 (SEAI National Heat Study cost figures) | Removed. Network costs are not modelled; the paper says so in its limitations. |
| 001-18 (heating cost and tariff figures) | Removed with the payback calculation. |
| 001-23 (EED Art. 26 transposition) | Resolved in v2.1: in July 2026 the Government stated that Article 26 would bind in Irish law once the Directive is fully transposed, and approved a revised General Scheme of the Heat Bill (DCEE, 2026). The paper now says Article 26 was not yet binding in Irish law as of July 2026. |
| 001-25 (peripheral counties) | Removed. |
| 002-10 (AR4 capacity remaining) | AR4 award stated as 2,852 MW and AR6 as 1,080 MW; the split after the AR6 hand-back is stated as unconfirmed. |
| 002-11 (CPI uplift) | Resolved in v2.1 from the ONS series D7BT: October 2026 = 144.9, 2012 annual average = 96.1 (the ≈93.1 used in v2.0 was wrong). Uplift ≈1.51: AR4 ≈£56, AR6 ≈£82; default £66 is a capacity-weighted blend under an unconfirmed split. Shifted revenue at defaults ≈£117M, time-value cost ≈£1.3M. |
| 002-12 (deferred vs. lost revenue) | Resolved from the AR6 generic CfD agreement: the term runs 15 years from the earlier of the start date and the end of the target commissioning window. Within the window revenue is deferred; beyond it the term is shortened. The paper explains both and models the deferred case. |
| 002-18 (Ørsted redundancies) | Removed; not needed for the argument. |
| 003-04 (96%) | Derived from the 2024 report: high-frequency/minimum-generation curtailment ≈605 GWh of ≈624 GWh total ROI curtailment (5.0% of 12,478 GWh). Stated as "about 96%" and attributed to the category, which reflects the minimum-units requirement, not solely to it. |
| 003-13 (capacity market cost to bills) | Removed. The paper cites the T-4 clearing prices from SEMO only. |
| 003-18 (kWh per home) | Replaced with the CSO 2024 median residential consumption, 3,246 kWh. |

Two facts in the interim December correction notes were themselves wrong and are fixed in 003 v2.0: the 2024/25 imperfections figure (€592.02M was the TSO submission; the approved figure is €567.21M), and the date of the minimum-units reduction (7 April 2024, not end-2024).

## 7. Change log, version 2.0 (26 December 2026)

**All three papers**
- Rebuilt from a single source (`src/papers/`), with one shared layout, as working papers: abstract, keywords, suggested citation, research question, case definition, conceptual background, approach and evidence, six-lens table, illustrative calculation, findings with the broken link stated, implications (existing levers, proposals, second-order effects), limitations, conclusion, APA references, equations and revision note.
- Every figure labelled reported, derived, assumption or scenario. Models renamed "illustrative calculations" with an explicit status line.
- Charts drawn by a small local script (no external CDN), so pages and PDFs render offline.
- PDF versions in `docs/pdf/`, with the Léargas SI mark, series line and citation on every page.
- File URLs unchanged, so existing links keep working. Earlier versions kept in `archive/`.

**001 Thermal Infrastructure as Settlement Policy**
- Model rebuilt for a generic 100 MW campus with heat pumps, seasonal matching, network losses and new-home demand: ≈29,000 household-equivalents (was ≈107,500 from an unverified 288 MW site).
- Heat balance and temperatures corrected (PUE does not measure the share of electricity that becomes heat; recoverable heat is typically 25–45 °C and usually needs upgrading).
- EED Art. 26 and the CRU large-energy-users decision added; Tallaght scheme described from SDCC, Codema and press sources; "NDF" corrected to the National Planning Framework (no longer cited).
- Grid-stability benefit, payback and unsourced cost figures withdrawn.

**002 Stranded Watts**
- State of the project in May 2026 corrected (≈25% complete, not complete); location of the delay corrected (National Grid's onshore connection works; the Norfolk converter station is a project asset).
- CfD awards corrected; Clean Power 2030 given as 43–50 GW; NESO reform figures added.
- Revenue reframed as shifted, with time-value cost; CfD term logic added.
- Broken link restated as the accountability gap: delay damages for transmission owners mostly £0/day; Ofgem's 2026 proposals added as the existing lever.
- Hornsea 4 causal link, SeAH contract, energy-security paragraph, requirements register and redundancy figure removed. First power (17 Dec 2026) added.

**003 Switched Off by Design** (was "The €700M Paradox")
- New title; €700M identified as the TSO forecast of total 2025/26 imperfections charges (approved €790.24M), not the cost of curtailment.
- Dispatch-down figures from the 2024 and 2025 EirGrid/SONI reports; ROI 2026 H1 figure added.
- Broken link restated: the minimum-generation requirements, not the SNSP limit itself, drive most curtailment.
- "50% curtailment by 2030", unsourced capex and payback, and NGO bill figures removed; Northern Ireland department corrected to DfE.

**Repository**
- `tools/check_models.py` added (Section 4.4); `tools/make_pdfs.py` added.
- Print layout: each top-level section is kept whole on a page where it fits, so short sections are no longer split by a page break.
- Licence CC BY 4.0 added (LICENSE), with CITATION.cff and .zenodo.json.
- Version 2.3 (30 December 2026): publisher name updated to TOPBASCH | Systems Intelligence (formerly TOPBASCH Systems Lab); unused wordmark files removed; banner redrawn. No content change. DOI 10.5281/zenodo.25786027.
- Version 2.2: author ORCID iD added (no content change). DOI 10.5281/zenodo.25663873.
- Version 2.1: seven system maps added (Sections 9–10 below); papers now cite the all-versions DOI; 002's 2012 CPI base corrected (96.1, not ≈93.1: default strike £66, shifted revenue ≈£117M, time-value cost ≈£1.3M); 001 records the Government's July 2026 statement that Article 26 binds only after full transposition.
- The Ecological lens renamed Environmental in all papers and documents (ecosystem effects read inside it). The claim register in Section 3 keeps the old name, because it describes the papers as they were.
- Landing page, README, METHOD.md (positioning paragraph and references) and AI_USE.md updated; `archive/2026-12-corrected/` added.

## 8. Readiness assessment and final report

**Per paper**

| Paper | Evidence | Model | Structure | Readiness |
|---|---|---|---|---|
| 001 | Core facts verified from primary sources; transposition status of Art. 26 not confirmed | Illustrative, tested, assumptions visible | Complete | Ready as a working paper / preprint |
| 002 | Core facts verified; two contract details (commissioning window, capacity split) not public | Illustrative, tested | Complete | Ready as a working paper / preprint |
| 003 | Strongest evidence base: system-operator and regulator data throughout | Illustrative, tested | Complete | Ready as a working paper / preprint |

**Series:** ready to share on ResearchGate as three working papers (preprints), clearly labelled as not peer reviewed. Not ready for journal submission without the further work below.

**Tests performed:** claim-by-claim source check (Section 3); citation check of the academic references against OpenAlex (all used references matched; Meadows not found and not used; Dincer & Rosen matched with low confidence, book confirmed and used); automated calculation tests, 42 passed (Section 4.4); render check of all pages with no JavaScript errors; visual check of the PDFs.

**What could not be verified:** Hornsea 3's commissioning windows and post-AR6 contract split (the EED Art. 26 status and the ONS 2012 CPI base were resolved in v2.1); the year label of the Climate Change Advisory Council review used for the 2.8% figure should be re-checked against the council's site before journal submission.

**What remains before a journal submission:**
1. A second, independent reader (supervisor or peer) for each paper.
2. Site-level data for 001 (hourly heat profiles, network routing, costs) and contract data for 002.
3. Interviews with operators and regulators, which all three papers name as the stronger design.
4. ~~A licence~~ Done: CC BY 4.0 (LICENSE, 26 December 2026).
5. ~~A DOI~~ Done: version 2.0 archived on Zenodo, https://doi.org/10.5281/zenodo.25661517 (all versions: https://doi.org/10.5281/zenodo.25661516).

## 9. System map register (version 2.1)

Seven figures, drawn in code (`tools/figures.py`, shared style in `tools/figkit.py`) and stored as SVG in `assets/figures/`, with 2.5× PNG copies in `assets/figures/png/`. The build inlines each SVG into its paper, so the pages and PDFs do not depend on any external board.

**Shared visual language.** Electricity = slate bands or arrows; heat = ochre; heat not used = light grey; institutional or contractual role = green dashed arrow; "must be ready before" = dotted arrow with open head; causal influence = thin grey arrow; missing link or seam = terracotta dashed. Solid box = reported fact or actor; dashed box = scenario, assumption or interpretation; green dashed box = lever under way or proposal; terracotta box = the broken link. Status pills use the papers' own labels.

| File | Paper, location | Type | Question it answers | Main components | Relationship types | Source basis | Evidence status |
|---|---|---|---|---|---|---|---|
| `series-leargas-si-triangle.svg` | Landing page, Figure 1 | Series map | How do the three cases relate? | Three failure modes; value chain availability → capture → access → utilisation | Reading-aid sequence only | The three papers | Author's framework; stated as not sequential and not exhaustive |
| `001-thermal-energy-flow.svg` | 001, Section 2.1, Figure 1 | Energy flow (Sankey) | Where does data-centre heat go, and how much is usable? | IT electricity, IT heat, recovery interface, heat pumps, network, users; rejected, unmatched, lost heat | Physical flows, proportional | Model in Section 7 (Appendix A) | Scenario values at default settings; overhead marked outside the model |
| `001-value-capture-system.svg` | 001, Section 8, Figure 3 | Governance and intervention map | Why does recovered heat not reach users? | Physical chain; operator, network owner, customers; EED Art. 26, Irish framework, CRU, spatial planning; levers ①–④ | Heat flow; institutional roles; missing agreements | Directive (EU) 2023/1791; CRU (2025); Government of Ireland (2024); SDCC and Codema (Tallaght) | Reported rules and actors; broken link is the paper's finding |
| `002-offshore-grid-architecture.svg` | 002, Section 2, Figure 1 | Architecture, dependency and timeline | What must be ready for export, and who owns each part? | Turbines, offshore HVDC converters (2), export cables, onshore converters (2), National Grid works, GB system; seam; key dates | Electricity path; readiness dependencies | Ørsted (2022, 2024, 2026a, 2026b) | Reported; expected operation date marked as expected; array cables not shown |
| `002-delay-cost-pathway.svg` | 002, Section 8, Figure 3 | Causal and value pathway with intervention | How does a late connection become a cost, and who pays? | Delay, later operation, shifted output, CfD window outcomes, TO, generator, consumers, Ofgem lever, side effects | Causal; institutional; gap | Ørsted (2026a); DESNZ (2024b); Ofgem (2026a, 2026b); Section 7 | Reported, scenario and interpretation each labelled |
| `003-dispatch-down-mechanism.svg` | 003, Section 5, Figure 1 | Mechanism map with stacked bar | Why is available wind dispatched down, and by which limit? | Availability, operators, generation; network constraints, SNSP 75%, minimum units; stability needs; 2025 volumes | Electricity; "sets" relations; colour key | EirGrid & SONI (2025a, 2026); EirGrid (2024) | Category volumes derived from reports and rounded (Table 1) |
| `003-intervention-map.svg` | 003, Section 9.1, Figure 3 | Intervention matrix | Which lever acts on which limit, and with what side effect? | Seven levers × three limits; status; second-order effects | Direct / indirect action | EirGrid & SONI (2025b); EirGrid (2026a, 2026b); SEM Committee (2026a); Newbery (2021) | Status as reported; one proposal labelled |

## 10. Visual QA report (version 2.1, 26 December 2026)

- **Accuracy against the text.** Every label, number and status in each figure was checked against its paper: 001 quantities equal the model defaults (613, 307, 123, 429, 193, 174 GWh; ≈29,000 homes; 6.4%); 002 dates and figures match Table 1 and Section 7 (£117M, £1.3M); 003 volumes match Table 1 (2,139; ≈1,425; ≈597; ≈116; ≈714 GWh). No figure adds a claim the paper does not make. Two wordings were narrowed during the check: the reporting lever in 003 says the SEM Committee asked for better reporting, and the Celtic Interconnector is marked "planned" because the paper gives only its expected date.
- **Relationships.** Each arrow type has one meaning and a legend. No feedback loops are drawn, because none is justified by the evidence in the papers.
- **Rendering.** Pages render with no JavaScript errors; the calculation tests still pass (42/42). On phones (390 px) figures keep a 660 px minimum width inside a sideways scroll, with a hint, so labels stay legible; the page itself does not overflow. In the PDFs each figure fits the column, is kept whole on one page, and remains legible at 100%.
- **Numbering.** In each paper the system maps are Figures 1 and 3 and the interactive chart is Figure 2; each figure is referred to in the text before it appears.
- **Side fix.** The two EirGrid & SONI 2025 references in 003 are now labelled 2025a and 2025b consistently.
- **Miro.** A private review board ("Léargas SI — System Maps v2.1") holds the seven PNG copies, one row per paper, for comments. The SVG files in this repository remain the masters; the published papers do not depend on the board.

## Sources used in this audit

- CSO, *Data Centres Metered Electricity Consumption 2024* and *2025*. cso.ie
- EirGrid, *All-Island Resource Adequacy Assessment 2025–2034*. eirgrid.ie
- EirGrid & SONI, *Annual Renewable Energy Constraint and Curtailment Report 2024* and *2025*; EirGrid news, 11 Apr 2024 and 28 Jul 2026; *Operational Policy Roadmap 2025–2035*; *TSO RES-E Multi-Year Plan 2025–2029*. eirgrid.ie
- SEM Committee, SEM-24-064 (2024/25), SEM-25-028 and SEM-25-053 (2025/26), SEM-26-46 (2026/27) Network Imperfections decisions. semcommittee.com
- SEMO, *Provisional Capacity Auction Results* 2028/29 T-4 and 2029/30 T-4. sem-o.com
- EirGrid, Celtic Interconnector project page. eirgrid.ie
- CRU, *Large Energy Users Connection Policy* proposed decision (CRU/202504) and final decision (12 Dec 2025). cru.ie
- Directive (EU) 2023/1791 (recast EED), Art. 26; Commission Recommendation (EU) 2024/2395. eur-lex.europa.eu
- SDCC, Tallaght District Heating Scheme; SEAI case study; Codema. sdcc.ie · seai.ie · codema.ie
- Government of Ireland, Climate Action Plan 2023/2024; DECC press releases on district heating; Climate Change Advisory Council, *Annual Review 2024 — Built Environment*. gov.ie · climatecouncil.ie
- SEAI, *Energy in Ireland*; *Energy in the Residential Sector*; National Heat Study (Report 2 and Appendix B). seai.ie
- Ørsted company announcements (Jul 2022, Sep 2024, May 2025, Dec 2026) and Q1 2026 earnings call transcript. orsted.com
- DESNZ, *Clean Power 2030 Action Plan* (Dec 2024). gov.uk
- NESO, Connections Reform results (8 Dec 2025) and *Detailed Results Data*. neso.energy
- Ofgem, *Transforming the Connections Experience* (Sept 2026); RIIO-ET3 connections ODI-F (Dec 2026). ofgem.gov.uk
- Newbery, D. (2021). National Energy and Climate Plans for the island of Ireland: wind curtailment, interconnectors and storage. *Energy Policy*, 158, 112513. IIEA lecture summary (June 2023).
- Data-centre heat recovery literature: Požgaj, Delač, Pavković & Medica-Viola (2026), *Applied Sciences* 16(1), 323; Ebrahimi et al. (2014); Wahlroos et al. (2017); Davies et al. (2016); Lund et al. (2014).
- Contracts for Difference AR6 generic agreement (DESNZ, 2024); ONS CPI index D7BT.
- Intereconomics (2026), 2026 Strait of Hormuz shock; Bruegel (2026).
