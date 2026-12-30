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
  ('Beauftragen Sie uns mit einem Verkehrswertgutachten nach §194 BauGB. Wir besichtigen', 'Für das Gutachten nach § 198 BewG haben wir einen öffentlich bestellten Sachverständigen im Team. Wir besichtigen')],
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

# 29.12.2026, Pruefung mit fuenf Durchgaengen: Steuerzahlen, Rechtsangaben und Zusagen berichtigt
B = 'blog/'
PRUEFUNG = {
B+'immobilie-geerbt-hannover-schritte.html':[
 ('Der Erwerb ist dem Finanzamt innerhalb von drei Monaten anzuzeigen, sofern nicht bereits ein Gericht oder Notar die Unterlagen übermittelt hat.','Den Erwerb müssen Sie dem Finanzamt innerhalb von drei Monaten schriftlich anzeigen (§ 30 ErbStG). Bei geerbten Immobilien gilt das auch dann, wenn ein Gericht oder Notar das Testament eröffnet hat.')],
B+'immobilie-erben-steuern.html':[
 ('<span class="num">15–30 %</span><div class="desc">Bedarfswert oft zu hoch angesetzt</div>','<span class="num">§ 198 BewG</span><div class="desc">erlaubt den Nachweis eines niedrigeren Werts</div>'),
 ('<span class="num">6–30 %</span>','<span class="num">7–50 %</span>'),
 ('Kurze Antwort: Fast immer, wenn der Bedarfswert den Freibetrag übersteigt.','Das hängt vom Abstand zwischen Bescheid und Marktwert ab.'),
 ('Erbschaftsteuer: 2.200 €','Erbschaftsteuer: 1.400 € (7 %)'),
 ('<strong>Ersparnis: 8.800 €</strong> – bei überschaubaren Gutachtenkosten','<strong>Ersparnis: 9.600 €</strong>, davon gehen die Gutachtenkosten ab'),
 ('wir beraten Sie kostenlos und unverbindlich, ob und wie viel Sie in Ihrem konkreten Fall sparen können.','wir rechnen kostenlos nach, wie weit Bescheid und Marktwert auseinanderliegen. Die Steuerwirkung klärt Ihre Steuerberatung.'),
 ('Ein Gegengutachten lohnt sich fast immer, wenn der Bedarfswert des Finanzamts höher als erwartet ausfällt. Bereits eine Wertreduzierung von 30.000 € spart Erben der Steuerklasse I (Kinder) bis zu 3.000 € Erbschaftsteuer.','Das hängt vom Abstand zwischen Bescheid und Marktwert ab. Bei einem Steuersatz von 11 % spart ein um 30.000 € niedrigerer Wert 3.300 € Erbschaftsteuer, davon gehen die Gutachtenkosten ab.')],
B+'restnutzungsdauergutachten-hannover.html':[
 ('schreibt das Gebäude pauschal mit 2 % pro Jahr ab – über 50 Jahre.','schreibt das Gebäude meist pauschal mit 2 % pro Jahr ab (2,5 % bei Fertigstellung vor 1925, 3 % ab 2023).'),
 ('80 Jahre für Einfamilienhäuser, 60–70 Jahre für Mehrfamilienhäuser in Massivbauweise','80 Jahre für Ein- und Mehrfamilienhäuser nach Anlage 1 ImmoWertV'),
 ('Praxis-Beispiel Hannover','Rechenbeispiel'),
 ('Das Gutachten wird nach §194 BauGB und der ImmoWertV erstellt und ist auf die Vorlage bei den Finanzbehörden ausgelegt.','Das Gutachten stützt sich auf die ImmoWertV und die Befunde an Ihrem Gebäude.'),
 ('stellt die methodisch einwandfreie Grundlage sicher.','ist dafür die fachliche Grundlage.'),
 ('ist eines der wirkungsvollsten Instrumente, mit dem Vermieter ihre Steuerlast legal und dauerhaft senken können.','hilft Vermietern, dasselbe Abschreibungsvolumen in kürzerer Zeit abzuschreiben. Der Vorteil liegt vor allem in Liquidität und Zinsen.'),
 ('Ja, und zwar uneingeschränkt. Das BMF','Ja. Das BMF')],
B+'verkehrswert-vs-marktwert.html':[
 ('rechtsverbindlicher Wert im Gutachten','begründeter Wert im Gutachten'),
 ('mit dem rechtsverbindlichen Verkehrswert','mit einem begründeten Verkehrswert'),
 ('Vollgutachten nach §194 BauGB nach § 194 BauGB.','Vollgutachten nach § 194 BauGB.')],
B+'was-kostet-immobilienbewertung-hannover.html':[
 ('Erforderlich bei <strong>Erbschaft, Schenkung, Scheidung, Zwangsversteigerung</strong> und gerichtlichen Auseinandersetzungen.','Sinnvoll bei <strong>Erbschaft, Schenkung, Scheidung, Zwangsversteigerung</strong> und gerichtlichen Auseinandersetzungen. Verlangt das Finanzamt eine öffentliche Bestellung, haben wir einen öffentlich bestellten Sachverständigen im Team.'),
 ('<strong>Festpreis vereinbaren:</strong> Seriöse Sachverständige nennen nach dem Erstgespräch einen verbindlichen Festpreis. Stundenhonorare ohne Deckelung sind ein Warnsignal.','<strong>Gesamtpreis klären:</strong> Fragen Sie vor dem Auftrag nach dem Gesamtpreis und danach, was er enthält.'),
 ('ist für rechtlich relevante Anlässe wertlos.','reicht für rechtlich relevante Anlässe meist nicht aus.'),
 ('Vor Finanzamt oder Gericht haben beide keinen Bestand.','Als Nachweis vor Finanzamt oder Gericht genügen beide in der Regel nicht.')],
B+'fehler-immobilienverkauf.html':[('Energieausweis (Pflicht nach §80 GEG)','Energieausweis (gesetzlich vorgeschrieben)')],
B+'verkehrswert-immobilie.html':[('Praxis-Beispiel','Rechenbeispiel')],
B+'immobilienpreise-hannover-2026.html':[('Praxis-Beispiel','Rechenbeispiel')],
B+'erbengemeinschaft-immobilie.html':[('Es dient als <strong>Nachweis gegenüber dem Finanzamt</strong>, wenn der Bedarfswert zu hoch angesetzt wurde','Es dient als <strong>Nachweis gegenüber dem Finanzamt</strong>, wenn der Bedarfswert zu hoch angesetzt wurde (dafür haben wir einen öffentlich bestellten Sachverständigen im Team)')],
'impressum.html':[('Bauingenieurswesen','Bauingenieurwesen')],
}
for _p, _l in PRUEFUNG.items():
    KORREKTUREN[_p] = KORREKTUREN.get(_p, []) + _l

def korrigiert(text, pfad=None):
    for alt, neu in VWG + KORREKTUREN.get(pfad, []):
        text = text.replace(alt, neu)
    # og-image.jpg gab es nicht (404), jetzt das vorhandene Bild
    # seit 29.12.2026 neues Vorschaubild beim Teilen von Links
    return preis_satz(text).replace('assets/og-image.jpg', 'assets/og-image-20261229b.jpg').replace('og-image-20261023.jpg', 'og-image-20261229b.jpg')
