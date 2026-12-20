// The fish tank ("Volume, area, capacity and weight") and the garden bed ("Why materials settle")
(() => {
  const $ = id => document.getElementById(id);
  if (!$('tank')) return;
  const f = n => (+n).toFixed(1), P = pts => `M${pts.map(p => p.map(f).join(' ')).join('L')}z`;
  const press = (list, on) => list.forEach(b => b.setAttribute('aria-pressed', b === on));
  const spread = (i, k) => (i * k + .37) % 1; // even scatter without random numbers

  const narrow = matchMedia('(max-width: 60rem)');

  /* Fish tank: 100 px to the foot, 4 x 1.5 x 2 ft */
  const L = 125, B = 322, dx = 96, dy = -58, H = 200, W = 400;
  const FILLS = {
    water: { name: 'water', kg: 1, front: '#4fb4d8', side: '#3796bb', top: '#a5e0f2' },
    soil: { name: 'soil', kg: 1.3, front: '#7a4a27', side: '#5c3519', top: '#96602f', dots: ['#a77446', '#4b2b14'] },
    gravel: { name: 'gravel', kg: 1.6, front: '#9c958e', side: '#7d766f', top: '#bdb6ae', dots: ['#d6d0c9', '#6d665f'] },
    concrete: { name: 'concrete', kg: 2.4, front: '#b5b0aa', side: '#938d87', top: '#d0cbc5' }
  };
  let fill = 'water', way = 'volume';
  const ways = [...document.querySelectorAll('[data-way]')], fills = [...document.querySelectorAll('[data-fill]')];
  const num = (k, part, text) => { document.querySelector(`[data-way=${k}] .ways-${part}`).textContent = text; };
  const tidy = n => String(Math.round(n * 10) / 10);

  function fish(x, y, s, c, flip) {
    return `<g transform="translate(${x} ${y}) scale(${flip ? -s : s} ${s})"><g class="fish"><path d="M-26 0l-20-13q5 13 0 26z" fill="${c[1]}"/><path d="M-4-14q8-13 20-10l-4 12z" fill="${c[1]}"/><ellipse rx="30" ry="16" fill="${c[0]}"/><path d="M2-15.500q9 15 0 31l-9 0q8-16 0-31z" fill="#fff" opacity=".9"/><circle cx="17" cy="-4" r="4" fill="#fff"/><circle cx="18" cy="-4" r="2.200" fill="#14142b"/></g></g>`;
  }
  function drawTank() {
    const l = $('tank-level').value / 100, m = FILLS[fill], h = H * l, y = B - h, on = k => way === k;
    const q = (x, z, up) => [L + x * 100 + z / 1.5 * dx, B + z / 1.5 * dy - up * 100]; // feet: along, back, up
    const floor = [q(0, 0, 0), q(4, 0, 0), q(4, 1.5, 0), q(0, 1.5, 0)], d = 2 * l;
    let s = '<ellipse cx="370" cy="424" rx="280" ry="14" fill="#14142b" opacity=".13"/>';
    // Scale
    s += `<path d="M92 340h470l-12 68q-2 12-14 12H118q-12 0-14-12z" fill="#e0600d"/><path d="M562 340l82-44-14 64-80 58z" fill="#a33b00"/><path d="${P([[78, 340], [576, 340], [658, 288], [160, 288]])}" fill="#ffb474"/><path d="M78 340h498v9H78z" fill="#c24f08"/><path d="M576 340l82-52v9l-82 52z" fill="#8a3200"/>`;
    s += `<rect x="227" y="357" width="200" height="52" rx="11" fill="#23150c" ${on('weight') ? 'stroke="#fff" stroke-width="5"' : ''}/><text x="327" y="395" style="fill:${on('weight') ? '#ffd257' : '#ffd9b8'}" font-size="34">${Math.round(339.8 * l * m.kg)} kg</text>`;
    // Back of the glass, then the contents
    s += `<path d="${P([q(0, 1.5, 0), q(4, 1.5, 0), q(4, 1.5, 2), q(0, 1.5, 2)])}" fill="#fff" opacity=".28"/><path d="${P(floor)}" fill="#fff" opacity=".5"/>`;
    if (l) {
      const a = fill === 'water' ? .72 : 1, o = on('area') ? .35 : a;
      s += `<g opacity="${o}"><path d="${P([q(0, 0, 0), q(4, 0, 0), q(4, 0, d), q(0, 0, d)])}" fill="${m.front}"/><path d="${P([q(4, 0, 0), q(4, 1.5, 0), q(4, 1.5, d), q(4, 0, d)])}" fill="${m.side}"/><path d="${P([q(0, 0, d), q(4, 0, d), q(4, 1.5, d), q(0, 1.5, d)])}" fill="${m.top}"/>`;
      if (m.dots) for (let i = 0; i < 170 * l; i++) { const r = fill === 'gravel' ? 5 + (i % 4) * 1.6 : 2 + i % 3, X = L + r + spread(i, .7549) * (W - 2 * r), Y = y + r + spread(i, .5698) * Math.max(0, h - 2 * r); if (h > 2 * r) s += `<ellipse cx="${f(X)}" cy="${f(Y)}" rx="${f(r)}" ry="${f(r * .8)}" fill="${m.dots[i % 2]}"/>`; }
      if (m.dots) for (let i = 0; i < 46; i++) { const p = q(.12 + spread(i, .7549) * 3.76, .1 + spread(i, .5698) * 1.3, d), r = fill === 'gravel' ? 5 : 2.5; s += `<ellipse cx="${f(p[0])}" cy="${f(p[1])}" rx="${r}" ry="${f(r * .6)}" fill="${m.dots[i % 2]}"/>`; }
      s += '</g>';
      if (fill === 'water' && h > 60) {
        s += `<g fill="none" stroke="#2f7d4a" stroke-width="7" stroke-linecap="round"><path d="M165 ${B - 3}q-13-${f(h * .18)} 0-${f(h * .34)}t0-${f(h * .3)}"/><path d="M184 ${B - 3}q12-${f(h * .13)} 0-${f(h * .25)}t0-${f(h * .2)}" stroke="#46a064"/><path d="M490 ${B - 3}q12-${f(h * .16)} 0-${f(h * .3)}t0-${f(h * .24)}"/></g>`;
        s += fish(290, B - h * .62, Math.min(1.1, h / 150), ['#f58a35', '#d0560a']) + (h > 110 ? fish(410, B - h * .3, .8, ['#ffc94d', '#e39a1b'], true) : '');
        s += `<g fill="none" stroke="#fff" stroke-width="2" opacity=".8"><circle cx="345" cy="${f(y + h * .2)}" r="5"/><circle cx="356" cy="${f(y + h * .1)}" r="3.500"/><circle cx="450" cy="${f(y + h * .32)}" r="4"/></g>`;
      }
    }
    // What the chosen measurement looks at
    let mark = '';
    if (on('area')) mark = `<path d="${P(floor)}" fill="#f58a35" opacity=".92"/><path d="${P(floor)}M${[1, 2, 3].map(i => `${q(i, 0, 0).map(f).join(' ')}L${q(i, 1.5, 0).map(f).join(' ')}`).join('M')}M${q(0, 1, 0).map(f).join(' ')}L${q(4, 1, 0).map(f).join(' ')}" fill="none" stroke="#fff" stroke-width="3"/><path d="${P(floor)}" fill="none" stroke="#b84300" stroke-width="5"/>`;
    if (on('volume') && l) {
      let g = ''; const a = (p, r) => { g += `M${p.map(f).join(' ')}L${r.map(f).join(' ')}`; };
      for (let i = 1; i < 4; i++) { a(q(i, 0, 0), q(i, 0, d)); a(q(i, 0, d), q(i, 1.5, d)); }
      a(q(4, 1, 0), q(4, 1, d)); a(q(0, 1, d), q(4, 1, d)); if (d > 1) { a(q(0, 0, 1), q(4, 0, 1)); a(q(4, 0, 1), q(4, 1.5, 1)); }
      mark = `<path d="${g}" stroke="#fff" stroke-width="2.500" fill="none"/><path d="${P([q(0, 0, 0), q(4, 0, 0), q(4, 1.5, 0), q(4, 1.5, d), q(0, 1.5, d), q(0, 0, d)])}" fill="none" stroke="#b84300" stroke-width="6" stroke-linejoin="round"/>`;
    }
    const rim = [q(0, 0, 2), q(4, 0, 2), q(4, 1.5, 2), q(0, 1.5, 2)];
    s += `<path d="${P([q(0, 0, 0), q(4, 0, 0), q(4, 0, 2), q(0, 0, 2)])}M${q(4, 0, 0).map(f).join(' ')}L${q(4, 1.5, 0).map(f).join(' ')}L${q(4, 1.5, 2).map(f).join(' ')}" fill="none" stroke="#35525f" stroke-width="3.500" stroke-linejoin="round"/><path d="${P(rim)}" fill="none" stroke="${on('capacity') ? '#b84300' : '#35525f'}" stroke-width="${on('capacity') ? 8 : 5}" stroke-linejoin="round"/><path d="M${L + 22} ${B - 180}v110M${L + 36} ${B - 180}v52" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".55"/>`;
    s += mark;
    if (on('capacity')) s += `<rect x="255" y="20" width="232" height="36" rx="18" fill="#b84300"/><text x="371" y="45" style="fill:#fff" font-size="20">holds 340 liters, full</text>`;
    s += `<g font-size="${narrow.matches ? 30 : 21}"><text x="66" y="${B - 92}">2 ft</text><text x="666" y="${B - 112}">1.5 ft</text>${on('capacity') ? '' : '<text x="420" y="50">4 ft</text>'}</g>`;
    $('tank').innerHTML = s;
    // The four numbers
    const kg = Math.round(339.8 * l * m.kg);
    num('volume', 'num', `${tidy(12 * l)} ft³`); num('volume', 'how', `6 ft² × ${tidy(d)} ft deep`);
    num('weight', 'num', `${kg} kg`); num('weight', 'how', `${Math.round(339.8 * l)} liters × ${fill === 'water' ? '' : 'about '}${m.kg} kg each`);
    $('tank-note').textContent = !l ? 'Empty. The floor area and the capacity have not changed, but there is nothing to weigh.'
      : fill === 'water' ? (l === 1 ? 'Full to the top, so the volume of water matches the capacity.' : 'Less water means less volume and less weight. The capacity is still 340 liters.')
      : l === 1 ? `Same volume as a full tank of water, but ${m.name} weighs ${kg - 340} kg more.` : `The tank still holds 340 liters. Only the volume and weight of the ${m.name} changed.`;
  }
  const pickWay = k => { way = k; ways.forEach(d => { const on = d.dataset.way === k; d.classList.toggle('on', on); d.querySelector('button').setAttribute('aria-pressed', on); }); drawTank(); };
  ways.forEach(d => d.querySelector('button').addEventListener('click', () => pickWay(d.dataset.way)));
  fills.forEach(b => b.addEventListener('click', () => { fill = b.dataset.fill; press(fills, b); drawTank(); }));
  $('tank-level').addEventListener('input', drawTank);
  pickWay('volume');

  /* Garden bed: 12 in deep, drawn at 12 px to the inch. This soil sinks to about 91% of its loose height */
  let heap = 0, frame = 0;
  const heaps = [...document.querySelectorAll('[data-heap]')], time = $('settle-time'), still = matchMedia('(prefers-reduced-motion: reduce)');
  const X1 = 322, X2 = 798, RIM = 196, BOT = 340;
  function drawBed() {
    const t = time.value / 100, sink = 1 - (1 - t) ** 1.8, full = heap ? 13.2 : 12, deep = full * (1 - sink * .0909), off = deep - 12;
    const edge = BOT - Math.min(deep, 11.9) * 12, crown = BOT - deep * 12 - (BOT - deep * 12 < edge - 1 ? (edge - (BOT - deep * 12)) * .5 : 0);
    const top = x => { const u = (x - X1) / (X2 - X1) * 2 - 1; return crown + (edge - crown) * u ** 4; };
    const rain = t > .12 && t < .5, can = t >= .5 && t < .85, sun = !rain;
    let s = `<defs><linearGradient id="sg" x2="0" y2="1"><stop stop-color="#85532c"/><stop offset="1" stop-color="#4a2a13"/></linearGradient></defs>`;
    // Background
    s += sun ? '<circle cx="705" cy="62" r="30" fill="#ffc94d"/><circle cx="705" cy="62" r="42" fill="#ffc94d" opacity=".3"/>' : '';
    s += '<path d="M0 262q150-70 320-34t330-6 470 6v60H0z" fill="var(--grass)" opacity=".55"/>';
    s += '<g><path d="M104 150h12v120h-12z" fill="#8a5a33"/><circle cx="110" cy="122" r="52" fill="#6f9e3c"/><circle cx="74" cy="148" r="34" fill="#7fb046"/><circle cx="146" cy="150" r="36" fill="#5f8c31"/><g fill="#e0600d"><circle cx="92" cy="120" r="7"/><circle cx="130" cy="106" r="7"/><circle cx="142" cy="154" r="7"/><circle cx="70" cy="156" r="7"/></g></g>';
    s += '<path d="M905 190l85-62 85 62v86H905z" fill="#f3dfc9"/><path d="M890 196l100-74 100 74-9 11-91-66-91 66z" fill="#b84300"/><path d="M966 214h48v62h-48z" fill="#8a4f25"/><circle cx="1005" cy="247" r="3.500" fill="#ffd257"/>';
    s += '<g fill="#fff" stroke="#d8c8b6" stroke-width="1.500">' + [190, 216, 242, 268, 842, 868].map(x => `<path d="M${x} 276v-56l9-10 9 10v56z"/>`).join('') + '</g><path d="M184 236h108M836 236h56" stroke="#fff" stroke-width="7"/>';
    s += `<path d="M0 272h1120v128H0z" fill="var(--earth)"/><path d="M0 268h${X1 - 22}v16H0zM${X2 + 22} 268H1120v16H${X2 + 22}z" fill="var(--grass)"/>`;
    for (let i = 0; i < 40; i++) { const x = spread(i, .7549) * 1120; if (x < X1 - 34 || x > X2 + 34) s += `<ellipse cx="${f(x)}" cy="${f(300 + spread(i, .5698) * 88)}" rx="${4 + i % 5}" ry="${3 + i % 3}" fill="#fff" opacity=".16"/>`; }
    if (rain) {
      s += '<g fill="#8fa3b3"><circle cx="480" cy="52" r="26"/><circle cx="516" cy="38" r="34"/><circle cx="556" cy="48" r="29"/><rect x="460" y="48" width="122" height="30" rx="15"/></g><g fill="#a5b6c4"><circle cx="636" cy="58" r="20"/><circle cx="664" cy="46" r="26"/><circle cx="692" cy="58" r="20"/><rect x="620" y="54" width="90" height="24" rx="12"/></g><g stroke="#3d9ac0" stroke-width="3.500" stroke-linecap="round">';
      for (let i = 0; i < 30; i++) { const x = 440 + spread(i, .7549) * 290, y = 90 + ((spread(i, .5698) + t * 9) % 1) * 84; s += `<path d="M${f(x)} ${f(y)}l-4 13"/>`; }
      s += '</g>';
    }
    // Soil, with air pockets that close up as it settles
    let line = `M${X1} ${BOT}V${f(edge)}`;
    for (let i = 1; i <= 24; i++) { const x = X1 + (X2 - X1) * i / 24; line += `L${f(x)} ${f(top(x))}`; }
    s += `<path d="${line}V${BOT}z" fill="url(#sg)"/>`;
    for (let i = 0; i < 230; i++) { const x = X1 + 8 + spread(i, .7549) * (X2 - X1 - 16), v = spread(i, .5698), r = 2 + i % 4; s += `<ellipse cx="${f(x)}" cy="${f(BOT - 6 - v * (BOT - top(x) - 14))}" rx="${r}" ry="${f(r * .75)}" fill="${['#a8733f', '#3d210e', '#6b3f1f'][i % 3]}"/>`; }
    for (let i = 0; i < 64; i++) { const x = X1 + 16 + spread(i, .6180) * (X2 - X1 - 32), v = spread(i, .4142), r = (5 + i % 4 * 1.8) * (1 - sink * .8); s += `<ellipse cx="${f(x)}" cy="${f(BOT - 12 - v * (BOT - top(x) - 28))}" rx="${f(r * 1.2)}" ry="${f(r)}" fill="#f2dfc8" opacity=".92"/>`; }
    // Plants grow while the level drops
    for (let i = 0; i < 5; i++) {
      const x = X1 + 42 + i * 62, y = top(x) + 2, g = .28 + t * .72, h = 58 * g;
      s += `<g transform="translate(${f(x)} ${f(y)}) scale(${f(1)})"><path d="M0 0q${i % 2 ? 4 : -4}-${f(h / 2)} 0-${f(h)}" stroke="#4c8a2b" stroke-width="4" fill="none"/>` + [[.35, -1], [.5, 1], [.72, -1], [.86, 1], [1, 0]].map(([k, d]) => `<ellipse cx="${f(d * 11 * g)}" cy="${f(-h * k - (d ? 0 : 5))}" rx="${f(12 * g)}" ry="${f(6 * g)}" transform="rotate(${d * -24} ${f(d * 11 * g)} ${f(-h * k)})" fill="${d > 0 ? '#79b648' : '#5c9c33'}"/>`).join('') + (t > .8 ? `<circle cx="${i % 2 ? 12 : -12}" cy="${f(-h * .42)}" r="6" fill="#e0600d"/>` : '') + '</g>';
    }
    if (can) s += '<g transform="translate(548 70) rotate(-24)"><path d="M0 0h58l-5 48H5z" fill="#e0600d"/><path d="M2 38L-46 4l5-7L4 18z" fill="#b84300"/><path d="M-54 6l14-18 6 5-14 18z" fill="#b84300"/><path d="M52 4q30 6 2 38" fill="none" stroke="#b84300" stroke-width="7"/><ellipse cx="29" cy="0" rx="29" ry="6" fill="#ffb474"/></g><g stroke="#3d9ac0" stroke-width="3.500" stroke-linecap="round"><path transform="translate(-152 -22)" d="M652 128l-6 16M644 120l-10 20M660 134l-3 18M636 146l-5 14M648 154l-4 14"/></g>';
    // Boards and the line it was filled to
    s += `<path d="M${X1 - 24} ${RIM}h24v${BOT - RIM + 10}h-24zM${X2} ${RIM}h24v${BOT - RIM + 10}h-24z" fill="#d98f55"/><path d="M${X1 - 24} ${RIM + 48}h24M${X1 - 24} ${RIM + 98}h24M${X2} ${RIM + 48}h24M${X2} ${RIM + 98}h24" stroke="#8a4a1d" stroke-width="3"/><path d="M${X1 - 24} ${RIM}h24M${X2} ${RIM}h24" stroke="#f7cfa5" stroke-width="5"/>`;
    s += `<path d="M${X1} ${RIM}h${X2 - X1}" stroke="#b84300" stroke-width="3.500" stroke-dasharray="10 7"/><rect x="${X2 - 168}" y="${RIM - 33}" width="158" height="26" rx="13" fill="#b84300"/><text x="${X2 - 89}" y="${RIM - 14}" style="fill:#fff" font-size="16">edge of the bed</text>`;
    $('bed-scene').innerHTML = s;
    const a = Math.abs(off) < .06 ? 'Level with the edge' : `${Math.abs(off).toFixed(1)} in ${off > 0 ? 'above' : 'below'} the edge`;
    $('bed-read').textContent = a;
    $('bed-note').textContent = t < .05 ? 'Day 1. The soil is loose and full of air pockets.' : rain ? 'Rain washes fine soil into the air pockets.' : can ? 'Watering pushes out more of the air.' : t < .5 ? 'The first days. It already starts to sink.'
      : heap ? 'The extra 10% has settled, and the bed is full.' : 'This soil sank by about 9%. Yours may sink more or less.';
    time.setAttribute('aria-valuetext', a);
  }
  time.addEventListener('input', () => { cancelAnimationFrame(frame); drawBed(); });
  heaps.forEach(b => b.addEventListener('click', () => {
    heap = +b.dataset.heap; press(heaps, b); cancelAnimationFrame(frame);
    if (still.matches) { time.value = 100; return drawBed(); }
    const start = performance.now(); time.value = 0; drawBed();
    frame = requestAnimationFrame(function tick(at) { const p = Math.min(1, Math.max(0, (at - start - 500) / 3500)); time.value = p * 100; drawBed(); if (p < 1) frame = requestAnimationFrame(tick); });
  }));
  const crop = () => $('bed-scene').setAttribute('viewBox', narrow.matches ? '270 0 580 400' : '0 0 1120 400');
  narrow.addEventListener('change', () => { crop(); drawTank(); }); crop(); drawBed();

  /* Sealed tank: the rise is drawn larger than life so it can be seen */
  function drawWet() {
    const t = $('wet-heat').value / 100, y = 78 - t * 42;
    $('wet').innerHTML = `<ellipse cx="180" cy="178" rx="150" ry="9" fill="#14142b" opacity=".12"/><path d="M78 150h22v26H78zM258 150h22v26h-22z" fill="#6b7480"/><clipPath id="wc"><rect x="36" y="30" width="286" height="132" rx="60"/></clipPath><rect x="36" y="30" width="286" height="132" rx="60" fill="var(--raised)"/><g clip-path="url(#wc)"><path d="M36 ${f(y)}q36-9 72 0t72 0 72 0 72 0V170H36z" fill="#4fb4d8"/><path d="M36 78h286" stroke="#fff" stroke-width="2.500" stroke-dasharray="7 6"/></g><rect x="36" y="30" width="286" height="132" rx="60" fill="none" stroke="#6b7480" stroke-width="7"/><path d="M160 12h38v18h-38z" fill="#6b7480"/><rect x="150" y="6" width="58" height="11" rx="5" fill="#4d5560"/><path d="M62 70q8-18 28-22" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none" opacity=".7"/><rect x="368" y="14" width="22" height="126" rx="11" fill="var(--raised)" stroke="#6b7480" stroke-width="4"/><circle cx="379" cy="152" r="20" fill="#d8341f" stroke="#6b7480" stroke-width="4"/><path d="M379 150V${f(120 - t * 92)}" stroke="#d8341f" stroke-width="10" stroke-linecap="round"/>`;
    $('wet-note').textContent = t < .15 ? 'Cold, with the liquid at the dashed line.' : t < .85 ? 'Warmer, so the level rises into the space you left.' : 'Hot, with almost no space left. The rise is drawn bigger than in real life.';
  }
  $('wet-heat').addEventListener('input', drawWet); drawWet();
})();
