// Kontakt-Endpunkt. Leitet Anfragen per Resend an das Postfach weiter und
// bestaetigt dem Interessenten den Eingang.
//
// Wichtig: Ein Lead darf niemals still verloren gehen. Schlaegt der Versand
// fehl, wird der komplette Datensatz in die Vercel-Logs geschrieben (dort
// unter "Runtime Logs" nachlesbar) UND ein 500 zurueckgegeben, damit das
// Formular im Browser den Fehler anzeigt statt faelschlich "Vielen Dank".

const crypto = require('crypto');

// Nur das Geschaeftspostfach (Wunsch des Inhabers, 29.12.2026)
const EMPFAENGER = ['info@3dimmobilienbewertung.de'];
const ABSENDER = '3D Immobilienbewertung <anfrage@3dimmobilienbewertung.de>';

// ─── Conversions API ────────────────────────────────────────────────
// Der Browser-Pixel allein verliert je nach Quelle 30-50 % der
// Ereignisse: iOS-Tracking-Schutz, Adblocker, abgelehnte Cookies.
// Bei 2-3 Leads pro Woche ist jedes verlorene Signal spuerbar - der
// Algorithmus hat ohnehin kaum Datenpunkte. Deshalb meldet der Server
// denselben Lead zusaetzlich direkt an Meta - aber nur, wenn der Besucher
// der Werbe-Messung zugestimmt hat (Feld "einwilligung").
//
// Beide Wege senden dieselbe event_id; Meta erkennt daran das Duplikat
// und zaehlt den Lead genau einmal.
//
// EINRICHTEN (Vercel -> Projekt -> Settings -> Environment Variables):
//   META_PIXEL_ID    = die Pixel-ID aus dem Events Manager
//   META_CAPI_TOKEN  = Events Manager -> Einstellungen -> Conversions API
//                      -> "Zugriffstoken generieren"
// Fehlt eine der beiden, wird der Versand still uebersprungen.

function hash(wert) {
  if (!wert) return undefined;
  return crypto.createHash('sha256')
    .update(String(wert).trim().toLowerCase())
    .digest('hex');
}

function telefonHash(nummer) {
  if (!nummer) return undefined;
  // Meta erwartet nur Ziffern inklusive Laendervorwahl
  let ziffern = String(nummer).replace(/[^\d]/g, '');
  if (ziffern.startsWith('0')) ziffern = '49' + ziffern.slice(1);
  if (!ziffern.startsWith('49') && ziffern.length <= 11) ziffern = '49' + ziffern;
  return crypto.createHash('sha256').update(ziffern).digest('hex');
}

async function sendeAnMeta(daten, req) {
  const pixel = process.env.META_PIXEL_ID;
  const token = process.env.META_CAPI_TOKEN;
  if (!pixel || !token) return { uebersprungen: 'Pixel-ID oder Token fehlt' };

  const name = String(daten.name || '').trim().split(/\s+/);
  const nutzer = {
    em: hash(daten.email),
    ph: telefonHash(daten.phone),
    fn: hash(name[0]),
    ln: name.length > 1 ? hash(name[name.length - 1]) : undefined,
    ct: hash(String(daten.ort || '').replace(/[\d\s]/g, '')),
    country: hash('de'),
    client_ip_address: (req.headers['x-forwarded-for'] || '').split(',')[0].trim() || undefined,
    client_user_agent: req.headers['user-agent'] || undefined,
    fbp: daten.fbp || undefined,
    fbc: daten.fbc || undefined
  };
  Object.keys(nutzer).forEach(k => nutzer[k] === undefined && delete nutzer[k]);

  const koerper = {
    data: [{
      event_name: 'Lead',
      event_time: Math.floor(Date.now() / 1000),
      event_id: daten.eventId || undefined,   // Deduplizierung mit dem Pixel
      event_source_url: daten.seite || req.headers.referer || undefined,
      action_source: 'website',
      user_data: nutzer,
      custom_data: {
        content_name: daten.anlass || 'Restnutzungsdauergutachten',
        content_category: daten.objekt || undefined
      }
    }]
  };

  const resp = await fetch(
    `https://graph.facebook.com/v21.0/${pixel}/events?access_token=${encodeURIComponent(token)}`,
    { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(koerper), signal: AbortSignal.timeout(4000) }
  );
  const text = await resp.text();
  if (!resp.ok) throw new Error(`Meta CAPI ${resp.status}: ${text}`);
  return JSON.parse(text);
}

function esc(v) {
  return String(v == null ? '' : v)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

function zeile(label, wert) {
  return `<tr><td style="padding:10px 0;color:#5c7088;font-size:14px;width:140px;border-bottom:1px solid #f0f4f8">${label}</td>` +
         `<td style="padding:10px 0;font-weight:600;color:#16365C;border-bottom:1px solid #f0f4f8">${wert || '&mdash;'}</td></tr>`;
}

// Freitext aus dem Formular: nur Text, begrenzte Laenge
function kurz(wert, laenge) {
  return typeof wert === 'string' || typeof wert === 'number' ? String(wert).trim().slice(0, laenge) : '';
}

async function sendeMail(apiKey, payload, wartezeit) {
  const resp = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    signal: AbortSignal.timeout(wartezeit),
    headers: { Authorization: `Bearer ${apiKey}`, 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  if (!resp.ok) throw new Error(`Resend ${resp.status}: ${await resp.text()}`);
  return resp.json();
}

module.exports = async function handler(req, res) {
  // Nur die eigene Website: Formulare auf derselben Domain brauchen keine Freigabe
  res.setHeader('Access-Control-Allow-Origin', 'https://www.3dimmobilienbewertung.de');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') return res.status(200).end();
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });

  const b = req.body || {};
  const name = kurz(b.name, 120), email = kurz(b.email, 200), phone = kurz(b.phone, 60);
  const objekt = kurz(b.objekt, 200), anlass = kurz(b.anlass, 200), ort = kurz(b.ort, 200);
  const zeitrahmen = kurz(b.zeitrahmen, 200), message = kurz(b.message, 5000), website = b.website;
  // Tracking-Felder werden nie in die E-Mail uebernommen
  const { eventId, fbp, fbc, seite, einwilligung } = b;

  // Honeypot: echte Nutzer sehen das Feld nicht, Bots fuellen es aus.
  // Bots bekommen ein freundliches 202, damit sie nicht erneut probieren.
  // Bewusst nicht 200: assets/consent.js zaehlt nur 200 als Anfrage.
  // Trotzdem protokollieren: fuellt ein Browser das Feld automatisch aus, geht so keine Anfrage verloren.
  if (website) {
    console.warn('SPAMFALLE:', JSON.stringify({ name, email, phone, objekt, anlass, ort, message: message.slice(0, 500) }));
    return res.status(202).json({ ok: true });
  }

  // Ein Weg genuegt: Telefon oder E-Mail (weniger Huerden fuer Anzeigen-Besucher)
  const mail = String(email || '').trim();
  const telefon = String(phone || '').trim();
  if (!name || (!mail && !telefon)) {
    return res.status(400).json({ error: 'Bitte Name und Telefon oder E-Mail angeben.' });
  }
  if (!mail && telefon.replace(/\D/g, '').length < 6) {
    return res.status(400).json({ error: 'Bitte eine gueltige Telefonnummer angeben.' });
  }
  if (mail && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail)) {
    return res.status(400).json({ error: 'Bitte eine gueltige E-Mail-Adresse angeben.' });
  }

  const eingang = new Date().toLocaleString('de-DE', { timeZone: 'Europe/Berlin' });
  // Anzeigen-Kennungen (gclid, utm) nur mit Einwilligung in die Mail uebernehmen
  const herkunft = kurz(req.headers.referer, 600);
  const quelle = (einwilligung === true ? herkunft : herkunft.split(/[?#]/)[0]) || '—';
  // Die Bestaetigung geht an eine beliebige Adresse: kein Freitext, keine Links im Namen
  const anrede = /[\/:@<>]|www\./i.test(name) ? '' : ' ' + esc(name.slice(0, 60));

  const html = `
    <div style="font-family:Arial,Helvetica,sans-serif;max-width:620px;padding:24px;background:#f9fbff">
      <div style="background:#16365C;padding:24px 32px;border-radius:12px 12px 0 0">
        <h1 style="color:#fff;margin:0;font-size:22px">Neue Anfrage${anlass ? ': ' + esc(anlass) : ''}</h1>
        <p style="color:#bcd6ff;margin:6px 0 0;font-size:14px">3D Immobilienbewertung &middot; ${esc(eingang)}</p>
      </div>
      <div style="background:#fff;padding:28px 32px;border:1px solid #e0e8f4;border-top:none;border-radius:0 0 12px 12px">
        <table style="width:100%;border-collapse:collapse">
          ${zeile('Name', esc(name))}
          ${zeile('E-Mail', mail ? `<a href="mailto:${esc(mail)}" style="color:#16365C">${esc(mail)}</a>` : '')}
          ${zeile('Telefon', phone ? `<a href="tel:${esc(String(phone).replace(/[^\d+]/g, ''))}" style="color:#16365C">${esc(phone)}</a>` : '')}
          ${zeile('Objektart', esc(objekt))}
          ${zeile('Anlass', esc(anlass))}
          ${zeile('Ort / PLZ', esc(ort))}
          ${zeile('Zeitrahmen', esc(zeitrahmen))}
          <tr><td style="padding:10px 0;color:#5c7088;font-size:14px;vertical-align:top">Angaben</td>
              <td style="padding:10px 0;color:#16365C">${esc(message || '—').replace(/\n/g, '<br>')}</td></tr>
        </table>
        <div style="margin-top:24px;padding:16px 20px;background:#f2f6fb;border-radius:8px">
          <p style="margin:0 0 6px;font-size:14px;color:#16365C;font-weight:700">Innerhalb von 24 Stunden antworten</p>
          <p style="margin:0;font-size:13px;color:#5c7088">
            ${mail ? `<a href="mailto:${esc(mail)}?subject=Ihre%20Anfrage%20bei%203D%20Immobilienbewertung" style="color:#16365C;font-weight:600">Per E-Mail antworten</a>` : ''}
            ${mail && phone ? '&nbsp;&middot;&nbsp;' : ''}
            ${phone ? `<a href="tel:${esc(String(phone).replace(/[^\d+]/g, ''))}" style="color:#16365C;font-weight:600">Jetzt anrufen</a>` : ''}
          </p>
        </div>
        <p style="color:#94a5b8;font-size:11px;margin:18px 0 0">Eingegangen &uuml;ber ${esc(quelle)}</p>
      </div>
    </div>`;

  // Bestaetigung an den Interessenten: schafft Vertrauen und belegt dem
  // Absender, dass die Anfrage wirklich angekommen ist.
  const bestaetigung = `
    <div style="font-family:Arial,Helvetica,sans-serif;max-width:600px;padding:24px;background:#f9fbff">
      <div style="background:#16365C;padding:26px 32px;border-radius:12px 12px 0 0">
        <h1 style="color:#fff;margin:0;font-size:21px">Ihre Anfrage ist angekommen</h1>
      </div>
      <div style="background:#fff;padding:30px 32px;border:1px solid #e0e8f4;border-top:none;border-radius:0 0 12px 12px;color:#2b3f56;line-height:1.65">
        <p style="margin:0 0 16px">Guten Tag${anrede},</p>
        <p style="margin:0 0 16px">vielen Dank f&uuml;r Ihre Anfrage. Wir haben sie erhalten und melden uns
        <strong>innerhalb von 24&nbsp;Stunden</strong> pers&ouml;nlich bei Ihnen &ndash; mit einer ersten
        Einsch&auml;tzung und allen offenen Fragen zu Ihrem Objekt.</p>
        <p style="margin:0 0 16px">Wenn es eilig ist, erreichen Sie uns direkt unter
        <a href="tel:+491747445452" style="color:#16365C;font-weight:700">+49 174 744 5452</a>.</p>
        <p style="margin:0 0 4px">Herzliche Gr&uuml;&szlig;e</p>
        <p style="margin:0;font-weight:700;color:#16365C">Vito &amp; Nandino Donnarumma</p>
        <p style="margin:2px 0 0;font-size:13px;color:#5c7088">3D Immobilienbewertung &middot; Donnarumma &amp; Donnarumma GbR</p>
      </div>
      <p style="color:#b0bec5;font-size:11px;margin-top:14px;text-align:center">
        Diese Best&auml;tigung wurde automatisch versendet. Bitte antworten Sie einfach auf diese E-Mail, wenn Sie etwas erg&auml;nzen m&ouml;chten.</p>
    </div>`;

  const apiKey = process.env.RESEND_API_KEY;
  if (!apiKey) {
    console.error('LEAD-NOTFALL (kein API-Key):', JSON.stringify(b));
    return res.status(500).json({ error: 'Konfigurationsfehler – API Key fehlt.' });
  }

  try {
    await sendeMail(apiKey, {
      from: ABSENDER,
      to: EMPFAENGER,
      ...(mail ? { reply_to: mail } : {}),
      subject: `Neue Anfrage: ${name} – ${anlass || objekt || 'Immobilienbewertung'}`.replace(/\s+/g, ' '),
      html
    }, 12000);
  } catch (err) {
    // Der Lead ist wertvoll: vollstaendig protokollieren, damit er aus den
    // Vercel-Runtime-Logs rekonstruiert werden kann.
    console.error('LEAD-NOTFALL – Versand fehlgeschlagen:', err.message, '| Daten:', JSON.stringify(b));
    return res.status(500).json({ error: 'E-Mail konnte nicht gesendet werden.' });
  }

  // Meldung an Meta: darf den Lead nie gefaehrden, deshalb abgeschirmt.
  // Ohne diese serverseitige Meldung verliert die Kampagne einen
  // erheblichen Teil ihrer Lernsignale.
  // Nur mit Cookie-Einwilligung: assets/consent.js reicht sie als "einwilligung" weiter.
  // Beides laeuft gleichzeitig und hoechstens 4 s, damit der Browser seine
  // Antwort bekommt, bevor er von einem Fehler ausgeht (Zeitlimit dort 20 s).
  const anMeta = async () => { if (einwilligung === true) try {
    const meta = await sendeAnMeta(
      { name, email: mail, phone, ort, objekt, anlass, eventId, fbp, fbc, seite }, req
    );
    if (meta && meta.uebersprungen) console.log('Meta CAPI übersprungen:', meta.uebersprungen);
  } catch (err) {
    console.error('Meta CAPI fehlgeschlagen (Lead ist zugestellt):', err.message);
  } };

  // Die Bestaetigung ist ein Bonus. Scheitert sie, ist der Lead trotzdem da –
  // deshalb darf sie die Antwort an den Browser nicht auf Fehler kippen.
  const bestaetige = async () => { if (mail) try {
    await sendeMail(apiKey, {
      from: ABSENDER,
      to: [mail],
      reply_to: 'info@3dimmobilienbewertung.de',
      subject: 'Ihre Anfrage bei 3D Immobilienbewertung – wir melden uns in 24 Stunden',
      html: bestaetigung
    }, 4000);
  } catch (err) {
    console.error('Bestaetigungsmail fehlgeschlagen (Lead ist zugestellt):', err.message);
  } };
  await Promise.all([anMeta(), bestaetige()]);

  return res.status(200).json({ ok: true });
};
