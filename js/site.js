/* Shared by every page: theme toggle, mobile menu, nav background on scroll. */
(function () {
  'use strict';
  var root = document.documentElement;
  var nav = document.querySelector('.nav');
  var toggle = document.querySelector('.theme-toggle');
  var menuBtn = document.querySelector('.menu-toggle');
  var links = document.getElementById('nav-links');
  var T = {
    en: { day: 'Switch to day', night: 'Switch to night' },
    cs: { day: 'Přepnout na den', night: 'Přepnout na noc' },
    pt: { day: 'Mudar para o dia', night: 'Mudar para a noite' },
    de: { day: 'Zum Tag wechseln', night: 'Zur Nacht wechseln' }
  }[(root.lang || 'en').slice(0, 2)] || {};

  function syncTheme() {
    var night = root.dataset.theme === 'night';
    toggle.setAttribute('aria-pressed', String(night));
    toggle.setAttribute('aria-label', night ? T.day : T.night);
  }
  window.setTheme = function (theme) {
    root.dataset.theme = theme;
    try { localStorage.setItem('theme', theme); } catch (e) {}
    syncTheme();
  };
  toggle.addEventListener('click', function () {
    window.setTheme(root.dataset.theme === 'night' ? 'day' : 'night');
  });
  syncTheme();

  // Language buttons: EN / CZ / DE / PT. Each language is its own copy of the
  // site (/, /cs/, /pt/, /de/); a button goes to this same page in that
  // language and remembers the choice (localStorage 'lang').
  var lang = (root.lang || 'en').slice(0, 2);
  function pageFile() {
    return location.pathname.replace(/^\/(cs|pt|de)(\/|$)/, '/').split('/').pop();
  }
  Array.prototype.forEach.call(document.querySelectorAll('.lang button'), function (b) {
    b.setAttribute('aria-pressed', String(b.dataset.lang === lang));
    b.addEventListener('click', function () {
      try { localStorage.setItem('lang', b.dataset.lang); } catch (e) {}
      if (b.dataset.lang === lang) return;
      location.href = '/' + (b.dataset.lang === 'en' ? '' : b.dataset.lang + '/') + pageFile() + location.hash;
    });
  });

  // Mark the current page in the menu
  var here = pageFile() || 'index.html';
  Array.prototype.forEach.call(links.querySelectorAll('a'), function (a) {
    var file = (a.getAttribute('href') || '').replace(/^(cs|pt|de)\//, '') || 'index.html';
    if (file === here) a.setAttribute('aria-current', 'page');
  });

  function setMenu(open) {
    links.classList.toggle('open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
  }
  menuBtn.addEventListener('click', function (e) {
    e.stopPropagation();
    setMenu(!links.classList.contains('open'));
  });
  document.addEventListener('click', function (e) {
    if (!e.target.closest('#nav-links')) setMenu(false);
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });

  // Footer: "Back to the village" fades out here and zooms out on the home page (village.js)
  var back = document.querySelector('.street-view');
  if (back && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    back.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return;   // new tab etc.
      e.preventDefault();
      try { sessionStorage.setItem('zoomOut', '1'); } catch (err) {}
      document.body.classList.add('leaving');
      setTimeout(function () { location.href = back.href; }, 300);
    });
    window.addEventListener('pageshow', function () { document.body.classList.remove('leaving'); });
  }

  function onScroll() { nav.classList.toggle('scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();
