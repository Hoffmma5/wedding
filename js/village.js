/* Homepage: village hotspots, orange tree, party mode, scroll into the story map. */
(function () {
  'use strict';
  var LANG = (document.documentElement.lang || 'en').slice(0, 2);
  var LOCALE = { en: 'en-GB', cs: 'cs-CZ', pt: 'pt-PT', de: 'de-DE' }[LANG] || 'en-GB';
  var T = {
    en: { waiting: 'Wherever you are, the Algarve is waiting for you.', finding: 'Finding your way to Tavira…',
          there: 'You’re already in Tavira! See you at the long table.',
          far: function (km, dir) { return 'You’re ' + km + ' km from Tavira. Head ' + dir + ' – we’ll keep a seat for you.'; },
          plane: function (h) { return ' (About ' + h + ' h by plane.)'; },
          dirs: ['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west'],
          noProblem: 'No problem – wherever you are, the Algarve is waiting for you.',
          sun: 'Bring back the Sun', night: 'Turn the night on',
          lampOff: 'Turn off the street lamp (day mode)', lampOn: 'Light the street lamp (night mode)',
          juice: 'That’s enough for a glass of fresh orange juice. See you in Tavira!',
          party: 'Welcome to the party! Eat well, dance lots, love always.', story: 'Our story – ArcGIS StoryMap' },
    cs: { waiting: 'Ať jste kdekoli, Algarve na vás čeká.', finding: 'Hledám cestu do Taviry…',
          there: 'Už jste v Taviře! Uvidíme se u dlouhého stolu.',
          far: function (km, dir) { return 'Jste ' + km + ' km od Taviry. Vydejte se ' + dir + ' – místo vám podržíme.'; },
          plane: function (h) { return ' (Letadlem asi ' + h + ' h.)'; },
          dirs: ['na sever', 'na severovýchod', 'na východ', 'na jihovýchod', 'na jih', 'na jihozápad', 'na západ', 'na severozápad'],
          noProblem: 'Nevadí – ať jste kdekoli, Algarve na vás čeká.',
          sun: 'Vrátit sluníčko', night: 'Rozsvítit noc',
          lampOff: 'Zhasnout lampu (denní režim)', lampOn: 'Rozsvítit lampu (noční režim)',
          juice: 'To stačí na sklenici čerstvého pomerančového džusu. Uvidíme se v Taviře!',
          party: 'Vítejte na párty! Dobře se najezte, hodně tančete, milujte navždy.', story: 'Náš příběh – ArcGIS StoryMap' },
    pt: { waiting: 'Estejam onde estiverem, o Algarve está à vossa espera.', finding: 'A procurar o caminho para Tavira…',
          there: 'Já estão em Tavira! Vemo-nos na mesa comprida.',
          far: function (km, dir) { return 'Estão a ' + km + ' km de Tavira. Sigam para ' + dir + ' – guardamos-vos um lugar.'; },
          plane: function (h) { return ' (Cerca de ' + h + ' h de avião.)'; },
          dirs: ['norte', 'nordeste', 'este', 'sudeste', 'sul', 'sudoeste', 'oeste', 'noroeste'],
          noProblem: 'Não faz mal – estejam onde estiverem, o Algarve está à vossa espera.',
          sun: 'Trazer o sol de volta', night: 'Acender a noite',
          lampOff: 'Apagar o candeeiro (modo dia)', lampOn: 'Acender o candeeiro (modo noite)',
          juice: 'Já chega para um copo de sumo de laranja fresco. Vemo-nos em Tavira!',
          party: 'Bem-vindos à festa! Comam bem, dancem muito, amem sempre.', story: 'A nossa história – ArcGIS StoryMap' },
    de: { waiting: 'Wo auch immer ihr seid, die Algarve wartet auf euch.', finding: 'Wir suchen euren Weg nach Tavira…',
          there: 'Ihr seid schon in Tavira! Wir sehen uns an der langen Tafel.',
          far: function (km, dir) { return 'Ihr seid ' + km + ' km von Tavira entfernt. Richtung ' + dir + ' – wir halten euch einen Platz frei.'; },
          plane: function (h) { return ' (Etwa ' + h + ' Std. mit dem Flugzeug.)'; },
          dirs: ['Norden', 'Nordosten', 'Osten', 'Südosten', 'Süden', 'Südwesten', 'Westen', 'Nordwesten'],
          noProblem: 'Kein Problem – wo auch immer ihr seid, die Algarve wartet auf euch.',
          sun: 'Die Sonne zurückholen', night: 'Die Nacht anknipsen',
          lampOff: 'Laterne ausmachen (Tagmodus)', lampOn: 'Laterne anmachen (Nachtmodus)',
          juice: 'Das reicht für ein Glas frischen Orangensaft. Wir sehen uns in Tavira!',
          party: 'Willkommen auf der Party! Gut essen, viel tanzen, für immer lieben.', story: 'Unsere Geschichte – ArcGIS StoryMap' }
  }[LANG] || {};

  var hero = document.querySelector('.hero');
  var picture = document.querySelector('.picture');
  var scroller = document.querySelector('.hero-scroll');
  var spots = Array.prototype.slice.call(document.querySelectorAll('.go'));
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Back from a footer: zoom out from the street to the whole village ---------- */

  var html = document.documentElement;
  if (html.classList.contains('returning')) {
    requestAnimationFrame(function () {
      requestAnimationFrame(function () {
        html.classList.add('zooming-out');
        html.classList.remove('returning');
        setTimeout(function () { html.classList.remove('zooming-out'); }, 800);
      });
    });
  }

  /* ---------- Hotspots: hover/tap shows the label, click walks in ---------- */

  var lastPointer = 'mouse';
  document.addEventListener('pointerdown', function (e) { lastPointer = e.pointerType; }, true);

  function closeAll(except) {
    spots.forEach(function (s) { if (s !== except) s.classList.remove('open'); });
  }

  function walkIn(spot) {
    var href = spot.getAttribute('href');
    if (reduceMotion) { location.href = href; return; }
    var h = hero.getBoundingClientRect();
    var b = spot.getBoundingClientRect();
    hero.style.setProperty('--ox', (b.left + b.width / 2 - h.left) + 'px');
    hero.style.setProperty('--oy', (b.top + b.height / 2 - h.top) + 'px');
    spot.classList.add('open');
    document.body.classList.add('entering');
    setTimeout(function () { location.href = href; }, 450);
  }

  spots.forEach(function (spot) {
    spot.addEventListener('click', function (e) {
      if (spot.dataset.held) { e.preventDefault(); delete spot.dataset.held; return; }   // a long press already did its thing
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return;   // new tab etc.
      e.preventDefault();
      // Touch has no hover: first tap shows the label (and opens a door), second tap goes in
      if (lastPointer === 'touch' && !spot.classList.contains('open')) {
        closeAll(spot);
        spot.classList.add('open');
        return;
      }
      walkIn(spot);
    });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.go')) closeAll(null); });
  window.addEventListener('pageshow', function () {
    document.body.classList.remove('entering');
    closeAll(null);
  });

  /* ---------- Weathervane: press and hold → it points to where you are ----------
     A normal click still opens the weather page. Holding asks (once) for the
     visitor's location, turns the arrow from Tavira towards them and tells
     them how far away Tavira is. Nothing is stored or sent anywhere. */

  var TAVIRA = { lat: 37.1273, lon: -7.6486 };
  var vane = document.querySelector('.vane');
  var vaneArrow = vane.querySelector('.vane-arrow');
  var holdTimer = null, homeTimer = null;

  function toRad(d) { return d * Math.PI / 180; }
  function distanceKm(a, b) {
    var dLat = toRad(b.lat - a.lat), dLon = toRad(b.lon - a.lon);
    var h = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
            Math.cos(toRad(a.lat)) * Math.cos(toRad(b.lat)) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return 6371 * 2 * Math.asin(Math.sqrt(h));
  }
  function bearing(a, b) {                       // initial great-circle bearing from a to b, degrees from north
    var y = Math.sin(toRad(b.lon - a.lon)) * Math.cos(toRad(b.lat));
    var x = Math.cos(toRad(a.lat)) * Math.sin(toRad(b.lat)) -
            Math.sin(toRad(a.lat)) * Math.cos(toRad(b.lat)) * Math.cos(toRad(b.lon - a.lon));
    return (Math.atan2(y, x) * 180 / Math.PI + 360) % 360;
  }
  function compassWord(deg) {
    return T.dirs[Math.round(deg / 45) % 8];
  }

  function pointHome() {
    var say = window.toast || function () {};
    if (!navigator.geolocation) { say(T.waiting); return; }
    say(T.finding, 2500);
    navigator.geolocation.getCurrentPosition(function (pos) {
      var you = { lat: pos.coords.latitude, lon: pos.coords.longitude };
      var km = distanceKm(TAVIRA, you);
      var toYou = bearing(TAVIRA, you);          // the arrow (standing in Tavira) points towards you
      var toTavira = bearing(you, TAVIRA);
      // rotateY: 0° = arrow head east, +90° = head away from us (north), so turn = 90° − bearing
      var turn = 90 - toYou;
      vaneArrow.classList.add('pointing');
      vaneArrow.style.setProperty('--turn', (turn + 720) + 'deg');
      var msg;
      if (km < 25) msg = T.there;
      else {
        var nice = km < 100 ? Math.round(km) : Math.round(km / 10) * 10;
        msg = T.far(nice.toLocaleString(LOCALE), compassWord(toTavira));
        if (km > 500) msg += T.plane((Math.max(1, Math.round((km / 800 + .5) * 2) / 2)).toLocaleString(LOCALE));
      }
      say(msg, 7000);
      clearTimeout(homeTimer);
      homeTimer = setTimeout(function () {
        vaneArrow.classList.remove('pointing');
        vaneArrow.style.removeProperty('--turn');
      }, 9000);
    }, function () {
      say(T.noProblem, 4500);
    }, { enableHighAccuracy: false, timeout: 10000, maximumAge: 600000 });
  }

  vane.addEventListener('pointerdown', function () {
    delete vane.dataset.held;
    clearTimeout(holdTimer);
    vane.classList.add('holding');
    holdTimer = setTimeout(function () {
      vane.dataset.held = '1';
      vane.classList.remove('holding');
      pointHome();
    }, 650);
  });
  ['pointerup', 'pointerleave', 'pointercancel'].forEach(function (ev) {
    vane.addEventListener(ev, function () { clearTimeout(holdTimer); vane.classList.remove('holding'); });
  });
  vane.addEventListener('contextmenu', function (e) { e.preventDefault(); });   // no long-press menu on phones

  /* ---------- Street lamp: switches day / night ---------- */

  var root = document.documentElement;
  var lamp = document.querySelector('.lamp');
  var lampTip = lamp.querySelector('.tip');
  function syncLamp() {
    var night = root.dataset.theme === 'night';
    lampTip.textContent = night ? T.sun : T.night;
    lamp.setAttribute('aria-label', night ? T.lampOff : T.lampOn);
    lamp.setAttribute('aria-pressed', String(night));
  }
  lamp.addEventListener('click', function () {
    window.setTheme(root.dataset.theme === 'night' ? 'day' : 'night');
  });
  new MutationObserver(syncLamp).observe(root, { attributes: true, attributeFilter: ['data-theme'] });
  syncLamp();

  /* ---------- Night: four special stars, our loved ones ----------
     Hover or focus shows the name; a tap toggles it on touch screens. */

  var memories = Array.prototype.slice.call(document.querySelectorAll('.memory-star'));
  memories.forEach(function (star) {
    star.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = !star.classList.contains('open');
      memories.forEach(function (m) { m.classList.remove('open'); m.setAttribute('aria-expanded', 'false'); });
      star.classList.toggle('open', open);
      star.setAttribute('aria-expanded', String(open));
    });
  });
  document.addEventListener('click', function () {
    memories.forEach(function (m) { m.classList.remove('open'); m.setAttribute('aria-expanded', 'false'); });
  });

  /* ---------- Orange tree ---------- */

  var shaken = 0;
  document.querySelector('.tree').addEventListener('click', function () {
    shaken++;
    if (shaken === 10 && window.toast) {
      window.toast(T.juice, 5000);
    }
    var o = document.createElement('span');
    var x = 500 + Math.random() * 230;        // canopy, picture pixels
    var y = 300 + Math.random() * 170;
    o.className = 'orange';
    o.style.left = (x / 1926 * 100) + '%';
    o.style.top = ((y + 360) / 1177 * 100) + '%';
    o.style.setProperty('--floor', ((690 + Math.random() * 25 + 360) / 1177 * 100) + '%');
    o.style.setProperty('--roll', ((Math.random() < .5 ? -1 : 1) * (15 + Math.random() * 50)) + 'px');
    o.style.setProperty('--dur', (0.55 + (700 - y) / 700).toFixed(2) + 's');
    picture.appendChild(o);
    setTimeout(function () { o.remove(); }, 4500);
  });

  /* ---------- Wedding weekend (1–3 Oct 2027): party mode ----------
     Preview any time by adding ?party to the address. */

  var now = new Date();
  var party = (now >= new Date(2027, 9, 1) && now < new Date(2027, 9, 4)) || /[?&]party(=|&|$)/.test(location.search);
  if (party) {
    document.documentElement.classList.add('party');
    picture.appendChild(bunting());
    try {
      if (!sessionStorage.getItem('partyHello')) {
        sessionStorage.setItem('partyHello', '1');
        setTimeout(function () { window.toast && window.toast(T.party, 6000); }, 1200);
      }
    } catch (e) {}
  }

  // Strings of paper flags between the chimneys (picture pixels; the sky is negative y)
  function bunting() {
    var NS = 'http://www.w3.org/2000/svg';
    var svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('class', 'bunting');
    svg.setAttribute('viewBox', '0 -360 1926 1177');
    svg.setAttribute('preserveAspectRatio', 'none');
    svg.setAttribute('aria-hidden', 'true');
    var colours = ['#2f5fb5', '#f2b705', '#e8664a', '#7b8152', '#fff6e0'];
    [[205, 70, 690, 270, 1165, 72], [1173, 72, 1490, 240, 1800, 70]].forEach(function (g, gi) {
      var x0 = g[0], y0 = g[1], cx = g[2], cy = g[3], x1 = g[4], y1 = g[5];
      var line = document.createElementNS(NS, 'path');
      line.setAttribute('class', 'string');
      line.setAttribute('d', 'M' + x0 + ' ' + y0 + 'Q' + cx + ' ' + cy + ' ' + x1 + ' ' + y1);
      svg.appendChild(line);
      var n = Math.round((x1 - x0) / 46);
      for (var i = 1; i < n; i++) {
        var t = i / n, u = 1 - t;
        var x = u * u * x0 + 2 * u * t * cx + t * t * x1;
        var y = u * u * y0 + 2 * u * t * cy + t * t * y1;
        var dx = 2 * u * (cx - x0) + 2 * t * (x1 - cx);
        var dy = 2 * u * (cy - y0) + 2 * t * (y1 - cy);
        var ang = Math.atan2(dy, dx) * 180 / Math.PI;
        var flag = document.createElementNS(NS, 'path');
        flag.setAttribute('d', 'M-15 0L15 0L0 36Z');
        flag.setAttribute('fill', colours[(i + gi * 2) % colours.length]);
        flag.setAttribute('stroke', 'rgba(90,70,50,.25)');
        flag.setAttribute('transform', 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + ang.toFixed(1) + ')');
        svg.appendChild(flag);
      }
    });
    return svg;
  }

  /* ---------- Small screens: start in the middle of the street ---------- */

  if (scroller.scrollWidth > scroller.clientWidth) {
    scroller.scrollLeft = (scroller.scrollWidth - scroller.clientWidth) * 0.42;
    var hint = document.querySelector('.swipe-hint');
    // listen only after our own initial scroll has settled, so the hint stays until the visitor swipes
    if (hint) setTimeout(function () {
      scroller.addEventListener('scroll', function () { hint.classList.add('gone'); }, { once: true, passive: true });
    }, 400);
  }

  /* ---------- Scroll: village fades out, story map grows in ---------- */

  var story = document.querySelector('.story');
  var frame = story.querySelector('.story-frame');
  var storyUrl = (story.dataset.storymap || '').trim();
  var loaded = false;

  function loadStory() {
    if (loaded || !storyUrl) return;
    loaded = true;
    var f = document.createElement('iframe');
    f.src = storyUrl;
    f.title = T.story;
    f.allow = 'fullscreen; geolocation';
    f.allowFullscreen = true;
    frame.innerHTML = '';
    frame.appendChild(f);
  }

  var ticking = false;
  function onScroll() {
    ticking = false;
    var vh = window.innerHeight;
    hero.style.setProperty('--leave', Math.min(1, Math.max(0, scrollY / (hero.offsetHeight * .6))).toFixed(3));
    var ft = frame.getBoundingClientRect().top;
    story.style.setProperty('--p', Math.min(1, Math.max(0, (vh - ft) / (vh * .8))).toFixed(3));
    if (ft < vh * 2) loadStory();
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();
})();
