// Calculators for building materials: concrete, cement, sand, gravel, soil, excavation, slabs and footings.
// The page holds the inputs; this file reads them and fills in the answer, the table and the steps.
(() => {
  const form = document.getElementById('mat');
  if (!form) return;
  const $ = id => document.getElementById(id);
  const kind = form.dataset.calc;
  const M = { ft: .3048, in: .0254, yd: .9144, m: 1, cm: .01 };
  const FT3 = .3048 ** 3, YD3 = .9144 ** 3, LB = .45359237;
  const PI = Math.PI;

  const fmt = (x, d = 2) => {
    if (!isFinite(x)) return '–';
    const a = Math.abs(x);
    const places = a >= 100 ? 1 : a >= 1 ? d : a >= .01 ? 3 : 4;
    return x.toLocaleString('en-US', { maximumFractionDigits: places });
  };
  const whole = x => Math.ceil(x - 1e-9).toLocaleString('en-US');
  const bags = x => `${whole(x)} ${Math.ceil(x - 1e-9) === 1 ? 'bag' : 'bags'}`;
  const visible = el => !el.closest('[hidden]');
  const pick = id => { const el = $(id); return el ? el.value : ''; };

  // Rows marked data-show="name=value" appear only when that select has that value
  function toggle() {
    for (const row of form.querySelectorAll('[data-show]')) {
      const [k, v] = row.dataset.show.split('=');
      row.hidden = !v.split('|').includes(pick('f-' + k));
    }
    const svg = $('drawing');
    if (!svg) return;
    for (const g of svg.querySelectorAll('g[data-v]')) g.style.display = g.dataset.v.split('|').includes(pick('f-shape') || 'rect') ? '' : 'none';
    for (const t of svg.querySelectorAll('rect.tag')) t.remove();
    for (const label of svg.querySelectorAll('text')) { // tinted tag behind each visible label
      if (label.closest('g').style.display === 'none') continue;
      const b = label.getBBox(), tag = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
      for (const [k, v] of Object.entries({ x: b.x - 7, y: b.y - 2, width: b.width + 14, height: b.height + 4, rx: 9, class: 'tag' })) tag.setAttribute(k, v);
      label.before(tag);
    }
  }

  // Reads every visible length in the unit of the first one, so the steps stay in one unit
  function read() {
    const lens = [...form.querySelectorAll('input[data-len]')].filter(visible);
    const unit = $('u-' + lens[0].dataset.len).value, v = {}, steps = [];
    let bad = '';
    for (const el of [...form.querySelectorAll('input')].filter(visible)) {
      const ok = el.value !== '' && el.valueAsNumber > 0 && (!el.dataset.count || Number.isInteger(el.valueAsNumber));
      el.setAttribute('aria-invalid', !ok);
      const label = el.labels[0].textContent.toLowerCase();
      if (!ok && !bad) bad = el.dataset.count ? `Enter a whole number of 1 or more for ${label}.` : `Enter a number above zero for ${label}.`;
      if (el.dataset.len) {
        const own = $('u-' + el.dataset.len).value;
        v[el.dataset.len] = el.valueAsNumber * M[own] / M[unit];
        if (ok && own !== unit) steps.push(`${el.labels[0].textContent}: ${el.valueAsNumber} ${own} = ${fmt(v[el.dataset.len], 4)} ${unit}`);
      } else v[el.id.slice(2)] = el.valueAsNumber;
    }
    return { v, unit, steps, bad, metric: unit === 'm' || unit === 'cm' };
  }

  // Volume of the shape, in the unit of the first length cubed
  function shapeVolume(v, u) {
    const shape = pick('f-shape') || 'rect';
    if (shape === 'round') {
      const r = v.diameter / 2, h = v.height ?? v.depth, word = v.height === undefined ? 'depth' : 'height';
      return { vol: PI * r * r * h, line: `π × (${fmt(v.diameter, 4)} ÷ 2)² × ${fmt(h, 4)}`, formula: `π × (diameter ÷ 2)² × ${word}` };
    }
    if (shape === 'horiz') {
      const r = v.diameter / 2;
      return { vol: PI * r * r * v.tlen, line: `π × (${fmt(v.diameter, 4)} ÷ 2)² × ${fmt(v.tlen, 4)}`, formula: 'π × (diameter ÷ 2)² × length' };
    }
    return { vol: v.length * v.width * v.depth, line: `${fmt(v.length, 4)} × ${fmt(v.width, 4)} × ${fmt(v.depth, 4)}`, formula: `length × width × ${kind === 'tank' ? 'height' : 'depth'}` };
  }

  const volumeRows = m3 => [['Cubic feet', `${fmt(m3 / FT3)} ft³`], ['Cubic yards', `${fmt(m3 / YD3)} yd³`], ['Cubic meters', `${fmt(m3)} m³`]];
  const BAGS = [[40, .30], [60, .45], [80, .60]]; // pounds of premix and the cubic feet each bag makes
  const concreteRows = m3 => [...volumeRows(m3), ...BAGS.map(([lb, ft]) => [`${lb} lb bags of premix`, whole(m3 / FT3 / ft)]), ['Weight, at about 2,400 kg/m³', `${fmt(m3 * 2.4)} t (${fmt(m3 * 2400 / LB / 2000)} US tons)`]];
  const MIX = { m10: ['M10', 1, 3, 6], m15: ['M15', 1, 2, 4], m20: ['M20', 1, 1.5, 3], m25: ['M25', 1, 1, 2] };
  const SWELL = { sand: 12, earth: 25, clay: 35, rock: 50 };
  const TRUCK = { y5: [5 * YD3, '5 yd³'], y10: [10 * YD3, '10 yd³'], y14: [14 * YD3, '14 yd³'], m6: [6, '6 m³'], m10: [10, '10 m³'] };

  function update() {
    toggle();
    const { v, unit, steps, bad, metric } = read();
    $('message').textContent = bad;
    if (bad) { $('big').textContent = '–'; $('table').innerHTML = ''; $('steps').innerHTML = ''; return; }
    const u3 = `${unit}³`, toM3 = x => x * M[unit] ** 3;
    const { vol, line, formula } = shapeVolume(v, unit);
    steps.unshift(`Volume = ${formula}`);
    steps.push(`${line} = ${fmt(vol)} ${u3}`);
    let total = vol;
    const count = v.count || 1;
    if (count > 1) { total *= count; steps.push(`${fmt(vol)} ${u3} × ${count} = ${fmt(total)} ${u3}`); }
    const extra = Number(pick('f-extra')) || 0;
    if (extra) { steps.push(`Add ${extra}% extra: ${fmt(total)} × ${1 + extra / 100} = ${fmt(total * (1 + extra / 100))} ${u3}`); total *= 1 + extra / 100; }
    let m3 = toM3(total);
    if (unit !== 'm') steps.push(`${fmt(total)} ${u3} = ${fmt(m3, 4)} m³`);
    let big, rows;
    if (kind === 'tank') { // a tank lying down holds a curved slice of water when part full
      const f = Number(pick('f-fill')) / 100;
      if (f < 1) {
        let share = f;
        if (pick('f-shape') === 'horiz') { const h = 2 * f - 1; share = (Math.acos(-h) + h * Math.sqrt(1 - h * h)) / PI; }
        steps.push(`Filled to ${f * 100}% of the height = ${fmt(share * 100, 1)}% of the tank: ${fmt(m3, 4)} × ${fmt(share, 4)} = ${fmt(m3 * share, 4)} m³`);
        m3 *= share;
      }
      const L = m3 * 1000;
      steps.push(`${fmt(m3, 4)} m³ × 1,000 = ${fmt(L)} liters`);
      big = `${L >= 100 ? Math.round(L).toLocaleString('en-US') : fmt(L)} L`;
      rows = [['US gallons', `${fmt(L / 3.785411784)} US gal`], ['UK gallons', `${fmt(L / 4.54609)} UK gal`], ['Cubic meters', `${fmt(m3, 3)} m³`], ['Cubic feet', `${fmt(m3 / FT3)} ft³`], ['Weight of water', `${fmt(L)} kg`]];
    }
    const mainVol = metric ? `${fmt(m3)} m³` : `${fmt(m3 / YD3)} yd³`;

    if (kind === 'concrete' || kind === 'slab' || kind === 'footing') {
      big = mainVol;
      rows = concreteRows(m3);
      steps.push(`80 lb bags: ${fmt(m3 / FT3)} ft³ ÷ 0.60 ft³ per bag = ${bags(m3 / FT3 / .6)}`);
    } else if (kind === 'cement') {
      const [name, c, s, a] = MIX[pick('f-mix')], sum = c + s + a, dry = m3 * 1.54;
      const cem = dry * c / sum, kg = cem * 1440;
      steps.push(`Dry materials = ${fmt(m3, 4)} m³ × 1.54 = ${fmt(dry, 4)} m³`);
      steps.push(`${name} mix is ${c} : ${s} : ${a}, so the parts add up to ${sum}`);
      steps.push(`Cement = ${fmt(dry, 4)} × ${c}/${sum} = ${fmt(cem, 4)} m³ × 1,440 kg/m³ = ${fmt(kg, 1)} kg`);
      steps.push(`50 kg bags = ${fmt(kg, 1)} ÷ 50 = ${bags(kg / 50)}`);
      big = bags(kg / 50);
      rows = [['Concrete', metric ? `${fmt(m3)} m³` : `${fmt(m3 / FT3)} ft³`], ['Cement, 50 kg bags', whole(kg / 50)], ['Cement, 94 lb bags', whole(kg / LB / 94)], ['Cement weight', `${fmt(kg, 1)} kg`],
        ['Sand', `${fmt(dry * s / sum)} m³ (${fmt(dry * s / sum / FT3)} ft³)`], ['Gravel or crushed stone', `${fmt(dry * a / sum)} m³ (${fmt(dry * a / sum / FT3)} ft³)`]];
    } else if (kind === 'sand' || kind === 'gravel') {
      const rho = Number(pick('f-density')), kg = m3 * rho;
      steps.push(`Weight = ${fmt(m3, 4)} m³ × ${rho.toLocaleString('en-US')} kg/m³ = ${fmt(kg, 0)} kg`);
      big = mainVol;
      rows = [...volumeRows(m3), ['Weight in metric tonnes', `${fmt(kg / 1000)} t`], ['Weight in US tons', `${fmt(kg / LB / 2000)} tons`], ['50 lb bags', whole(kg / LB / 50)]];
    } else if (kind === 'soil') {
      big = metric ? `${fmt(m3 * 1000, 0)} L` : `${fmt(m3 / FT3)} ft³`;
      rows = [...volumeRows(m3), ['Liters', `${fmt(m3 * 1000, 0)} L`], ['1 cu ft bags', whole(m3 / FT3)], ['1.5 cu ft bags', whole(m3 / FT3 / 1.5)], ['2 cu ft bags', whole(m3 / FT3 / 2)], ['50 L bags', whole(m3 * 20)]];
      steps.push(`2 cu ft bags: ${fmt(m3 / FT3)} ÷ 2 = ${bags(m3 / FT3 / 2)}`);
    } else if (kind === 'excavation') {
      const sw = SWELL[pick('f-soil')], loose = m3 * (1 + sw / 100), [cap, capName] = TRUCK[pick('f-truck')];
      steps.push(`Loose soil = ${fmt(m3, 4)} m³ × ${1 + sw / 100} (${sw}% swell) = ${fmt(loose, 4)} m³`);
      steps.push(`Truck loads = ${fmt(loose, 4)} m³ ÷ ${fmt(cap, 3)} m³ (${capName}) = ${whole(loose / cap)}`);
      big = mainVol;
      rows = [['In the ground', metric ? `${fmt(m3)} m³` : `${fmt(m3 / YD3)} yd³`], ['Loose, after digging', metric ? `${fmt(loose)} m³` : `${fmt(loose / YD3)} yd³`], ['Loose, in cubic feet', `${fmt(loose / FT3)} ft³`], [`Truck loads (${capName})`, whole(loose / cap)]];
    }
    $('big').textContent = big;
    $('table').innerHTML = rows.map(([a, b]) => `<tr><th scope="row">${a}</th><td>${b}</td></tr>`).join('');
    $('steps').innerHTML = steps.map(t => `<li>${t}</li>`).join('');
  }

  const start = new Map([...form.elements].filter(el => el.id).map(el => [el, el.value]));
  form.addEventListener('input', update);
  form.addEventListener('change', update);
  form.addEventListener('submit', e => { e.preventDefault(); update(); $('status').textContent = 'Updated.'; });
  $('reset-button').addEventListener('click', () => { for (const [el, val] of start) el.value = val; update(); $('status').textContent = 'Back to the example values.'; });
  $('copy').addEventListener('click', () => {
    const text = `${$('result-label').textContent}: ${$('big').textContent}`;
    navigator.clipboard?.writeText(text).then(() => { $('status').textContent = 'Copied.'; }, () => { $('status').textContent = 'Could not copy. Select the answer and copy it yourself.'; });
  });
  update();
})();
