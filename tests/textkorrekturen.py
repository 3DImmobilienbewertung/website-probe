"""28.12.2026, Textpruefung: unhaltbare Zusagen, falsche Preise und Fachfehler berichtigt.
Je Datei (alt, neu); der Vergleich mit dem alten Stand rechnet diese Aenderungen heraus."""
import re

VWG = [
    ('beginnt ab 490 €', 'kostet ab 490 €'),
    ('gibt es ab 490 €, ein', 'kostet ab 490 €, ein'),
]
def preis_satz(text):
    text = re.sub(r'(kostet ab 490 €), ein (?:vollständiges )?Verkehrswertgutachten (?:nach )?§194 BauGB – Preis nach Honorarliste\.',
                  r'\1. Beim Verkehrswertgutachten nach §194 BauGB richtet sich der Preis nach der Honorarliste.', text)
    return text.replace('beginnen Gutachten ab 490 € (Kurzgutachten) bzw. Preis nach Honorarliste für ein vollständiges Verkehrswertgutachten §194 BauGB.',
                        'kostet ein Kurzgutachten ab 490 €. Beim Verkehrswertgutachten nach §194 BauGB richtet sich der Preis nach der Honorarliste.')

BANK = 'Die Anforderungen der empfangenden Stelle klären wir vorab.'
KORREKTUREN = {
 'restnutzungsdauer-rechner.html': [
  ('Wir liefern den Nachweis, den das Finanzamt anerkennt.', 'Den Nachweis begründen wir an Ihrem Gebäude.'),
  ('nachvollziehbar, prüfsicher und auf die Anerkennung nach § 7 Abs. 4 S. 2 EStG ausgelegt.', 'nachvollziehbar und mit Blick auf § 7 Abs. 4 S. 2 EStG. Über die Anerkennung entscheidet das Finanzamt.')],
 'immobilienbewertung-zwangsversteigerung.html': [
  ('Gerichtsfestes Verkehrswertgutachten', 'Nachvollziehbares Verkehrswertgutachten'),
  ('schützt Ihre Interessen. nachvollziehbar hergeleitet', 'schützt Ihre Interessen. Nachvollziehbar hergeleitet'),
  ('vor Gericht widersprechen und einen höheren Erlös sichern', 'vor Gericht Einwände begründen'),
  ('nachvollziehbar, anerkannt und mit', 'nachvollziehbar und mit'),
  ('Haeufige Fragen', 'Häufige Fragen')],
 'ueber-uns.html': [('Das ist die Grundlage daf&uuml;r, dass ein Wert vor Finanzamt, Gericht und Miterben Bestand hat.', 'So bleibt unsere Bewertung unabh&auml;ngig.')],
 'immobilienbewertung-garbsen.html': [('Vollgutachten für Finanzamt, Gericht und Bank – normkonform nach ImmoWertV.', 'Vollgutachten nach ImmoWertV. '+BANK)],
 'immobilienbewertung-langenhagen.html': [('Vollgutachten nach ImmoWertV für Finanzamt, Gericht und Bank.', 'Vollgutachten nach ImmoWertV. '+BANK)],
 'immobilienbewertung-wedemark.html': [
  ('Mo–Fr 08–18 Uhr', 'Mo–Fr 09–18 Uhr'),
  ('Vollgutachten für Finanzamt, Gericht, Notar und Bank – nachvollziehbar hergeleitet nach ImmoWertV.', 'Vollgutachten, nachvollziehbar hergeleitet nach ImmoWertV. '+BANK),
  ('Das macht unsere Gutachten präziser als Bewertungen von externen Gutachtern ohne lokale Marktkenntnisse.', 'Und wir besichtigen jede Immobilie selbst.')],
 'immobilienbewertung-kauf-verkauf.html': [
  ('Für Finanzamt, Gericht und Bank erstellt', 'Zweck und Anforderungen vorab geklärt'),
  ('zur Vorlage bei Finanzamt, Gerichten und Banken.', 'die Anforderungen der empfangenden Stelle klären wir vorab.'),
  ('data-count="15">0</div><div class="l">Jahre Erfahrung', 'data-count="103">0</div><div class="l">Google-Bewertungen'),
  ('data-count="100">0</div><div class="l">% Normkonform', 'data-count="2">0</div><div class="l">Gutachter, persönlich vor Ort')],
 'blog/immobilie-erben-steuern.html': [
  ('Das Finanzamt setzt den Bedarfswert oft 15–30 % zu hoch an. Ein Gegengutachten vom Sachverständigen spart oft tausende Euro Steuer.', 'Der Bedarfswert des Finanzamts kann über dem echten Marktwert liegen. Wie Sie das mit einem Gutachten nachweisen.'),
  ('den Bedarfswert oft 15–30 % zu hoch an', 'den Bedarfswert manchmal zu hoch an'),
  ('Der Bedarfswert liegt in der Praxis häufig <strong>15–30 % über dem echten Marktwert</strong>.', 'Der Bedarfswert kann <strong>über dem echten Marktwert</strong> liegen.'),
  ('Sie können das Finanzamt zwingen, einen niedrigeren Wert anzusetzen', 'Sie können einen niedrigeren Wert nachweisen'),
  ('Das Finanzamt ist gesetzlich verpflichtet, den niedrigeren Wert anzuerkennen, wenn das Gutachten methodisch korrekt erstellt wurde.', 'Das Finanzamt prüft das Gutachten und entscheidet über den niedrigeren Wert.'),
  ('Beauftragen Sie uns mit einem Verkehrswertgutachten nach §194 BauGB. Wir besichtigen', 'Das Gutachten nach § 198 BewG erstellen wir gemeinsam mit qualifizierten Partnern. Wir besichtigen')],
 'blog/index.html': [
  ('Der Bedarfswert des Finanzamts liegt oft 15–30 % über dem echten Marktwert.', 'Der Bedarfswert des Finanzamts kann über dem echten Marktwert liegen.'),
  ('kosten Eigentümer im Schnitt 15.000 € zu wenig beim Verkauf', 'kosten Eigentümer beim Verkauf viel Geld')],
 'blog/fehler-immobilienverkauf.html': [
  ('kosten Verkäufer in Hannover oft 15.000 €', 'kosten Verkäufer in Hannover viel Geld'),
  ('kosten Immobilienverkäufer im Schnitt 15.000 €', 'kosten Immobilienverkäufer viel Geld'),
  ('einem professionellen Verkehrswertgutachten vor dem Verkauf. Schon ab 490 €', 'einem Kurzgutachten vor dem Verkauf. Schon ab 490 €')],
 'blog/immobilienbewertung-scheidung-zugewinnausgleich.html': [
  ('Dessen Gutachten ist für das Verfahren bindend.', 'Dessen Gutachten würdigt das Gericht frei.'),
  ('dessen Gutachten für das Verfahren bindend ist.', 'dessen Gutachten das Gericht frei würdigt.'),
  ('nachvollziehbares, nachvollziehbares Dokument', 'nachvollziehbares Dokument')],
 'blog/restnutzungsdauergutachten-hannover.html': [
  ('Das Finanzamt ist an diesen Nachweis gebunden, sofern das Gutachten methodisch korrekt erstellt wurde.', 'Das Finanzamt prüft den Nachweis im Einzelfall.'),
  ('eine Bewertung nach anerkannten Bewertungsverfahren – insbesondere dem Sachwertverfahren gemäß ImmoWertV.', 'eine Begründung am konkreten Gebäude, zum Beispiel nach dem Modell der ImmoWertV 2021 (§ 4 und Anlage 2).'),
  ('Gutachten nach dem Sachwertverfahren (SW-Verfahren) gemäß ImmoWertV sind weiterhin anerkannt.', 'Gutachten nach dem Modell der ImmoWertV bleiben möglich, über die Anerkennung entscheidet das Finanzamt.'),
  ('nach dem Sachwertverfahren gemäß ImmoWertV und erstellen ein finanzamtstaugliches Gutachten', 'nach § 4 und Anlage 2 ImmoWertV und begründen sie im Gutachten an Ihrem Gebäude'),
  ('Das Restnutzungsdauergutachten ist ein Kurzgutachten mit klarem Fokus:', 'Das Restnutzungsdauergutachten hat einen klaren Fokus:'),
  ('Bei 3D Immobilienbewertung starten Kurzgutachten <strong>ab 490 €</strong>', 'Bei 3D Immobilienbewertung kostet das Restnutzungsdauergutachten <strong>ab 1.490 €</strong>')],
 'blog/verkehrswert-immobilie.html': [
  ('wie wird er ermittelt und warum ist er bindend?', 'wie wird er ermittelt und wann brauchen Sie ihn?'),
  ('ein unabhängiger Sachverständiger ermittelt. Rechtlich bindend.', 'ein unabhängiger Sachverständiger ermittelt.')],
 'blog/was-kostet-immobilienbewertung-hannover.html': [
  ('– das Gutachten für unter 1.500 € hat sich mehr als sechsfach bezahlt gemacht.', '(Rechenbeispiel, die Gutachtenkosten gehen davon ab).'),
  ('Der Preis richtet sich nach dem Objekt – Sie erhalten vorab ein Festpreisangebot.', 'Der Preis richtet sich nach der Honorarliste, Sie erhalten vorab ein Angebot.')],
}

def korrigiert(text, pfad=None):
    for alt, neu in VWG + KORREKTUREN.get(pfad, []):
        text = text.replace(alt, neu)
    # og-image.jpg gab es nicht (404), jetzt das vorhandene Bild
    # seit 29.12.2026 neues Vorschaubild beim Teilen von Links
    return preis_satz(text).replace('assets/og-image.jpg', 'assets/og-image-20261229b.jpg').replace('og-image-20261023.jpg', 'og-image-20261229b.jpg')
