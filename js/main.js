/* Power Gauge Pro — interactions */
(() => {
  'use strict';

  // Nav scroll state + mobile burger
  const nav = document.querySelector('.nav');
  if (nav) {
    const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 24);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    const burger = nav.querySelector('.nav__burger');
    burger && burger.addEventListener('click', () => nav.classList.toggle('open'));
    nav.querySelectorAll('.nav__links a').forEach(a =>
      a.addEventListener('click', () => nav.classList.remove('open')));
  }

  // Scroll-reveal
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  // Hero load reveal
  requestAnimationFrame(() => document.querySelector('.hero')?.classList.add('loaded'));

  // Animated counters
  const animateNumber = (el, to, dur = 1800, suffix = '') => {
    const start = performance.now();
    const from = 0;
    const step = (t) => {
      const p = Math.min((t - start) / dur, 1);
      const eased = 1 - Math.pow(1 - p, 3);
      const v = from + (to - from) * eased;
      el.textContent = (Number.isInteger(to) ? Math.floor(v) : v.toFixed(1)).toString() + suffix;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const counterIO = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        const el = e.target;
        const to = parseFloat(el.dataset.to);
        const suffix = el.dataset.suffix || '';
        animateNumber(el, to, 1600, suffix);
        counterIO.unobserve(el);
      }
    });
  }, { threshold: 0.5 });
  document.querySelectorAll('[data-counter]').forEach(el => counterIO.observe(el));

  // Gauge sweep
  const sweepGauge = () => {
    const svgs = document.querySelectorAll('.gauge-svg .arc');
    svgs.forEach(arc => {
      const len = arc.getTotalLength();
      arc.style.strokeDasharray = len;
      arc.style.strokeDashoffset = len;
      const rpmEl = arc.closest('.gauges__visual')?.querySelector('.rpm');
      const target = 0.82; // portion of the arc to fill
      let start;
      const dur = 2400;
      const run = (t) => {
        start ??= t;
        const p = Math.min((t - start) / dur, 1);
        const eased = 1 - Math.pow(1 - p, 4);
        arc.style.strokeDashoffset = len * (1 - eased * target);
        if (rpmEl) rpmEl.textContent = Math.floor(eased * 7850).toLocaleString();
        if (p < 1) requestAnimationFrame(run);
      };
      const observer = new IntersectionObserver((entries) => {
        if (entries[0].isIntersecting) { requestAnimationFrame(run); observer.disconnect(); }
      }, { threshold: 0.4 });
      observer.observe(arc.closest('.gauges__visual'));
    });
  };
  sweepGauge();

  // Cursor glow
  const glow = document.createElement('div');
  glow.className = 'cursor-glow';
  document.body.appendChild(glow);
  window.addEventListener('pointermove', (e) => {
    glow.style.left = e.clientX + 'px';
    glow.style.top = e.clientY + 'px';
  }, { passive: true });

  // FAQ accordion
  document.querySelectorAll('.faq-item').forEach(item => {
    item.addEventListener('click', () => item.classList.toggle('open'));
  });

  // Live ticker for hero dash cells
  const liveCells = document.querySelectorAll('[data-live]');
  if (liveCells.length) {
    const jitter = (base, range) => base + (Math.random() - 0.5) * range;
    setInterval(() => {
      liveCells.forEach(el => {
        const kind = el.dataset.live;
        if (kind === 'rpm') el.textContent = Math.floor(jitter(6420, 280)).toLocaleString();
        if (kind === 'speed') el.textContent = Math.floor(jitter(134, 6));
        if (kind === 'gear') {} // static
        if (kind === 'boost') el.textContent = jitter(18.4, 1.2).toFixed(1);
        if (kind === 'temp') el.textContent = Math.floor(jitter(214, 4));
        if (kind === 'oil') el.textContent = Math.floor(jitter(72, 3));
        if (kind === 'bat') el.textContent = jitter(14.2, 0.3).toFixed(1);
        if (kind === 'lap') el.textContent = `1:${Math.floor(jitter(28, 2)).toString().padStart(2,'0')}.${Math.floor(Math.random()*99).toString().padStart(2,'0')}`;
      });
    }, 600);
  }

  // Home hero: scroll-linked zoom-in (no vertical translate)
  const heroBg = document.querySelector('.hero__bg');
  const heroSection = document.querySelector('.hero');
  if (heroBg && heroSection) {
    const onHeroScroll = () => {
      const h = heroSection.offsetHeight || 1;
      const p = Math.max(0, Math.min(1, window.scrollY / h));
      const scale = 1 + p * 0.25;              // 1.0 -> 1.25 zoom in
      const brightness = 1 - p * 0.35;         // gradual darken
      const blur = p * 4;                      // soft focus as it recedes
      heroBg.style.transform = `scale(${scale.toFixed(3)})`;
      heroBg.style.filter = `brightness(${brightness.toFixed(3)}) contrast(1.05) saturate(${(0.9 - p * 0.2).toFixed(3)}) blur(${blur.toFixed(2)}px)`;
    };
    window.addEventListener('scroll', onHeroScroll, { passive: true });
    onHeroScroll();
  }

  // Newsletter pseudo-submit
  document.querySelectorAll('.nl__form').forEach(form => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const btn = form.querySelector('button');
      const input = form.querySelector('input');
      btn.textContent = 'LOCKED IN';
      input.value = '';
      input.placeholder = "You're on the grid. Watch your inbox.";
      setTimeout(() => { btn.textContent = 'SUBSCRIBE'; input.placeholder = "YOUR@EMAIL.COM"; }, 4000);
    });
  });

  // Year in footer
  document.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());

  // ============================================================
  // 3D SCROLL PARALLAX (unified engine)
  // ============================================================
  const parallaxEls = Array.from(document.querySelectorAll('[data-parallax]')).map(el => {
    const speed = parseFloat(el.dataset.parallax) || 0.2;
    const rotate = parseFloat(el.dataset.rotate) || 0;
    const scale = parseFloat(el.dataset.scale) || 0;
    return { el, speed, rotate, scale };
  });
  const pageHero = document.querySelector('.page-hero');
  const pageHeroBg = document.querySelector('.page-hero__bg');
  requestAnimationFrame(() => pageHero?.classList.add('loaded'));

  let scrollY = window.scrollY;
  const onRaf = () => {
    const vh = window.innerHeight;
    scrollY = window.scrollY;
    // page-hero dynamic: subtle scale + brightness shift, NO vertical translate
    if (pageHero && pageHeroBg) {
      const h = pageHero.offsetHeight || 1;
      const p = Math.max(0, Math.min(1, scrollY / h));
      const scale = 1.08 - p * 0.04;       // 1.08 -> 1.04 (gentle zoom-out as you scroll)
      const brightness = 1 - p * 0.35;     // darken as it leaves
      const blur = p * 3;                  // slight blur as it exits (px)
      const hueShift = p * 6;              // tiny warm shift
      pageHeroBg.style.transform = `scale(${scale.toFixed(3)})`;
      pageHeroBg.style.filter = `brightness(${brightness.toFixed(3)}) saturate(${(1 - p * 0.2).toFixed(3)}) blur(${blur.toFixed(2)}px) hue-rotate(${hueShift}deg)`;
    }
    // generic parallax
    parallaxEls.forEach(({ el, speed, rotate, scale }) => {
      const rect = el.getBoundingClientRect();
      const center = rect.top + rect.height / 2;
      const progress = (center - vh / 2) / vh; // -1 .. +1 across viewport
      const ty = -progress * 100 * speed;
      const r = progress * rotate;
      const s = 1 + progress * scale;
      el.style.transform = `translate3d(0, ${ty.toFixed(2)}px, 0) rotate(${r.toFixed(3)}deg) scale(${s.toFixed(3)})`;
    });
    // scroll-ring rotation
    document.querySelectorAll('.scroll-ring').forEach(r => {
      r.style.transform = `rotate(${scrollY * 0.05}deg)`;
    });
  };
  let ticking = false;
  const schedule = () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { onRaf(); ticking = false; }); } };
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule);
  schedule();

  // ============================================================
  // 3D TILT on hover (mouse-driven)
  // ============================================================
  const tiltTargets = document.querySelectorAll('.tilt, .feat, .price-card, .ecu-card, .dash-panel, .product-stage__image');
  tiltTargets.forEach(el => {
    el.style.transformStyle = 'preserve-3d';
    let raf = null;
    const onMove = (e) => {
      const r = el.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width;
      const y = (e.clientY - r.top) / r.height;
      const rx = (0.5 - y) * 10;
      const ry = (x - 0.5) * 12;
      if (raf) cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        el.style.transform = `perspective(1000px) rotateX(${rx}deg) rotateY(${ry}deg) translateZ(6px)`;
      });
    };
    const onLeave = () => {
      if (raf) cancelAnimationFrame(raf);
      el.style.transform = '';
    };
    el.addEventListener('pointermove', onMove);
    el.addEventListener('pointerleave', onLeave);
  });

  // (Home hero uses scroll-driven zoom — no mouse parallax to avoid fighting the transform.)

  // ============================================================
  // Split-text reveal
  // ============================================================
  const splitIO = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); splitIO.unobserve(e.target); } });
  }, { threshold: 0.3 });
  document.querySelectorAll('.split-reveal').forEach(el => splitIO.observe(el));

  // ============================================================
  // Product-stage render: scroll-linked 3D rotation
  // ============================================================
  const stageImg = document.querySelector('.product-stage__image');
  if (stageImg) {
    const stage = stageImg.closest('.product-stage');
    const onStageScroll = () => {
      const r = stage.getBoundingClientRect();
      const vh = window.innerHeight;
      const p = Math.max(-1, Math.min(1, (r.top + r.height / 2 - vh / 2) / vh));
      stageImg.style.transform = `perspective(1600px) rotateX(${p * 10 + 6}deg) rotateY(${p * -4}deg) translateY(${p * -40}px)`;
    };
    window.addEventListener('scroll', onStageScroll, { passive: true });
    onStageScroll();
  }
})();
