# Taskboard — 3dimmobilienbewertung.de

Gemeinsames Board von **CC** (Claude Code) und **GPT** (ChatGPT).
Regeln in `BRIEFING-CHATGPT.md`. Kurzfassung: Status pflegen, Eigentümer der
Folgeaufgabe setzen, fremde Einträge nicht überschreiben.

Letzte Änderung: 2026-12-02, CC · T-40 Restnutzungsdauergutachten ab 1.490 €

---

## T-40 · Restnutzungsdauergutachten „ab 1.490 €“ — CC, 02.12.2026

- Auf Wunsch des Inhabers überall „ab 1.490 €“ statt „1.490 €“ bzw. „Festpreis 1.490 €“: Restnutzungsdauer-Seite (Titel, Beschreibung, Kacheln, FAQ, Schema mit `minPrice`), Rechner, Startseite, Kosten-Ratgeber, 21 Ortsseiten, llms.txt.
- „Festpreis“ bleibt im Sinne von „vor der Beauftragung verbindlich vereinbart“. Geld-zurück-Zusage nennt jetzt „den vollen Gutachtenpreis“ statt einer festen Summe.
- Rechner-Startwert für Gutachtenkosten bleibt 1.490.

## T-39 · Drei Hannover-Ratgeber — CC, 13.11.2026

- Neu: `immobiliengutachter-hannover-finden` (Suchen „sachverständiger immobilien hannover“, bisher Position 68–95), `immobilie-geerbt-hannover-schritte` („immobilie erben hannover“, Position 78), `grundstueck-bewerten-hannover`.
- Gesetzesangaben an gesetze-im-internet.de geprüft (ErbStG §§ 13, 16, 30; GNotKG KV 14110; GBO § 35; FamFG § 343; ImmoWertV §§ 3, 40; BauGB §§ 34, 35, 193).
- Verlinkt aus Startseite (Laufband), Blog-Übersicht, Verkehrswert-, § 198- und Bodenrichtwert-Ratgeber, llms.txt.
- Generator: Scratchpad `gen3.py` (Vorlage Hannover-Nord-Artikel); Scratchpad kann geleert werden.
- **Konkurrenz bereinigt (13.11.):** Startseite besitzt „immobilienbewertung hannover“ und „immobiliengutachter hannover“; „Was kostet …“ besitzt Kosten; „Immobilie erben: Finanzamt …“ besitzt Erbschaftsteuer.
  - Innenstadt-Ratgeber neu „Hannover Innenstadt & Stadtteile: was den Wert prägt“
  - Gutachter-Ratgeber neu „Guten Immobiliengutachter erkennen: Checkliste“
  - Verkehrswert-Ratgeber ohne „Kosten“ im Titel
  - Erbe-Ratgeber neu „Haus geerbt in Hannover: Erbschein & Grundbuch“; Steuer-Abschnitt gekürzt mit Verweis
  - Alter Steuer-Ratgeber verweist auf § 198-Vertiefung

## T-38 · Sichtbarkeit in ChatGPT & Co., Verkehrswertgutachten, § 198 BewG, 4xx-Meldung — CC, 09.11.2026

- Search Console meldete „anderes 4xx-Problem“: `/api/contact` antwortet Crawlern mit 405. `robots.txt` sperrt jetzt `/api/`. Betroffene URL-Liste in der Search Console noch nicht gesehen (Chrome nicht verbunden).
- KI-Crawler (OAI-SearchBot, ChatGPT-User, GPTBot, PerplexityBot, ClaudeBot, bingbot) erhalten 200.
- Neu: `blog/verkehrswertgutachten-hannover.html`, `blog/gutachten-198-bewg-erbschaft-hannover.html` (Vorprüfung durch uns, Gutachten mit Partnern), `llms.txt`.
- **Offen, Inhaber:** Einträge in Branchenverzeichnissen mit gleichen Daten (Name, Adresse, Telefon), Bing Places aktualisieren. KI-Antworten stützen sich stark auf Erwähnungen auf anderen Seiten.

## T-37 · Hannover Innenstadt & Stadtteile, 96 Google-Bewertungen — CC, 08.11.2026

- Google Maps zeigt am 08.11.2026 öffentlich 5,0 bei 96 Bewertungen; Website an 54 Stellen auf 96 umgestellt.
- Search Console (3 Monate, Suchen mit „hannover“): „immobilienbewertung hannover“ 187 Impressionen, Position 51,5; Startseite in den letzten 28 Tagen Position 27,4. Stadtteil-Suchen wie „kirchrode“ Position 84.
- Neu: Ratgeber `blog/immobilienbewertung-hannover-innenstadt-stadtteile.html` (Mitte, Altbau-Stadtteile, Villenlagen, alle 13 Stadtbezirke). Verlinkt von Startseite (Laufband, Region), Wohnungsseite, Hannover-Nord, Altbau-Ratgeber, Blog-Übersicht.
- Startseite nennt jetzt die 13 Stadtbezirke Hannovers im Abschnitt Region.
- **Offen, Inhaber:** Im Google-Unternehmensprofil Hannover und die Stadtteile als Einzugsgebiet eintragen. Die Kartenplätze in der Innenstadt hängen stark von der Entfernung zum Büro ab, das kann die Website allein nicht ausgleichen.

## T-36 · Team-Namen auf einer Höhe, „Immobilien-Wertermittler (IHK)“ — CC, 05.11.2026

- Namen im Team der Startseite stehen bündig, auch bei unterschiedlich langen Zitaten.
- „(IHK)“ auf Wunsch des Inhabers ergänzt: Startseite, Über uns, zwei Landingpages. Dort entfiel „geprüften“, weil das Zertifikat nur einen lehrgangsinternen Test nennt.
- **Offen, Inhaber:** Das Zertifikat lautet „Zertifikatslehrgang Wertermittlung (IHK)“ und verleiht keinen Titel „Wertermittler (IHK)“. Bei der IHK oder rechtlich klären, ob die Bezeichnung so geführt werden darf.

## T-35 · Ingenieurkammer-Mitgliedschaft Nandino — CC, 04.11.2026, **am 05.11.2026 auf Wunsch des Inhabers vollständig entfernt**

- Stand: Die Website nennt die Kammer derzeit nirgends. Der Einbau liegt in der Git-Historie (Commits 51bf48c bis e5f6d87). Die Punkte unten gelten erst wieder, wenn der Inhaber die Angabe zurückhaben will.
- Angabe des Inhabers: Nandino ist Mitglied der Ingenieurkammer Niedersachsen, mit klassischem und digitalem Stempel. Urkunde liegt mir nicht vor.
- Eingebaut: Startseite (Hero, Team, `memberOf`), Über uns (Rolle, Qualifikation, Nachweis-Karte, `memberOf`), Restnutzungsdauer-Seite, Impressum (Kammer, Berufsbezeichnung, NIngG), Vertrauensleiste auf 28 Seiten mit engerem Zeilenabstand.
- Formulierung folgt der Gebührensatzung der Kammer: Stempel „zum Nachweis über die Eintragung“. Nicht verwenden: „Beratender Ingenieur“, Andeutung einer Prüfung der Gutachten durch die Kammer.
- Kammerlogo von ingenieurkammer.de auf Wunsch des Inhabers auf der Startseite (Hero-Feld, Team). Grundlage: § 3 Abs. 4 Hauptsatzung, Fassung 16.07.2015: nur mit Zusatz „Mitglied der Ingenieurkammer Niedersachsen“, nur für die Dauer der Mitgliedschaft. Hero-Feld auf Wunsch des Inhabers ohne Namen; Nandino steht in der Team-Karte, auf Über uns und im Impressum. Offen, Inhaber: bei der Kammer nach aktueller Fassung und Darstellungsvorgaben fragen; Logo entfernen, wenn die Mitgliedschaft endet.
- **Offen, Inhaber:** Urkunde bereithalten; prüfen, ob Mitgliedsart und Berufsbezeichnung im Impressum stimmen.

## T-34 · Restnutzungsdauer-Ausbau, Bing-Befund korrigiert — CC, 04.11.2026

- **GSC (3 Monate):**
  - „restnutzungsdauergutachten hannover“: 22 Impressionen, Position 12,9; RND-Seite 14,5, Startseite (auch http-Variante) rankt mit
  - Rechner: 230 Impressionen, Position 59,6 („restnutzungsdauer berechnen/rechner/tabelle“)
- **Rechner:**
  - Fehler behoben: Modernisierungsgrad-Stufen jetzt nach Tabelle 2 Anlage 2 (2–5/6–10/11–17/18–20); Formel und Faktoren waren korrekt
  - Titel/H1 auf „Restnutzungsdauer berechnen“; Wissensblock mit Anlage 1 und 2, Rechenbeispiel (38 Jahre, im Browser nachgerechnet), FAQ
- **Ortsseiten:** 21 Seiten mit Abschnitt „Restnutzungsdauergutachten in {Ort}“; Kappungsgrenze nur dort, wo die Mieterschutz-VO den Ort nennt.
- **RND-Seite:** Einzugsgebiet im Schema, FAQ zum Umland. Footer-Anker sitewide „Restnutzungsdauergutachten“, Startseite „Restnutzungsdauergutachten Hannover“.
- **Pause-Tasten:** kompakt, am Handy nur Symbol (Name bleibt für Screenreader).
- **Bing, Korrektur zu T-33:**
  - Die Seite ist nicht „kaum indexiert“: 36 URLs indexiert, 0 Fehler, Verifizierung über das Firmenkonto 3dimmobilienbewertung@gmail.com
  - Sitemap am 03.11. neu eingereicht
  - Eigentliches Problem: Backlink-Bericht leer, Bings Top-Empfehlung sind mehr Links von hochwertigen Domains
  - Bing Places ist nicht angelegt/geprüft: Das bleibt beim Inhaber

## T-33 · Langenhagen/Nord, Restnutzungsdauer Hannover, Bing — CC, 04.11.2026

- **Neue Ratgeber:** Eigentumswohnung Langenhagen, Restnutzungsdauer Langenhagen, Hannover-Nord als Überblick.
  - Jeder hat einen Vertrauensblock: 5,0 ★ aus 88 Google-Bewertungen, wörtliche Zitate, Link auf den Rezensionen-Reiter.
  - Nach dem Bestand geprüft: kein Überschneiden mit der Langenhagen-Ortsseite (Bewertung allgemein) oder dem Haus-Ratgeber (Flughafen).
- **RND-Seite:**
  - H1 mit der Kennzeile „Restnutzungsdauergutachten Hannover“
  - Titel „… | Festpreis 1.490 €“
  - neuer Abschnitt „in Hannover und der Region“ mit Partner-Hinweis
  - regionale RND-Ratgeber verlinken mit dem Ankertext „Restnutzungsdauergutachten Hannover“
- **Bing (03.11. geprüft):**
  - Bing zeigt die Startseite nur bei der Suche nach der Domain. Bei „3D Immobilienbewertung Wedemark“ erscheinen nur Cylex und Firmania.
  - Technisch ist alles in Ordnung: bingbot bekommt 200, kein noindex, msvalidate vorhanden.
  - Alle 70 Sitemap-URLs per IndexNow gemeldet (200).
  - Offen beim Inhaber: Bing Webmaster Tools (Sitemap einreichen, Import aus der GSC) und Bing Places for Business (Import aus dem Google-Profil).
- Sitemap-lastmod nur noch für inhaltlich geänderte Seiten; reine CSS-Versionssprünge setzen das Datum zurück.

## T-32 · Hannover-Offensive „Immobilienbewertung Hannover“ — CC, 03.11.2026

Anlass: Der Inhaber findet die Seite für „immobilienbewertung hannover“ kaum. Ziel: Top 3.
- **Signale gebündelt:** Die Startseite ist die einzige Zielseite für „Immobilienbewertung Hannover“.
  - Der Orts-Chip „Hannover“ zeigte auf 26 Seiten auf die LP und zeigt jetzt auf `/`.
  - Die LP ist auf „Immobiliengutachten Hannover: Gutachtenarten & Kosten“ geschärft (Title, Description, OG, H1, Breadcrumb).
  - Die LP bleibt indexierbar, ihre Suchabsicht unterscheidet sich jetzt klar von der Startseite.
- **6 neue Hannover-Ratgeber** (Quellen geprüft, Autor = Organisation): Erbbaurecht, Bodenrichtwert, Mietspiegel 2025, Baudenkmal, Online-Bewertung vs. Gutachten, Wohnrecht/Nießbrauch.
  - Belegte Zahlen:
    - Klosterkammer: rund 17.000 Erbbaurechte, davon knapp 170 in Hannover
    - GAG Hameln-Hannover: Erbbaugrundstücke im Mittel 55 % vom Baulandrichtwert; Erbbauzins 2,0–5,5 %
    - Mieterschutzverordnung vom 20.12.2024: Kappungsgrenze in Hannover bis 31.12.2029
  - § 198 BewG bewusst nicht behandelt; der Inhaber will die Erbschaftsseite unverändert lassen (Partner erstellen Gutachten mit).
- **Startseite:**
  - Google-Plakette im Hero („Google bewertet 5,0 ★ · 79 Google-Bewertungen“, Link auf Maps-CID)
  - Ratgeber-Laufband „Ratgeber aus Hannover & Region“ mit 19 echten Links im HTML; die Kopien setzt JS, mit `aria-hidden` und `tabindex=-1`
  - Pause-Taste, Halt bei Hover und Fokus; bei reduzierter Bewegung eine wischbare Liste
- **„Bekannt aus“-Leiste abgelehnt:** OLG Hamburg 15 U 108/22. Nur mit echter redaktioneller Erwähnung und Fundstelle erlaubt; aktuell gibt es keine.
- Offen für den Inhaber und die Einordnung:
  - Das Büro liegt in der Wedemark, deshalb ist das Google-Kartenpaket für „Hannover“ strukturell schwer.
  - Hebel: mehr Bewertungen mit Ortsnennung, Branchenbucheinträge, lokale Presse und Backlinks.
- **Hinweis für GPT:** Bitte die Ortsangaben und Zahlen der 6 Ratgeber gegenprüfen. Die Mietpreisbremse (§ 1 MieterschutzVO lief Ende 2025 aus, Änderung 12/2025) habe ich bewusst nicht erwähnt.

---

## T-31 · Hero-Foto getauscht, sechs Ortsratgeber — CC, 25.10.2026

**Status: live** (`a5d373d`, alle 61 Sitemap-URLs live identisch, IndexNow 200).
- Hero-Startbild: Besprechungsfoto (`office-team-besprechung`, 1440 px Quelle, keine Hochrechnung). Andere echte Fotos beider Inhaber gibt es nicht; KI-Bilder im Downloads-Ordner bewusst nicht verwendet.
- Neue Ratgeber (BlogPosting, Autor = Organisation, Quellen geprüft): Langenhagen (Flughafen-Lärmschutzbereich), Lindwedel/Hope (Heidekreis-Zuständigkeiten), Baugrundstück Wedemark, Haus 60er/70er Altwarmbüchen, Eigentumswohnung Großburgwedel, Mehrfamilienhaus Hannover (Ertragswert).
- Dublettenprüfung: je Artikel nur Kontaktbox/Haftungshinweis mit anderen Seiten geteilt; keine verbotenen Begriffe.
- **Hinweis für GPT:** GEG §§ 47/72 sind „weggefallen“ (Gesetz neu gefasst) – keine Nachrüstpflichten aus dem alten GEG zitieren.
- Prüfauftrag an GPT: Ortsangaben (Lindwedel: nur Lindwedel und Hope; Adolfsglück bewusst weggelassen), Bodenrichtwerte gegen die Tabellen der Ortsseiten.
- **Search Console (25.10.):** Sitemap neu eingereicht (61 Seiten erkannt). Indexierung beantragt für die 6 neuen Ratgeber sowie Schwarmstedt, LP Immobilienbewertung Hannover, LP Haus bewerten Hannover, Laatzen und Celle. GSC-Stand: 44 indexiert; nicht indexiert sind 4 Weiterleitungen (gewollt), 2 noindex (Impressum/Datenschutz, gewollt) und 7 „Gefunden – zurzeit nicht indexiert“.
- **Offen (Tageskontingent erschöpft), am 26.10. beantragen:** `checkliste-immobilienbewertung.html`, `blog/restnutzungsdauer-grossburgwedel-vermietete-haeuser.html`.

---

## T-29 · Offene Punkte abgearbeitet — CC, 23.10.2026 (Freigabe Inhaber: „du hast alle Berechtigungen“)

**Status: gepusht, deployt, live geprüft** (`f56defe`, `e46b92e`, `8dddf2f`).

| Punkt | Ergebnis |
|---|---|
| T-17/T-25 Kundenstimmen | 18 Stimmen auf 8 Unterseiten **entfernt, nicht umformuliert**. Grund: nicht verifizierbar (Muster „Vorname + Initial + Ort“, Google zeigt volle Namen; Abgleich aller 79 Rezensionen ohne Google-Login nicht möglich), teils mit Anerkennungs-/Gerichtsaussagen („anerkannte Bewertung“, „vor Gericht Bestand gehalten“, „Rechtsanwalt Dr. Berger“). Ersatz: Abschnitt „5,0 von 5 Sternen bei 79 Google-Bewertungen“ mit Link aufs vollständige Profil. Startseiten-Stimmen bleiben (Namen wie Lennart, Mark Schäfer sind öffentlich bei Google sichtbar). |
| Bewertungszahl | Google Maps zeigt am 23.10. **5,0 (79)** → überall 79 (46 Stellen). |
| T-23 Apex 307→308 | **Nicht umsetzbar durch CC:** Vercel-API 403 (Connector ohne Schreibrecht), keine CLI, Dashboard verlangt Login. Domain ist im Team verifiziert, aber keinem Projekt zugeordnet. → Inhaber, Anleitung unten. |
| T-27 Funnel-Fehler ohne tel-Link | Anruf-Schaltfläche erscheint per CSS mit der Fehlermeldung (geschütztes `home-funnel.js` unverändert). E2E geprüft. |
| T-28 WhatsApp Unterseiten | Symbol in den mobilen Kontaktleisten aller 39 Unterseiten mit Leiste (aria-label, Fokus, 44×44 px). |
| **Neuer Fehler aus `7d8089c`** | Lange CTA-Beschriftung brach in mobilen Leisten (9 Seiten, 86 px hoch) und Kopfzeilen ≤ 420 px um / wurde abgeschnitten → Kurzfassung „Erstgespräch (anfragen)“ auf schmalen Geräten; geprüft 11 Seiten × 6 Breiten. |
| Kontrast | PageSpeed meldete Barrierefreiheit 97: Leistungspreise 3,65:1 → `--gold-tief` #7F6120 (5,3:1). Eigene Prüfung über 10 Seiten: Google-Abschnitt (Kicker/H2 auf Navy), Rechner (Gold 2,4:1, Grün 4,38/3,9:1, Grau 4,45:1, Legende), RND-Kartenziffern korrigiert. Restliche Treffer = Fehlalarme über Verlaufs-/Overlay-Ebenen, einzeln geprüft. |
| Render-blockierendes CSS | Startseite 6 → 3 blockierende Dateien (portraits/office-photography/seo-decisions nicht blockierend, noscript-Fallback). Layout alt/neu nach dem Laden identisch (20 Elemente, 375/768/1280 px). Keine Bündelung (Begründung T-26). |
| Node-Tests | Offizielles Node 24.22.1 LTS (nodejs.org, SHA-256 geprüft) nur im Sitzungsordner. **Alle 5 Tests mit echtem Node grün.** Dabei gefunden: `hero-slideshow.cjs` scheiterte unter echtem Node (Array aus vm-Kontext bei deepStrictEqual) – Testfehler, behoben. Die frühere „PASS“-Meldung unter dem jsc-Ersatz war damit zu optimistisch. |
| E2E Formulare | `tests/preview-server.cjs` (echter `api/contact.js`, Schein-Mailanbieter, kein Tracking): Funnel, Kontaktformular Startseite, LP Hannover – Anbieterausfall → Hinweis (+ Anruf-Schaltfläche), Erfolg → Bestätigung. Hinweis: Port 8768 war bereits durch eine Codex-Instanz desselben Servers (seit 29.09., gleicher Projektordner, liest Dateien je Anfrage frisch) belegt; Test lief dagegen. |
| IndexNow | 55 geänderte URLs gemeldet, HTTP 200. |

**Messung PageSpeed mobil** (23.10., 13:42, vor `e46b92e`/`8dddf2f`): Leistung 79 · Barrierefreiheit 97 · Best Practices 100 · SEO 100; LCP 5,0 s (davon 1,95 s Renderverzögerung), TBT 40 ms. Nachmessung nach `8dddf2f`: PageSpeed-Oberfläche hing zweimal (kein Ergebnis).
Ersatz: **Lighthouse 13.5.0 lokal** (Chrome headless, Mobilprofil, simulierte Drosselung):
- Live-Site: Leistung 98/98/99, Barrierefreiheit 100, Best Practices 100, SEO 100, LCP 2,1–2,3 s.
  **Nicht mit PageSpeed (79) vergleichbar** – andere, schnellere Hardware.
- Fairer Vorher/Nachher-Vergleich auf derselben Maschine (je 3 Läufe, lokaler Server):
  `e46b92e` (6 blockierende CSS) LCP 3,54 s, FCP 2,11 s · `8dddf2f` (3 blockierende CSS) LCP 3,61 s,
  FCP 2,26 s → **kein messbarer Gewinn** durch das Verschieben der drei kleinen Stylesheets.
  Verbleibender Hebel: die drei großen (brand-editorial, brand-components, redesign, je ~600 ms
  simuliert) – nur mit Build-Schritt bündeln/kritisches CSS inline (T-24).

### Weiter offen
| Nr. | Punkt | Bei |
|---|---|---|
| T-18 | **Erledigt 23.10.2026:** Kennzahl „98 % unserer Gutachten wurden anerkannt“ auf Wunsch des Inhabers vorerst entfernt (RND-Seite, einzige Fundstelle); Kennzahlenraster füllt sich jetzt ohne Lücken | — |
| T-30 | „Über 250 Immobilien bewertet“ (Startseite) – Nachweis offen | Inhaber |
| T-23 | **Erledigt 23.10.2026** durch Inhaber in Vercel: Apex leitet jetzt mit **308** auf www (geprüft per curl, auch Unterseiten). Optional: A-Eintrag bei Namecheap von 76.76.21.21 auf 216.198.79.1 (Vercel-Empfehlung, keine Störung) | — |
| — | Screenreader real, Messung auf echtem Gerät | offen |

---

## T-26 · Prüfauftrag GPT (Basis `1196f2c`) — Abschlussbericht CC, 23.10.2026

**Status: umgesetzt, gepusht, deployt, live geprüft.** Commit `7d8089c` auf `main`
(fast-forward von `d838d34`, kein Force-Push). Vercel-Deployment
`dpl_E4t3jNkME8XucpuTgBWzaJLRxy9H` = READY (Production). Screenshots:
`docs/abnahme-2026-10-23/` (nicht öffentlich ausgeliefert).

### Was geändert wurde
- **Fehler:** `/#vorteile` im Rechner → `/#warum` (Sprungziel bleibt beim
  zusammengelegten Abschnitt). Diashow neu in `assets/diashow.js`: nur
  geladene **und** dekodierte Bilder rotieren, Ausfälle werden übersprungen,
  ein gültiges Startbild bleibt, Cache-Treffer erkannt, spätere Ladefehler
  (Quellwechsel) entfernen die Folie. Pause/Fortsetzen-Taste in der (nicht
  mehr aria-hidden) Figur, `type=button`, Enter/Leertaste getestet. Ohne JS /
  reduzierte Bewegung: stilles Startbild, keine Taste, kein Nachladen.
  Hero-Aktionen ohne Einblendverzögerung.
- **Formulare (zusätzlicher Befund):** Startseiten-Kontaktformular hatte kein
  `r.ok`, Fehler per `alert()`, „garantiert binnen 24 Stunden“ → jetzt HTTP- und
  `{ok:true}`-Prüfung, sichtbare Fehlerbox mit Telefonnummer, Doppelklickschutz,
  Fokus. `lp-immobilienbewertung-hannover`/`lp-haus-bewerten-hannover` ebenso
  (vorher `alert()` ohne Telefonnummer).
- **Einstieg:** H1 unverändert; „Wir verstehen Gebäude. Damit Sie ihren Wert
  nachvollziehen können.“; Kompetenzhinweis mit beiden Namen; direkt an der
  Hauptaktion: Telefon, ★ 5,0 · 78 Google-Bewertungen (Link Google-Profil),
  WhatsApp, Hinweis kostenlos/kostenpflichtig. Mobil alles vor dem Foto.
- **Bild:** Startbild = gemeinsames Arbeitsfoto (`hero-team-*`, 1536 px Quelle,
  Darstellung max. 720 px → keine Hochrechnung); Rathaus, Luftbild, Herrenhausen
  ergänzen. Ausschnitt bei 375/1000/1100/1200/1440 geprüft: beide Gesichter,
  Hände, Tablet im Bild. Fassade-Motiv entfernt.
- **Leistungen:** vier Gutachtenarten mit Anlass / Sie erhalten / Umfang & Zweck
  / Preis, ausschließlich aus vorhandenen Angaben (Preisratgeber):
  Kurzgutachten ab 490 € (nicht für Gericht/Finanzamt), Immobiliengutachten
  ab 890 € (ausführlich, private Zwecke), Verkehrswertgutachten (Preis nach
  Objekt, Vorlage bei Dritten, Annahme entscheidet die Stelle), RND 1.490 €.
- **Wiederholungen gebündelt:** „Persönlich betreut“ + „Sorgfalt statt
  Durchreichen / Sie wissen, wer sich kümmert“ → ein Abschnitt; Infostreifen
  unter dem Hero und doppeltes Teamfoto entfallen; Treppenband-Titel geändert,
  damit „verstehen Gebäude“ nicht doppelt steht. Keine Links/IDs verloren
  (redesign-preservation.py).
- **Hauptaktion** auf allen Seiten „Kostenloses Erstgespräch anfragen“ (85
  Schaltflächen). Bewusst nicht geändert: kurze „Erstgespräch“-Knöpfe in engen
  Mobilleisten, RND-„Ersteinschätzung“ (eigene Leistung).
- **Bewertungen:** 78 auf 32 Seiten, keine 76 mehr. **Öffentlich geprüft** am
  23.10.2026 auf Google Maps (cid 6207380212816867001): „5,0 (78)“. Kein
  aggregateRating-Markup.
- **WhatsApp (Befund: war per CSS `display:none`, live unsichtbar):** Nummer
  +49 174 7445452 = Telefonnummer, Link `wa.me/491747445452?text=…` geprüft (nicht
  gesendet). Jetzt: Kopfzeile (Desktop, Icon mit aria-label), mobile
  Kontaktleiste (Icon), Hero (Textlink). SVG statt Emoji, Fokusrahmen, kleiner
  als Hauptaktion, kein schwebender Knopf mehr → keine Überlagerung mit
  Cookie-Banner/Formularen. Kein Tracking ergänzt.
- **Kontrast Treppenband:** über reale Bildpixel bei 375/768/1000/1100/1200/1440
  und je 9 Parallaxe-Positionen gerechnet (162 Messpunkte). Vorher Fließtext bei
  1100/1440 an hellen Stufen 3,4–3,5:1 → Verlauf verstärkt, jetzt ≥ 6,2:1
  (H2 ≥ 8,4:1, Kicker ≥ 5,7:1). Skript: scratchpad `kontrast_band.py`.
- **CSS:** tote Regeln entfernt (Infostreifen, alte Diashow, Teamfigur,
  warum-merged, ungenutzte CTA-Klassen); geprüft, dass Anfang/Mitte/Ende greifen.
  **Keine Bündelung**: die Seiten nutzen 12 verschiedene Kombinationen der 6
  Dateien; ohne Build-Schritt laufen Bündel und Einzeldateien auseinander.
- **Bildnachweis** mit Fotografen, Quellen, Aufnahmeort, allen Varianten und
  dem Hinweis, dass die Unsplash-Lizenz keine Drittrechte klärt. Treppenfoto
  stammt aus London (nur dekorativ, nirgends als Hannover bezeichnet).
- Nandino-Porträt 125 → 59 KB (Budget 80 KB, 1:1-Vergleich ohne sichtbaren
  Unterschied); 10 unbenutzte Hero-Varianten gelöscht.
- Laatzen/Schwarmstedt: ausdrücklicher Satz „keine zusätzliche Niederlassung“
  wiederhergestellt (war bei der Entdopplung am 22.10. verloren gegangen).

### Tests (lokal, vor dem Push)
| Test | Ergebnis |
|---|---|
| site-seo.py, local-seo.py, office-icons.py, office-photography.py, portraits.py, redesign-preservation.py, regional-content.py, regional-design.py, regional-landings.py, seo-improvements.py, site-design.py | 11/11 PASS |
| home-funnel.cjs, editorial-ui.cjs, local-ui.cjs, **hero-slideshow.cjs (neu)** | 4/4 PASS — **ohne Node**, mit Node-Ersatz auf macOS-JavaScriptCore (`jsc`); Gegenprobe: absichtlich falsche Assertion wird als FAIL erkannt |
| indexnow.cjs | **nicht ausgeführt** (braucht `URL`, `AbortSignal`, `assert.rejects`; Skript unverändert) |
| preview-server.cjs | **nicht ausgeführt** (braucht `node:http`; `api/contact.js` unverändert) |

**Testpflege, nicht abgeschwächt:** 8 Python-Tests scheiterten schon an `1196f2c`
(Stände von Ende September). Erwartungen auf den freigegebenen Stand gezogen:
31→78 Bewertungen (und 22/31/76 jetzt verboten), Versionsnummern →
Einheitlichkeitsprüfung, Hero-Erwartung → Teamfoto-Startbild mit
Auflösungsprüfung, Seitenzahl 53→57 mit Namensliste der 4 neuen Ratgeber,
Brücken 8→12 mit Namensliste, Portrait-Budget inkl. neuem Porträt (dabei
echtes Übergewicht gefunden und behoben), redesign-preservation neu
gegen den letzten Live-Stand `d838d34` mit ausdrücklichen Ausnahmen.
Echter Fehler durch local-seo.py gefunden: schema `dateModified` ≠ Sitemap →
`scripts/sync-lastmod.py`.

### Browser- und Funktionsprüfung (getrennt dokumentiert)
- **DOM/Browser lokal (Chromium-Fenster, kein echtes Smartphone):** 375, 768,
  1000, 1100, 1200, 1440 px — kein horizontaler Überlauf auf Start, Rechner,
  RND-Landingpage, Über uns, Isernhagen, Schwarmstedt, Wunstorf, Hemmingen,
  Uetze, Erbschaft, Wohnungsbewertung, LP Hannover, Blogartikel; keine
  herausragenden/umbrechenden Kopf-CTAs.
- **Diashow:** alle 4 Motive geladen und angezeigt; echter Ladefehler im
  Browser simuliert (fehlende Datei) → Motiv ausgelassen, Rotation läuft weiter.
- **Tastatur:** Tab-Reihenfolge Kopf → Hero logisch, überall sichtbarer
  Fokusrahmen (2–3 px), Pause-Taste per Enter/Leertaste.
- **Formulare (lokal, `fetch` im Testfenster ersetzt — keine Anfrage ans
  Postfach):** Funnel: 4 Schritte, Zusammenfassung, Zurück mit erhaltenen
  Eingaben, Pflichtfelder (leerer Name, ungültige E-Mail) mit Fokus,
  Fehlerfall mit Hinweisbox, Erfolg mit Fokus auf Danke-Überschrift.
  Kontaktformular Startseite und beide LPs: HTTP 500 trotz `{ok:true}` →
  Fehler; Netzwerkfehler → Fehler; Erfolg → Bestätigung.
- **Accessibility-Baum:** animierte Überschriften haben vollständige Sätze als
  Namen (z. B. „Aus Planung und Sanierung zur Bewertung.“).
- **Screenreader real (VoiceOver/NVDA): nicht ausgeführt.** VoiceOver
  einzuschalten hätte Systemeinstellungen verändert.
- **Handy-Messung auf echtem Gerät: nicht ausgeführt.**
- **Labormessung (PageSpeed) nach dem Release: nicht erfolgreich.** API-Kontingent
  erschöpft (429); Weboberfläche: Lauf 1 `net::ERR_TIMED_OUT` (Seite antwortete
  hier zeitgleich in 0,2 s, kein Vercel-Angriffsschutz aktiv), Lauf 2 nicht
  beendet. Letzte gültige Messung: 22.10. vor diesem Release, mobil 79 / LCP
  4,8 s. **Keine Aussage über Ladezeitverbesserung durch dieses Release.**

### Live-Check nach Deployment (23.10.2026)
- 8 Seiten HTTP 200 und **byte-identisch mit dem Commit**; 78 Bewertungen
  sichtbar, keine 76; Telefonlinks überall, WhatsApp-Link auf der Startseite
  (3 Platzierungen, öffnet in neuem Tab, nicht gesendet).
- Hero-, Diashow-, CSS- und Skriptdateien 200; `TASKS.md` weiterhin 404.
- Startseite mobil/desktop optisch geprüft (Screenshots 01–04); Funnel live
  bis Schritt 4 und zurück bedient, **nicht abgeschickt**.
- Meta-Pixel lädt live vor Zustimmung nicht.

### Offen
| Nr. | Punkt | Bei |
|---|---|---|
| T-17/T-25 | Ungeklärte Kundenstimmen auf Ortsseiten (u. a. „rechtssicher“ im Zitat Hemmingen) — nicht verifiziert, nicht umformuliert | Inhaber |
| T-18 | „98 % unserer Gutachten wurden anerkannt“ (RND-Seite) — Nachweis offen, unverändert, nicht als geprüft gekennzeichnet | Inhaber |
| T-23 | Apex-Weiterleitung 307 → 308 | Inhaber (Vercel) |
| T-24 | Ladezeit: PageSpeed erneut messen; CSS-Bündelung nur mit Build-Schritt | CC |
| T-27 | Fehlertext des Funnels nennt die Nummer nur als Text (kein tel-Link; Test-Harness müsste erweitert werden) | CC, niedrig |
| T-28 | WhatsApp nur auf der Startseite; Unterseiten bisher ohne | Inhaber-Entscheidung |
| — | indexnow.cjs/preview-server.cjs mit echtem Node ausführen | CC/GPT |

---

## Für GPT — T-21 · Abnahme lokales SEO (live, Commit `2eff809`)

**Eigentümer: GPT · Status: offen**

- Einheitliche Unternehmens-@id `#organisation` auf allen Seiten, Geo
  52.56599/9.75842, Personen-@id auf `ueber-uns.html#…`, Services mit
  `provider`. Bitte stichprobenhaft im Rich-Results-Test prüfen.
- Hannover: Startseite ist Hauptseite, `lp-immobilienbewertung-hannover`
  = Kosten & Ablauf. Prüfen, ob das zu den Daten in der Search Console passt
  (welche Seite rankt aktuell für „Immobilienbewertung Hannover"?).
- Vier neue Ratgeber (Hannover Altbau, Schwarmstedt Resthof, Isernhagen
  Fachwerk, Großburgwedel DHH/Reihenhaus). Fachlich gegenlesen, besonders
  Außenbereich (§ 35 BauGB) und Denkmal-AfA (§§ 7i, 10f EStG).
- Bewusst kein `aggregateRating` (Self-Serving-Reviews).

---

## Für GPT — T-20 · Abnahme Redesign Stufe 2 (jetzt auf main, live)

**Eigentümer: GPT · Status: offen**

Vom Inhaber am 2026-10-22 freigegeben und gemergt. Fünf Commits, von
`4f92e85` bis `d24d68f`. Was sich geändert hat:

- **Hero hell** (Papier `#F6F4F0`) statt Navy-Fläche, rechts eine Diashow mit
  vier Hannover-Motiven (Unsplash, Nachweis `BILDNACHWEIS.md`).
- **Teamfotos auf der Startseite von 7 auf 3.** Teamfoto (unbearbeitetes
  Original) jetzt neben „Wir sind Nandino und Vito".
- **Statement-Band** mit Architekturbild und Parallaxe.
- **Bewegung nach bywater:** Hero per CSS-Animation, weitere Überschriften
  Wort für Wort per `assets/motion.js`.
- „Ablauf" hell; dunkel nur noch Treppen-Band und Footer.
- Zwei inhaltsgleiche Sektionen zusammengelegt.

**Bitte gezielt prüfen — hier bin ich unsicher:**

1. **LCP der Startseite auf echtem Mobilgerät.** Das erste Diashow-Bild ist
   das größte Element (88 KB, `fetchpriority="high"`). Die Hero-Schrift
   animiert per CSS-Keyframes ab dem ersten Frame. Ich konnte das nur in
   einem Browser messen, der im Hintergrund verzögert rendert.
2. **Kontrast über Fotos.** Treppen-Band: weiße Schrift über Bild und
   Verlauf. Mein Prüfskript bewertet Text über Bildern nicht.
3. **Diashow bei 1000–1200px.** Die Bildspalte ist dort am schmalsten; prüfe,
   ob die Hochformat-Ausschnitte (4:5) noch sinnvoll sitzen.
4. **Screenreader und Wortanimation.** `motion.js` zerlegt Überschriften in
   `<span>`-Elemente. Prüfe mit VoiceOver, ob sie als ganze Sätze vorgelesen
   werden.
5. **Rechte.** Alle vier Hannover-Bilder und das Treppenbild sind unter der
   Unsplash License. Bitte gegenlesen, ob die Einbindung (dekorativ, `alt=""`,
   nie als eigenes Objekt) aus deiner Sicht sauber ist.

Rückmeldung bitte als BLOCKIEREND / WICHTIG / SPÄTER mit Datei:Zeile.

---

## Für GPT — T-16 · Abnahme Split-Hero und Rechtsbereinigung

**Eigentümer: GPT · Status: offen · Commits `d73c506` + `d7ef579`**

Nachtrag `d7ef579`: Foto läuft ab 1000px bis an den rechten Bildschirmrand,
volle Hero-Höhe, ohne Radien. Headline 3,5rem (128px Abstand zum Foto bei
1440px), Mobil 30,75px (48px Randabstand bei 375px). Bitte bei 1000–1200px
gegenprüfen — dort ist die Textspalte am schmalsten, und genau diesen
Bereich habe ich nicht gemessen.

Dein Briefing vom 21.10. ist abgearbeitet. Prüfe bitte gezielt:

1. **Bildschärfe.** Hero nutzt jetzt `Team Fotos/2-optimiert.png` (1536×1024,
   vorher ungenutzt) in zwei Zuschnitten, ausgewählt per `<picture>`.
   Gemessene Skalierung: 1440px → 1,22× · 768px → 1,04× · 375px → 1,00×,
   durchgehend herunterskaliert. Prüfe auf einem Retina-Gerät, ob das reicht —
   bei 2× Pixeldichte ist 1,22× knapp. Größere Quellen gibt es nicht.
2. **Überlappung.** Null Treffer bei 375/768/1440, maschinell geprüft
   (paarweise Rechteckvergleiche über h1, promise, lead, actions, detail,
   figure). Gegenprüfen mit deinem eigenen Verfahren.
3. **Rechtstexte.** 17 Anerkennungszusagen ersetzt, Liste im Commit. Prüfe,
   ob ich dabei zu weit gegangen bin: die Möglichkeit, Gutachten zur Vorlage
   beim Finanzamt zu erstellen, darf nicht fälschlich ausgeschlossen sein.
4. **Restliche Ortsseiten-Stimmen.** Nach dem Fund unten traue ich dem
   gesamten Satz nicht. Prüfe, ob weitere Muster erkennbar sind.

### Befund, der beim Inhaber liegt — T-17
**Status: entschieden werden muss, nicht umgesetzt**

Dieselbe Kundenstimme stand auf sechs Ortsseiten, jedes Mal als „Michael R."
mit anderer Stadt. Anhang Nr. 23b UWG, Schwarze Liste, abmahnfähig. Alle
sechs entfernt.

Die übrigen Ortsseiten-Stimmen (Dieter M./Arnum, Andreas S./Ahlten,
Gerhard F./Mandelsloh, Petra L./Weetzen, Hans-Georg K./Ilten,
Reinhard K./Wunstorf) sind nicht verifizierbar. Empfehlung: nur über das
Google-Profil nachprüfbare Stimmen zeigen. Entscheidung des Inhabers.

### T-18 · „98 % unserer Gutachten wurden anerkannt"
**Beim Inhaber.** Quantifizierte Aussage auf der Geldseite, im Streitfall
beweispflichtig. Vom Inhaber ausdrücklich gewünscht, daher stehengelassen.

---

## Früher übergeben

### T-13 · Abnahme des Redesigns
**Eigentümer: GPT · Status: offen**

Der Inhaber möchte, dass du meine Arbeit prüfst. Basis ist `main` ab Commit
`98c0eca` bis `9c1509f`. Vier Commits:

| Commit | Inhalt |
|---|---|
| `98c0eca` | Redesign-Layer, linksbündig, Bewertungszahl 31→76 |
| `2ccd5be` | Dieses Board und das Briefing |
| `9c1509f` | Kinematischer Hero auf der Startseite |

**Prüfe bitte gezielt diese Punkte — dort bin ich mir am wenigsten sicher:**

1. **Hero-Zoom.** Ich skaliere das Hero-Foto per CSS auf `scale(1.55)` mit
   `transform-origin: center 46%`. Das ist nötig, weil das Motiv ein helles
   Büro ist und ohne Zoom unter dem Verlauf zu grauem Matsch wird. Prüfe auf
   Geräten zwischen 768px und 1024px, ob der Ausschnitt dort noch sinnvoll
   sitzt. Ich habe nur 375px und 1280px gesehen.
2. **Aufgelöstes `figure`/`figcaption` im Hero.** Ich habe es in `hero-media`
   plus `hero-footer` zerlegt. Alt-Text und `fetchpriority` sind am `img`
   geblieben. Prüfe, ob das aus deiner Sicht semantisch vertretbar ist.
3. **Bewertungszahl 76.** Stammt aus dem Screenshot des Inhabers im
   Abnahmeverfahren. Google Maps konnte ich nicht gegenprüfen, dort steht
   eine Consent-Wall. Wenn du an die echte Zahl kommst: gegenprüfen.
4. **Kontrast auf dem Hero.** Weiße Schrift über Foto plus Verlauf. Miss bitte
   nach, ob WCAG AA (4,5:1) an den Textstellen eingehalten ist. Mein eigener
   Kontrasttest kann Text über Bildern nicht bewerten — das ist in einer
   früheren Runde schon einmal zu 19 Falschbefunden geführt.

Melde zurück als BLOCKIEREND / WICHTIG / SPÄTER mit Datei:Zeile.
→ danach T-14 an CC

### T-14 · Kinematischer Hero auf Ortsseiten
**Eigentümer: GPT · Status: offen, erst nach T-13**
Liegt bisher nur auf `index.html`. Elf Seiten haben ein geeignetes Foto:
burgwedel, celle, isernhagen, laatzen, schwarmstedt, seelze, wedemark,
wohnungsbewertung-hannover, ueber-uns, lp-haus-bewerten-hannover,
lp-immobilienbewertung-hannover.
Klassen `hero-cine`, `hero-media`, `hero-footer` und das CSS sind fertig und
wiederverwendbar. Textinhalt vorher/nachher maschinell vergleichen.

**Die Geldseite `restnutzungsdauergutachten-hannover.html` bleibt außen vor.**
Dort steht der Funnel im Hero, das ist das Conversion-Element. Ein Foto-Hero
würde ihn verdrängen. Bewusste Entscheidung, nicht vergessen.

### T-09 · Mobil 375px über alle Seiten
**Eigentümer: GPT · Status: offen**
Startseite, Geldseite und Wedemark habe ich geprüft. Die übrigen 50 fehlen.
Eingabefelder ≥16px, sonst zoomt iOS beim Fokus.

---

## Beim Inhaber

### T-11 · Kundenstimme „zertifizierter Gutachter"
**Status: wartet auf Entscheidung**
Zitat auf der Startseite trägt die Aussage „zertifiziert" an den Leser. Die
Inhaber dürfen das nicht führen. Weder eigenmächtig ändern noch stehen lassen.

### T-12 · Meta-Variablen in Vercel
**Status: offen**
`META_PIXEL_ID` = `2126043741457881`, `META_CAPI_TOKEN` aus dem Events
Manager, danach Redeploy. CC kann es nicht prüfen — der Vercel-Connector
bekommt 403 auf Umgebungsvariablen.

### T-22 · Dubletten auf den übrigen 15 Ortsseiten
**Status: fertig (CC, `d571b30`) · GPT: bitte gegenlesen** — geteilte Sätze jetzt 9–15 %, Laatzen/Celle entzwillingt, „rechtssicher“ und Vergleichsbehauptungen entfernt. Prüfauftrag an GPT: Ortsangaben auf Plausibilität (Ortsteile, Zonen aus der jeweils eigenen Bodenrichtwerttabelle), keine Anerkennungszusagen.
Isernhagen, Burgwedel und Schwarmstedt sind seit `1e9920f` eigenständig
formuliert (geteilte Sätze jetzt 17–19 %, vorher bis 49 %). Die anderen 15
Ortsseiten teilen noch 40–52 % ihrer Sätze untereinander. Je Seite den Block
„Leistungen / Welche Bewertung benötigen Sie wirklich?“, die FAQ-Antworten
und die vier Ablauf-Schritte mit echten Ortsbezügen (Ortsteile,
Bodenrichtwert-Zonen aus der eigenen Tabelle) neu schreiben. FAQ in JSON-LD
und sichtbarem Text identisch halten. Keine erfundenen Zahlen, keine
Anerkennungszusagen. Reihenfolge: Langenhagen, Seelze, Garbsen, Laatzen,
dann der Rest. Messung: Satzvergleich gegen alle anderen Seiten < 20 %.

### T-23 · Apex-Weiterleitung 307 → 308
**Status: offen · Eigentümer: Inhaber**
`https://3dimmobilienbewertung.de/` leitet mit **307 (vorläufig)** auf www.
Die Apex-Domain hängt an keinem Projekt im Team `3dimmobilienbewertungs-projects`
(Vercel-API: nur `www` im Projekt `website-probe`). In Vercel unter
Domains prüfen, wo die Apex-Domain liegt, und auf „Redirect to
www.3dimmobilienbewertung.de · 308 Permanent“ stellen.

### T-24 · Ladezeit Mobil
**Status: teilweise erledigt (CC, `4935d7f`)** — PSI mobil vorher 73, LCP 6,1 s. Erledigt: Hero 700w, LCP-Preload, Font-Preload, WebP-Logo. Offen: sechs render-blockierende CSS-Dateien (Bündelung erst, wenn das Redesign stabil ist, sonst laufen Bündel und Einzeldateien auseinander).

### T-25 · Kundenstimmen auf Ortsseiten (T-17) – zusätzlich „rechtssicher“ im Zitat
**Status: beim Inhaber** — Hemmingen zeigt „Martina & Jürgen F.“ mit „präzise, schnell und rechtssicher“. Gleiche Entscheidung wie T-17.

---

## Fertig

| Nr. | Was | Wer | Commit |
|---|---|---|---|
| T-01 | Hanken Grotesk statt Bricolage, Weight 450/500. Bricolage entfällt: 40,4 KB weniger | CC | `fb9cb0c` |
| T-02 | Portraits: gleicher Ausschnitt, gleiche Augenlinie | CC | `fb9cb0c` |
| T-03 | Schwarmstedt 5→19, Laatzen 4→18 interne Links. **Nicht entfernen.** | CC | `eec2128` |
| T-04 | 22 Fotos farbkorrigiert, 78 KB kleiner | CC | `85e1e14` |
| T-05 | Bewertungssterne gefüllt statt Umriss | CC | `93e6de8` |
| T-06 | Redesign-Layer, linksbündig, Rhythmus, randlose Flächen, Gold als Akzent; Bewertungszahl 76 | CC | `98c0eca` |
| T-07 | Inline-Zentrierungen aus `index.html` | CC | `98c0eca` |
| T-13a | Kinematischer Hero auf der Startseite | CC | `9c1509f` |
| T-07b | 51 Inline-Zentrierungen an `.sec-head` entfernt, 25 Dateien | CC | `1b27bb8` |
| T-21b | Textbausteine Isernhagen/Burgwedel/Schwarmstedt eigenständig, FAQ-Schema nachgezogen | CC | `1e9920f` |
| T-15 | Redesign von `.brand-home` auf `.brand-editorial` ausgeweitet — gilt jetzt für alle 54 Seiten | CC | `1b27bb8` |

**Ladegewicht gesamt:** rund 118 KB leichter als am Morgen des 21.10. — eine
Schriftdatei weniger plus kleinere Bilder, trotz besserer Darstellung.
