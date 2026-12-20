const $ = id => document.getElementById(id);
const METERS = { ft: .3048, in: .0254, yd: .9144, m: 1, cm: .01, mm: .001 };
// Name and size in cubic meters
const VOLUMES = {
  ft3: ['Cubic feet', .3048 ** 3], yd3: ['Cubic yards', .9144 ** 3], in3: ['Cubic inches', .0254 ** 3],
  m3: ['Cubic meters', 1], cm3: ['Cubic centimeters', 1e-6], l: ['Liters', .001],
  usgal: ['US gallons', .003785411784], ukgal: ['UK gallons', .00454609]
};
const PI = Math.PI;
// "round" lists the radius fields, which can also be entered as diameters
const SHAPES = {
  cube: { name: 'Cube', fields: { side: 'Side' }, formula: 'side × side × side',
    calc: v => v.side ** 3, show: v => `${v.side} × ${v.side} × ${v.side}`,
    svg: `<path class="s" d="M85 55h80v80H85zM85 55l28-28h80l-28 28zM165 55l28-28v80l-28 28z"/><path class="m" d="M85 135h80"/><text x="125" y="156">side</text>` },
  box: { name: 'Box', fields: { length: 'Length', width: 'Width', height: 'Height or depth' }, formula: 'length × width × height',
    calc: v => v.length * v.width * v.height, show: v => `${v.length} × ${v.width} × ${v.height}`,
    svg: `<path class="s" d="M50 70h130v60H50zM50 70l40-35h130l-40 35zM180 70l40-35v60l-40 35z"/><path class="m" d="M50 130h130M180 130l40-35M50 70v60"/><text x="115" y="151">length</text><text x="224" y="126">width</text><text x="23" y="104">height</text>` },
  cylinder: { name: 'Cylinder', round: { r: '' }, fields: { height: 'Height' }, formula: 'π × radius² × height',
    calc: v => PI * v.r ** 2 * v.height, show: v => `π × ${v.r}² × ${v.height}`,
    svg: `<path class="s" d="M85 40v90a55 18 0 0 0 110 0V40"/><ellipse class="s" cx="140" cy="40" rx="55" ry="18"/><path class="m" d="M140 40h55M85 40v90"/><text x="140" y="15">radius</text><text x="55" y="90">height</text>` },
  sphere: { name: 'Sphere', round: { r: '' }, fields: {}, formula: '4/3 × π × radius³',
    calc: v => 4 / 3 * PI * v.r ** 3, show: v => `4/3 × π × ${v.r}³`,
    svg: `<circle class="s" cx="140" cy="85" r="68"/><ellipse class="h" cx="140" cy="85" rx="68" ry="20"/><path class="m" d="M140 85h68"/><text x="174" y="80">radius</text>` },
  cone: { name: 'Cone', round: { r: '' }, fields: { height: 'Height' }, formula: '1/3 × π × radius² × height',
    calc: v => PI * v.r ** 2 * v.height / 3, show: v => `1/3 × π × ${v.r}² × ${v.height}`,
    svg: `<path class="s" d="M140 15L75 125a65 18 0 0 0 130 0z"/><path class="m" d="M140 15v110h65"/><text x="172" y="162">radius</text><text x="166" y="114">height</text>` },
  pyramid: { name: 'Pyramid', fields: { length: 'Base length', width: 'Base width', height: 'Height' }, formula: '1/3 × base length × base width × height',
    calc: v => v.length * v.width * v.height / 3, show: v => `1/3 × ${v.length} × ${v.width} × ${v.height}`,
    svg: `<path class="s" d="M140 15L60 135h110zM140 15l30 120 45-35z"/><path class="m" d="M60 135h110M170 135l45-35M140 15v102"/><text x="115" y="156">length</text><text x="217" y="128">width</text><text x="114" y="112">height</text>` },
  hemisphere: { name: 'Hemisphere', round: { r: '' }, fields: {}, formula: '2/3 × π × radius³',
    calc: v => 2 / 3 * PI * v.r ** 3, show: v => `2/3 × π × ${v.r}³`,
    svg: `<path class="s" d="M65 110a75 75 0 0 1 150 0a75 20 0 0 1-150 0z"/><path class="m" d="M140 110h75"/><text x="177" y="102">radius</text>` },
  capsule: { name: 'Capsule', round: { r: '' }, fields: { straight: 'Straight length' }, formula: 'π × radius² × straight length + 4/3 × π × radius³',
    calc: v => PI * v.r ** 2 * v.straight + 4 / 3 * PI * v.r ** 3, show: v => `π × ${v.r}² × ${v.straight} + 4/3 × π × ${v.r}³`,
    svg: `<path class="s" d="M80 45h110a38 38 0 0 1 0 76H80a38 38 0 0 1 0-76z"/><path class="h" d="M80 45v76M190 45v76"/><path class="m" d="M80 121h110M190 83h38"/><text x="135" y="143">straight length</text><text x="254" y="88">radius</text>` },
  prism: { name: 'Triangular prism', fields: { base: 'Triangle base', tri: 'Triangle height', length: 'Length' }, formula: '1/2 × triangle base × triangle height × length',
    calc: v => v.base * v.tri * v.length / 2, show: v => `1/2 × ${v.base} × ${v.tri} × ${v.length}`,
    svg: `<path class="s" d="M40 135h120L100 35zM160 135l70-30L170 5l-70 30z"/><path class="m" d="M40 135h120M160 135l70-30M100 35v100"/><text x="100" y="156">base</text><text x="217" y="137">length</text><text x="77" y="127">height</text>` },
  tube: { name: 'Tube or pipe', round: { R: 'Outer ', r: 'Inner ' }, fields: { height: 'Length or height' }, formula: 'π × (outer radius² − inner radius²) × length',
    calc: v => PI * (v.R ** 2 - v.r ** 2) * v.height, show: v => `π × (${v.R}² − ${v.r}²) × ${v.height}`,
    check: v => v.r < v.R ? '' : 'The inner size must be smaller than the outer size.',
    svg: `<path class="s" d="M85 45v85a55 18 0 0 0 110 0V45"/><ellipse class="s" cx="140" cy="45" rx="55" ry="18"/><ellipse class="s hole" cx="140" cy="45" rx="30" ry="9"/><path class="m" d="M140 45h55M140 45h-30M85 45v85"/><text x="190" y="19">outer</text><text x="104" y="19">inner</text><text x="54" y="94">length</text>` }
};
const START = { side: '2', length: '6', width: '3', height: '1', r: '2', R: '3', straight: '4', base: '4', tri: '3' };
const SYMBOL = { ft3: 'ft³', yd3: 'yd³', in3: 'in³', m3: 'm³', cm3: 'cm³', l: 'L', usgal: 'gal', ukgal: 'gal' };
const full = !!$('items'); // single-shape pages have no totals, bags or converter
let values = { ...START }, units = {}, items = [], latest = null;
const unitOf = k => units[k] || 'ft';
const tidy = n => +n.toPrecision(6);

function fmt(n) {
  const a = Math.abs(n);
  if (a >= 1e15 || (a && a < 1e-9)) return n.toExponential(3);
  return n.toLocaleString('en-US', a >= 1 ? { maximumFractionDigits: 2 } : { maximumSignificantDigits: 4 });
}
const rows = (m3, keys) => keys.map(k => `<tr><th scope="row">${VOLUMES[k][0]}</th><td>${m3 === null ? '–' : fmt(m3 / VOLUMES[k][1]) + ' ' + SYMBOL[k]}</td></tr>`).join('');
const shape = () => SHAPES[document.querySelector('[name=shape]:checked').value];
const positive = el => Number.isFinite(el.valueAsNumber) && el.valueAsNumber > 0;

const hasCalc = !!$('calc');
if (hasCalc) $('shapes').innerHTML = Object.entries(SHAPES).map(([id, s]) =>
  `<label><input type="radio" name="shape" value="${id}"${id === 'box' ? ' checked' : ''}><svg viewBox="30 0 220 160" aria-hidden="true">${s.svg}</svg>${s.name}</label>`).join('');

function buildInputs() {
  const s = shape(), fields = {};
  for (const [k, prefix] of Object.entries(s.round || {})) {
    const word = prefix + $('round').value;
    fields[k] = word[0].toUpperCase() + word.slice(1);
  }
  Object.assign(fields, s.fields);
  $('round-field').hidden = !s.round;
  $('inputs').innerHTML = Object.entries(fields).map(([k, label]) =>
    `<div class="row"><label for="in-${k}">${label}</label><div class="combo"><input id="in-${k}" data-key="${k}" type="number" inputmode="decimal" min="0" step="any" aria-describedby="message"><select id="unit-${k}" data-unit="${k}" aria-label="Unit for ${label.toLowerCase()}">${Object.keys(METERS).map(u => `<option${u === unitOf(k) ? ' selected' : ''}>${u}</option>`).join('')}</select></div></div>`).join('');
  for (const el of $('inputs').querySelectorAll('input')) el.value = values[el.dataset.key];
  const svg = $('drawing');
  svg.innerHTML = s.svg;
  svg.setAttribute('aria-label', `${s.name} with its measurements marked`);
  for (const label of svg.querySelectorAll('text')) { // tinted tag behind each label
    const b = label.getBBox(), tag = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
    for (const [k, v] of Object.entries({ x: b.x - 7, y: b.y - 2, width: b.width + 14, height: b.height + 4, rx: 9 })) tag.setAttribute(k, v);
    svg.querySelector('.m').before(tag);
  }
}

function update() {
  const s = shape(), fields = [...$('inputs').querySelectorAll('input')], v = {}, parts = [], steps = [`Volume = ${s.formula}`];
  const unit = unitOf(fields[0].dataset.key); // the answer uses the first field's unit
  let bad = '';
  for (const el of fields) {
    const k = el.dataset.key, label = el.labels[0].textContent, own = unitOf(k), ok = positive(el);
    el.setAttribute('aria-invalid', !ok);
    if (!ok && !bad) bad = `Enter a number above zero for ${label.toLowerCase()}.`;
    v[k] = el.valueAsNumber * (own === unit ? 1 : METERS[own] / METERS[unit]);
    if (ok && own !== unit) steps.push(`${label}: ${el.valueAsNumber} ${own} = ${tidy(v[k])} ${unit}`);
    parts.push(`${label.toLowerCase()} ${el.valueAsNumber} ${own}`);
  }
  if (!bad && s.check) bad = s.check(v);
  $('message').textContent = bad;
  $('copy').disabled = !!bad;
  if (full) $('add').disabled = !!bad;
  latest = null;
  $('result-label').textContent = 'Volume';
  if (!bad) {
    if (s.round && $('round').value === 'diameter') for (const [k, prefix] of Object.entries(s.round)) {
      steps.push(`${prefix ? `${prefix}radius` : 'Radius'} = ${tidy(v[k])} ÷ 2 = ${tidy(v[k] / 2)} ${unit}`);
      v[k] /= 2;
    }
    const base = s.calc(v), extra = +$('extra').value, total = base * (1 + extra / 100);
    steps.push(`${s.show(Object.fromEntries(Object.entries(v).map(([k, n]) => [k, tidy(n)])))} = ${fmt(base)} ${unit}³`);
    if (extra) {
      steps.push(`Add ${extra}% extra: ${fmt(base)} × ${1 + extra / 100} = ${fmt(total)} ${unit}³`);
      $('result-label').textContent = `Volume with ${extra}% extra`;
    }
    latest = { name: s.name, detail: `${parts.join(', ')}${extra ? `, plus ${extra}%` : ''}`, text: `${fmt(total)} ${unit}³`, m3: total * METERS[unit] ** 3 };
  } else steps.length = 1;
  $('big').textContent = latest ? latest.text : '–';
  $('table').innerHTML = rows(latest && latest.m3, Object.keys(VOLUMES).filter(k => k !== unit + '3'));
  $('steps').innerHTML = steps.map(t => `<li>${t}</li>`).join('');
  updateBags();
}

function updateItems() {
  $('items').innerHTML = items.map((it, i) =>
    `<li><span>${it.name}: ${fmt(it.m3 / VOLUMES.ft3[1])} ft³<small>${it.detail}</small></span><button type="button" class="btn" data-remove="${i}" aria-label="Remove ${it.name}">Remove</button></li>`).join('');
  $('empty').hidden = items.length > 0;
  $('total-area').hidden = !items.length;
  $('total').innerHTML = rows(items.reduce((sum, it) => sum + it.m3, 0), ['ft3', 'yd3', 'm3', 'l', 'usgal']);
  updateBags();
}

function updateBags() {
  if (!full) return;
  const m3 = items.length ? items.reduce((sum, it) => sum + it.m3, 0) : latest && latest.m3;
  const source = items.length ? 'your total' : 'the shape above';
  const price = $('price').valueAsNumber;
  if (!m3 || !positive($('bag'))) { $('bags').textContent = '–'; $('bags-note').textContent = m3 ? 'Enter a bag size above zero.' : 'Enter valid measurements above first.'; return; }
  const count = Math.ceil(m3 / ($('bag').valueAsNumber * VOLUMES[$('bag-unit').value][1]) - 1e-9);
  $('bags').textContent = `${fmt(count)} ${count === 1 ? 'bag' : 'bags'}` + (price > 0 ? `, costing ${(count * price).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}` : '');
  $('bags-note').textContent = `Based on ${source}, rounded up to whole bags.`;
}

function convert() {
  const n = $('amount').valueAsNumber, from = VOLUMES[$('from').value], to = VOLUMES[$('to').value];
  $('converted').textContent = Number.isFinite(n) && n >= 0
    ? `${fmt(n * from[1] / to[1])} ${to[0].replace(/^[CL]/, c => c.toLowerCase())}`
    : 'Enter a number of zero or more.';
}

const showResult = () => $('result').scrollIntoView({ block: 'nearest' });
if (hasCalc) {
$('calc').addEventListener('submit', e => {
  e.preventDefault();
  update();
  const wrong = $('inputs').querySelector('[aria-invalid=true]');
  if (wrong) wrong.focus(); else if (latest) { showResult(); $('status').textContent = `${latest.name}: ${latest.text}`; }
});
$('calc').addEventListener('input', e => {
  const { key, unit } = e.target.dataset;
  $('status').textContent = '';
  if (key) values[key] = e.target.value;
  if (unit) {
    const selects = [...$('inputs').querySelectorAll('select')], old = unitOf(unit);
    // Changing the first unit carries along any field that still matched it
    const change = e.target === selects[0] ? selects.filter(el => unitOf(el.dataset.unit) === old) : [e.target];
    for (const el of change) { units[el.dataset.unit] = e.target.value; el.value = e.target.value; }
  }
  if (e.target.name === 'shape' || e.target.id === 'round') buildInputs();
  update();
});
$('reset-button').addEventListener('click', () => {
  const picked = document.querySelector('[name=shape]:checked');
  $('calc').reset(); picked.checked = true; values = { ...START }; units = {};
  $('status').textContent = ''; buildInputs(); update();
});
for (const b of document.querySelectorAll('[data-try]')) b.addEventListener('click', () => {
  const { shape: name, extra = '0', ...numbers } = JSON.parse(b.dataset.try);
  document.querySelector(`[name=shape][value=${name}]`).checked = true;
  $('round').value = 'radius'; $('extra').value = extra; units = {};
  for (const [k, v] of Object.entries(numbers)) { values[k] = String(parseFloat(v)); if (/[a-z]/.test(v)) units[k] = v.replace(/[\d.]/g, ''); }
  buildInputs(); update();
  $('calculator').scrollIntoView();
  $('inputs').querySelector('input').focus({ preventScroll: true });
});
if (full) $('add').addEventListener('click', () => { if (latest) { items.push(latest); updateItems(); $('status').textContent = `${latest.name} added to your total below.`; } });
$('copy').addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(`${latest.name}: ${latest.text} (${fmt(latest.m3 / VOLUMES.l[1])} liters, ${fmt(latest.m3 / VOLUMES.usgal[1])} US gallons)`);
    $('status').textContent = 'Result copied.';
  } catch { $('status').textContent = "Your browser didn't allow copying. Select the result and copy it by hand."; }
});
if (full) {
$('items').addEventListener('click', e => { if (e.target.dataset.remove) { items.splice(+e.target.dataset.remove, 1); updateItems(); } });
$('clear').addEventListener('click', () => { items = []; updateItems(); });
for (const id of ['bag', 'bag-unit', 'price']) $(id).addEventListener('input', updateBags);
}

const wanted = new URLSearchParams(location.search).get('shape') || $('calc').dataset.shape;
if (Object.hasOwn(SHAPES, wanted || '')) document.querySelector(`[name=shape][value=${wanted}]`).checked = true;
buildInputs(); update();
if (full) updateItems();
}

if ($('converted')) {
const options = Object.entries(VOLUMES).map(([k, [name]]) => `<option value="${k}">${name}</option>`).join('');
$('from').innerHTML = $('to').innerHTML = options;
$('from').value = 'ft3'; $('to').value = 'l';
for (const id of ['amount', 'from', 'to']) $(id).addEventListener('input', convert);
$('swap').addEventListener('click', () => { [$('from').value, $('to').value] = [$('to').value, $('from').value]; convert(); });
convert();
}

if ($('settle-time')) $('settle-time').addEventListener('input', e => e.target.closest('.settle').style.setProperty('--t', e.target.value / 100));
