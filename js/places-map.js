/* "Our favourites" map on the Algarve page — ArcGIS Maps SDK for JavaScript.
   Uses js/arcgis-common.js (SDK loading + Marek's "Azulejo Complete" basemap).

   Places live in assets/data/places.geojson. Each feature needs:
     name      – shown on the marker popup and in the list
     category  – "beach", "food", "sight" (things to do, with kids too) or "venue"
     area      – the town or stretch of coast, shown under the name
     tip       – one or two sentences from you
   Add, remove or move points there (e.g. with geojson.io) and the map follows.

   Overview inset: the same azulejo tiles at small scale; it follows the main map and frames it. */
(function () {
  'use strict';

  var WM = window.WeddingMaps;
  var LANG = (document.documentElement.lang || 'en').slice(0, 2);
  var T = {
    en: { beach: 'Beaches', food: 'Eat & drink', sight: 'Things to do', venue: 'The wedding', km: 'km from the Quinta',
          google: 'See it on Google Maps', failed: 'The map could not load right now – the list has everything.',
          full: 'Full screen', exitFull: 'Exit full screen' },
    cs: { beach: 'Pláže', food: 'Jídlo a pití', sight: 'Co podniknout', venue: 'Svatba', km: 'km od Quinty',
          google: 'Zobrazit v Google Mapách', failed: 'Mapu se teď nepodařilo načíst – v seznamu je ale všechno.',
          full: 'Celá obrazovka', exitFull: 'Zavřít celou obrazovku' },
    pt: { beach: 'Praias', food: 'Comer e beber', sight: 'O que fazer', venue: 'O casamento', km: 'km da Quinta',
          google: 'Ver no Google Maps', failed: 'Não foi possível carregar o mapa agora – a lista tem tudo.',
          full: 'Ecrã inteiro', exitFull: 'Sair do ecrã inteiro' },
    de: { beach: 'Strände', food: 'Essen & Trinken', sight: 'Unternehmungen', venue: 'Die Hochzeit', km: 'km von der Quinta',
          google: 'In Google Maps ansehen', failed: 'Die Karte lädt gerade nicht – in der Liste steht alles.',
          full: 'Vollbild', exitFull: 'Vollbild beenden' }
  }[LANG] || {};
  // A place's text in this page's language: name_cs, area_pt, tip_de … (English if missing)
  function inLang(p, field) { return p[field + '_' + LANG] || p[field] || ''; }
  // Full addresses: the ArcGIS SDK loads these itself and ignores <base href="/">,
  // which the /cs/, /pt/ and /de/ pages rely on
  function abs(path) { return new URL(path, document.baseURI).href; }
  var DATA = abs('assets/data/places.geojson');

  var CATS = {
    // One family of simple round icons in the page ink (assets/map/*.svg)
    beach: { label: T.beach, icon: abs('assets/map/beach.svg'), w: 26, h: 26 },
    food:  { label: T.food, icon: abs('assets/map/food.svg'),  w: 26, h: 26 },
    sight: { label: T.sight, icon: abs('assets/map/sight.svg'), w: 26, h: 26 },
    venue: { label: T.venue, icon: abs('assets/map/venue.svg'), w: 30, h: 30 }
  };

  var mapEl = document.getElementById('places-map');
  if (!mapEl) return;
  var listEl = document.getElementById('places-list');
  var chips = Array.prototype.slice.call(document.querySelectorAll('.place-chips button'));
  if (!WM) return;

  /* ---------- the list under the map works even before / without the SDK ---------- */

  var places = [];
  var api = null;          // filled in once the map is ready: { focus(place), filter(cat) }
  var activeCat = '';

  fetch(DATA).then(function (r) { return r.json(); }).then(function (geo) {
    places = geo.features.map(function (f) {
      var p = f.properties;
      return { name: p.name, area: p.area, label: inLang(p, 'name'), where: inLang(p, 'area'), tip: inLang(p, 'tip'),
               category: p.category, lon: f.geometry.coordinates[0], lat: f.geometry.coordinates[1] };
    });
    renderList();
  });

  // Straight-line distance from the Quinta, rounded: "12 km from the Quinta"
  var QUINTA = { lon: -7.75093, lat: 37.15356 };
  function fromQuinta(lon, lat) {
    var R = 6371, rad = Math.PI / 180;
    var dLat = (lat - QUINTA.lat) * rad, dLon = (lon - QUINTA.lon) * rad;
    var h = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
            Math.cos(QUINTA.lat * rad) * Math.cos(lat * rad) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
    var km = 2 * R * Math.asin(Math.sqrt(h));
    return km < 1 ? '' : (km < 10 ? Math.round(km) : Math.round(km / 5) * 5) + '&nbsp;' + T.km;
  }

  // The place itself on Google Maps (reviews, photos, opening hours), found by
  // its name and area, so guests can decide whether to go
  function onGoogle(p) {
    return 'https://www.google.com/maps/search/?api=1&query=' +
      encodeURIComponent(p.name + (p.area ? ', ' + p.area : '') + ', Portugal');
  }

  // Compact side list: icon + name + category. The details live in the map popup.
  // (Without the map, a click shows the tip inline so nothing is ever lost.)
  function renderList() {
    if (!listEl) return;
    listEl.innerHTML = '';
    places.filter(function (p) { return !activeCat || p.category === activeCat || p.category === 'venue'; })
      .forEach(function (p) {
        var c = CATS[p.category] || CATS.sight;
        var li = document.createElement('li');
        li.className = 'place place-' + p.category;
        li.dataset.name = p.name;
        li.innerHTML =
          '<span class="place-icon"><img src="' + c.icon + '" alt="" width="' + c.w + '" height="' + c.h + '"></span>' +
          '<span class="place-text"><b>' + escapeHtml(p.label) + '</b><span class="place-cat">' + c.label + '</span></span>' +
          '<span class="place-tip">' + (p.where ? escapeHtml(p.where) + '. ' : '') + escapeHtml(p.tip) + ' <a href="' + onGoogle(p) + '" target="_blank" rel="noopener">' + T.google + '&nbsp;&nearr;</a></span>';
        li.tabIndex = 0;
        li.setAttribute('role', 'button');
        function pick(e) {
          if (e && e.target.closest('a')) return;
          setActive(p.name);
          if (api) {
            api.focus(p);
            var r = mapEl.getBoundingClientRect();          // on phones the map sits above the list
            if (r.bottom < 60 || r.top > window.innerHeight - 60) mapEl.scrollIntoView({ behavior: 'smooth', block: 'center' });
          } else {
            li.classList.toggle('show-tip');
          }
        }
        li.addEventListener('click', pick);
        li.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); } });
        listEl.appendChild(li);
      });
  }

  function setActive(name) {
    if (!listEl) return;
    Array.prototype.forEach.call(listEl.children, function (li) {
      var on = li.dataset.name === name;
      li.setAttribute('aria-current', on ? 'true' : 'false');
      if (on) {                                          // keep the row in view inside the list only
        var top = li.offsetTop - listEl.offsetTop, bottom = top + li.offsetHeight;
        if (top < listEl.scrollTop || bottom > listEl.scrollTop + listEl.clientHeight) {
          listEl.scrollTo({ top: top - 8, behavior: 'smooth' });
        }
      }
    });
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (ch) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch];
    });
  }

  chips.forEach(function (b) {
    b.addEventListener('click', function () {
      activeCat = b.dataset.cat || '';
      chips.forEach(function (c) { c.setAttribute('aria-pressed', String(c === b)); });
      renderList();
      if (api) api.filter(activeCat);
    });
  });

  /* ---------- load the ArcGIS SDK only when the map is about to scroll into view ---------- */

  WM.whenNear(mapEl, function () {
    WM.load([
      'esri/Map', 'esri/Basemap', 'esri/views/MapView', 'esri/layers/GeoJSONLayer',
      'esri/layers/WebTileLayer', 'esri/layers/VectorTileLayer', 'esri/Graphic', 'esri/core/reactiveUtils'
    ]).then(function (m) { build.apply(null, m); }).catch(function (err) {
      console.error('[wedding map]', err);
      mapEl.classList.add('failed');
      mapEl.textContent = T.failed;
    });
  });

  function build(Map, Basemap, MapView, GeoJSONLayer, WebTileLayer, VectorTileLayer, Graphic, reactiveUtils) {
    var renderer = {
      type: 'unique-value',
      field: 'category',
      uniqueValueInfos: Object.keys(CATS).map(function (k) {
        var c = CATS[k];
        return { value: k, label: c.label, symbol: { type: 'picture-marker', url: c.icon, width: c.w + 'px', height: c.h + 'px' } };
      })
    };

    var layer = new GeoJSONLayer({
      url: DATA,
      outFields: ['*'],
      renderer: renderer,
      popupTemplate: {
        title: function (e) { return inLang(e.graphic.attributes, 'name'); },
        content: function (e) {
          var a = e.graphic.attributes, g = e.graphic.geometry;
          var c = CATS[a.category] || CATS.sight;
          var div = document.createElement('div');
          div.className = 'place-popup place-popup-' + a.category;
          var dist = a.category === 'venue' ? '' : fromQuinta(g.longitude, g.latitude);
          var where = [inLang(a, 'area') ? escapeHtml(inLang(a, 'area')) : '', dist].filter(Boolean).join(' &middot; ');
          div.innerHTML =
            '<span class="pp-cat"><img src="' + c.icon + '" alt="" width="' + c.w + '" height="' + c.h + '">' + c.label + '</span>' +
            (where ? '<span class="pp-where">' + where + '</span>' : '') +
            '<p>' + escapeHtml(inLang(a, 'tip')) + '</p>' +
            '<a class="pp-go" href="' + onGoogle(a) + '" target="_blank" rel="noopener">' + T.google + ' &nearr;</a>';
          return div;
        }
      }
    });

    var map = new Map({ layers: [layer] });
    WM.azulejoBasemap({ Basemap: Basemap, VectorTileLayer: VectorTileLayer, WebTileLayer: WebTileLayer }, map);
    var view = new MapView({
      container: mapEl,
      map: map,
      center: [-7.66, 37.12],
      zoom: 11,
      constraints: { snapToZoom: false, minZoom: 5 },          // zoom out as far as the whole of Portugal (whole numbers only)
      popup: {
        dockEnabled: false,
        actions: [],
        visibleElements: { collapseButton: false, featureNavigation: false, actionBar: false }
      },
      ui: { components: ['zoom'] }                     // SDK 5.x adds the attribution line by itself
    });
    WM.tameScrolling(view, mapEl);                          // don't hijack page scrolling

    /* ---------- Full screen: the whole app (list + map), to explore freely ---------- */
    var app = mapEl.closest('.places-app');
    var ICON_OPEN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>';
    var ICON_CLOSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg>';
    var fsBtn = document.createElement('button');
    fsBtn.type = 'button';
    fsBtn.className = 'esri-widget esri-widget--button esri-interactive places-fs';
    function isFull() { return app.classList.contains('is-full'); }
    function syncBtn() {
      var on = isFull();
      fsBtn.innerHTML = on ? ICON_CLOSE : ICON_OPEN;
      fsBtn.title = on ? T.exitFull : T.full;
      fsBtn.setAttribute('aria-label', fsBtn.title);
      fsBtn.setAttribute('aria-pressed', String(on));
    }
    function setFull(on) {
      app.classList.toggle('is-full', on);
      document.documentElement.classList.toggle('map-full', on);
      view.navigation.mouseWheelZoomEnabled = on;            // in full screen the map owns the wheel
      syncBtn();
    }
    fsBtn.addEventListener('click', function () {
      if (!isFull()) {
        // real full screen where the browser allows it (not on iPhone) – otherwise fill the window
        var real = app.requestFullscreen && !/iPhone|iPod/.test(navigator.userAgent);
        setFull(true);
        if (real) app.requestFullscreen().catch(function () {});
      } else {
        if (document.fullscreenElement) document.exitFullscreen().catch(function () {});
        setFull(false);
      }
    });
    document.addEventListener('fullscreenchange', function () {
      if (!document.fullscreenElement && isFull()) setFull(false);   // left with Esc / browser UI
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && isFull() && !document.fullscreenElement) setFull(false);
    });
    syncBtn();
    view.ui.add(fsBtn, 'top-left');

    // Start on the stretch of coast we love most: Albufeira to Tavira, with Loulé and the Quinta
    var HOME = { type: 'extent', xmin: -8.3, ymin: 36.97, xmax: -7.55, ymax: 37.24, spatialReference: { wkid: 4326 } };
    view.when(function () { return view.goTo(HOME, { animate: false }); });

    /* ---------- Azulejo Atlas overview inset ---------- */
    if (WM.ATLAS) {
      var inset = document.createElement('div');
      inset.className = 'places-overview';
      inset.setAttribute('aria-hidden', 'true');
      mapEl.parentNode.insertBefore(inset, mapEl.nextSibling);
      mapEl.parentNode.classList.add('has-overview');

      var azulejo = new VectorTileLayer({ url: WM.ATLAS, effect: WM.isNight() ? WM.NIGHT_EFFECT : null });
      new MutationObserver(function () { azulejo.effect = WM.isNight() ? WM.NIGHT_EFFECT : null; })
        .observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
      var ov = new MapView({
        container: inset,
        map: new Map({ basemap: new Basemap({ baseLayers: [azulejo] }) }),
        center: [-8.1, 39.6],
        scale: 18000000,
        constraints: { snapToZoom: false, rotationEnabled: false },
        ui: { components: [] },
        popupEnabled: false
      });
      // the inset ignores the mouse (pointer-events: none in CSS) – it's a picture, not a second map to pan
      var frame = new Graphic({
        symbol: { type: 'simple-fill', color: [217, 112, 90, 0.18], outline: { color: [196, 84, 60, 1], width: 1.6 } }
      });
      var pin = new Graphic({
        geometry: { type: 'point', longitude: -7.6486, latitude: 37.1273 },
        symbol: { type: 'simple-marker', size: 7, color: [196, 84, 60, 1], outline: { color: [255, 255, 255, 1], width: 1.2 } }
      });
      ov.graphics.addMany([frame, pin]);
      // follow the big map: re-centre on it and keep it framed at a readable scale
      reactiveUtils.watch(function () { return view.stationary && view.extent; }, function (ext) {
        if (!ext) return;
        frame.geometry = ext;
        frame.visible = ext.width > 8000;                     // tiny frame at street level: the dot is enough
        var scale = Math.min(Math.max(view.scale * 12, 1200000), 18000000);
        ov.when(function () { ov.goTo({ center: ext.center, scale: scale }, { animate: false }).catch(function () {}); });
      }, { initial: true });
      azulejo.load().catch(function () { inset.remove(); mapEl.parentNode.classList.remove('has-overview'); });
    }

    view.whenLayerView(layer).then(function (lv) {
      api = {
        filter: function (cat) {
          lv.filter = cat ? { where: "category = '" + cat + "' OR category = 'venue'" } : null;
        },
        focus: function (place) {
          layer.queryFeatures({ where: "name = '" + place.name.replace(/'/g, "''") + "'", returnGeometry: true, outFields: ['*'] })
            .then(function (res) {
              if (!res.features.length) return;
              var f = res.features[0];
              view.goTo({ target: f.geometry, zoom: 12.5 }).then(function () {
                view.openPopup({ features: [f], location: f.geometry });
              });
            });
        }
      };
      if (activeCat) api.filter(activeCat);
      // clicking a marker on the map highlights its row in the side list
      reactiveUtils.watch(function () { return view.popup && view.popup.selectedFeature; }, function (f) {
        setActive(f && f.attributes ? f.attributes.name : null);
      });
    });
  }
})();
