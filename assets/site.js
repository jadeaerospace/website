// Stage rail (tracks which part of the chain is on screen) + scene-frame corner ticks.
(function () {
  document.documentElement.classList.add('js');
  if (!('IntersectionObserver' in window)) {
    document.querySelectorAll('.frame').forEach(function (f) { f.classList.add('in'); });
    return;
  }

  var frames = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('in'); frames.unobserve(e.target); }
    });
  }, { threshold: 0.25 });
  document.querySelectorAll('.frame').forEach(function (f) { frames.observe(f); });

  var links = {};
  document.querySelectorAll('.rail a').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
  var current = null;
  var spy = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      // The hero is not a rail stage: back at the top, no stage is current.
      var id = e.target.classList.contains('hero') ? null : e.target.id;
      if (id === current || (id && !links[id])) return;
      if (current && links[current]) links[current].removeAttribute('aria-current');
      if (id) links[id].setAttribute('aria-current', 'true');
      current = id;
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  Object.keys(links).forEach(function (id) {
    var el = document.getElementById(id);
    if (el) spy.observe(el);
  });
  var hero = document.querySelector('.hero');
  if (hero) spy.observe(hero);
})();

// Light / dark toggle: flips the effective theme and remembers it in this browser.
(function () {
  var btn = document.querySelector('[data-theme-toggle]');
  if (!btn) return;
  btn.addEventListener('click', function () {
    var root = document.documentElement;
    var now = root.dataset.theme || (window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
    var next = now === 'light' ? 'dark' : 'light';
    root.dataset.theme = next;
    try { localStorage.setItem('theme', next); } catch (e) {}
  });
})();

// Overview intro video: custom play overlay + clickable chapter timestamps.
(function () {
  var box = document.querySelector('[data-video-box]');
  if (!box) return;
  var video = box.querySelector('video');
  var cover = box.querySelector('[data-video-play]');
  if (!video) return;
  if (cover) video.controls = false;

  function startAt(sec) {
    if (cover) cover.hidden = true;
    video.controls = true;
    if (typeof sec === 'number' && !isNaN(sec)) {
      if (video.readyState >= 1) {
        video.currentTime = sec;
      } else {
        video.addEventListener('loadedmetadata', function onMeta() {
          video.removeEventListener('loadedmetadata', onMeta);
          video.currentTime = sec;
        });
      }
    }
    var p = video.play();
    if (p && typeof p.catch === 'function') p.catch(function () {});
  }

  if (cover) {
    cover.addEventListener('click', function () { startAt(null); });
  }
  video.addEventListener('play', function () { if (cover) cover.hidden = true; });
  video.addEventListener('ended', function () { if (cover) cover.hidden = false; });

  document.querySelectorAll('[data-seek]').forEach(function (el) {
    el.addEventListener('click', function (ev) {
      ev.stopPropagation();
      var t = parseFloat(el.getAttribute('data-seek'));
      startAt(t);
      if (window.innerWidth <= 1100) {
        box.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
    });
  });
})();

// Mobile navigation drawer (<=1100px): toggle, escape close, link auto-close.
(function () {
  var btn = document.querySelector('[data-menu-toggle]');
  var drawer = document.getElementById('mob-drawer');
  if (!btn || !drawer) return;

  function setOpen(open) {
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    drawer.hidden = !open;
  }

  btn.addEventListener('click', function () {
    setOpen(drawer.hidden);
  });

  drawer.querySelectorAll('[data-drawer-link]').forEach(function (a) {
    a.addEventListener('click', function () { setOpen(false); });
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !drawer.hidden) { setOpen(false); btn.focus(); }
  });

  document.addEventListener('click', function (e) {
    if (!drawer.hidden && !drawer.contains(e.target) && !btn.contains(e.target)) {
      setOpen(false);
    }
  });
})();
