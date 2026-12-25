// Single-purpose converters (liters to gallons, cups to grams and so on).
// The page lists its units in data-units as [key, name, symbol, size, kind]: size is in milliliters for
// volumes ("v") and grams for weights ("m"). Pages that mix the two also list substances with their density.
(() => {
  const box = document.getElementById('converter');
  if (!box) return;
  const $ = id => document.getElementById(id);
  const units = Object.fromEntries(JSON.parse(box.dataset.units).map(([k, name, sym, size, kind]) => [k, { name, sym, size, kind }]));
  const amount = $('amount'), from = $('from'), to = $('to'), stuff = $('substance');
  const sig = x => {
    if (!isFinite(x)) return '–';
    const a = Math.abs(x);
    if (a !== 0 && (a < .0001 || a >= 1e12)) return x.toExponential(4);
    return x.toLocaleString('en-US', { maximumSignificantDigits: a >= 1e6 ? 10 : 6 });
  };
  const word = (x, u) => `${sig(x)} ${u.sym}${/cup$/.test(u.sym) && sig(x) !== '1' ? 's' : ''}`;
  const density = () => stuff ? Number(stuff.value) : 1; // grams per milliliter

  function convert(x, a, b) {
    let base = x * a.size;
    if (a.kind !== b.kind) base = a.kind === 'v' ? base * density() : base / density();
    return base / b.size;
  }

  function update() {
    const x = amount.valueAsNumber, a = units[from.value], b = units[to.value];
    const ok = amount.value !== '' && x >= 0;
    amount.setAttribute('aria-invalid', !ok);
    if (!ok) { $('converted').textContent = 'Enter an amount'; $('conv-line').textContent = ''; $('conv-all').innerHTML = ''; return; }
    const y = convert(x, a, b);
    $('converted').textContent = word(y, b);
    let line = `${word(x, a)} = ${word(y, b)}` + (x === 1 ? '.' : `, because 1 ${a.sym} = ${word(convert(1, a, b), b)}.`);
    if (a.kind !== b.kind) {
      const name = stuff.selectedOptions[0].text.toLowerCase(), cup = units.uscup && !units.l;
      line += cup ? ` This uses about ${Math.round(density() * 236.5882365)} g of ${name} in one US cup.` : ` This uses ${name}, which weighs about ${sig(density())} kg per liter.`;
    }
    $('conv-line').textContent = line;
    $('conv-all').innerHTML = Object.entries(units).filter(([k]) => k !== from.value)
      .map(([, u]) => `<div><dt>${u.name}</dt><dd>${word(convert(x, a, u), u)}</dd></div>`).join('');
    for (const p of document.querySelectorAll('[data-conv]')) p.setAttribute('aria-pressed', p.dataset.conv === `${from.value},${to.value}`);
  }

  for (const el of [amount, from, to, stuff]) if (el) el.addEventListener('input', update);
  $('swap').addEventListener('click', () => { [from.value, to.value] = [to.value, from.value]; update(); });
  for (const p of document.querySelectorAll('[data-conv]')) p.addEventListener('click', () => { [from.value, to.value] = p.dataset.conv.split(','); update(); amount.focus(); });
  $('copy-conv').addEventListener('click', () => {
    navigator.clipboard?.writeText($('converted').textContent).then(() => { $('conv-status').textContent = 'Copied.'; }, () => { $('conv-status').textContent = 'Could not copy. Select the result and copy it yourself.'; });
  });
  update();
})();
