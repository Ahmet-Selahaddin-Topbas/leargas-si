"""Draw the Léargas SI system maps into assets/figures/*.svg.

Usage: python3 tools/figures.py   (then python3 src/build_papers.py inlines them into the papers)
Every number shown is taken from the paper it belongs to; see research/AUDIT.md, System map register.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from figkit import *

OUT = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'figures'
OUT.mkdir(parents=True, exist_ok=True)
FIGS = {}


def fig(fn):
    FIGS[fn.__name__] = fn
    return fn


# ------------------------------------------------------------------ 001
@fig
def f001_thermal_energy_flow():
    """Physical pathway from electricity to useful heat, with quantities from the paper's model defaults."""
    f = Fig('f001a', 780, 430, 'Data-centre electricity to useful heat: where the heat goes',
            'Flow diagram for one generic 100 MW data-centre campus at the paper\'s default settings. Of 613 GWh a year '
            'of IT heat, 307 is captured and 307 rejected to air; heat pumps add 123 GWh of electricity, giving 429 GWh; '
            '193 GWh is matched to demand and 236 is not; after 19 GWh of network losses, 174 GWh is delivered and used.')
    k, OY = 0.2, 120
    it, cap = 613.2, 306.6
    hp_e = 122.6
    out = cap + hp_e
    matched = out * 0.45
    used = matched * 0.9
    h = lambda v: v * k
    X = [40, 178, 316, 454, 592, 716]
    BW = 8
    # stage labels
    labels = [('Electricity', 'to IT equipment'), ('IT heat', 'from the servers'), ('Heat recovery', 'interface'),
              ('Heat pumps', 'raise the temperature'), ('Heat network', 'district heating'), ('Heat users', 'homes, buildings')]
    for x, (a, b) in zip(X, labels):
        f.text(x + BW / 2, 34, a, size=12, weight=700, anchor='middle')
        f.text(x + BW / 2, 49, b, size=10.5, fill=MUTE, anchor='middle')
        f.rule(x + BW / 2, 58, x + BW / 2, 70, color=INK, opacity=0.25)
    # electricity -> IT heat
    y0 = OY
    f.band(X[0] + BW, y0, X[1], y0, h(it), ELEC)
    f.add(f'<rect x="{X[0]}" y="{y0}" width="{BW}" height="{h(it)}" fill="{ELEC}"/>')
    f.add(f'<rect x="{X[1]}" y="{y0}" width="{BW}" height="{h(it)}" fill="{HEAT}"/>')
    f.text(X[0] - 6, y0 + h(it) / 2 - 2, ['613', 'GWh'], size=11, weight=700, anchor='end', lh=13)
    # captured / rejected
    f.band(X[1] + BW, y0, X[2], y0, h(cap), HEAT)
    rej_y = 300
    f.band(X[1] + BW, y0 + h(cap), X[2], rej_y, h(it - cap), LOSS, 1)
    f.add(f'<rect x="{X[2]}" y="{y0}" width="{BW}" height="{h(cap)}" fill="{HEAT}"/>')
    f.text(X[2] + 14, rej_y + 14, ['Rejected to air by the cooling', 'system: 307 GWh (50%)'], size=10.5, fill=INK2, lh=13)
    f.text(X[1] + BW + 10, y0 + h(cap) / 2 + 4, 'captured 307', size=10.5, weight=700, fill=INK)
    # heat pumps: heat in + electricity in
    hp_top = y0 - h(hp_e)
    f.band(X[2] + BW, y0, X[3], y0, h(cap), HEAT)
    f.vband(X[3] - 70, 66, h(hp_e), X[3], hp_top, ELEC)
    f.text(X[3] - 78, 74, ['+123 GWh', 'electricity'], size=10.5, weight=700, fill=ELEC, anchor='end', lh=12.5)
    f.add(f'<rect x="{X[3]}" y="{hp_top}" width="{BW}" height="{h(out)}" fill="{HEAT}"/>')
    f.text(X[3] - 6, hp_top + h(out) + 15, '429 GWh out', size=10.5, weight=700, anchor='end')
    # matched / not matched
    f.band(X[3] + BW, hp_top, X[4], hp_top, h(matched), HEAT)
    nm_y = 236
    f.band(X[3] + BW, hp_top + h(matched), X[4], nm_y, h(out - matched), LOSS, 1)
    f.add(f'<rect x="{X[4]}" y="{hp_top}" width="{BW}" height="{h(matched)}" fill="{HEAT}"/>')
    f.text(X[4] + 14, nm_y + 14, ['Not matched to demand:', 'summer surplus, no users', 'nearby: 236 GWh (55%)'], size=10.5, fill=INK2, lh=13)
    f.text(X[3] + BW + 10, hp_top + h(matched) / 2 + 4, 'matched 193', size=10.5, weight=700)
    # losses / delivered
    f.band(X[4] + BW, hp_top, X[5], hp_top, h(used), HEAT)
    ls_y = 196
    f.band(X[4] + BW, hp_top + h(used), X[5] - 30, ls_y, h(matched - used), LOSS, 1)
    f.text(X[5] - 34, ls_y + 15, ['losses', '19'], size=10, fill=INK2, anchor='middle', lh=12)
    f.add(f'<rect x="{X[5]}" y="{hp_top}" width="{BW}" height="{h(used)}" fill="{HEAT}"/>')
    # result box
    f.box(560, 330, 200, 58, 'Delivered and used: 174 GWh', ['≈ 29,000 new homes\' heat demand', '≈ 6.4% of the 2.7 TWh 2030 target'],
          status='reported', title_size=11.5, body_size=10.5)
    f.link([(X[5] + BW / 2, hp_top + h(used) + 4), (X[5] + BW / 2, 326)], 'cause')
    # overhead note
    f.box(20, 330, 270, 58, 'Not shown: facility overhead', ['Electricity for cooling and power conversion also ends',
          'as heat, mostly at low temperature. Not modelled.'], status='interp', title_size=11, body_size=10)
    f.legend(414, [('elec', 'electricity'), ('heat', 'heat'), ('loss', 'heat not used'),
                   ('reported', 'model result, default settings'), ('interp', 'outside the model')])
    return f


@fig
def f001_value_capture_system():
    """Who has to act for recovered heat to reach users, and where the chain breaks."""
    f = Fig('f001b', 780, 590, 'Why recovered heat does not reach users: the value-capture system',
            'System map in three layers. Top: the physical heat chain from data centre through heat recovery and heat pumps '
            'to a heat network and heat users. Middle: the actors each step needs; the heat-network owner and operator is '
            'the broken link, because no actor in Ireland is yet both obliged and equipped to connect a source to a demand, '
            'except in Tallaght. Bottom: rules and institutions; the EU waste-heat obligation is in force, the Irish framework '
            'is being built, and data-centre location and housing location are decided separately. Numbered markers show '
            'the levers in Section 9.')
    L = 56
    for y0, y1, s in [(48, 136, 'Physical chain'), (196, 316, 'Who has to act'), (368, 476, 'Rules and institutions')]:
        cy = (y0 + y1) / 2
        f.add(f'<text transform="translate(26 {cy}) rotate(-90)" font-family="{SANS}" font-size="9.5" font-weight="700" '
              f'fill="{MUTE}" text-anchor="middle" letter-spacing="1.4">{s.upper()}</text>')
        f.rule(38, y0, 38, y1, opacity=0.25)
    # physical chain
    xs = [L, 240, 424, 608]
    names = [('Data centre', ['servers release low-grade', 'heat, typically 25–45 °C']), ('Capture + heat pump', ['heat exchanger; heat pump', 'raises the temperature']),
             ('Heat network', ['insulated pipes to', 'nearby demand']), ('Heat users', ['homes, public buildings,', 'businesses'])]
    for x, (t, b) in zip(xs, names):
        f.box(x, 56, 156, 72, t, b)
    for a, b in zip(xs[:-1], xs[1:]):
        f.link([(a + 158, 92), (b - 4, 92)], 'heat')
    # actors
    f.box(L, 206, 156, 86, 'Data-centre operator', ['owns the heat; little to', 'gain from supplying it,', 'some operational risk'], mark=4)
    f.box(296, 206, 220, 104, 'Network owner and operator', ['must invest up front and sell heat', 'for decades. In Ireland no actor is', 'yet both obliged and equipped to', 'connect a source to a demand.'],
          status='broken', mark=3)
    f.tag(306, 192, 'broken link')
    f.box(608, 206, 156, 86, 'Heat customers', ['need price certainty and', 'consumer protection'])
    f.link([(134, 204), (134, 132)], 'inst', label='supplies heat', lx=142, ly=172, lanchor='start')
    f.link([(480, 204), (480, 132)], 'inst', label='builds and runs', lx=488, ly=172, lanchor='start')
    f.link([(686, 132), (686, 204)], 'inst', label='buys heat', lx=694, ly=172, lanchor='start')
    f.link([(214, 250), (292, 250)], 'broken', label='heat agreement', lx=253, ly=243)
    f.link([(518, 250), (604, 250)], 'broken', label='supply contract', lx=561, ly=243)
    f.text(330, 330, ['Tallaght (since 2023): Heat Works, owned by South Dublin', 'County Council, closes this link at small scale.'],
           size=10, fill=ACC, italic=True, family=SERIF, lh=12.5)
    # institutions
    f.box(L, 376, 224, 98, 'EU Energy Efficiency Directive', ['Art. 26: data centres > 1 MW must', 'use waste heat unless not technically', 'or economically feasible'], tag='in force', mark=1)
    f.box(296, 376, 220, 98, 'Irish framework', ['transposition of Art. 26, heat-', 'network regulation (Heat Bill),', 'heat planning'], tag='under way', mark=2)
    f.box(532, 376, 108, 98, 'CRU (2025)', ['connection policy', 'steers where data', 'centres connect'], title_size=11.5, body_size=10.5)
    f.box(656, 376, 108, 98, 'Spatial', ['planning steers', 'where homes are', 'built'], title_size=11.5, body_size=10.5)
    f.link([(282, 425), (293, 425)], 'inst')
    f.link([(134, 374), (134, 296)], 'inst', label='obliges, if feasible', lx=142, ly=340, lanchor='start')
    f.link([(312, 374), (312, 314)], 'inst', label='would create, regulate', lx=304, ly=352, lanchor='end')
    f.text(648, 494, ['No institution owns the match between where', 'heat is released and where it is needed.'],
           size=10.5, fill=BROKEN, italic=True, family=SERIF, anchor='middle', lh=13)
    f.text(L, 516, 'Levers in Section 9:', size=10, weight=700, fill=INK2)
    f.text(L, 531, ['① apply Art. 26 with published cost-benefit assessments    ② heat-network regulation',
                    '③ public network ownership, as in Tallaght    ④ data-centre reporting to map heat sources'], size=10, fill=INK2, lh=13.5)
    f.legend(576, [('heat', 'heat flow'), ('inst', 'institutional or contractual role'), ('broken', 'missing link'),
                   ('broken', 'broken link'), ('interp', '')][:3] + [('reported', 'actor or rule')], x=L)
    return f


# ------------------------------------------------------------------ 002
@fig
def f002_offshore_grid_architecture():
    """Hornsea 3 from turbine to market: owners, the seam, readiness dependencies and dates."""
    f = Fig('f002a', 820, 520, 'Hornsea 3 from turbine to market: owners, dependencies and dates',
            'Architecture of Hornsea 3: wind turbines, two offshore HVDC converter stations, HVDC export cables and two onshore '
            'converter stations near Norwich are project assets; National Grid\'s onshore connection works follow, then the GB '
            'transmission system operated by NESO. A seam separates the project\'s assets from the transmission owner\'s works. '
            'Full export needs every link ready. A timeline shows the contracts of 2022 and 2024, the delay reported in May 2026, '
            'first power on 17 December 2026, and expected commercial operation in Q4 2027 or Q1 2028.')
    xs = [20, 152, 296, 422, 564, 708]
    ws = [116, 128, 110, 126, 128, 102]
    f.add(f'<rect x="12" y="34" width="544" height="118" rx="4" fill="{SOFT}"/>')
    f.kicker(20, 50, 'Project assets (developer)')
    f.kicker(564, 50, 'Transmission owner')
    f.kicker(708, 50, 'Operator')
    data = [('Wind turbines', ['2.9 GW, about', '120 km off', 'Norfolk']), ('Offshore HVDC', ['converter stations', '(2); first installed', 'by May 2026']),
            ('Export cables', ['HVDC to shore;', 'landed by', 'May 2026']), ('Onshore HVDC', ['converter stations', '(2) near Norwich']),
            ('Onshore link', ['National Grid', 'works; delayed up', 'to two months']), ('GB system', ['NESO dispatches;', 'CfD pays per', 'MWh generated'])]
    for x, w, (t, b) in zip(xs, ws, data):
        f.box(x, 60, w, 84, t, b, title_size=12, body_size=10.5)
    for i in range(5):
        f.link([(xs[i] + ws[i] + 1, 102), (xs[i + 1] - 3, 102)], 'elec')
    f.rule(560, 26, 560, 300, color=BROKEN, sw=1.6, dash='6 4')
    f.text(566, 290, ['The seam: different owners,', 'different timetables (Section 8)'], size=10.5, fill=BROKEN, italic=True, family=SERIF, lh=13)
    f.box(190, 204, 330, 70, 'Commissioning and full export', ['need every link ready. Commissioning is staged:', 'output ramps up as turbines come online.'],
          title_size=12, body_size=10.5)
    for x, w in zip(xs[:5], ws[:5]):
        cx = x + w / 2
        f.link([(cx, 146), (min(max(cx, 205), 505), 200)], 'dep')
    y = 400
    f.kicker(20, 330, 'Key dates')
    yrs = [(2022, 40), (2023, 150), (2024, 260), (2025, 370), (2026, 480), (2027, 590), (2028, 700)]
    f.rule(30, y, 790, y, opacity=0.5)
    for yr, x in yrs:
        f.rule(x, y - 4, x, y + 4, opacity=0.6)
        f.text(x, y + 18, str(yr), size=10, fill=MUTE, anchor='middle')
    def ev(x, lines, top=True, status='reported'):
        col = INK if status == 'reported' else MUTE
        f.add(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{col if status == "reported" else PANEL}" stroke="{col}" stroke-width="1.4"/>')
        f.text(x, y - 34 if top else y + 38, lines, size=10, fill=col, anchor='middle', lh=12)
    ev(40 + 110 * 0.52, ['CfD, Allocation', 'Round 4 (Jul)'])
    ev(260 + 110 * 0.67, ['CfD, Allocation', 'Round 6 (Sep)'])
    ev(480 + 110 * 0.35, ['about 25% complete;', 'connection delayed'], top=False)
    ev(480 + 110 * 0.96, ['first power', '17 Dec'])
    ev(590 + 110 * 0.92, ['expected commercial', 'operation Q4 2027–Q1 2028'], top=False, status='expected')
    f.legend(500, [('elec', 'electricity path'), ('dep', 'must be ready for full export'), ('broken', 'seam between owners')], x=20)
    f.add(f'<circle cx="612" cy="499" r="4.5" fill="{INK}"/>')
    f.text(622, 503, 'reported', size=10, fill=INK2)
    f.add(f'<circle cx="690" cy="499" r="4.5" fill="{PANEL}" stroke="{MUTE}" stroke-width="1.4"/>')
    f.text(700, 503, 'expected', size=10, fill=INK2)
    return f


@fig
def f002_delay_cost_pathway():
    """How a late connection turns into cost, who carries it, and what changing that would set off."""
    f = Fig('f002b', 780, 580, 'From a late connection to who pays',
            'Causal pathway. A late onshore connection moves commercial operation later and shifts output. Under the CfD, a start '
            'inside the target commissioning window defers revenue, so the cost is the time value of waiting; a start beyond it '
            'shortens the contract term. The generator carries the cost; the transmission owner\'s delay damages are mostly set '
            'at zero, which is the broken link. Higher risk premiums may pass to consumers. Ofgem\'s plan to set damages above zero '
            'would address the gap, with possible second-order effects on connection dates and network charges.')
    H = 96
    f.kicker(20, 28, 'What happens')
    f.box(20, 40, 160, H, 'Connection late', ['onshore works delayed', 'by up to two months'], tag='reported')
    f.box(200, 40, 160, H, 'Operation later', ['expected Q4 2027 or', 'Q1 2028 (was H2 2027)'], tag='reported')
    f.box(380, 40, 160, H, 'Output shifted', ['≈ 1.8 TWh for two', 'months at defaults'], tag='scenario', status='interp')
    f.link([(182, 88), (196, 88)], 'cause')
    f.link([(362, 88), (376, 88)], 'cause')
    f.box(586, 14, 174, H, 'Start inside window', ['CfD revenue deferred:', '≈ £121M moves later;', 'waiting costs ≈ £1.4M'], tag='scenario', status='interp')
    f.box(586, 122, 174, H, 'Start beyond window', ['term still ends on its', 'fixed date; overrun', 'earns market prices'], tag='reported')
    f.link([(542, 76), (582, 62)], 'cause')
    f.link([(542, 100), (582, 168)], 'cause')
    f.text(673, 234, 'rule in the CfD agreement', size=10, fill=MUTE, italic=True, family=SERIF, anchor='middle')
    # trunk to generator
    f.add(f'<path d="M586,{14 + H / 2 + 18} L570,{14 + H / 2 + 18}" fill="none" stroke="{MUTE}" stroke-width="1.3"/>')
    f.add(f'<path d="M586,{122 + H - 14} L570,{122 + H - 14} L570,300 L520,300" fill="none" stroke="{MUTE}" stroke-width="1.3" marker-end="url(#f002b-a-cause)"/>')
    f.add(f'<path d="M570,{14 + H / 2 + 18} L570,{122 + H - 14}" fill="none" stroke="{MUTE}" stroke-width="1.3"/>')
    f.kicker(20, 262, 'Who pays')
    f.box(20, 272, 220, H, 'Transmission owner', ['sets and delivers the date; delay', 'damages exist in the codes but', 'are mostly £0 a day'], status='broken', tag='broken link')
    f.box(296, 272, 220, H, 'Generator', ['carries deferred or lost CfD', 'months, plus financing cost'], tag='reported')
    f.box(586, 272, 174, H, 'Consumers', ['may pay through higher', 'risk premiums in later bids'], tag='interpretation', status='interp')
    f.link([(170, 270), (170, 140)], 'inst', label='controls the date', lx=178, ly=210, lanchor='start')
    f.link([(518, 344), (582, 344)], 'cause')
    f.link([(242, 330), (292, 330)], 'broken')
    f.text(267, 350, ['cost', 'passed on'], size=10, fill=BROKEN, italic=True, family=SERIF, anchor='middle', lh=11)
    f.kicker(20, 412, 'Lever and side effects')
    f.box(20, 422, 220, H, 'Ofgem: damages above £0', ['minded to require it (2026);', 'connections incentive in', 'RIIO-ET3 under development'], tag='under way', status='proposal')
    f.box(296, 422, 220, H, 'Defensive dates', ['owners may offer later,', 'safer connection dates'], tag='interpretation', status='interp')
    f.box(586, 422, 174, H, 'Who finally pays', ['may be passed back to', 'consumers via network', 'charges, unless ruled out'], tag='interpretation', status='interp')
    f.link([(215, 420), (215, 372)], 'inst', label='would put cost on the owner', lx=223, ly=400, lanchor='start')
    f.link([(242, 470), (292, 470)], 'cause')
    f.add(f'<path d="M240,{422 + H - 10} C380,{422 + H + 26} 470,{422 + H + 26} 582,{422 + H - 10}" fill="none" stroke="{MUTE}" stroke-width="1.3" marker-end="url(#f002b-a-cause)"/>')
    f.legend(566, [('cause', 'leads to'), ('inst', 'institutional role'), ('broken', 'gap'), ('reported', 'reported'),
                   ('interp', 'scenario or interpretation'), ('proposal', 'lever under way')], x=20)
    return f


# ------------------------------------------------------------------ 003
@fig
def f003_dispatch_down_mechanism():
    """Why available wind is dispatched down: three distinct limits and how much each removed in 2025."""
    f = Fig('f003a', 780, 500, 'Why available wind is dispatched down: three different limits',
            'Mechanism map for the island of Ireland, 2025. About 15.8 TWh of wind was available; 13.7 TWh was generated and '
            '2.1 TWh (13.4%) was dispatched down. The system operators dispatch within three distinct limits: network '
            'constraints in particular areas (about 1.4 TWh), the 75% SNSP limit (about 0.12 TWh), and the minimum number of '
            'conventional units online with the high-frequency and minimum-generation limits (about 0.60 TWh), the largest '
            'curtailment category and the broken link. Stability needs for inertia, system strength and reserve justify the '
            'system-wide limits.')
    CON, SN = '#7A8C99', MUTE
    f.box(20, 50, 160, 86, 'Wind available', ['all-island, 2025:', '≈ 15.8 TWh'], tag='derived')
    f.box(236, 50, 210, 86, 'System operators dispatch', ['EirGrid and SONI decide, hour', 'by hour, how much wind runs'])
    f.link([(182, 93), (232, 93)], 'elec')
    f.box(500, 20, 130, 74, 'Wind generated', ['13,675 GWh'], tag='reported', title_size=11.5)
    f.link([(448, 70), (496, 60)], 'elec')
    k = 0.12
    bx, by = 672, 150
    segs = [(1425, CON), (597, BROKEN), (116, SN)]
    y, tops = by, []
    for v, col in segs:
        hh = v * k
        f.add(f'<rect x="{bx}" y="{y}" width="40" height="{hh}" fill="{col}" fill-opacity="0.92"/>')
        tops.append((y, hh)); y += hh
    f.link([(448, 118), (666, 156)], 'cause', label='dispatched down', lx=548, ly=146)
    f.text(bx + 20, by - 22, ['Dispatched down', '2,139 GWh (13.4%)'], size=10.5, weight=700, anchor='middle', lh=12.5)
    f.text(bx + 48, tops[0][0] + tops[0][1] / 2, ['constraints', '≈ 1,425'], size=10, fill=INK2, lh=12)
    f.text(bx + 48, tops[1][0] + 16, ['high freq. /', 'min. gen.', '≈ 597'], size=10, fill=BROKEN, lh=12)
    f.text(bx + 48, tops[2][0] + 11, 'SNSP ≈ 116', size=10, fill=INK2)
    f.rule(bx - 6, tops[1][0], bx - 6, y, color=MUTE, sw=1)
    f.text(bx - 10, (tops[1][0] + y) / 2 + 4, ['curtail-', 'ment', '≈ 714'], size=10, fill=MUTE, anchor='end', lh=12)
    f.kicker(20, 196, 'The limits the operators work within')
    f.box(20, 208, 190, 104, 'Network constraints', ['not enough transmission', 'capacity in a particular', 'area; a local problem'], tag='reported', stripe=CON)
    f.box(226, 208, 190, 104, 'SNSP limit: 75%', ['cap on the share of non-', 'synchronous output at', 'any moment; system-wide'], tag='reported', stripe=SN)
    f.box(432, 208, 214, 104, 'Minimum units online', ['7 conventional units all-island', '(8 until 7 Apr 2024), with high-', 'frequency and min.-gen. limits'], status='broken', tag='broken link', stripe=BROKEN)
    f.link([(115, 206), (290, 140)], 'cause')
    f.link([(321, 206), (330, 140)], 'cause')
    f.link([(539, 206), (400, 140)], 'cause')
    f.text(250, 172, 'limit how much wind runs', size=10, fill=MUTE, italic=True, family=SERIF, anchor='end')
    f.box(226, 392, 420, 66, 'Stability needs of a small island system', ['inertia, system strength, reserve: today mostly from large', 'synchronous units, so the system-wide limits protect them'])
    f.link([(321, 390), (321, 316)], 'cause', label='justify', lx=314, ly=358, lanchor='end')
    f.link([(600, 390), (600, 316)], 'cause')
    f.text(586, 340, ['Their minimum output takes room that', 'wind could fill when demand is low.'], size=10.5, fill=BROKEN, italic=True, family=SERIF, anchor='end', lh=13)
    f.legend(488, [('elec', 'electricity'), ('cause', 'leads to or sets'), ('reported', 'value read from the reports'),
                   ('broken', 'largest curtailment cause')], x=20)
    return f


@fig
def f003_intervention_map():
    """Which lever addresses which limit, its status, and its main second-order effect."""
    f = Fig('f003b', 780, 470, 'Which lever addresses which limit',
            'Intervention matrix. Rows are levers; columns show their status, whether each acts directly or indirectly on network '
            'constraints, the SNSP limit or the minimum-units requirement, and its main second-order effect.')
    C = {'lever': 20, 'status': 222, 'net': 388, 'snsp': 448, 'min': 508, 'eff': 548}
    f.kicker(C['lever'], 44, 'Lever'); f.kicker(C['status'], 44, 'Status')
    f.kicker(C['net'], 44, 'Network', anchor='middle'); f.kicker(C['snsp'], 44, 'SNSP', anchor='middle'); f.kicker(C['min'], 44, 'Min. units', anchor='middle')
    f.kicker(C['eff'] + 22, 44, 'Main second-order effect')
    f.kicker(C['snsp'], 26, 'acts on', anchor='middle')
    f.rule(20, 54, 760, 54, opacity=0.6)
    rows = [
        (['Transmission investment'], ['named remedy for', 'constraints (Section 8)'], 'not assessed', '●  ', ['outside this paper\'s scope']),
        (['Low-carbon inertia services'], ['procured by EirGrid'], 'under way', ' ○○', ['units run fewer hours, so', 'capacity costs shift']),
        (['Fewer minimum units'], ['8 → 7 all-island,', 'April 2024'], 'under way', '  ●', ['less inertia if it runs ahead', 'of replacement services']),
        (['80% SNSP trial;', 'path to 95%'], ['trial prepared'], 'trial', ' ● ', ['less inertia if it runs ahead', 'of replacement services']),
        (['Celtic Interconnector,', '700 MW'], ['expected in operation', 'Q4 2028'], 'planned', ' ○○', ['relief only when the other', 'side can absorb the energy']),
        (['Report constraint and', 'curtailment costs separately'], ['SEM Committee asked for', 'better reporting (2026)'], 'under way', '   ', ['makes the cost of each', 'limit visible']),
        (['Capacity market that rewards', 'flexibility and inertia'], ['policy change; needs', 'state-aid approval'], 'proposal', ' ○○', ['shifts who is paid for', 'stability']),
    ]
    y = 78
    for lever, status, tag, marks, eff in rows:
        n = max(len(lever), len(status) + 1, len(eff))
        f.text(C['lever'], y, lever, size=11.5, weight=700, lh=14)
        f.text(C['status'], y, status, size=10.5, fill=INK2, lh=13)
        f.tag(C['status'], y + 13 * len(status) - 4, tag)
        for key, m in zip(('net', 'snsp', 'min'), marks):
            if m == '●':
                f.add(f'<circle cx="{C[key]}" cy="{y - 4}" r="6" fill="{ACC}"/>')
            elif m == '○':
                f.add(f'<circle cx="{C[key]}" cy="{y - 4}" r="5.5" fill="none" stroke="{ACC}" stroke-width="1.6"/>')
        f.text(C['eff'] + 22, y, eff, size=10.5, fill=INK2, lh=13)
        y += max(14 * len(lever), 13 * len(status) + 16, 13 * len(eff)) + 16
        f.rule(20, y - 14, 760, y - 14, opacity=0.12)
    f.rule(20, y - 14, 760, y - 14, opacity=0.6)
    f.text(20, y + 6, ['Across all levers: fewer conventional running hours raise capacity payments; compensating generators',
                      'for dispatch-down moves cost to consumers, not compensating them raises future auction prices (Section 9.3).'],
           size=10.5, fill=INK2, italic=True, family=SERIF, lh=13.5)
    ly = y + 50
    f.add(f'<circle cx="26" cy="{ly - 4}" r="6" fill="{ACC}"/>')
    f.text(38, ly, 'acts directly', size=10, fill=INK2)
    f.add(f'<circle cx="126" cy="{ly - 4}" r="5.5" fill="none" stroke="{ACC}" stroke-width="1.6"/>')
    f.text(138, ly, 'enables or helps indirectly', size=10, fill=INK2)
    f.text(300, ly, 'Status as reported by the operators and regulators; "proposal" = not an existing instrument.', size=10, fill=MUTE)
    f.h = ly + 16
    return f


# ------------------------------------------------------------------ series
@fig
def fseries_leargas_si_triangle():
    f = Fig('fseries', 780, 520, 'The Léargas SI Triangle: three structural failure modes across the energy transition value chain',
            'A triangle whose corners are the three cases: 001 not captured (data-centre waste heat), 002 cannot enter (Hornsea 3 '
            'and its grid connection), 003 destroyed by design (renewable dispatch-down). Below, the value chain: availability, '
            'capture, access, utilisation, with each case marked at the stage where its value is lost. A note says the cases are '
            'complementary perspectives, not a sequence and not an exhaustive classification.')
    P1, P2, P3 = (240, 300), (390, 62), (540, 300)
    f.add(f'<polygon points="{P1[0]},{P1[1]} {P2[0]},{P2[1]} {P3[0]},{P3[1]}" fill="none" stroke="{INK}" stroke-opacity="0.25"/>')
    f.text(390, 222, ['value the system', 'already has'], size=19, italic=True, family=SERIF, anchor='middle', lh=24)
    def corner(p, no, mode, case, anchor, dx, dy):
        f.add(f'<rect x="{p[0] - 18}" y="{p[1] - 18}" width="36" height="36" fill="{ACC}"/>')
        f.text(p[0], p[1] + 4, no, size=11, weight=700, fill=PANEL, anchor='middle', spacing=1.2)
        f.text(p[0] + dx, p[1] + dy, mode, size=17, family=SERIF, anchor=anchor)
        f.text(p[0] + dx, p[1] + dy + 17, case, size=10.5, fill=MUTE, anchor=anchor)
    corner(P1, '001', 'Not captured', 'data-centre waste heat, Ireland', 'end', -30, 2)
    corner(P2, '002', 'Cannot enter', 'Hornsea 3 and its grid connection', 'start', 30, 0)
    corner(P3, '003', 'Destroyed by design', 'renewable dispatch-down, Ireland', 'start', 30, 2)
    y = 388
    f.kicker(20, y - 18, 'Energy transition value chain: a reading aid')
    stages = [('Availability', 'energy exists or can be made', None), ('Capture', 'turned into something usable', '001'),
              ('Access', 'connected to the system', '002'), ('Utilisation', 'used once it is there', '003')]
    x, w = 20, 176
    for i, (t, sub, case) in enumerate(stages):
        f.add(f'<rect x="{x}" y="{y}" width="{w}" height="58" fill="{PANEL}" stroke="{INK}" stroke-width="1.1"/>')
        f.text(x + 12, y + 22, t, size=13, weight=700)
        f.text(x + 12, y + 40, sub, size=10.5, fill=INK2)
        if case:
            f.add(f'<rect x="{x + w - 40}" y="{y + 9}" width="30" height="17" fill="{ACC}"/>')
            f.text(x + w - 25, y + 21.5, case, size=9.5, weight=700, fill=PANEL, anchor='middle', spacing=0.8)
        if i < 3:
            f.link([(x + w + 2, y + 29), (x + w + 15, y + 29)], 'cause')
        x += w + 18
    f.text(20, y + 86, ['The three cases are complementary perspectives on where value is lost, not stages of one process and',
                        'not a complete list of how energy transitions fail. In a new case, the first question is: which of the three is this?'],
           size=10.5, fill=INK2, italic=True, family=SERIF, lh=13.5)
    f.h = y + 112
    return f

if __name__ == '__main__':
    names = sys.argv[1:] or list(FIGS)
    for n in names:
        svg = FIGS[n]().svg()
        p = OUT / (n[1:].replace('_', '-', 1).replace('_', '-') + '.svg')
        p.write_text(svg, encoding='utf-8')
        print('wrote', p.name, len(svg))
