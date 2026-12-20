const SEARCH = __INDEX__; // [title, where it is, link]

(() => {
  const root = document.documentElement, $ = s => document.querySelector(s);
  const menu = $('.menu'), panel = $('#head-panel'), menus = [...document.querySelectorAll('.tools')];
  const closeMenus = except => menus.forEach(m => { if (m !== except) m.open = false; });
  menus.forEach(m => m.addEventListener('toggle', () => { if (m.open) closeMenus(m); }));
  const setMenu = open => { panel.classList.toggle('open', open); menu.setAttribute('aria-expanded', open); };
  menu.addEventListener('click', () => setMenu(!panel.classList.contains('open')));
  panel.addEventListener('click', e => { if (e.target.closest('a')) { setMenu(false); closeMenus(); } });

  // Once the page scrolls, the header becomes a floating card
  const head = $('.site-head'), floatHead = () => head.classList.toggle('float', scrollY > 24);
  addEventListener('scroll', floatHead, { passive: true });
  floatHead();

  // Light and dark
  const toggle = $('.theme');
  const showTheme = () => toggle.setAttribute('aria-checked', root.dataset.theme === 'dark');
  toggle.addEventListener('click', () => {
    root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('theme', root.dataset.theme); } catch {}
    showTheme();
  });
  showTheme();

  // Search
  const form = $('.search'), input = $('#search'), list = $('#search-results');
  const find = () => {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    list.hidden = !words.length;
    list.textContent = '';
    if (!words.length) return;
    const score = ([title]) => title.toLowerCase().startsWith(words[0]) ? 0 : 1;
    const hits = SEARCH.filter(([title, where]) => words.every(w => `${title} ${where}`.toLowerCase().includes(w)))
      .sort((a, b) => score(a) - score(b)).slice(0, 7);
    for (const [title, where, link] of hits) {
      const li = document.createElement('li'), a = document.createElement('a'), small = document.createElement('small');
      a.href = link; a.textContent = title; small.textContent = where;
      a.append(small); li.append(a); list.append(li);
    }
    if (!hits.length) { const li = document.createElement('li'); li.textContent = 'Nothing found. Try a shape or unit, such as "cone" or "liters".'; list.append(li); }
  };
  // On wide screens the search box opens from its round button
  const finder = $('.find');
  const setSearch = open => { form.classList.toggle('open', open); finder.setAttribute('aria-expanded', open); if (open) input.focus(); };
  finder.addEventListener('click', () => setSearch(!form.classList.contains('open')));
  input.addEventListener('input', find);
  input.addEventListener('focus', find);
  form.addEventListener('submit', e => { e.preventDefault(); list.querySelector('a')?.click(); });
  form.addEventListener('keydown', e => {
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
    const stops = [input, ...list.querySelectorAll('a')], next = stops[stops.indexOf(document.activeElement) + (e.key === 'ArrowDown' ? 1 : -1)];
    if (next) { e.preventDefault(); next.focus(); }
  });
  list.addEventListener('click', e => { if (e.target.closest('a')) { list.hidden = true; setSearch(false); } });

  document.addEventListener('click', e => {
    if (!form.contains(e.target)) { list.hidden = true; if (!finder.contains(e.target)) setSearch(false); }
    closeMenus(menus.find(m => m.contains(e.target)));
  });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    const open = menus.find(m => m.open);
    if (open) { open.open = false; open.querySelector('summary').focus(); }
    list.hidden = true;
    if (form.classList.contains('open')) { setSearch(false); finder.focus(); }
  });

  // Footer email sign-up. Set this to your mailing service's form address to switch it on.
  const SIGNUP_URL = '';
  const signup = $('.signup'), email = signup.elements.email, note = $('#signup-note');
  signup.addEventListener('submit', async e => {
    e.preventDefault();
    const ok = email.validity.valid;
    email.setAttribute('aria-invalid', !ok);
    if (!ok) { note.textContent = 'Please enter a valid email address.'; email.focus(); return; }
    if (!SIGNUP_URL) { note.textContent = "Sign-up isn't open yet, so your email was not saved. Please check back soon."; return; }
    try {
      const reply = await fetch(SIGNUP_URL, { method: 'POST', body: new FormData(signup), headers: { Accept: 'application/json' } });
      if (!reply.ok) throw new Error(reply.status);
      signup.reset();
      note.textContent = "Thanks, you're on the list.";
    } catch { note.textContent = "That didn't go through. Please try again in a moment."; }
  });

  // Open a question when a link points to it
  const openTarget = () => { const el = document.getElementById(location.hash.slice(1)); if (el?.tagName === 'DETAILS') { el.open = true; el.scrollIntoView(); } };
  addEventListener('hashchange', openTarget);
  openTarget();
})();
