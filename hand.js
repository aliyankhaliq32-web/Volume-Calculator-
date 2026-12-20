// "Working out volume by hand": one planter, redrawn for each line of the sum
(() => {
  const $ = id => document.getElementById(id), art = $('hand-art');
  if (!art) return;
  const f = n => n.toFixed(1), num = n => n.toLocaleString('en-US', { maximumFractionDigits: 2 });
  const rows = [...document.querySelectorAll('.hand-book li')], wide = $('hand-width'), deep = $('hand-depth'), go = document.querySelector('.hand-end [data-try]');
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const CX = 310, YB = 402, K = 10, FLAT = .42; // px per inch, and how flat circles look from this angle
  let step = 0, frame = 0;

  const tag = (x, y, text) => { const w = text.length * 13 + 26; return `<rect x="${f(x - w / 2)}" y="${f(y - 20)}" width="${w}" height="38" rx="19" fill="#b84300"/><text x="${f(x)}" y="${f(y + 8)}">${text}</text>`; };
  const sums = () => { const w = +wide.value, d = +deep.value, r = w / 2, sq = r * r, area = Math.round(sq * 314) / 100, vol = Math.round(area * d * 100) / 100; return { w, d, r, sq, area, vol, ft: vol / 1728 }; };

  function pot(s, see) { // see: the front wall turns to glass so the layers show
    const R = s.r * K, o = R + 9, ry = R * FLAT, oy = o * FLAT, yt = YB - s.d * K;
    const body = `M${f(CX - o)} ${f(yt)}V${YB}A${f(o)} ${f(oy)} 0 0 0 ${f(CX + o)} ${YB}V${f(yt)}`;
    return { yt, R, ry,
      back: `<ellipse cx="${CX}" cy="${YB + 14}" rx="${f(o + 26)}" ry="${f(oy + 10)}" fill="#2b1a10" opacity=".22"/>` + (see ? '' : `<path d="${body}A${f(o)} ${f(oy)} 0 0 1 ${f(CX - o)} ${f(yt)}z" fill="url(#clay)"/><path d="M${f(CX - o + 2.5)} ${f(yt + 30)}A${f(o - 2.5)} ${f(oy)} 0 0 0 ${f(CX + o - 2.5)} ${f(yt + 30)}" fill="none" stroke="#7a2f08" stroke-opacity=".45" stroke-width="5"/>`) + `<ellipse cx="${CX}" cy="${f(yt)}" rx="${f(o)}" ry="${f(oy)}" fill="${see ? '#f9a25f55' : '#f9b27a'}"/>`,
      glass: `<path d="${body}A${f(o)} ${f(oy)} 0 0 1 ${f(CX - o)} ${f(yt)}z" fill="#f9a25f" fill-opacity=".2" stroke="#b84300" stroke-width="3.500"/><ellipse cx="${CX}" cy="${f(yt)}" rx="${f(o)}" ry="${f(oy)}" fill="none" stroke="#b84300" stroke-width="3.500"/>` };
  }
  function cube(x, y, e, full) { // bottom corner at x, y
    const a = e * .866, b = e / 2, h = e * full, F = (c, p) => `<path d="M${p.map(q => q.map(f).join(' ')).join('L')}z" fill="${c}"/>`;
    const ghost = full < .97 ? `<path d="M${f(x)} ${f(y)}l${f(-a)} ${f(-b)}v${f(-e)}l${f(a)} ${f(-b)}l${f(a)} ${f(b)}v${f(e)}zM${f(x - a)} ${f(y - b - e)}l${f(a)} ${f(b)}l${f(a)} ${f(-b)}M${f(x)} ${f(y - e)}v${f(e)}" fill="none" stroke="#7a3308" stroke-width="2" stroke-dasharray="6 5"/>` : '';
    return `<ellipse cx="${f(x)}" cy="${f(y - b)}" rx="${f(a * 1.12)}" ry="${f(b * 1.15)}" fill="#2b1a10" opacity=".2"/>` + F('#f9a25f', [[x, y - h], [x - a, y - b - h], [x, y - 2 * b - h], [x + a, y - b - h]]) + F('#e0600d', [[x, y - h], [x - a, y - b - h], [x - a, y - b], [x, y]]) + F('#b84300', [[x, y - h], [x + a, y - b - h], [x + a, y - b], [x, y]]) + ghost;
  }

  function draw(t) { // t: 0 to 1, how far this step has played
    const s = sums();
    let g = '<defs><linearGradient id="clay"><stop stop-color="#a84a14"/><stop offset=".3" stop-color="#e8793a"/><stop offset=".6" stop-color="#d3601f"/><stop offset="1" stop-color="#8a3508"/></linearGradient></defs><path d="M0 0h620v330H0z" fill="var(--wall)"/><path d="M0 330h620v150H0z" fill="var(--table)"/><path d="M-900 330h2420M-900 372h2420M-900 424h2420" stroke="var(--table2)" stroke-width="4"/>';
    if (step === 4) {
      const n = Math.ceil(s.ft - 1e-6), big = n <= 4, e = big ? 72 : 50, per = big ? 4 : 5, gap = big ? 146 : 108, seen = t * n;
      for (let row = Math.ceil(n / per) - 1; row >= 0; row--) {
        const count = Math.min(per, n - row * per);
        for (let i = 0; i < count; i++) { const k = row * per + i; if (k < seen) g += cube(CX + (i - (count - 1) / 2) * gap, (big ? 420 : 434) - row * 128, e, Math.min(1, s.ft - k)); }
      }
      g += tag(CX, 70, `${num(Math.round(s.ft * 100) / 100)} cubic feet`);
    } else {
      const p = pot(s, step === 3), { yt, R, ry } = p, at = (x, y) => [CX + x * K, yt - y * K * FLAT], L = (a, b) => `M${a.map(f).join(' ')}L${b.map(f).join(' ')}`;
      g += p.back;
      if (step === 3) {
        const n = t * s.d;
        g += `<ellipse cx="${CX}" cy="${YB}" rx="${f(R)}" ry="${f(ry)}" fill="#5a331a"/>`;
        for (let i = 0; i < n; i++) { const h = Math.min(1, n - i) * K, y = YB - i * K; g += `<path d="M${f(CX - R)} ${f(y - h)}V${f(y)}A${f(R)} ${f(ry)} 0 0 0 ${f(CX + R)} ${f(y)}V${f(y - h)}z" fill="${i % 2 ? '#6b3f1f' : '#8a5730'}"/><ellipse cx="${CX}" cy="${f(y - h)}" rx="${f(R)}" ry="${f(ry)}" fill="#a8703d"/>`; }
        g += p.glass;
      } else {
        g += `<ellipse cx="${CX}" cy="${f(yt)}" rx="${f(R)}" ry="${f(ry)}" fill="#fff6ea"/><clipPath id="mouth"><ellipse cx="${CX}" cy="${f(yt)}" rx="${f(R)}" ry="${f(ry)}"/></clipPath>`;
        const grid = (x1, x2, y1, y2) => { let d = ''; for (let x = x1; x <= x2; x++) d += L(at(x, y1), at(x, y2)); for (let y = y1; y <= y2; y++) d += L(at(x1, y), at(x2, y)); return `<path d="${d}" stroke="#fff" stroke-width="1.3" opacity=".85"/>`; };
        if (step === 1) g += `<path d="M${[at(0, 0), at(s.r, 0), at(s.r, s.r * t), at(0, s.r * t)].map(q => q.map(f).join(' ')).join('L')}z" fill="#e0600d"/>${grid(0, s.r, 0, Math.floor(s.r * t))}<ellipse cx="${CX}" cy="${f(yt)}" rx="${f(R)}" ry="${f(ry)}" fill="none" stroke="#7a2f08" stroke-width="2.500"/>`;
        if (step === 2) { // sweeps round like a clock hand
          const a = t * 2 * Math.PI, [ex, ey] = at(s.r * Math.cos(a), s.r * Math.sin(a));
          g += (t > .999 ? `<ellipse cx="${CX}" cy="${f(yt)}" rx="${f(R)}" ry="${f(ry)}" fill="#e0600d"/>` : t > 0 ? `<path d="M${CX} ${f(yt)}H${f(CX + R)}A${f(R)} ${f(ry)} 0 ${t > .5 ? 1 : 0} 0 ${f(ex)} ${f(ey)}z" fill="#e0600d"/>` : '') + `<g clip-path="url(#mouth)">${grid(-s.r, s.r, -s.r, s.r)}</g>`;
        }
        if (step === 0) g += `<path d="${L(at(-s.r, 0), at(0, 0))}" stroke="#14142b" stroke-width="3" stroke-dasharray="7 6"/>`;
        if (step < 2) g += `<path d="${L(at(0, 0), at(s.r * (step ? 1 : t), 0))}" stroke="${step ? '#7a2f08' : '#b84300'}" stroke-width="7" stroke-linecap="round"/><circle cx="${CX}" cy="${f(yt)}" r="7" fill="#14142b"/>`;
      }
      // Measurements for this step
      const o = R + 9, over = yt - o * FLAT - 22, dim = d => `<path d="${d}" fill="none" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/>`;
      if (step === 0) g += dim(`M${f(CX - R)} ${f(over)}H${f(CX + R)}M${f(CX - R)} ${f(over - 9)}v18M${f(CX + R)} ${f(over - 9)}v18`) + tag(CX, over - 24, `${s.w} in`) + tag(CX + R + 78, yt, `${num(s.r)} in`);
      if (step === 1) g += tag(CX, over - 16, `${s.r} × ${s.r} = ${num(s.sq)}`);
      if (step === 2) g += tag(CX, over - 16, `${num(s.area)} in²`);
      if (step === 3) { const x = CX + o + 24; g += dim(`M${f(x)} ${f(yt)}V${YB}M${f(x - 9)} ${f(yt)}h18M${f(x - 9)} ${YB}h18`) + tag(x + 54, (yt + YB) / 2, `${s.d} in`) + tag(CX, over - 16, `${num(s.vol)} in³`); }
    }
    art.innerHTML = g;
  }

  function write() {
    const s = sums(), ft = num(Math.round(s.ft * 100) / 100);
    [[`${s.w} ÷ 2 =`, `${s.r} inches.`], [`${s.r} × ${s.r} =`, `${num(s.sq)}.`], [`${num(s.sq)} × 3.14 =`, `${num(s.area)} square inches.`], [`${num(s.area)} × ${s.d} =`, `${num(s.vol)} cubic inches.`], [`${num(s.vol)} ÷ 1,728 =`, `about ${ft}.`]]
      .forEach(([a, b], i) => { rows[i].querySelector('p span').textContent = a; rows[i].querySelector('p b').textContent = b; });
    $('hand-w').textContent = s.w; $('hand-d').textContent = s.d; $('hand-wo').textContent = `${s.w} in`; $('hand-do').textContent = `${s.d} in`;
    const bags = Math.ceil(s.ft / 2 - 1e-6), left = bags * 2 - s.ft, word = ['', 'one bag', 'two bags', 'three bags', 'four bags', 'five bags'][bags];
    $('hand-end').textContent = `So ${word} of 2 cubic feet will fill it, with ${left < 1 ? 'a little' : 'some'} left over. The calculator gives ${num(Math.PI * s.r * s.r * s.d)} cubic inches, because it uses a more exact value of π.`;
    go.dataset.try = JSON.stringify({ shape: 'cylinder', r: `${s.r}in`, height: `${s.d}in` });
    $('hand-note').textContent = [`The radius runs from the middle to the edge. It is half of ${s.w} inches.`,
      `A square with the radius as its side covers ${num(s.sq)} square inches. Each small square is 1 inch wide.`,
      `The whole circle covers a little over three of those squares, or 3.14 of them.`,
      `Stack up ${s.d} layers, each 1 inch deep, until the planter is full.`,
      `A 1-foot cube holds 1,728 cubic inches. Each block here is 1 cubic foot.`][step];
  }
  function pick(i, move) {
    cancelAnimationFrame(frame); step = i;
    rows.forEach((li, k) => { li.classList.toggle('on', k === i); li.querySelector('button').setAttribute('aria-pressed', k === i); });
    $('hand-next').textContent = i === 4 ? 'Start again' : 'Next step';
    write();
    if (!move || still.matches) return draw(1);
    const start = performance.now(), time = i === 3 ? 1800 : 900;
    draw(0);
    frame = requestAnimationFrame(function tick(at) { const p = Math.min(1, Math.max(0, (at - start) / time)); draw(p * (2 - p)); if (p < 1) frame = requestAnimationFrame(tick); });
  }
  rows.forEach((li, i) => li.querySelector('button').addEventListener('click', () => pick(i, true)));
  $('hand-next').addEventListener('click', () => pick((step + 1) % 5, true));
  for (const el of [wide, deep]) el.addEventListener('input', () => { cancelAnimationFrame(frame); write(); draw(1); });
  pick(0);
})();
