// Scenes above the quick tables. Everything in a scene is drawn at one scale, next to a person 6 ft tall
(() => {
  const f = n => n.toFixed(1), num = (n, d = 2) => n.toLocaleString('en-US', { maximumFractionDigits: d });
  const poly = (pts, fill, more = '') => `<path d="M${pts.map(p => p.map(f).join(' ')).join('L')}z" fill="${fill}" ${more}/>`;
  const line = (a, b, c, w = 1.5) => `<path d="M${a.map(f).join(' ')}L${b.map(f).join(' ')}" stroke="${c}" stroke-width="${w}" fill="none"/>`;
  // x runs down to the right, y down to the left, z straight up, all in feet
  const iso = (cx, cy, k) => (x, y, z = 0) => [cx + (x - y) * k * .866, cy + (x + y) * k * .5 - z * k];
  function person(x, y, h) { // feet at x, y
    const s = h / 100;
    return `<ellipse class="shade" cx="${f(x)}" cy="${f(y)}" rx="${f(20 * s)}" ry="${f(5 * s)}"/><path class="man" transform="translate(${f(x)} ${f(y)}) scale(${s.toFixed(3)})" d="M0-100a8 8 0 1 1 0 16 8 8 0 0 1 0-16zM-9-81H9q6 0 7 6l4 27q0 5-3 5t-4-4l-4-19 1 63q0 3-4 3t-4-3L0-42l-2 39q0 3-4 3t-4-3l1-63-4 19q-1 4-4 4t-3-5l4-27q1-6 7-6z"/>`;
  }
  function block(p, x, y, z, w, d, h, [top, left, right], more = '') {
    return poly([p(x, y, z + h), p(x + w, y, z + h), p(x + w, y + d, z + h), p(x, y + d, z + h)], top, more) +
      poly([p(x, y + d, z + h), p(x + w, y + d, z + h), p(x + w, y + d, z), p(x, y + d, z)], left, more) +
      poly([p(x + w, y, z + h), p(x + w, y + d, z + h), p(x + w, y + d, z), p(x + w, y, z)], right, more);
  }
  const ORANGE = ['#f9a25f', '#e0600d', '#b84300'], CREAM = ['#fffaf2', '#ecd9c6', '#d3b89f'];

  const kinds = {
    soil: {
      draw([a, b, deep]) {
        const k = 15, d = deep / 12, p = iso(205 - (b - a) * k * .433, 178 - (a + b) * k * .25, k), t = .22;
        let s = person(...p(-1.3, a * .35), 6 * k) + poly([p(-.5, -.3), p(b + .9, -.3), p(b + .9, a + .5), p(-.5, a + .5)], '#2b1a1022');
        s += poly([p(0, 0, 1), p(b, 0, 1), p(b, a, 1), p(0, a, 1)], '#d99a62') + poly([p(t, t, 1), p(b - t, t, 1), p(b - t, t, 0), p(t, t, 0)], '#8a4f25') + poly([p(t, t, 1), p(t, a - t, 1), p(t, a - t, 0), p(t, t, 0)], '#a5622f');
        // Soil is clipped by the near walls, so it looks lower when the bed is filled less
        s += `<clipPath id="bed"><path d="M${[p(t, t, 1), p(b - t, t, 1), p(b - t, a - t, 1), p(t, a - t, 1)].map(q => q.map(f).join(' ')).join('L')}z"/></clipPath><g clip-path="url(#bed)">${poly([p(t, t, d - .04), p(b - t, t, d - .04), p(b - t, a - t, d - .04), p(t, a - t, d - .04)], '#5f3719')}`;
        for (let i = 0; i < a * b * 2; i++) { const q = p(t + ((i * .7549) % 1) * (b - 2 * t), t + ((i * .5698 + .2) % 1) * (a - 2 * t), d); s += `<circle cx="${f(q[0])}" cy="${f(q[1])}" r="1.700" fill="${i % 2 ? '#8a5730' : '#3f220d'}"/>`; }
        s += '</g>';
        for (let y = 1; y < a; y += 1.5) for (let x = 1; x < b; x += 1.5) { const [X, Y] = p(x, y, d); s += `<path d="M${f(X)} ${f(Y)}q-9-2-10-11 9 1 10 11 0-11 8-14 2 9-8 14 8-5 12-1-4 6-12 1z" fill="#5f9a36" stroke="#3f7420" stroke-width=".8"/>`; }
        s += poly([p(0, a, 1), p(b, a, 1), p(b, a), p(0, a)], '#c07a42') + poly([p(b, 0, 1), p(b, a, 1), p(b, a), p(b, 0)], '#94562a') + line(p(0, a, .5), p(b, a, .5), '#8a4f25') + line(p(b, 0, .5), p(b, a, .5), '#6d3b19');
        // One sack for every 2 cubic feet, stacked five to a layer
        const bags = Math.ceil(a * b * d / 2 - 1e-6);
        s += '<ellipse class="shade" cx="465" cy="262" rx="88" ry="8"/>';
        for (let i = 0; i < bags; i++) { const r = Math.floor(i / 5), x = 383 + (i % 5) * 33 + (r % 2 ? 3 : 0), y = 246 - r * 15; s += `<rect x="${x}" y="${y}" width="32" height="15" rx="6" fill="${r % 2 ? '#e8772a' : '#f08a3c'}" stroke="#9c3f05"/><path d="M${x + 8} ${y + 7.5}h16" stroke="#fff3e6" stroke-width="3"/>`; }
        return s;
      },
      read([a, b, deep]) { const v = a * b * deep / 12, n = Math.ceil(v / 2 - 1e-6); return [`${num(v)} cubic feet`, `${a} × ${b} ft, ${deep} in deep. That takes ${n} bags of 2 cubic feet.`]; },
      open: ([a, b, deep]) => ({ shape: 'box', length: `${b}ft`, width: `${a}ft`, height: `${deep}in` })
    },
    slab: {
      draw([a, b]) {
        const k = 8.6, p = iso(195 - (b - a) * k * .433, 172 - (a + b) * k * .25, k), h = 1 / 3, v = a * b / 81 * 1.1;
        let s = person(...p(-1.6, a * .3), 6 * k) + poly([p(-.8, -.6), p(b + 1, -.6), p(b + 1, a + 1), p(-.8, a + 1)], '#2b1a1022') + block(p, 0, 0, 0, b, a, h, ['#c9c4be', '#97908a', '#7d7670']);
        for (let i = 1; i < b / 4 - .1; i++) s += line(p(i * 4, 0, h), p(i * 4, a, h), '#a39c95');
        for (let i = 1; i < a / 4 - .1; i++) s += line(p(0, i * 4, h), p(b, i * 4, h), '#a39c95');
        for (let i = 0; i < a * b / 2; i++) { const q = p(.3 + ((i * .7549) % 1) * (b - .6), .3 + ((i * .5698 + .2) % 1) * (a - .6), h); s += `<circle cx="${f(q[0])}" cy="${f(q[1])}" r="1.100" fill="${i % 2 ? '#eae6e1' : '#8f8882'}"/>`; }
        // Cubic-yard blocks at the same scale, the last one part full
        for (let i = 0; i < Math.ceil(v - 1e-6); i++) {
          const q = iso(400 + (i % 3) * 54, 218 - Math.floor(i / 3) * 62, k), full = Math.min(1, v - i);
          const edge = [q(0, 0, 3), q(3, 0, 3), q(3, 0), q(3, 3), q(0, 3), q(0, 3, 3)], mid = q(3, 3, 3);
          s += block(q, 0, 0, 0, 3, 3, 3 * full, ORANGE) + (full < .9 ? poly(edge, 'none', 'stroke="#7a3308" stroke-dasharray="3 3"') + [q(0, 3, 3), q(3, 0, 3), q(3, 3)].map(e => `<path d="M${mid.map(f).join(' ')}L${e.map(f).join(' ')}" stroke="#7a3308" stroke-dasharray="3 3"/>`).join('') : '');
        }
        return s;
      },
      read: ([a, b]) => [`${num(a * b / 81 * 1.1)} cubic yards`, `${a} × ${b} ft with 10% extra. Each orange block is one cubic yard.`],
      open: ([a, b]) => ({ shape: 'box', length: `${b}ft`, width: `${a}ft`, height: '4in' })
    },
    pool: {
      draw([w]) {
        const k = 17, cx = 305, r = w * k / 2, ry = r * .24, base = 212, rim = base - 4.5 * k, top = base - 4 * k;
        const band = (y1, y2) => `M${f(cx - r)} ${f(y1)}A${f(r)} ${f(ry)} 0 0 0 ${f(cx + r)} ${f(y1)}V${f(y2)}A${f(r)} ${f(ry)} 0 0 1 ${f(cx - r)} ${f(y2)}z`;
        let s = `<ellipse class="shade" cx="${cx}" cy="${base + 5}" rx="${f(r + 18)}" ry="${f(ry + 8)}"/>` + person(cx - r - 36, base + 4, 6 * k);
        s += `<path d="${band(rim, base)}" fill="#2f86a8"/><path d="${band(base - 2.8 * k, base - 1.7 * k)}" fill="#7cc8e0"/>`;
        for (let i = 0; i <= 10; i++) { const a = Math.PI * i / 10, x = cx - r * Math.cos(a), d = ry * Math.sin(a); s += `<path d="M${f(x)} ${f(rim + d)}V${f(base + d)}" stroke="#f3f7f8" stroke-width="4"/>`; }
        s += `<ellipse cx="${cx}" cy="${f(rim)}" rx="${f(r)}" ry="${f(ry)}" fill="#1f6d8c"/><clipPath id="rim"><ellipse cx="${cx}" cy="${f(rim)}" rx="${f(r)}" ry="${f(ry)}"/></clipPath><g clip-path="url(#rim)"><ellipse cx="${cx}" cy="${f(top)}" rx="${f(r)}" ry="${f(ry)}" fill="#57c0df"/><g fill="none" stroke="#d5f3fb" stroke-width="3" stroke-linecap="round">`;
        for (const [x, y, l] of [[-.55, -.25, .3], [.1, -.45, .35], [-.2, .12, .4], [.35, .2, .3], [-.6, .35, .22], [.05, .62, .3]]) { const X = cx + x * r, Y = top + y * ry, L = l * r / 3; s += `<path d="M${f(X)} ${f(Y)}q${f(L / 2)}-5 ${f(L)} 0t${f(L)} 0t${f(L)} 0"/>`; }
        const bx = cx + r * .42, by = top - ry * .12;
        s += `</g><g transform="translate(${f(bx)} ${f(by)})"><ellipse rx="22" ry="9" fill="#e0600d"/><path d="M-21-2a22 9 0 0 1 12-6l5 4q-5 1-6 3zM21 2a22 9 0 0 1-12 6l-5-4q5-1 6-3z" fill="#fff"/><ellipse rx="10" ry="3.600" fill="#3ba5c6"/></g></g><ellipse cx="${cx}" cy="${f(rim)}" rx="${f(r)}" ry="${f(ry)}" fill="none" stroke="#fff" stroke-width="7"/>`;
        const lx = cx - r * .35, ly = ry * Math.sin(Math.acos(.35)), y = rim + ly;
        return s + `<g fill="none" stroke="#6b7480" stroke-width="5" stroke-linecap="round"><path d="M${f(lx - 13)} ${f(base + ly + 4)}V${f(y - 24)}q0-9 8-13M${f(lx + 13)} ${f(base + ly + 4)}V${f(y - 24)}q0-9-8-13"/><path stroke-width="4" d="${[8, 26, 44, 62].map(d => `M${f(lx - 13)} ${f(y + d)}h26`).join('')}"/></g>`;
      },
      read([w]) { const g = Math.PI * w * w / 4 * 4 * 1728 / 231; return [`${num(g, 0)} US gallons`, `A ${w} ft pool, 4 ft deep. A hose running at 9 gallons a minute needs about ${num(g / 540, 0)} hours.`]; },
      open: ([w]) => ({ shape: 'cylinder', r: `${w / 2}ft`, height: '4ft' })
    },
    unit: {
      draw(v, id) {
        const k = 80, base = 250; let x = 84, s = person(48, base - 4, 1.83 * k);
        for (const [key, m] of [['m', 1], ['yd', .9144], ['ft', .3048], ['uk', .1657], ['us', .1558], ['l', .1]]) {
          const half = m * k * .866, p = iso(x + half, base - m * k, k), on = key === id;
          s += `<ellipse class="shade" cx="${f(x + half)}" cy="${base - f(m * k / 2)}" rx="${f(half * 1.12 + 3)}" ry="${f(m * k * .5 + 3)}"/>` + block(p, 0, 0, 0, m, m, m, on ? ORANGE : CREAM, `stroke="${on ? '#7a3308' : '#b59a80'}" stroke-width="1" stroke-linejoin="round"`);
          if (on) { const y = base - m * k * 2 - 12; s += `<path d="M${f(x + half)} ${f(y)}l-9-15h18z" fill="#b84300"/>`; }
          x += half * 2 + 17;
        }
        return s;
      },
      read: (v, id) => ({ m: ['1 cubic meter', 'A box about waist high on a grown-up.'], yd: ['1 cubic yard', 'A little bigger than a washing machine.'], ft: ['1 cubic foot', 'About the size of a milk crate.'], uk: ['1 UK gallon', 'A little more than a US milk jug.'], us: ['1 US gallon', 'One large US milk jug.'], l: ['1 liter', 'One large water bottle.'] })[id]
    }
  };

  const still = matchMedia('(prefers-reduced-motion: reduce)');
  for (const q of document.querySelectorAll('.q')) {
    const kind = kinds[q.dataset.kind], rows = [...q.querySelectorAll('tbody tr')], deeps = [...q.querySelectorAll('[data-deep]')];
    const svg = q.querySelector('.q-scene svg'), open = q.querySelector('[data-try]');
    let row = rows.find(r => r.classList.contains('on')), deep = 6, shown = null, frame = 0;
    const target = () => { const v = row.dataset.v.split(' ').map(Number); return deeps.length ? [...v, deep] : v; };
    function update(move) {
      const to = target(), id = row.dataset.v, from = shown || to;
      rows.forEach(r => { r.classList.toggle('on', r === row); r.querySelector('button').setAttribute('aria-pressed', r === row); });
      deeps.forEach((b, i) => { b.setAttribute('aria-pressed', +b.dataset.deep === deep); rows.forEach(r => r.cells[i + 1].classList.toggle('pick', r === row && +b.dataset.deep === deep)); });
      const [big, note] = kind.read(to, id);
      q.querySelector('.q-read b').textContent = big; q.querySelector('.q-read p').textContent = note;
      if (open) open.dataset.try = JSON.stringify(kind.open(to));
      cancelAnimationFrame(frame);
      const paint = v => { shown = v; svg.innerHTML = kind.draw(v, id); };
      if (!move || still.matches || !kind.open) return paint(to);
      const start = performance.now();
      frame = requestAnimationFrame(function tick(at) {
        const p = Math.min(1, Math.max(0, (at - start) / 450)), e = p * (2 - p);
        paint(p < 1 ? to.map((n, i) => from[i] + (n - from[i]) * e) : to);
        if (p < 1) frame = requestAnimationFrame(tick);
      });
    }
    rows.forEach(r => r.addEventListener('click', e => {
      row = r;
      const col = e.target.closest('td') ? e.target.closest('td').cellIndex - 1 : -1;
      if (deeps[col]) deep = +deeps[col].dataset.deep;
      update(true);
    }));
    deeps.forEach(b => b.addEventListener('click', () => { deep = +b.dataset.deep; update(true); }));
    update(false);
  }
})();
