/* Sunraj Patel portfolio: lens switcher, charts, zoom, search, theme. No dependencies. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const toast = m => { const t = document.createElement('div'); t.className = 'toast'; t.textContent = m; document.body.append(t); setTimeout(() => t.remove(), 1600); };

  // header rule on scroll
  const bar = $('.bar');
  const onScroll = () => bar.classList.toggle('scrolled', scrollY > 6);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // theme
  $('.theme')?.addEventListener('click', () => {
    const t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = t; localStorage.setItem('theme', t);
  });

  // hero curve: switch dashed style back on after the draw-in
  $$('.hx-plain.draw').forEach(p => p.addEventListener('animationend', () => { p.classList.remove('draw'); p.classList.add('done'); }));

  // lens (home only)
  const L = window.LENS;
  if (L) {
    const list = $('.work'), evWrap = $('.evidence');
    const cvTxt = { research: ['Research CV (PDF)', 'resumes/sunraj-patel-research.pdf'], ml: ['ML / AI / DS resume (PDF)', 'resumes/sunraj-patel-ml-ai-ds.pdf'], systems: ['SDE resume (PDF)', 'resumes/sunraj-patel-sde.pdf'] };
    const apply = (k, first) => {
      $$('.lens button').forEach(b => b.setAttribute('aria-pressed', b.dataset.lens === k));
      const [h, p] = L.hero[k]; $('#hero-h').textContent = h; $('#hero-p').textContent = p;
      const cv = $('#hero-cv'); cv.textContent = cvTxt[k][0]; cv.href = cvTxt[k][1];
      L.order[k].forEach(key => { const li = $(`li[data-k="${key}"]`, list); list.append(li); if (!first && !reduce) { li.classList.remove('moving'); void li.offsetWidth; li.classList.add('moving'); } });
      const evs = $$('.ev', evWrap); evs.forEach(e => e.hidden = !L.ev[k].includes(e.dataset.key));
      L.ev[k].forEach(key => evWrap.append($(`.ev[data-key="${key}"]`, evWrap)));
      $$('.cv').forEach(c => c.classList.toggle('pick', c.dataset.k === k));
      if (!first) { const u = new URL(location); u.searchParams.set('for', k); history.replaceState(null, '', u); }
    };
    const start = new URLSearchParams(location.search).get('for');
    apply(L.order[start] ? start : 'research', true);
    $$('.lens button').forEach(b => b.addEventListener('click', () => apply(b.dataset.lens)));
  }

  // charts
  $$('.chart[data-chart="engine"]').forEach(c => {
    const set = k => {
      const fl = $$('.fl', c), vals = fl.map(f => +f.dataset[k]), max = Math.max(...vals);
      fl.forEach((f, i) => { f.style.width = (vals[i] / max * 100) + '%'; f.closest('.hbar').querySelector('.v').textContent = vals[i].toLocaleString('en-US'); });
      $$('.seg button', c).forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k));
    };
    $$('.seg button', c).forEach(b => b.addEventListener('click', () => set(b.dataset.k))); set('1');
  });
  $$('.chart[data-chart="split"]').forEach(c => {
    const set = k => {
      $$('.col', c).forEach(col => { const v = +col.dataset[k]; col.style.height = (v / 0.7 * 100) + '%'; col.previousElementSibling.textContent = v.toFixed(3); });
      c.classList.toggle('grouped', k === 'g');
      $$('.seg button', c).forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k));
    };
    $$('.seg button', c).forEach(b => b.addEventListener('click', () => set(b.dataset.k))); set('r');
  });
  const grow = c => $$('.fb', c).forEach(b => b.style.setProperty('--w', b.dataset.w + '%'));
  $$('.chart[data-chart="funnel"]').forEach(c => {
    if (reduce || !('IntersectionObserver' in window)) return grow(c);
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { grow(c); io.disconnect(); } }), { threshold: .4 });
    io.observe(c);
  });

  // zoom
  const zoom = $('#zoom');
  $$('[data-zoom]').forEach(b => b.addEventListener('click', () => {
    $('img', zoom).src = b.dataset.zoom; $('img', zoom).alt = $('img', b).alt;
    $('p', zoom).textContent = b.closest('figure').querySelector('figcaption').textContent;
    zoom.showModal();
  }));
  zoom.addEventListener('click', () => zoom.close());

  // citations
  $$('.cite').forEach(b => b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(b.dataset.cite); toast('Citation copied'); } catch { toast('Copy failed: select the text instead'); }
  }));

  // search palette
  const pal = $('#palette'), inp = $('input', pal), ul = $('ul', pal), items = window.PALETTE || [];
  let sel = 0, shown = [];
  const render = () => {
    const q = inp.value.trim().toLowerCase();
    shown = items.filter(i => !q || (i.t + ' ' + i.s).toLowerCase().includes(q)).slice(0, 12);
    sel = Math.min(sel, Math.max(shown.length - 1, 0));
    ul.innerHTML = '';
    if (!shown.length) { const li = document.createElement('li'); li.style.cssText = 'padding:10px 12px;color:var(--muted);font-family:var(--display)'; li.textContent = 'No match. Try a project name, "resume" or "papers".'; ul.append(li); return; }
    shown.forEach((it, i) => { const li = document.createElement('li'), a = document.createElement('a'); a.href = it.h; a.className = i === sel ? 'on' : ''; a.textContent = it.t; const s = document.createElement('small'); s.textContent = it.s; a.append(s); if (it.h.startsWith('http')) { a.target = '_blank'; a.rel = 'noopener'; } li.append(a); ul.append(li); });
  };
  const open = () => { inp.value = ''; sel = 0; render(); pal.showModal(); inp.focus(); };
  $$('[data-palette]').forEach(b => b.addEventListener('click', open));
  addEventListener('keydown', e => { if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); pal.open ? pal.close() : open(); } if (e.key === '/' && !pal.open && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); open(); } });
  inp.addEventListener('input', () => { sel = 0; render(); });
  inp.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown') { e.preventDefault(); sel = Math.min(sel + 1, shown.length - 1); render(); }
    if (e.key === 'ArrowUp') { e.preventDefault(); sel = Math.max(sel - 1, 0); render(); }
    if (e.key === 'Enter' && shown[sel]) { e.preventDefault(); $$('a', ul)[sel].click(); pal.close(); }
  });
  pal.addEventListener('click', e => { if (e.target === pal) pal.close(); if (e.target.closest('a')) pal.close(); });
})();
