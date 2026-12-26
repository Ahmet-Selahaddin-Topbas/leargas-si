// Minimal SVG line chart (no external libraries). lineChart(el, {x, series:[{name, values, dash}], xlabel, ylabel, fmt})
function lineChart(el, o) {
  const W = 720, H = 300, L = 64, R = 18, T = 16, B = 46;
  const all = o.series.flatMap(s => s.values);
  let ymax = Math.max(...all) * 1.12; if (!isFinite(ymax) || ymax <= 0) ymax = 1;
  const mag = Math.pow(10, Math.floor(Math.log10(ymax))); const step = [1, 2, 2.5, 5, 10].map(m => m * mag).find(s => ymax / s <= 6);
  ymax = Math.ceil(ymax / step) * step;
  const xs = i => L + (W - L - R) * (o.x.length === 1 ? 0.5 : i / (o.x.length - 1));
  const ys = v => T + (H - T - B) * (1 - v / ymax);
  const fmt = o.fmt || (v => v.toLocaleString('en-GB'));
  let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${o.aria || ''}" font-family="Manrope, system-ui, sans-serif" font-size="12">`;
  for (let v = 0; v <= ymax + 1e-9; v += step) {
    s += `<line x1="${L}" x2="${W - R}" y1="${ys(v)}" y2="${ys(v)}" stroke="#0B100E" stroke-opacity="${v === 0 ? 0.6 : 0.12}"/>`;
    s += `<text x="${L - 8}" y="${ys(v) + 4}" text-anchor="end" fill="#5F615C">${fmt(v)}</text>`;
  }
  o.x.forEach((x, i) => { s += `<text x="${xs(i)}" y="${H - B + 18}" text-anchor="middle" fill="#5F615C">${x}</text>`; });
  if (o.xlabel) s += `<text x="${(L + W - R) / 2}" y="${H - 6}" text-anchor="middle" fill="#3A3D39">${o.xlabel}</text>`;
  if (o.ylabel) s += `<text x="14" y="${(T + H - B) / 2}" text-anchor="middle" fill="#3A3D39" transform="rotate(-90 14 ${(T + H - B) / 2})">${o.ylabel}</text>`;
  const cols = ['#245B46', '#0B100E', '#6FA98A'];
  o.series.forEach((se, k) => {
    const pts = se.values.map((v, i) => `${xs(i)},${ys(v)}`).join(' ');
    s += `<polyline points="${pts}" fill="none" stroke="${cols[k % 3]}" stroke-width="2.4" ${se.dash ? 'stroke-dasharray="6 5"' : ''}/>`;
    se.values.forEach((v, i) => { s += `<circle cx="${xs(i)}" cy="${ys(v)}" r="3" fill="${cols[k % 3]}"/>`; });
    if (o.series.length > 1) s += `<g transform="translate(${L + 12 + k * 230},${T + 6})"><line x1="0" x2="22" y1="0" y2="0" stroke="${cols[k % 3]}" stroke-width="2.4" ${se.dash ? 'stroke-dasharray="6 5"' : ''}/><text x="28" y="4" fill="#0B100E">${se.name}</text></g>`;
  });
  el.innerHTML = s + '</svg>';
}
function bind(ids, fn) { ids.forEach(id => document.getElementById(id).addEventListener('input', fn)); fn(); }
function val(id) { return parseFloat(document.getElementById(id).value); }
function put(id, v) { document.getElementById(id).textContent = v; }
const nf = (v, d = 0) => v.toLocaleString('en-GB', { minimumFractionDigits: d, maximumFractionDigits: d });
