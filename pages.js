// Behavior for the inner pages. Each block runs only where its elements exist.
(() => {
  const $ = s => document.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];

  // Table of contents: closed on small screens, highlights the section in view
  for (const toc of $$('.toc')) {
    if (innerWidth < 960) toc.open = false;
    const links = new Map($$('a', toc).map(a => [a.hash.slice(1), a]));
    const seen = new IntersectionObserver(entries => {
      for (const e of entries) if (e.isIntersecting) {
        links.forEach(a => a.removeAttribute('aria-current'));
        links.get(e.target.id).setAttribute('aria-current', 'true');
      }
    }, { rootMargin: '-15% 0px -70% 0px' });
    links.forEach((a, id) => { const h = document.getElementById(id); if (h) seen.observe(h); });
    toc.addEventListener('click', e => { if (e.target.closest('a') && innerWidth < 960) toc.open = false; });
  }

  // Filter buttons that work as one choice
  const chips = (group, key, onChange) => group.addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b) return;
    $$('button', group).forEach(x => x.setAttribute('aria-pressed', x === b));
    onChange(b.dataset[key]);
  });
  const clean = s => s.toLowerCase().replace(/×/g, 'x').replace(/(\d)\s*x\s*(\d)/g, '$1x$2').replace(/,/g, '');
  const matches = (text, words) => words.every(w => text.includes(w));
  const wordsIn = input => clean(input.value).split(/\s+/).filter(Boolean);

  // Quick tables
  const find = $('#table-search');
  if (find) {
    let group = '';
    const items = $$('.t-item').map(el => ({ el, rows: $$('tbody tr', el).map(tr => ({ tr, text: clean(tr.textContent.replace(/ft³|yd³/g, ' ')) + ' ' })),
      head: clean(`${el.querySelector('h2').textContent} ${el.dataset.group} ${el.querySelector('caption').textContent} ${el.querySelector('thead').textContent}`) }));
    const show = () => {
      const words = wordsIn(find);
      let tables = 0, count = 0;
      for (const { el, rows, head } of items) {
        let hits = 0;
        // a word may match the row itself or the table's title and headings
        const inHead = words.length > 0 && matches(head, words);
        for (const { tr, text } of rows) { const ok = inHead || matches(`${text} ${head}`, words); tr.hidden = !ok; hits += ok; }
        el.hidden = (group && el.dataset.group !== group) || !hits;
        if (!el.hidden) { tables++; count += hits; }
      }
      $('#table-empty').hidden = tables > 0;
      $('#table-count').textContent = words.length || group ? `Showing ${count} ${count === 1 ? 'row' : 'rows'} in ${tables} ${tables === 1 ? 'table' : 'tables'}` : `${tables} tables`;
    };
    chips($('.chips'), 'group', g => { group = g; show(); });
    find.addEventListener('input', show);
    $('#table-clear').addEventListener('click', () => { find.value = ''; $('.chips button').click(); find.focus(); });
    show();
  }

  // Blog
  const blog = $('#blog-search');
  if (blog) {
    let cat = '';
    const rows = $$('.b-row').map(el => ({ el, text: clean(el.textContent) }));
    const show = () => {
      const words = wordsIn(blog), filtered = !!(cat || words.length);
      $('#featured').hidden = filtered;
      let n = 0;
      for (const { el, text } of rows) {
        const lead = el.classList.contains('b-lead-copy');
        const ok = (!cat || el.dataset.cat === cat) && matches(text, words);
        el.hidden = !ok || (lead && !filtered);
        n += ok;
      }
      $('#blog-empty').hidden = n > 0;
      $('#blog-count').textContent = filtered ? `${n} ${n === 1 ? 'article' : 'articles'} found` : '';
    };
    chips($('.chips'), 'cat', c => { cat = c; show(); });
    blog.addEventListener('input', show);
    $('#blog-clear').addEventListener('click', () => { blog.value = ''; $('.chips button').click(); blog.focus(); });
    show();
  }

  // Converter page: adds to the converter in calculator.js
  if ($('#conv-all')) {
    const amount = $('#amount'), from = $('#from'), to = $('#to'), status = $('#conv-status'), copy = $('#copy-conv');
    const name = k => VOLUMES[k][0].replace(/^[CL]/, c => c.toLowerCase());
    const extra = () => {
      const n = amount.valueAsNumber, ok = Number.isFinite(n) && n >= 0, m3 = n * VOLUMES[from.value][1];
      amount.setAttribute('aria-invalid', !ok);
      copy.disabled = !ok;
      $('#conv-line').textContent = ok ? `${amount.value} ${name(from.value)} × ${+(VOLUMES[from.value][1] / VOLUMES[to.value][1]).toPrecision(6)} = ${$('#converted').textContent}` : '';
      $('#conv-all').innerHTML = Object.keys(VOLUMES).map(k => `<div${k === to.value ? ' class="on"' : ''}><dt>${VOLUMES[k][0]}</dt><dd>${ok ? fmt(m3 / VOLUMES[k][1]) : '–'}</dd></div>`).join('');
      $$('[data-conv]').forEach(b => b.setAttribute('aria-pressed', b.dataset.conv === `${from.value},${to.value}`));
    };
    for (const el of [amount, from, to]) el.addEventListener('input', extra);
    $('#swap').addEventListener('click', extra);
    $$('[data-conv]').forEach(b => b.addEventListener('click', () => { [from.value, to.value] = b.dataset.conv.split(','); to.dispatchEvent(new Event('input')); }));
    copy.addEventListener('click', async () => {
      const label = copy.lastChild;
      try { await navigator.clipboard.writeText(`${amount.value} ${name(from.value)} = ${$('#converted').textContent}`); label.textContent = 'Copied'; }
      catch { label.textContent = 'Copy failed'; }
      status.textContent = label.textContent;
      setTimeout(() => { label.textContent = 'Copy result'; }, 2000);
    });
    extra();
  }

  // Contact form. Opens the visitor's email app with the message ready to send.
  // To receive messages without an email app, set CONTACT_URL to a form service address (Formspree, for example).
  const CONTACT_URL = '';
  const form = $('#contact-form');
  if (form) {
    const state = $("#contact-state");
    const problem = el => {
      const v = el.value.trim();
      if (el.required && !v) return el.name === 'subject' ? 'Add a short subject.' : 'Write your message here.';
      if (el.name === 'message' && v.length < 10) return 'Please write a little more, so we can help.';
      if (el.type === 'email' && !el.validity.valid) return 'Enter an email address like name@example.com.';
      return '';
    };
    const check = el => {
      const text = problem(el);
      el.setAttribute('aria-invalid', !!text);
      $(`#${el.id}-err`).textContent = text;
      return !text;
    };
    const inputs = $$('input, textarea', form);
    inputs.forEach(el => {
      el.addEventListener('blur', () => { if (el.value) check(el); });
      el.addEventListener('input', () => { if (el.getAttribute('aria-invalid') === 'true') check(el); });
    });
    const say = (kind, title, text, link) => {
      state.className = `c-state ${kind}`;
      state.textContent = '';
      const h = document.createElement('h3'), p = document.createElement('p');
      h.textContent = title; p.textContent = text; state.append(h, p);
      if (link) { const a = document.createElement('a'); a.className = 'btn main'; a.href = link; a.textContent = 'Open my email app again'; state.append(a); }
      state.hidden = false; state.focus();
    };
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const bad = inputs.filter(el => !check(el));
      if (bad.length) { state.hidden = true; bad[0].focus(); return; }
      const data = Object.fromEntries(new FormData(form));
      if (CONTACT_URL) {
        try {
          const reply = await fetch(CONTACT_URL, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
          if (!reply.ok) throw new Error(reply.status);
          form.reset(); say('ok', 'Message sent', 'Thanks for getting in touch.');
        } catch { say('bad', 'Your message was not sent', 'Something went wrong. Your text is still here, so please try again.'); }
        return;
      }
      const to = form.dataset.to;
      const from = [data.name.trim(), data.email.trim()].filter(Boolean).join(', ');
      const body = data.message.trim() + (from ? `\n\nFrom: ${from}` : '');
      const link = `mailto:${to}?subject=${encodeURIComponent(data.subject.trim())}&body=${encodeURIComponent(body)}`;
      location.href = link;
      say('ok', 'Your email app should open now', `Your message is ready in your email app. Press Send there to send it. If nothing opened, write to ${to} yourself.`, link);
    });
  }
})();
