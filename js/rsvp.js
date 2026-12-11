/* RSVP form (rsvp.html): group -> name -> yes / no + an optional note -> thanks.
   Built like the save-the-date form (save.marekandpaulo.com): the names come
   from guests.csv (columns name,group), answers go to a Google Sheet through
   the Apps Script in apps-script/rsvp.gs, whose address is in js/rsvp-config.js.
   Without that address the form runs in demo mode and sends nothing. */
(function () {
  'use strict';

  var app = document.getElementById('rsvp-app');
  if (!app) return;
  var CONFIG = window.RSVP_CONFIG || {};
  var GROUPS = { cz: 'cs', pt: 'pt', friends: 'en' };
  var LANG = (document.documentElement.lang || 'en').slice(0, 2);
  var T = {
    en: { none: 'No name matches – try a shorter search.', fail: 'The guest list could not load. Please try again in a moment.',
          pick: 'Please choose yes or no.', sending: 'Sending…', error: 'Something went wrong. Please try again, or just send us a message.',
          send: 'Send', yes: 'We can’t wait to celebrate with you in Tavira!', no: 'We’ll miss you – thank you for letting us know.',
          demo: ' (Demo: nothing was sent yet.)' },
    cs: { none: 'Žádné jméno neodpovídá – zkuste kratší hledání.', fail: 'Seznam hostů se nepodařilo načíst. Zkuste to prosím za chvíli znovu.',
          pick: 'Vyberte prosím ano, nebo ne.', sending: 'Odesílám…', error: 'Něco se pokazilo. Zkuste to prosím znovu, nebo nám prostě napište.',
          send: 'Odeslat', yes: 'Už se moc těšíme, až to s vámi oslavíme v Taviře!', no: 'Budete nám chybět – díky, že jste nám dali vědět.',
          demo: ' (Ukázka: zatím se nic neodeslalo.)' },
    pt: { none: 'Nenhum nome corresponde – tentem uma pesquisa mais curta.', fail: 'Não foi possível carregar a lista de convidados. Tentem de novo daqui a pouco.',
          pick: 'Escolham sim ou não.', sending: 'A enviar…', error: 'Algo correu mal. Tentem de novo, ou mandem-nos simplesmente uma mensagem.',
          send: 'Enviar', yes: 'Mal podemos esperar para celebrar convosco em Tavira!', no: 'Vamos ter saudades – obrigado por nos avisarem.',
          demo: ' (Demonstração: ainda nada foi enviado.)' },
    de: { none: 'Kein Name passt – versucht eine kürzere Suche.', fail: 'Die Gästeliste konnte nicht geladen werden. Bitte versucht es gleich noch einmal.',
          pick: 'Bitte wählt ja oder nein.', sending: 'Wird gesendet…', error: 'Da ist etwas schiefgelaufen. Bitte versucht es noch einmal oder schreibt uns einfach.',
          send: 'Senden', yes: 'Wir können es kaum erwarten, mit euch in Tavira zu feiern!', no: 'Ihr werdet uns fehlen – danke, dass ihr Bescheid gebt.',
          demo: ' (Demo: Es wurde noch nichts gesendet.)' }
  }[LANG] || {};

  var form = document.getElementById('rsvp-form');
  var list = document.getElementById('rsvp-guests');
  var filter = document.getElementById('rsvp-filter');
  var guestStatus = document.getElementById('rsvp-guest-status');
  var who = document.getElementById('rsvp-who-name');
  var status = document.getElementById('rsvp-status');
  var submit = document.getElementById('rsvp-submit');
  var thanksText = document.getElementById('rsvp-thanks-text');

  var state = { group: null, guest: null };

  function showStep(name) {
    app.querySelectorAll('[data-step]').forEach(function (s) { s.hidden = s.dataset.step !== name; });
    var first = app.querySelector('[data-step="' + name + '"] .rsvp-q');
    if (first) { first.tabIndex = -1; first.focus({ preventScroll: true }); }
    var top = app.getBoundingClientRect().top;
    if (top < 70) window.scrollBy({ top: top - 90, behavior: 'smooth' });
  }

  app.querySelectorAll('[data-back]').forEach(function (b) {
    b.addEventListener('click', function () { showStep(b.dataset.back); });
  });

  // ---------- step 1: group ----------
  app.querySelectorAll('.rsvp-choice').forEach(function (b) {
    b.addEventListener('click', function () {
      state.group = b.dataset.group;
      filter.value = '';
      showStep('name');
      renderGuests();
    });
  });

  // ---------- step 2: name ----------
  var guestsPromise = null;

  function loadGuests() {
    if (!guestsPromise) {
      guestsPromise = fetch('guests.csv', { cache: 'no-cache' })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
        .then(parseGuests)
        .catch(function (err) { guestsPromise = null; throw err; });
    }
    return guestsPromise;
  }

  // CSV with a header "name,group" (any column order). Commas or semicolons
  // (Czech Excel saves with semicolons), quoted values and a UTF-8 BOM are fine.
  function parseGuests(text) {
    var lines = text.replace(/^﻿/, '').split(/\r?\n/).filter(function (l) { return l.trim(); });
    var sep = lines[0].indexOf(';') >= 0 ? ';' : ',';
    var head = splitRow(lines[0], sep).map(function (h) { return h.trim().toLowerCase(); });
    var gi = head.indexOf('group'), ni = head.indexOf('name');
    return lines.slice(1).map(function (l) {
      var cells = splitRow(l, sep);
      return { group: (cells[gi] || '').trim().toLowerCase(), name: (cells[ni] || '').trim() };
    }).filter(function (g) { return g.name && GROUPS[g.group]; });
  }

  function splitRow(line, sep) {
    var out = [], cur = '', quoted = false;
    for (var i = 0; i < line.length; i++) {
      var c = line[i];
      if (quoted) {
        if (c === '"' && line[i + 1] === '"') { cur += '"'; i++; }
        else if (c === '"') quoted = false;
        else cur += c;
      } else if (c === '"') quoted = true;
      else if (c === sep) { out.push(cur); cur = ''; }
      else cur += c;
    }
    out.push(cur);
    return out;
  }

  function plain(s) { return s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }

  function renderGuests() {
    list.innerHTML = '';
    guestStatus.textContent = '';
    loadGuests().then(function (all) {
      var mine = all
        .filter(function (g) { return g.group === state.group; })
        .sort(function (a, b) { return a.name.localeCompare(b.name, GROUPS[state.group]); });
      filter.hidden = mine.length <= 8;
      var q = plain(filter.value.trim());
      var shown = mine.filter(function (g) { return !q || plain(g.name).indexOf(q) >= 0; });
      shown.forEach(function (g) {
        var li = document.createElement('li');
        var b = document.createElement('button');
        b.type = 'button';
        b.className = 'rsvp-guest';
        b.textContent = g.name;
        b.addEventListener('click', function () { chooseGuest(g.name); });
        li.appendChild(b);
        list.appendChild(li);
      });
      if (!shown.length) guestStatus.textContent = T.none;
    }).catch(function () {
      filter.hidden = true;
      guestStatus.textContent = T.fail;
    });
  }

  filter.addEventListener('input', renderGuests);

  function chooseGuest(name) {
    state.guest = name;
    who.textContent = name;
    form.reset();
    status.textContent = '';
    showStep('answer');
  }

  // ---------- step 3: yes / no and a note ----------
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    status.textContent = '';
    var data = new FormData(form);
    var coming = data.get('coming');
    if (!coming) {
      status.textContent = T.pick;
      form.querySelector('input[name="coming"]').focus();
      return;
    }
    if (data.get('website')) { showThanks(coming, false); return; }   // a bot filled the trap

    var payload = new URLSearchParams({
      name: state.guest,
      group: state.group,
      coming: coming,
      note: String(data.get('note') || '').trim()
    });

    if (!CONFIG.scriptUrl) {
      console.info('RSVP demo mode, would send:', Object.fromEntries(payload));
      showThanks(coming, true);
      return;
    }

    submit.disabled = true;
    submit.textContent = T.sending;
    // Apps Script sends no CORS headers, so the answer cannot be read
    // ("no-cors"). The request still arrives; a network failure still throws.
    fetch(CONFIG.scriptUrl, { method: 'POST', mode: 'no-cors', body: payload })
      .then(function () { showThanks(coming, false); })
      .catch(function () { status.textContent = T.error; })
      .then(function () { submit.disabled = false; submit.textContent = T.send; });
  });

  function showThanks(coming, demo) {
    thanksText.textContent = (coming === 'yes'
      ? T.yes
      : T.no) +
      (demo ? T.demo : '');
    showStep('thanks');
  }

  document.getElementById('rsvp-again').addEventListener('click', function () {
    state = { group: null, guest: null };
    form.reset();
    showStep('group');
  });
})();
