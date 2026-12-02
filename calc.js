function estimate(inp, RATES, CITIES) {
  var L = Math.max(0, +inp.length || 0), lines = [];
  function add(label, qty, unitLabel, low, high, evidence) { lines.push({label: label, qty: qty, unit: unitLabel, low: low, high: high, evidence: evidence}); }
  var m = RATES[inp.method] || RATES.open;
  add(m.label, L, 'ft', L * m.low, L * m.high, m.evidence);
  var s = Math.max(0, +inp.slab || 0); if (s) add(RATES.slab.label, s, 'ft', s * RATES.slab.low, s * RATES.slab.high, RATES.slab.evidence);
  var lw = Math.max(0, +inp.lawn || 0); if (lw) add(RATES.lawn.label, lw, 'sq ft', lw * RATES.lawn.low, lw * RATES.lawn.high, RATES.lawn.evidence);
  var hd = Math.max(0, +inp.hard || 0); if (hd) add(RATES.hard.label, hd, 'sq ft', hd * RATES.hard.low, hd * RATES.hard.high, RATES.hard.evidence);
  if (inp.inspect) add(RATES.inspect.label, 1, '', RATES.inspect.low, RATES.inspect.high, RATES.inspect.evidence);
  var c = CITIES[inp.city];
  if (c && c.permit_calc) { var fee = c.permit_calc.base + Math.max(0, L - c.permit_calc.included_ft) * c.permit_calc.per_ft; add('Permit (' + c.name + ' fee schedule)', 1, '', fee, fee, 'Official fee schedule'); }
  else add(RATES.permit.label, 1, '', RATES.permit.low, RATES.permit.high, RATES.permit.evidence);
  if (inp.cleanout) add(RATES.cleanout.label, 1, '', RATES.cleanout.low, RATES.cleanout.high, RATES.cleanout.evidence);
  var low = 0, high = 0; lines.forEach(function (l) { low += l.low; high += l.high; });
  function r10(n) { return Math.round(n / 10) * 10; }
  return {low: r10(low), high: r10(high), lines: lines};
}
if (typeof module !== 'undefined') module.exports = estimate;
