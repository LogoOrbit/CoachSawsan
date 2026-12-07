(() => {
  document.documentElement.classList.add('js');

  const header = document.querySelector('.site-header');
  const bar = document.querySelector('.actionbar');
  const onScroll = () => {
    const y = window.scrollY;
    header && header.classList.toggle('scrolled', y > 16);
    bar && bar.classList.toggle('show', y > 560);
  };
  onScroll();
  addEventListener('scroll', onScroll, { passive: true });

  // Mobile menu
  const btn = document.querySelector('.menu-btn');
  if (btn) {
    const close = () => { document.body.classList.remove('menu-open'); btn.setAttribute('aria-expanded', 'false'); };
    btn.addEventListener('click', () => btn.setAttribute('aria-expanded', String(document.body.classList.toggle('menu-open'))));
    document.querySelectorAll('.nav a').forEach(a => a.addEventListener('click', close));
    addEventListener('keydown', e => e.key === 'Escape' && close());
  }

  // Reveal on scroll
  const els = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    }), { rootMargin: '0px 0px -6% 0px', threshold: .06 });
    els.forEach(el => io.observe(el));
  } else els.forEach(el => el.classList.add('in'));

  // Testimonial slider
  document.querySelectorAll('[data-quotes]').forEach(root => {
    const items = [...root.querySelectorAll('.quote')];
    const dots = [...root.querySelectorAll('.dots button')];
    let i = 0, timer;
    const show = n => {
      i = (n + items.length) % items.length;
      items.forEach((q, k) => q.classList.toggle('is-active', k === i));
      dots.forEach((d, k) => d.setAttribute('aria-current', String(k === i)));
    };
    const auto = () => { clearInterval(timer); timer = setInterval(() => show(i + 1), 9000); };
    root.querySelector('[data-prev]')?.addEventListener('click', () => { show(i - 1); auto(); });
    root.querySelector('[data-next]')?.addEventListener('click', () => { show(i + 1); auto(); });
    dots.forEach((d, k) => d.addEventListener('click', () => { show(k); auto(); }));
    show(0);
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) auto();
  });

  // Certificate lightbox
  const lb = document.querySelector('.lightbox');
  if (lb) {
    const img = lb.querySelector('img'), cap = lb.querySelector('p'), x = lb.querySelector('button');
    let last;
    const close = () => { lb.classList.remove('open'); document.body.style.overflow = ''; last && last.focus(); };
    document.querySelectorAll('[data-full]').forEach(b => b.addEventListener('click', () => {
      last = b; img.src = b.dataset.full; img.alt = b.dataset.alt; cap.textContent = b.dataset.alt;
      lb.classList.add('open'); document.body.style.overflow = 'hidden'; x.focus();
    }));
    x.addEventListener('click', close);
    lb.addEventListener('click', e => e.target === lb && close());
    addEventListener('keydown', e => e.key === 'Escape' && lb.classList.contains('open') && close());
  }

  // Buttons: fill grows from where the pointer enters or the finger taps
  document.querySelectorAll('.btn').forEach(b => {
    const at = e => { const r = b.getBoundingClientRect(); b.style.setProperty('--x', (e.clientX - r.left) + 'px'); b.style.setProperty('--y', (e.clientY - r.top) + 'px'); };
    b.addEventListener('pointerenter', at);
    b.addEventListener('pointerleave', at);
    b.addEventListener('pointerdown', e => {
      at(e);
      if (e.pointerType !== 'mouse') { b.classList.add('tap'); setTimeout(() => b.classList.remove('tap'), 600); }
    });
  });

  // Home hero: intro sequence + scroll parallax (progress written to --p)
  const hero = document.querySelector('[data-parallax]');
  if (hero) {
    const startHero = () => requestAnimationFrame(() => hero.classList.add('hero-in'));
    const reel = document.querySelector('.reel');
    if (reel && document.documentElement.classList.contains('reel-on')) {
      let ended = false;
      const end = () => {
        if (ended) return; ended = true;
        try { sessionStorage.setItem('cs-reel', '1'); } catch (e) {}
        reel.classList.add('reel-out');
        setTimeout(startHero, 350);
        setTimeout(() => { document.documentElement.classList.remove('reel-on'); reel.remove(); }, 1100);
      };
      requestAnimationFrame(() => reel.classList.add('reel-play'));
      setTimeout(end, 3300);
      reel.addEventListener('click', end);
      addEventListener('keydown', end, { once: true });
    } else {
      reel && reel.remove();
      startHero();
    }
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      let ticking = false;
      const set = () => {
        const h = hero.offsetHeight || 1;
        const p = Math.min(1, Math.max(0, scrollY / h));
        hero.style.setProperty('--p', p.toFixed(4));
        ticking = false;
      };
      addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(set); } }, { passive: true });
      set();
    }
  }

  const yr = document.querySelector('[data-year]');
  if (yr) yr.textContent = new Date().getFullYear();
})();
