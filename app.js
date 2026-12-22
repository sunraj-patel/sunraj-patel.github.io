/* Sunraj Patel site: project sheets, carousel, filters, theme, citations. No dependencies. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const toast = (msg) => { const t = document.createElement('div'); t.className = 'toast'; t.textContent = msg; document.body.append(t); setTimeout(() => t.remove(), 1600); };

  /* theme */
  const root = document.documentElement;
  $('.theme-btn')?.addEventListener('click', () => {
    const t = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = t; localStorage.setItem('theme', t);
  });

  /* filters: hide chips with no matches in their section */
  $$('.filters').forEach(f => {
    const grid = f.nextElementSibling, cards = $$('.card', grid);
    $$('.chip', f).forEach(ch => {
      const k = ch.dataset.f;
      if (k !== 'all' && !cards.some(c => c.dataset.tags.split(' ').includes(k))) ch.hidden = true;
      ch.addEventListener('click', () => {
        $$('.chip', f).forEach(x => x.classList.toggle('on', x === ch));
        cards.forEach(c => c.classList.toggle('hide', k !== 'all' && !c.dataset.tags.split(' ').includes(k)));
      });
    });
  });

  /* reveal on scroll */
  if (!reduce && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    $$('.card, .pubgroup, .xrow, .rrow').forEach((el, i) => { el.classList.add('reveal'); el.style.transitionDelay = (i % 3) * 60 + 'ms'; io.observe(el); });
  }

  /* project sheet */
  const dlg = $('#sheet'), inner = $('#sheet-inner'), zoom = $('#zoom');
  let car = null, lastFocus = null;

  function buildCarousel(el) {
    const track = $('.track', el), figs = $$('figure', track);
    figs.forEach((f, i) => {
      const img = $('img', f), frame = document.createElement('div');
      frame.className = 'frame'; f.insertBefore(frame, img); frame.append(img);
      img.loading = i < 2 ? 'eager' : 'lazy';
      const cap = $('figcaption', f); cap.insertAdjacentHTML('afterbegin', `<b>${i + 1}/${figs.length}</b>`);
      frame.addEventListener('click', () => openZoom(img.src, cap.textContent.replace(/^\d+\/\d+/, '')));
    });
    const prev = Object.assign(document.createElement('button'), { className: 'car-nav prev', innerHTML: '←', ariaLabel: 'Previous figure' });
    const next = Object.assign(document.createElement('button'), { className: 'car-nav next', innerHTML: '→', ariaLabel: 'Next figure' });
    el.append(prev, next);
    const thumbs = document.createElement('div'); thumbs.className = 'thumbs';
    figs.forEach((f, i) => { const b = document.createElement('button'); b.setAttribute('aria-label', 'Figure ' + (i + 1)); b.innerHTML = `<img src="${$('img', f).src}" alt="" loading="lazy">`; b.onclick = () => go(i); thumbs.append(b); });
    el.append(thumbs);
    let idx = 0;
    const go = (i) => { idx = Math.max(0, Math.min(figs.length - 1, i)); track.scrollTo({ left: figs[idx].offsetLeft - track.offsetLeft, behavior: reduce ? 'auto' : 'smooth' }); sync(); };
    const sync = () => { prev.disabled = idx === 0; next.disabled = idx === figs.length - 1; $$('button', thumbs).forEach((b, j) => b.classList.toggle('on', j === idx)); $$('button', thumbs)[idx]?.scrollIntoView({ block: 'nearest', inline: 'nearest' }); };
    prev.onclick = () => go(idx - 1); next.onclick = () => go(idx + 1);
    let t; track.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(() => { const w = track.clientWidth; idx = Math.round(track.scrollLeft / (w + 14)); sync(); }, 80); }, { passive: true });
    sync();
    return { go: (d) => go(idx + d) };
  }

  function openSheet(id, push = true) {
    const tpl = document.getElementById(id); if (!tpl) return;
    lastFocus = document.activeElement;
    inner.replaceChildren(tpl.content.cloneNode(true));
    const h = $('.sheet-head h2', inner); if (h) h.id = 'sheet-title';
    const c = $('.carousel', inner); car = c ? buildCarousel(c) : null;
    const show = () => { if (!dlg.open) dlg.showModal(); inner.scrollTop = 0; };
    if (document.startViewTransition && !reduce && !dlg.open) document.startViewTransition(show); else show();
    if (push && location.hash !== '#' + id) history.pushState({ sheet: id }, '', '#' + id);
    document.title = (h ? h.textContent.trim() + ' · ' : '') + 'Sunraj Patel';
  }
  const baseTitle = document.title;
  function closeSheet(pop = true) {
    if (!dlg.open) return;
    dlg.close();
  }
  dlg.addEventListener('close', () => {
    document.title = baseTitle;
    if (location.hash.startsWith('#p-')) history.pushState({}, '', location.pathname + location.search);
    lastFocus?.focus?.();
  });
  dlg.addEventListener('click', e => { if (e.target === dlg) closeSheet(); });
  $('[data-act="close"]', dlg).onclick = () => closeSheet();
  $('[data-act="share"]', dlg).onclick = async () => { try { await navigator.clipboard.writeText(location.href); toast('Link copied'); } catch { toast(location.href); } };
  document.addEventListener('keydown', e => {
    if (zoom.open) return;
    if (!dlg.open || !car) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); car.go(1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); car.go(-1); }
  });
  $$('.card-link').forEach(a => a.addEventListener('click', e => { e.preventDefault(); openSheet(a.getAttribute('href').slice(1)); }));
  const fromHash = () => { const h = location.hash.slice(1); if (h.startsWith('p-')) openSheet(h, false); else if (dlg.open) dlg.close(); };
  window.addEventListener('popstate', fromHash);
  fromHash();

  /* zoom */
  function openZoom(src, cap) { $('img', zoom).src = src; $('p', zoom).textContent = cap.trim(); zoom.showModal(); }
  zoom.addEventListener('click', () => zoom.close());

  /* citations */
  $$('.cite').forEach(b => b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(b.dataset.cite); b.textContent = 'Copied'; b.classList.add('done'); setTimeout(() => { b.textContent = 'Copy citation'; b.classList.remove('done'); }, 1500); } catch { toast('Copy failed'); }
  }));
})();
