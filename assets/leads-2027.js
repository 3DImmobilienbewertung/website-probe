/* Leistungsseiten 2027: Anfrageformular in drei Schritten, Videos, Handy-Leiste.
   Mehrere Formulare je Seite sind erlaubt (.anfrage). Versand über /api/contact;
   Messung übernimmt assets/consent.js, das fetch('/api/contact') beobachtet. */
(() => {
  'use strict';
  const doc = document.documentElement;
  doc.classList.add('js');
  const jahr = document.getElementById('year');
  if (jahr) jahr.textContent = new Date().getFullYear();
  window.leadsBereit = true; // siehe Sicherheitsnetz im <head>

  const TITEL = ['Anliegen', 'Immobilie', 'Kontakt'];
  const MAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const melde = (name, daten) => { try { if (window.gtag) window.gtag('event', name, daten || {}); } catch (_) {} };

  document.querySelectorAll('.anfrage').forEach(box => {
    const form = box.querySelector('form');
    const schritte = [...form.querySelectorAll('.schritt')];
    const balken = box.querySelector('.fortschritt i');
    const text = box.querySelector('.fortschritt span');
    const senden = form.querySelector('[data-senden]');
    const sendenText = senden.innerHTML;
    const fehler = form.querySelector('.fehler');
    const feld = name => form.elements[name];
    const werte = { anlass: box.dataset.anlass || '', objekt: '' };
    let aktuell = 1, laeuft = false, begonnen = false, eventId = '';

    function zeige(nr, fokus) {
      aktuell = nr;
      schritte.forEach(s => { s.hidden = Number(s.dataset.schritt) !== nr; });
      balken.style.width = (nr / 3 * 100) + '%';
      text.textContent = `Schritt ${nr} von 3: ${TITEL[nr - 1]}`;
      form.querySelectorAll('.kachel').forEach(k => k.setAttribute('aria-pressed', String(werte[k.dataset.feld] === k.dataset.wert)));
      form.querySelectorAll('[data-zeigt]').forEach(e => {
        e.textContent = e.dataset.zeigt === 'alles'
          ? [werte.anlass, werte.objekt, feld('ort').value.trim()].filter(Boolean).join(', ')
          : werte[e.dataset.zeigt];
      });
      if (fokus) {
        schritte[nr - 1].querySelector('.frage').focus({ preventScroll: true });
        const oben = box.getBoundingClientRect().top;
        if (oben < 70 || oben > (innerWidth < 760 ? 120 : innerHeight * .6)) box.scrollIntoView({ block: 'start' });
      }
    }
    function beginn() {
      if (begonnen) return;
      begonnen = true;
      melde('form_start', { form_location: box.dataset.ort || 'seite', anlass: werte.anlass });
    }
    function melden(name, nachricht) {
      const f = feld(name);
      f.setAttribute('aria-invalid', 'true');
      fehler.textContent = nachricht;
      f.closest('.feld').append(fehler); // direkt am Feld, sonst liegt der Hinweis hinter der Tastatur
      fehler.hidden = false;
      f.focus();
    }
    function bereit() {
      laeuft = false;
      senden.disabled = false;
      senden.innerHTML = sendenText;
      box.removeAttribute('aria-busy');
    }
    function frei() {
      fehler.hidden = true;
      form.querySelectorAll('[aria-invalid]').forEach(f => f.removeAttribute('aria-invalid'));
    }

    form.addEventListener('click', e => {
      const kachel = e.target.closest('.kachel');
      if (kachel && !laeuft) {
        beginn();
        werte[kachel.dataset.feld] = kachel.dataset.wert;
        if (kachel.dataset.feld === 'anlass') zeige(2, true);
        else {
          zeige(2, false);
          // Auf dem Handy nicht ungefragt die Tastatur öffnen
          if (matchMedia('(hover:hover)').matches) feld('ort').focus({ preventScroll: true });
          // Sonst liegt „Weiter“ unter dem Bildrand und das Antippen scheint nichts zu bewirken
          else form.querySelector('[data-weiter]').scrollIntoView({ block: 'end', behavior: 'smooth' });
        }
        return;
      }
      const zu = e.target.closest('[data-zu]');
      if (zu && !laeuft) { frei(); zeige(Number(zu.dataset.zu), true); }
    });
    form.addEventListener('input', () => { beginn(); frei(); });
    form.addEventListener('keydown', e => {
      if (e.key === 'Enter' && aktuell === 2 && e.target.tagName === 'INPUT') { e.preventDefault(); zeige(3, true); }
    });

    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (laeuft) return;
      if (aktuell !== 3) { zeige(Math.min(3, aktuell + 1), true); return; }
      frei();
      const name = feld('name').value.trim(), telefon = feld('phone').value.trim(), mail = feld('email').value.trim();
      if (!name) return melden('name', 'Bitte geben Sie Ihren Namen an.');
      if (!telefon && !mail) return melden('phone', 'Bitte geben Sie eine Telefonnummer oder E-Mail-Adresse an, damit wir uns melden können.');
      if (telefon && telefon.replace(/\D/g, '').length < 6) return melden('phone', 'Bitte prüfen Sie die Telefonnummer.');
      if (mail && !MAIL.test(mail)) return melden('email', 'Bitte prüfen Sie die E-Mail-Adresse.');

      laeuft = true;
      senden.disabled = true;
      senden.textContent = 'Wird gesendet …';
      box.setAttribute('aria-busy', 'true');
      // Dieselbe Kennung bei jedem Versuch: ein zweites Absenden zählt nicht als zweite Anfrage
      eventId = eventId || (window.neueEventId ? window.neueEventId() : '');
      const abbruch = new AbortController();
      const uhr = setTimeout(() => abbruch.abort(), 20000);
      try {
        const r = await fetch('/api/contact', {
          method: 'POST', headers: { 'Content-Type': 'application/json' }, signal: abbruch.signal,
          body: JSON.stringify({ name, phone: telefon, email: mail, anlass: werte.anlass, objekt: werte.objekt,
            ort: feld('ort').value.trim(), message: feld('message').value.trim(), website: feld('website').value, eventId })
        });
        if (!r.ok) throw new Error('HTTP ' + r.status);
        const d = await r.json();
        if (!d || d.ok !== true) throw new Error('nicht bestätigt');
        // Kurzer Vorlauf, damit die Messung das Ereignis noch abschicken kann
        setTimeout(() => { location.href = '/danke.html'; }, 400);
      } catch (err) {
        bereit();
        senden.before(fehler);
        const unklar = err && err.name === 'AbortError';
        fehler.innerHTML = (unklar
          ? 'Wir haben keine Bestätigung erhalten. Vielleicht ist Ihre Anfrage trotzdem angekommen. '
          : 'Das hat leider nicht geklappt. Ihre Eingaben sind noch da. Bitte versuchen Sie es erneut. ')
          + 'Direkt erreichen Sie uns per <a href="tel:+491747445452">Telefon 0174 744 5452</a> oder <a href="https://wa.me/491747445452" target="_blank" rel="noopener">WhatsApp</a>.';
        fehler.hidden = false;
        fehler.focus();
      } finally { clearTimeout(uhr); }
    });

    // Anliegen von einer Karte übernehmen, auch wenn es dafür keine Kachel gibt
    box.addEventListener('anliegen', e => {
      if (laeuft) return;
      beginn(); frei();
      werte.anlass = e.detail;
      zeige(2, true);
    });
    // Zurück-Taste nach dem Absenden: Der Browser zeigt die alte Seite, das Formular muss wieder gehen
    addEventListener('pageshow', e => { if (e.persisted) bereit(); });

    zeige(werte.anlass ? 2 : 1, false);
  });

  /* Leistungskarten: Klick auf „Anfragen“ wählt das Anliegen im Formular vor */
  document.querySelectorAll('a[data-anlass]').forEach(a => a.addEventListener('click', () => {
    const box = document.querySelector('.hero .anfrage');
    // Nach dem Ankersprung, sonst verliert die Frage den Fokus wieder
    if (box) setTimeout(() => box.dispatchEvent(new CustomEvent('anliegen', { detail: a.dataset.anlass })), 0);
  }));
  document.querySelectorAll('[data-cookies]').forEach(k => k.addEventListener('click', () => { if (window.cookieEinstellungen) window.cookieEinstellungen(); }));

  /* Videos: erst beim Antippen laden */
  document.querySelectorAll('.reel').forEach(knopf => knopf.addEventListener('click', () => {
    if (knopf.classList.contains('laeuft')) return;
    document.querySelectorAll('.reel video').forEach(v => v.pause());
    const huelle = document.createElement('div');
    huelle.className = 'reel laeuft';
    const v = document.createElement('video');
    v.src = knopf.dataset.src;
    v.poster = knopf.querySelector('img').currentSrc;
    v.controls = true;
    v.playsInline = true;
    v.setAttribute('aria-label', knopf.dataset.titel);
    huelle.append(v);
    knopf.replaceWith(huelle);
    v.play().catch(() => {});
    v.focus();
    melde('video_start', { video_title: knopf.dataset.titel });
  }));

  /* Stumme Schleife über dem Teamfoto: lädt erst nach der Seite und nur, wenn sie zu sehen ist.
     Das Foto bleibt stehen bei reduzierter Bewegung, Datensparmodus oder wenn das Abspielen scheitert. */
  const schleife = document.querySelector('.schleife');
  const sparen = (navigator.connection && navigator.connection.saveData) || matchMedia('(prefers-reduced-motion:reduce)').matches;
  if (schleife && !sparen && 'IntersectionObserver' in window) {
    let film, vonHand = false;
    const baue = () => {
      film = document.createElement('video');
      film.muted = film.defaultMuted = film.loop = film.playsInline = true;
      film.setAttribute('aria-hidden', 'true');
      film.tabIndex = -1;
      film.disablePictureInPicture = true;
      const knopf = document.createElement('button');
      knopf.type = 'button';
      const zustand = () => { knopf.className = film.paused ? 'steht' : ''; knopf.setAttribute('aria-label', film.paused ? 'Video abspielen' : 'Video anhalten'); };
      knopf.addEventListener('click', () => { vonHand = !film.paused; vonHand ? film.pause() : film.play().catch(() => {}); });
      film.addEventListener('playing', () => { schleife.classList.add('an'); zustand(); });
      film.addEventListener('pause', zustand);
      film.src = matchMedia('(max-width:760px)').matches ? schleife.dataset.klein : schleife.dataset.gross;
      schleife.append(film, knopf);
    };
    const los = () => new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { if (!film) baue(); if (!vonHand) film.play().catch(() => {}); }
      else if (film) film.pause();
    }), { threshold: .15 }).observe(schleife);
    if (document.readyState === 'complete') los(); else addEventListener('load', los);
  }

  /* Handy-Leiste: ausblenden, solange ein Formular zu sehen ist */
  const leiste = document.querySelector('.leiste');
  if (leiste && 'IntersectionObserver' in window) {
    const sichtbar = new Set();
    const io = new IntersectionObserver(es => {
      es.forEach(e => e.isIntersecting ? sichtbar.add(e.target) : sichtbar.delete(e.target));
      leiste.classList.toggle('weg', sichtbar.size > 0);
    }, { rootMargin: '-15% 0px -15% 0px' });
    document.querySelectorAll('.anfrage').forEach(b => io.observe(b));
  }

  /* Menü auf dem Handy nach Auswahl schließen */
  const menue = document.querySelector('.menue');
  if (menue) {
    menue.addEventListener('click', e => { if (e.target.closest('a')) menue.open = false; });
    document.addEventListener('click', e => { if (!menue.contains(e.target)) menue.open = false; });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && menue.open) { menue.open = false; menue.querySelector('summary').focus(); } });
  }

  /* Einblenden mit Sicherheitsnetz: nach 2,5 s ist alles sichtbar */
  const auf = document.querySelectorAll('.auf');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('da'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -8% 0px' });
    auf.forEach(e => io.observe(e));
    setTimeout(() => auf.forEach(e => e.classList.add('da')), 2500);
  } else auf.forEach(e => e.classList.add('da'));
})();
