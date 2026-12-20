// The "How to measure properly" scene. Each scene draws itself for a tape position t, from 0 to 1
(() => {
  const $ = id => document.getElementById(id), stage = $('stage');
  if (!stage) return;
  const items = [...document.querySelectorAll('.bench li')], slider = $('tape');
  const mix = (a, b, t) => a + (b - a) * t, r1 = n => String(Math.round(n * 10) / 10), inch = n => `${r1(n)} in`;

  // A tape between two points that reads `len` inches
  function tape(x1, y1, x2, y2, len) {
    const L = Math.hypot(x2 - x1, y2 - y1), px = L / len, step = [1, 2, 3, 4, 6].find(s => s * px >= 34) || 6;
    let ticks = '', nums = '';
    for (let i = 1; i < len - .3; i++) {
      ticks += `M${(i * px).toFixed(1)}-15v${i % step ? 7 : 11}`;
      if (i % step === 0 && L - i * px > 13) nums += `<text x="${(i * px).toFixed(1)}" y="12">${i}</text>`;
    }
    return `<g transform="translate(${x1.toFixed(1)} ${y1.toFixed(1)}) rotate(${(Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI).toFixed(2)})"><rect y="-12" width="${L.toFixed(1)}" height="30" rx="2" fill="#4a1f0030"/><rect y="-15" width="${L.toFixed(1)}" height="30" fill="url(#tp)"/><path d="${ticks}" stroke="#2b1a10" stroke-width="1.6"/>${nums}<path d="M0-19v38M${L.toFixed(1)}-19v38" stroke="#5d6570" stroke-width="6" stroke-linecap="round"/></g>`;
  }
  const floor = (x, y, rx, ry) => `<ellipse class="floor" cx="${x}" cy="${y}" rx="${rx}" ry="${ry}"/>`;
  const grad = (id, stops, dir = 'x2="1" y2="0"') => `<linearGradient id="${id}" x1="0" y1="0" ${dir}>${stops.map(([o, c]) => `<stop offset="${o}" stop-color="${c}"/>`).join('')}</linearGradient>`;
  const down = 'x2="0" y2="1"';
  const defs = `<defs>${grad('tp', [[0, '#ffd75e'], [.55, '#f7bf2b'], [1, '#e2a311']], down)}${grad('wd', [[0, '#d98f55'], [1, '#b9682f']], down)}${grad('rd', [[0, '#8f5227'], [.3, '#c47c43'], [.62, '#b06a35'], [1, '#6d3b19']])}${grad('bx', [[0, '#f58a35'], [1, '#d0560a']], down)}${grad('sl', [[0, '#8a5730'], [1, '#54311a']], down)}${grad('wt', [[0, '#9ddcf0'], [1, '#4ba7c8']], down)}${grad('sn', [[0, '#f2cf94'], [.5, '#e0b06a'], [1, '#b07c3a']])}</defs>`;

  const scenes = [
    { alt: 'A wooden planter seen from above its front edge, with a tape across the opening', of: 'across the planter', ends: ['Outer edges', 'Inner walls'], from: 0, to: 1,
      draw(t) {
        // The rim is 24 in wide outside and 20 in wide inside, with the tape halfway back
        const px = 340 / 24, a = mix(150, 150 + 2 * px, t), b = mix(490, 490 - 2 * px, t);
        return floor(320, 352, 235, 18) + '<path d="M130 190h380l-14 160H144z" fill="url(#wd)"/><path d="M134 232h372M139 284h362" stroke="#8a4a1d" stroke-width="3"/><path d="M160 208q60 9 120 0t130 2M170 258q80-9 150 1t150-2M165 316q70 9 140 0t160 2" fill="none" stroke="#8a4a1d" stroke-opacity=".4" stroke-width="2"/>' +
          '<path d="M170 100h300l40 90H130z" fill="#eab07c"/><path d="M196.500 112h247l34 64h-315z" fill="#6f3a15"/><path d="M196.500 112h247l12 22h-271z" fill="#9b5524"/><path d="M184.500 134h271l22 42h-315z" fill="url(#sl)"/><path d="M130 190h380" stroke="#f7cfa5" stroke-width="3"/>' +
          tape(a, 145, b, 145, mix(24, 20, t));
      },
      read: t => [mix(24, 20, t), t > .98 ? 'Right. This is the space the soil will fill.' : `${inch(mix(4, 0, t))} too wide. The walls are included.`] },
    { alt: 'A storage box with a lid and two handles, with a tape held above it', of: 'across the box', ends: ['Box only', 'Handle to handle'], from: 0, to: 1,
      draw(t) {
        const px = 14, w = mix(20, 26, t) * px / 2, y = mix(330, 178, t);
        return floor(320, 354, 220, 16) + '<path d="M186 222h-38v62h38M454 222h38v62h-38" fill="none" stroke="#7a3308" stroke-width="20" stroke-linejoin="round"/><path d="M186 219h-41M454 219h41" stroke="#a34b12" stroke-width="6"/>' +
          '<path d="M180 170h280v182H180z" fill="url(#bx)"/><path d="M204 206h232v118H204z" fill="none" stroke="#a84306" stroke-width="3" opacity=".6"/><path d="M196 110h248l30 34H166z" fill="#ffb474"/><path d="M166 144h308v30H166z" fill="#c24f08"/><path d="M180 174h280v9H180z" fill="#7a2f0055"/>' +
          `<path class="lead-line" d="M${320 - w} 72V${y}M${320 + w} 72V${y}"/>` + tape(320 - w, 64, 320 + w, 64, w * 2 / px);
      },
      read: t => [mix(20, 26, t), t > .98 ? 'Right. This is the gap it needs to fit through.' : `${inch(mix(6, 0, t))} too small. It would get stuck on the handles.`] },
    { alt: 'A round wooden lid seen from above, with a tape across it', of: 'across the circle', ends: ['Top edge', 'Bottom edge'], from: .12, to: .5,
      draw(t) {
        const R = 150, d = mix(-126, 126, t), h = Math.sqrt(R * R - d * d);
        return '<circle cx="324" cy="214" r="153" fill="#6b35102e"/><circle cx="320" cy="206" r="150" fill="url(#wd)"/><g fill="none" stroke="#8a4a1d" stroke-width="3"><path d="M220 94v224M270 65v282M320 56v300M370 65v282M420 94v224"/><circle cx="320" cy="206" r="148"/></g><path d="M240 130v60M296 230v80M344 90v70M394 220v90" stroke="#8a4a1d" stroke-opacity=".45" stroke-width="2"/><path class="lead-line" style="stroke:#fff" d="M170 206h300"/>' + tape(320 - h, 206 + d, 320 + h, 206 + d, h * 24 / R / 1);
      },
      read: t => { const d = mix(-126, 126, t), v = 2 * Math.sqrt(150 * 150 - d * d) * 12 / 150; return [v, Math.abs(t - .5) < .03 ? 'Right. This is the largest number, so the radius is 12 in.' : `${inch(24 - v)} short. Keep moving until the number stops growing.`]; } },
    { alt: 'A tree trunk with a tape wrapped around it', of: 'around the trunk', ends: ['Start', 'All the way round'], from: .1, to: 1,
      draw(t) {
        const cx = 320, rx = 108, ry = 26, y = 215, len = t * 37.7, at = a => [cx - rx * Math.cos(a), y + ry * Math.sin(a)];
        let front = [], back = [], ticks = '';
        for (let i = 0; i <= 120; i++) { const a = i / 120 * 2 * Math.PI; if (a <= t * 2 * Math.PI + 1e-6) (a <= Math.PI + 1e-6 ? front : back).push(at(a)); }
        const strip = p => p.length < 2 ? '' : `M${p.map(([x, v]) => `${x.toFixed(1)} ${(v - 15).toFixed(1)}`).join('L')}L${[...p].reverse().map(([x, v]) => `${x.toFixed(1)} ${(v + 15).toFixed(1)}`).join('L')}z`;
        for (let i = 1; i < Math.min(len, 18.85); i++) { const [x, v] = at(i / 18.85 * Math.PI); ticks += `M${x.toFixed(1)} ${(v - 15).toFixed(1)}v${i % 3 ? 7 : 11}`; }
        let nums = ''; for (let i = 3; i < Math.min(len - 1.2, 17); i += 3) { const [x, v] = at(i / 18.85 * Math.PI); nums += `<text x="${x.toFixed(1)}" y="${(v + 12).toFixed(1)}">${i}</text>`; }
        const [ex, ey] = at(t * 2 * Math.PI);
        return floor(320, 356, 175, 18) + '<path d="M212 78v250q-10 18-34 28 50 2 70-8 30 14 72 12 44 2 72-12 22 10 70 8-24-10-34-28V78z" fill="url(#rd)"/><path d="M242 108c8 60-6 110 4 226M284 116c-8 70 8 140-2 226M336 118c8 60-6 130 4 222M386 110c-6 70 8 120-2 220" fill="none" stroke="#5b2f12" stroke-opacity=".55" stroke-width="4" stroke-linecap="round"/><ellipse cx="320" cy="78" rx="108" ry="28" fill="#8f5227"/><ellipse cx="320" cy="77" rx="98" ry="23" fill="#f0c08c"/><g fill="none" stroke="#c98a50" stroke-width="2.500"><ellipse cx="320" cy="77" rx="74" ry="17"/><ellipse cx="320" cy="77" rx="48" ry="11"/><ellipse cx="320" cy="77" rx="22" ry="5"/></g>' +
          (back.length ? `<path d="${strip(back)}" fill="none" stroke="#f7bf2b" stroke-width="2" stroke-dasharray="5 5"/>` : '') + `<path d="${strip(front)}" fill="url(#tp)"/><path d="${ticks}" stroke="#2b1a10" stroke-width="1.6"/>${nums}<path d="M212 196v38M${ex.toFixed(1)} ${(ey - 19).toFixed(1)}v38" stroke="#5d6570" stroke-width="6" stroke-linecap="round"/>`;
      },
      read: t => [t * 37.7, t > .98 ? 'Right. 37.7 ÷ 3.14 = 12 in across.' : 'Not round yet. Bring the tape back to where it started.'] },
    { alt: 'A hole with an uneven floor, cut open to show the depth in five places', ends: ['1 place', '5 places'], from: 0, to: 1,
      draw(t) {
        const n = Math.round(t * 4) + 1, dep = [4, 7, 8, 5, 6], px = 24;
        return '<path d="M84 120h66c6 44 10 92 40 96s34 64 74 74 60 32 86 22 34-70 62-72 34 26 60 22 24-90 28-142h56v232q0 14-14 14H98q-14 0-14-14z" fill="url(#sl)"/><path d="M152 136c5 38 10 76 38 80s34 64 74 74 60 32 86 22 34-70 62-72 34 26 60 22 24-82 27-126z" fill="url(#wt)" opacity=".55"/><g fill="#c99a6b" opacity=".5"><circle cx="120" cy="190" r="7"/><circle cx="140" cy="290" r="9"/><circle cx="216" cy="330" r="6"/><circle cx="420" cy="310" r="8"/><circle cx="520" cy="220" r="7"/><circle cx="500" cy="320" r="5"/></g><path d="M84 122v-10q8-12 14 0 8-14 16 0 8-14 16 0 8-12 20 0v10zM500 122v-10q8-12 14 0 8-14 16 0 8-12 26 0v10z" fill="#6f9e3c"/><path class="lead-line" d="M150 120h350"/>' +
          dep.slice(0, n).map((d, i) => { const x = 188 + i * 68; return tape(x, 120, x, 120 + d * px, d) + `<text class="lbl" x="${x}" y="88">${d} in</text>`; }).join('');
      },
      read: t => { const n = Math.round(t * 4) + 1, d = [4, 7, 8, 5, 6].slice(0, n), s = d.reduce((a, b) => a + b); return [s / n, n === 5 ? `Right. ${d.join(' + ')} = ${s}, and ${s} ÷ 5 = 6.` : n === 1 ? 'One place can fool you. This is the shallow end.' : n === 4 ? `${d.join(' + ')} = ${s}, and ${s} ÷ 4 = 6. One more will confirm it.` : `${d.join(' + ')} = ${s}, and ${s} ÷ ${n} = ${r1(s / n)}. Take a few more.`, n > 3]; }, of: 'average depth', step: 25 },
    { alt: 'A pile of sand with a tape running from its tip to the ground', of: 'from tip to ground', ends: ['Down the slope', 'Straight down'], from: 0, to: 1,
      draw(t) {
        const a = mix(Math.atan(18 / 24), 0, t), H = 264, x = 320 + H * Math.tan(a);
        return floor(320, 348, 235, 22) + '<path d="M320 76q8 0 14 9l184 254q-60 22-198 22t-198-22L306 85q6-9 14-9z" fill="url(#sn)"/><g fill="#8f6228" opacity=".55"><circle cx="250" cy="250" r="3"/><circle cx="286" cy="190" r="3"/><circle cx="230" cy="310" r="4"/><circle cx="350" cy="220" r="3"/><circle cx="400" cy="300" r="4"/><circle cx="300" cy="330" r="3"/><circle cx="270" cy="290" r="3"/><circle cx="372" cy="334" r="3"/><circle cx="180" cy="334" r="3"/><circle cx="330" cy="140" r="3"/></g><path class="lead-line" d="M320 340h198"/>' + tape(320, 76, x, 340, 24 / Math.cos(a));
      },
      read: t => { const v = 24 / Math.cos(mix(Math.atan(18 / 24), 0, t)); return [v, t > .98 ? 'Right. This is the true height.' : `${inch(v - 24)} too long. The slope is not the height.`]; } }
  ];

  let now = 0, frame = 0;
  const still = matchMedia('(prefers-reduced-motion: reduce)'), narrow = matchMedia('(max-width: 60rem)');
  function show(t) {
    const s = scenes[now], [value, note, ok = note.startsWith('Right')] = s.read(t);
    $('scene').innerHTML = defs + s.draw(t);
    $('read').textContent = inch(value);
    $('read-of').textContent = s.of;
    $('verdict').textContent = note;
    stage.className = `stage ${ok ? 'good' : 'bad'}`;
    slider.setAttribute('aria-valuetext', `${inch(value)} ${s.of}. ${note}`);
  }
  // Wide screens keep the scene beside the list. Narrow ones open it inside the chosen item
  const place = () => narrow.matches ? items[now].append(stage) : items[0].parentNode.before(stage);
  function pick(i, move) {
    cancelAnimationFrame(frame);
    now = i;
    const s = scenes[i];
    items.forEach((li, k) => { li.classList.toggle('on', k === i); li.querySelector('button').setAttribute('aria-pressed', k === i); });
    $('scene').setAttribute('aria-label', s.alt);
    $('end-a').textContent = s.ends[0]; $('end-b').textContent = s.ends[1];
    slider.step = s.step || 1;
    const top = items[i].getBoundingClientRect().top;
    place();
    if (move) scrollBy({ top: items[i].getBoundingClientRect().top - top, behavior: 'instant' }); // keep the tapped item still
    const set = t => { slider.value = t * 100; show(s.step ? slider.value / 100 : t); };
    if (!move || still.matches) return set(s.to);
    const start = performance.now();
    (function tick(at) {
      const p = Math.min(1, Math.max(0, (at - start - 350) / 1300));
      set(mix(s.from, s.to, p * p * (3 - 2 * p)));
      if (p < 1) frame = requestAnimationFrame(tick);
    })(start);
  }
  slider.addEventListener('input', () => { cancelAnimationFrame(frame); show(slider.value / 100); });
  items.forEach((li, i) => li.querySelector('button').addEventListener('click', () => pick(i, true)));
  narrow.addEventListener('change', place);
  pick(0);
})();
