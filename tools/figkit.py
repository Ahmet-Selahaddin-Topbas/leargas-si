"""Shared visual language for the Léargas SI system maps.

Every figure in the series is drawn with these primitives so that colour, line style and
evidence status mean the same thing in all three papers:

  Flows (physical)    electricity = slate, heat = ochre, unused or lost = light grey bands
  Relationships       institutional / contractual / regulatory = green dashed
                      dependency ("must be ready before") = ink dotted, open arrowhead
                      causal influence = grey solid thin
  Box status          solid outline = reported fact; dashed outline = interpretation or assumption;
                      green dashed fill = proposal; terracotta = the broken link
"""
from html import escape

INK, INK2, MUTE = '#0B100E', '#3A3D39', '#5F615C'
ACC, ACC2 = '#245B46', '#6FA98A'
BG, PANEL, SOFT = '#F4F0E6', '#FBF9F4', '#E9E5DA'
ELEC, HEAT, LOSS, BROKEN = '#33536B', '#B5832E', '#CFC9BC', '#A4452C'
SANS = "Manrope, system-ui, -apple-system, 'Segoe UI', sans-serif"
SERIF = "'Source Serif 4', Georgia, serif"


class Fig:
    def __init__(self, fid, w, h, title, desc):
        self.id, self.w, self.h = fid, w, h
        self.title, self.desc = title, desc
        self.parts = []

    # ---------- low-level ----------
    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, lines, size=12, weight=400, fill=INK, anchor='start', family=SANS,
             italic=False, lh=None, spacing=None):
        if isinstance(lines, str):
            lines = [lines]
        lh = lh or size * 1.3
        st = ' font-style="italic"' if italic else ''
        ls = f' letter-spacing="{spacing}"' if spacing else ''
        out = [f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
               f'fill="{fill}" text-anchor="{anchor}"{st}{ls}>']
        for i, ln in enumerate(lines):
            out.append(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{escape(ln)}</tspan>')
        out.append('</text>')
        self.add(''.join(out))

    def kicker(self, x, y, s, fill=MUTE, anchor='start'):
        self.text(x, y, s.upper(), size=9.5, weight=700, fill=fill, spacing=1.4, anchor=anchor)

    # ---------- boxes ----------
    def box(self, x, y, w, h, title, body=(), status='reported', tag=None, title_size=12.5,
            body_size=11, fill=None, align='start', mark=None, stripe=None):
        """status: reported | interp | proposal | broken | plain | underway"""
        stroke, dash, sw, bg = INK, '', 1.1, fill or PANEL
        if status == 'interp':
            dash, stroke = ' stroke-dasharray="4 3"', INK2
        elif status == 'proposal':
            dash, stroke, bg = ' stroke-dasharray="4 3"', ACC, fill or '#EEF3EE'
        elif status == 'broken':
            stroke, sw, bg = BROKEN, 2.2, fill or '#F7ECE6'
        elif status == 'plain':
            stroke, sw = 'none', 0
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{bg}" stroke="{stroke}" '
                 f'stroke-width="{sw}"{dash}/>')
        if stripe:
            self.add(f'<rect x="{x}" y="{y}" width="6" height="{h}" fill="{stripe}"/>')
        tx = x + (16 if stripe else 10) if align == 'start' else x + w / 2
        ty = y + 18
        if tag:
            self.tag(tx if align == 'start' else x + w / 2 - (len(tag) * 5.6 + 12) / 2, y + 9, tag)
            ty = y + 38
        if mark is not None:
            self.marker(x + w - 13, y + h - 13, mark)
        tl = [title] if isinstance(title, str) else list(title)
        self.text(tx, ty, tl, size=title_size, weight=700, anchor=align, fill=INK if status != 'broken' else BROKEN)
        if body:
            self.text(tx, ty + title_size * 1.3 * (len(tl) - 1) + body_size * 1.45, list(body), size=body_size,
                      fill=INK2, anchor=align, lh=body_size * 1.35)

    def tag(self, x, y, label, anchor='start'):
        """Evidence-status pill, same words as the papers' tags."""
        colors = {'reported': (ACC, ACC), 'derived': (INK2, INK2), 'assumption': (MUTE, MUTE),
                  'scenario': (MUTE, MUTE), 'interpretation': (MUTE, MUTE), 'proposal': (ACC, ACC),
                  'under way': (ACC, ACC), 'in force': (ACC, ACC), 'trial': (ACC, ACC), 'planned': (INK2, INK2),
                  'broken link': (BROKEN, BROKEN)}
        fg, st = colors.get(label, (MUTE, MUTE))
        w = len(label) * 5.6 + 12
        x0 = x - w if anchor == 'end' else x
        dash = ' stroke-dasharray="3 2"' if label in ('interpretation', 'assumption', 'scenario', 'proposal') else ''
        self.add(f'<rect x="{x0}" y="{y - 1}" width="{w}" height="13" rx="6.5" fill="{PANEL}" stroke="{st}" '
                 f'stroke-width="0.9"{dash}/>')
        self.text(x0 + w / 2, y + 8.6, label.upper(), size=7.6, weight=700, fill=fg, anchor='middle', spacing=0.6)

    def marker(self, x, y, n, fill=ACC):
        self.add(f'<circle cx="{x}" cy="{y}" r="9" fill="{fill}"/>')
        self.text(x, y + 4, str(n), size=10.5, weight=700, fill=PANEL, anchor='middle')

    # ---------- relationships ----------
    def defs(self):
        i = self.id
        return (f'<defs>'
                f'<marker id="{i}-a-inst" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="{ACC}"/></marker>'
                f'<marker id="{i}-a-dep" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" fill="none" stroke="{INK}" stroke-width="1.4"/></marker>'
                f'<marker id="{i}-a-cause" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="{MUTE}"/></marker>'
                f'<marker id="{i}-a-heat" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{HEAT}"/></marker>'
                f'<marker id="{i}-a-elec" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{ELEC}"/></marker>'
                f'<marker id="{i}-a-broken" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="{BROKEN}"/></marker>'
                f'</defs>')

    def link(self, pts, kind='cause', label=None, lx=None, ly=None, lanchor='middle', both=False, curve=False):
        """kind: inst | dep | cause | heat | elec | broken"""
        style = {'inst': (ACC, 1.4, ' stroke-dasharray="6 4"'), 'dep': (INK, 1.5, ' stroke-dasharray="1.5 3"'),
                 'cause': (MUTE, 1.3, ''), 'heat': (HEAT, 4.5, ''), 'elec': (ELEC, 4.5, ''),
                 'broken': (BROKEN, 1.6, ' stroke-dasharray="6 4"')}[kind]
        col, sw, dash = style
        if curve and len(pts) == 2:
            (x0, y0), (x1, y1) = pts
            mx = (x0 + x1) / 2
            d = f'M{x0},{y0} C{mx},{y0} {mx},{y1} {x1},{y1}'
        else:
            d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
        cap = ' stroke-linecap="round"' if kind == 'dep' else ''
        start = f' marker-start="url(#{self.id}-a-{kind})"' if both else ''
        self.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"{dash}{cap}{start} '
                 f'marker-end="url(#{self.id}-a-{kind})"/>')
        if label:
            if lx is None:
                (x0, y0), (x1, y1) = pts[0], pts[-1]
                lx, ly = (x0 + x1) / 2, (y0 + y1) / 2 - 6
            self.text(lx, ly, label, size=10, fill=col if kind not in ('heat', 'elec') else INK2,
                      anchor=lanchor, italic=True, family=SERIF)

    def band(self, x0, y0, x1, y1, h, color, opacity=0.85):
        """Flow band of thickness h from (x0, y0top) to (x1, y1top), smooth S-curve."""
        mx = (x0 + x1) / 2
        d = (f'M{x0},{y0} C{mx},{y0} {mx},{y1} {x1},{y1} L{x1},{y1 + h} '
             f'C{mx},{y1 + h} {mx},{y0 + h} {x0},{y0 + h} Z')
        self.add(f'<path d="{d}" fill="{color}" fill-opacity="{opacity}"/>')

    def vband(self, x0, y0, w, x1, y1, color, opacity=0.85):
        """Vertical-entry band of width w starting at (x0..x0+w, y0) and ending horizontally at (x1, y1..y1+w)."""
        d = (f'M{x0},{y0} C{x0},{y1} {x0},{y1} {x1},{y1} L{x1},{y1 + w} '
             f'C{x0 + w},{y1 + w} {x0 + w},{y1 + w} {x0 + w},{y0} Z')
        self.add(f'<path d="{d}" fill="{color}" fill-opacity="{opacity}"/>')

    def rule(self, x0, y0, x1, y1, color=INK, sw=1, dash=None, opacity=1):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{color}" stroke-width="{sw}" '
                 f'stroke-opacity="{opacity}"{d}/>')

    # ---------- legend ----------
    def legend(self, y, items, x=20):
        """items: list of (kind, label); kind in heat, elec, loss, inst, dep, cause, reported, interp, proposal, broken"""
        self.rule(x, y - 14, self.w - 20, y - 14, color=INK, opacity=0.2)
        cx = x
        for kind, label in items:
            if kind in ('heat', 'elec', 'loss'):
                col = {'heat': HEAT, 'elec': ELEC, 'loss': LOSS}[kind]
                self.add(f'<rect x="{cx}" y="{y - 5}" width="22" height="9" fill="{col}" fill-opacity="0.85"/>')
            elif kind in ('inst', 'dep', 'cause', 'broken'):
                self.link([(cx, y), (cx + 24, y)], kind)
            else:
                st = {'reported': ('', INK, PANEL), 'interp': (' stroke-dasharray="4 3"', INK2, PANEL),
                      'proposal': (' stroke-dasharray="4 3"', ACC, '#EEF3EE'), 'broken': ('', BROKEN, '#F7ECE6')}[kind]
                sw = 2 if kind == 'broken' else 1.1
                self.add(f'<rect x="{cx}" y="{y - 6}" width="22" height="12" rx="2" fill="{st[2]}" stroke="{st[1]}" stroke-width="{sw}"{st[0]}/>')
            self.text(cx + 30, y + 4, label, size=10, fill=INK2)
            cx += 30 + len(label) * 5.4 + 18

    # ---------- output ----------
    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'aria-labelledby="{self.id}-t {self.id}-d" class="sysmap">'
                f'<title id="{self.id}-t">{escape(self.title)}</title><desc id="{self.id}-d">{escape(self.desc)}</desc>'
                f'{self.defs()}<rect width="{self.w}" height="{self.h}" fill="{BG}"/>' + ''.join(self.parts) + '</svg>\n')
