/**
 * 3D Immobilienbewertung – Cookie Consent & Google Analytics
 * DSGVO-konform mit Google Consent Mode v2
 *
 * SETUP: Ersetzen Sie 'G-XXXXXXXXXX' durch Ihre echte Google Analytics 4 Mess-ID.
 * Diese finden Sie in Google Analytics unter: Verwaltung → Datenstreams → Mess-ID
 */

(function () {
  'use strict';

  var GA_ID = 'G-XS9EQ5RSRC'; // Google Analytics 4 – 3D Immobilienbewertung
  var CONSENT_KEY = '3dim_consent_2027'; // neuer Name: die Einwilligung umfasst jetzt auch die Werbe-Messung
  var CONSENT_DURATION = 365; // Tage

  // ─── Helper ───────────────────────────────────────────────
  function getCookie(name) {
    var match = document.cookie.match(new RegExp('(^| )' + name + '=([^;]+)'));
    return match ? match[2] : null;
  }

  function setCookie(name, value, days) {
    var expires = new Date(Date.now() + days * 864e5).toUTCString();
    document.cookie = name + '=' + value + ';expires=' + expires + ';path=/;SameSite=Lax';
  }

  function getConsent() {
    try { return JSON.parse(getCookie(CONSENT_KEY) || 'null'); } catch (e) { return null; }
  }

  // ─── Google Consent Mode v2 Default (blocked) ─────────────
  window.dataLayer = window.dataLayer || [];
  // Ereignisse ohne Einwilligung werden verworfen, nicht vorgemerkt
  function gtag() {
    if (arguments[0] === 'event') {
      var wahl = getConsent();
      if (!wahl || !wahl.analytics) return;
    }
    dataLayer.push(arguments);
  }
  window.gtag = gtag;

  gtag('consent', 'default', {
    'analytics_storage': 'denied',
    'ad_storage': 'denied',
    'ad_user_data': 'denied',
    'ad_personalization': 'denied',
    'wait_for_update': 500
  });

  // ─── Google Ads ───────────────────────────────────────────
  // EINRICHTEN: Conversion-ID (AW-...) und die drei Labels aus Google Ads
  // eintragen (Zielvorhaben -> Conversions -> Tag-Einrichtung). Leer = aus.
  // Gemeldet wird nur nach Einwilligung.
  var ADS_ID = '';
  var ADS_LABEL = { formular: '', anruf: '', whatsapp: '' };
  var adsGemeldet = {}; // je Seitenaufruf jede Art nur einmal, sonst zählt Google doppelt
  function meldeAds(art) {
    var wahl = getConsent();
    if (!ADS_ID || !ADS_LABEL[art] || !wahl || !wahl.analytics || adsGemeldet[art]) return;
    adsGemeldet[art] = true;
    gtag('event', 'conversion', { send_to: ADS_ID + '/' + ADS_LABEL[art], transport_type: 'beacon' });
  }

  // ─── GA4 erst nach Einwilligung laden ─────────────────────
  // Vorher lud das Skript immer und schickte auch ohne Zustimmung
  // cookielose Signale. Die Datenschutzerklärung sagt: ohne Zustimmung
  // keine Daten an Google.
  var gaGeladen = false;
  function loadGA() {
    if (gaGeladen || !GA_ID || GA_ID === 'G-XXXXXXXXXX') return;
    var wahl = getConsent();
    if (!wahl || !wahl.analytics) return;
    gaGeladen = true;
    var s = document.createElement('script');
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    s.async = true;
    document.head.appendChild(s);
    gtag('js', new Date());
    gtag('config', GA_ID, { 'anonymize_ip': true });
    if (ADS_ID) gtag('config', ADS_ID);
  }

  // Nach Ablehnung oder Widerruf: vorhandene Mess-Cookies entfernen
  function loescheMessCookies() {
    var teile = location.hostname.split('.');
    var orte = [''];
    for (var i = 0; i < teile.length - 1; i++) orte.push(';domain=.' + teile.slice(i).join('.'));
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (!/^(_ga|_gid|_gat|_gcl|_fbp|_fbc)/.test(name)) return;
      orte.forEach(function (o) { document.cookie = name + '=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/' + o; });
    });
  }

  // ─── Meta-Pixel (Facebook / Instagram) ────────────────────
  // Ohne Pixel kann Meta die Kampagne nicht auf Anfragen optimieren:
  // Der Algorithmus lernt dann nur, wer *klickt*, nicht wer *anfragt*.
  // Genau das erzeugt viele Klicks bei kaum Leads.
  //
  // EINRICHTEN: Pixel-ID im Meta Events Manager kopieren
  // (Events Manager -> Datenquellen -> Pixel -> ID, 15-16 Ziffern)
  // und unten eintragen. Bis dahin bleibt der Pixel inaktiv.
  // Datensatz "3D Immobilienbewertung Website" - aus dem Werbekonto heraus
  // angelegt und dadurch mit ihm verknuepft. Der zuerst im Events Manager
  // erstellte Datensatz war nicht mit dem Werbekonto verbunden und in der
  // Kampagne deshalb nicht auswaehlbar.
  var META_PIXEL_ID = '2126043741457881';

  // Das Skript von connect.facebook.net wird erst nach Einwilligung geladen.
  // Vorher hielt der Pixel Ereignisse zwar zurueck ("revoke"), der Abruf
  // allein uebermittelte Meta aber schon die IP-Adresse. Ohne Einwilligung
  // gingen ohnehin keine Ereignisse raus - Leads meldet zusaetzlich die
  // Conversions API serverseitig.
  function ladeMetaPixel() {
    if (!META_PIXEL_ID || window.fbq) return;
    var c = getConsent();
    if (!c || !c.analytics) return;
    /* eslint-disable */
    !function (f, b, e, v, n, t, s) {
      if (f.fbq) return; n = f.fbq = function () {
        n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments);
      };
      if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = [];
      t = b.createElement(e); t.async = !0; t.src = v;
      s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
    }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
    /* eslint-enable */
    fbq('init', META_PIXEL_ID);
    fbq('track', 'PageView');
  }
  ladeMetaPixel();

  // Meldet ein Ereignis an alle vorhandenen Messsysteme gleichzeitig.
  // metaName darf null sein, wenn nur GA4 gemeint ist.
  function meldeEreignis(gaName, metaName, daten, optionen) {
    try { gtag('event', gaName, daten || {}); } catch (e) {}
    try {
      var stand = getConsent();
      if (window.fbq && metaName && stand && stand.analytics) {
        var istStandard = ['Lead', 'Contact', 'ViewContent', 'InitiateCheckout',
          'CompleteRegistration', 'Schedule', 'SubmitApplication', 'Search'].indexOf(metaName) > -1;
        fbq(istStandard ? 'track' : 'trackCustom', metaName, daten || {}, optionen || {});
      }
    } catch (e) {}
  }
  window.trackLead = meldeEreignis;

  // Eindeutige Ereignis-ID: Browser-Pixel und Server melden denselben
  // Lead: Meta erkennt am gleichen Wert das Duplikat und zaehlt einmal.
  window.neueEventId = function () {
    try {
      if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    } catch (e) {}
    return 'ev-' + Date.now() + '-' + Math.floor(Math.random() * 1e9);
  };

  // Die Meta-Cookies muessen an den Server weitergereicht werden, sonst
  // kann die Conversions API den Nutzer nicht der Anzeige zuordnen.
  window.metaCookies = function () {
    return { fbp: getCookie('_fbp') || '', fbc: getCookie('_fbc') || '' };
  };

  // ─── Lead-Event-Tracking (Schlüsselereignisse) ────────────
  // Misst echte Lead-Aktionen statt nur Seitenaufrufe. Gemeldet
  // wird nur nach Einwilligung (siehe gtag oben).
  //   • generate_lead  → jeder erfolgreiche Formular-/Funnel-Versand (HTTP 200 von /api/contact)
  //   • phone_call     → Klick auf eine Telefonnummer (Anruf-Intent), auf allen Seiten
  (function () {
    // 1) Formular-Leads: erfolgreicher POST an /api/contact.
    //    Der Abfangmechanismus reichert JEDE Anfrage um Ereignis-ID und
    //    Meta-Cookies an - damit funktionieren Deduplizierung und
    //    Conversions API auch auf den aelteren Formularseiten, ohne dass
    //    dort etwas geaendert werden muss.
    if (window.fetch) {
      var _origFetch = window.fetch;
      window.fetch = function (input, init) {
        var url = (typeof input === 'string') ? input : (input && input.url) || '';
        var istLead = url.indexOf('/api/contact') !== -1;
        var eventId = null;

        if (istLead && init && typeof init.body === 'string') {
          try {
            var nutzlast = JSON.parse(init.body);
            eventId = nutzlast.eventId || window.neueEventId();
            var ck = window.metaCookies();
            nutzlast.eventId = eventId;
            nutzlast.fbp = nutzlast.fbp || ck.fbp;
            nutzlast.fbc = nutzlast.fbc || ck.fbc;
            nutzlast.seite = nutzlast.seite || location.href;
            var wahl = getConsent();
            nutzlast.einwilligung = !!(wahl && wahl.analytics);
            init = Object.assign({}, init, { body: JSON.stringify(nutzlast) });
            arguments[1] = init;
          } catch (e) { /* kein JSON-Koerper: unveraendert weiterreichen */ }
        }

        return _origFetch.call(this, input, init).then(function (res) {
          if (istLead && res && res.status === 200) { // 202 = Spamfalle, keine Anfrage
            // Meta braucht dieses Ereignis, um die Kampagne auf Anfragen
            // statt auf Klicks zu optimieren.
            meldeEreignis('generate_lead', 'Lead',
              { lead_source: location.pathname },
              eventId ? { eventID: eventId } : undefined);
            meldeAds('formular');
          }
          return res;
        });
      };
    }
    // 2) Click-Kontakt-Intents auf jeder Seite: Telefon, E-Mail, WhatsApp
    document.addEventListener('click', function (e) {
      var t = e.target;
      var a = (t && t.closest) ? t.closest('a[href]') : null;
      if (!a) return;
      var href = a.getAttribute('href') || '';
      try {
        if (href.indexOf('tel:') === 0) {
          // Ein Anruf ist bei diesem Geschaeft ein vollwertiger Lead
          meldeEreignis('phone_call', 'Contact',
            { phone_number: href.replace('tel:', ''), link_location: location.pathname });
          meldeAds('anruf');
        } else if (href.indexOf('mailto:info@3dimmobilienbewertung.de') === 0) {
          // nur Geschäfts-Mail – Behörden-Mail in der Datenschutzerklärung bleibt außen vor
          gtag('event', 'email_click', { link_location: location.pathname });
        } else if (href.indexOf('wa.me/') !== -1 || href.indexOf('api.whatsapp.com') !== -1) {
          gtag('event', 'whatsapp_click', { link_location: location.pathname });
          meldeAds('whatsapp');
        }
      } catch (e2) {}
    }, true);
  })();

  // ─── Update consent after user choice ─────────────────────
  function updateConsent(analyticsAllowed, merken) {
    var stand = analyticsAllowed ? 'granted' : 'denied';
    gtag('consent', 'update', {
      'analytics_storage': stand,
      // Werbe-Messung erst, wenn Google Ads eingerichtet ist
      'ad_storage': ADS_ID ? stand : 'denied',
      'ad_user_data': ADS_ID ? stand : 'denied',
      'ad_personalization': 'denied'
    });
    try {
      if (window.fbq) fbq('consent', analyticsAllowed ? 'grant' : 'revoke');
    } catch (e) {}
    // Nur bei einem Klick speichern: Die 12 Monate zählen ab der Entscheidung, nicht ab dem letzten Besuch
    if (merken) setCookie(CONSENT_KEY, JSON.stringify({ analytics: analyticsAllowed, ts: Date.now() }), CONSENT_DURATION);
    window['ga-disable-' + GA_ID] = !analyticsAllowed;
    if (analyticsAllowed) { loadGA(); ladeMetaPixel(); } else loescheMessCookies();
  }

  // ─── Banner HTML ───────────────────────────────────────────
  var bannerHTML = '<div id="cookie-banner" style="' +
    'position:fixed;bottom:0;left:0;right:0;z-index:9999;' +
    'background:#fff;border-top:1px solid rgba(16,36,61,.12);' +
    'box-shadow:0 -8px 40px rgba(16,36,61,.12);' +
    'padding:20px 24px;display:flex;align-items:center;' +
    'justify-content:space-between;flex-wrap:wrap;gap:16px;' +
    'font-family:\'Hanken Grotesk\',sans-serif;font-size:14.5px;color:#2A445F;">' +
    '<div style="flex:1;min-width:200px;max-width:680px;">' +
    '<strong class="cb-titel" style="color:#10243D;font-size:15px;">Diese Website verwendet Cookies</strong>' +
    '<p class="cb-lang" style="margin-top:6px;line-height:1.55;color:#5C708A">' +
    'Mit Ihrer Einwilligung messen wir mit Google und Meta (Facebook, Instagram), wie die Website genutzt wird und welche Anzeigen zu Anfragen führen. ' +
    'Dabei können Daten in die USA übertragen werden. Ohne Zustimmung setzen wir nur technisch notwendige Cookies. Widerruf jederzeit unter „Cookie-Einstellungen“. ' +
    '<a href="/datenschutz.html" style="color:#16365C;font-weight:600;">Datenschutzerklärung</a>' +
    '</p>' +
    '<p class="cb-kurz" style="font-size:12.8px">' +
    'Statistik und Werbe-Messung mit Google und Meta nur mit Ihrer Zustimmung, auch in den USA. Widerruf jederzeit unter „Cookie-Einstellungen“. ' +
    '<a href="/datenschutz.html" style="color:#16365C;font-weight:600;">Datenschutz</a>' +
    '</p></div>' +
    '<div class="cb-btns" style="display:flex;gap:10px;flex-shrink:0;flex-wrap:nowrap;">' +
    '<button id="consent-decline" style="' +
    'padding:11px 20px;border:1.5px solid #16365C;border-radius:100px;' +
    'background:#fff;color:#16365C;font-size:14px;font-weight:700;cursor:pointer;' +
    'font-family:inherit;white-space:nowrap;">' +
    'Nur notwendige' +
    '</button>' +
    '<button id="consent-accept" style="' +
    'padding:11px 22px;border:none;border-radius:100px;' +
    'background:#16365C;color:#fff;font-size:14px;font-weight:700;cursor:pointer;' +
    'font-family:inherit;white-space:nowrap;box-shadow:0 4px 16px rgba(22,54,92,.3);">' +
    'Alle akzeptieren ✓' +
    '</button>' +
    '</div>' +
    '</div>';

  /* Auf dem Smartphone belegte der Banner rund 30 % des Bildschirms und
     verdeckte damit genau den Bereich, in dem der erste Handlungsaufruf
     und die Anrufleiste sitzen. Auf schmalen Displays wird er deshalb
     deutlich kompakter: kurzer Text, Knoepfe nebeneinander. Er sitzt
     ueber der Aktionsleiste, nicht auf ihr. */
  var bannerCSS =
    '#cookie-banner .cb-lang{display:block}' +
    '#cookie-banner .cb-kurz{display:none}' +
    '@media(max-width:600px){' +
    '#cookie-banner{padding:12px 16px calc(12px + env(safe-area-inset-bottom))!important;' +
    'gap:10px!important;bottom:74px!important;border-radius:14px 14px 0 0;' +
    'box-shadow:0 -6px 24px rgba(16,36,61,.16)!important}' +
    '#cookie-banner .cb-lang{display:none}' +
    '#cookie-banner .cb-kurz{display:block;line-height:1.45;color:#5C708A;margin-top:3px}' +
    '#cookie-banner .cb-titel{font-size:14px!important}' +
    '#cookie-banner .cb-btns{width:100%;gap:8px!important}' +
    '#cookie-banner .cb-btns button{flex:1;padding:12px 10px!important;font-size:13.5px!important}' +
    '#cookie-banner{padding:9px 16px 10px!important;gap:7px!important}' +
    '#cookie-banner .cb-titel{display:none}' +
    '#cookie-banner .cb-kurz{margin-top:0}' +
    '#cookie-banner .cb-btns button{padding:8px 10px!important;min-height:44px}' +
    'body:not(:has(.leiste,.mobile-contact)) #cookie-banner{bottom:0!important;padding-bottom:calc(10px + env(safe-area-inset-bottom))!important}' +
    '}' +
    '@media(max-height:480px){#cookie-banner{padding:10px 16px!important;gap:8px!important}#cookie-banner .cb-lang{display:none}#cookie-banner .cb-kurz{display:block;line-height:1.45;color:#5C708A;margin-top:3px}}';

  // ─── Show / Hide banner ────────────────────────────────────
  function showBanner() {
    if (document.getElementById('cookie-banner')) return;
    var stil = document.createElement('style');
    stil.textContent = bannerCSS;
    document.head.appendChild(stil);

    var wrap = document.createElement('div');
    wrap.innerHTML = bannerHTML;
    document.body.appendChild(wrap.firstChild);

    document.getElementById('consent-accept').addEventListener('click', function () {
      updateConsent(true, true);
      hideBanner();
    });
    document.getElementById('consent-decline').addEventListener('click', function () {
      updateConsent(false, true);
      hideBanner();
    });
  }

  // Wird vom Knopf in der Datenschutzerklärung aufgerufen
  window.cookieEinstellungen = showBanner;

  function hideBanner() {
    var b = document.getElementById('cookie-banner');
    if (b) {
      b.style.transition = 'transform .3s ease, opacity .3s ease';
      b.style.transform = 'translateY(100%)';
      b.style.opacity = '0';
      setTimeout(function () { if (b.parentNode) b.parentNode.removeChild(b); }, 320);
    }
  }

  // Anzeigen-Kennung: Sie soll beim Wechsel auf eine andere Seite nicht verloren gehen,
  // sonst fehlt der Anfrage ihre Herkunft. Nur nach einer Ablehnung geben wir sie nicht weiter.
  // Sie bleibt nur in der Adresse, gespeichert wird nichts.
  var KENNUNG = /^(gclid|gbraid|wbraid|fbclid|utm_[a-z]+)$/;
  function reicheKennungWeiter() {
    if (!location.search || !window.URLSearchParams) return;
    var mit = [];
    new URLSearchParams(location.search).forEach(function (wert, name) { if (KENNUNG.test(name)) mit.push([name, wert]); });
    if (!mit.length) return;
    document.addEventListener('click', function (e) {
      var wahl = getConsent();
      if (wahl && !wahl.analytics) return;
      var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
      if (!a || a.origin !== location.origin || a.pathname === location.pathname) return;
      var ziel = new URL(a.href);
      mit.forEach(function (p) { if (!ziel.searchParams.has(p[0])) ziel.searchParams.set(p[0], p[1]); });
      a.href = ziel.href;
    }, true);
  }

  // Widerruf auf jeder Seite: ältere Fußzeilen hatten den Knopf nicht
  function knopfInFusszeile() {
    var fuss = document.querySelector('.office-footer-legal');
    if (!fuss || document.querySelector('[data-cookies]')) return;
    var k = document.createElement('button');
    k.type = 'button';
    k.textContent = 'Cookie-Einstellungen';
    k.style.cssText = 'background:none;border:0;padding:0;margin:0;font:inherit;color:inherit;cursor:pointer;text-align:left';
    k.addEventListener('click', showBanner);
    fuss.appendChild(k);
  }

  // ─── Init ─────────────────────────────────────────────────
  function init() {
    knopfInFusszeile();
    reicheKennungWeiter();
    var stored = getConsent();
    if (stored !== null) {
      // Bereits entschieden – Consent wiederherstellen
      updateConsent(stored.analytics === true);
    } else {
      // Noch keine Entscheidung – Banner zeigen
      showBanner();
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  // Öffentliche API für Datenschutz-Seite
  window.__cmp = { showUi: showBanner };

})();
