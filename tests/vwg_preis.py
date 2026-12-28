"""28.12.2026, Wunsch des Inhabers: Verkehrswertgutachten kosten nach Honorarliste (vorher: Preis nach Objekt / Festpreis)."""
import re

WORTE = [
    ('Preis nach Objekt als Festpreis nach dem Erstgespräch', 'Preis nach Honorarliste, vor dem Auftrag genannt'),
    ('Preis nach Objekt und Umfang', 'Preis nach der Honorarliste'),
    ('Preis nach Objekt', 'Preis nach Honorarliste'),
    ('richtet sich der Preis nach dem Objekt', 'richtet sich der Preis nach der Honorarliste'),
    ('je nach Objekt – den Festpreis kennen Sie', 'nach Honorarliste – den Preis kennen Sie'),
    ('je nach Objekt. Sie bekommen den Festpreis vor der Beauftragung', 'nach Honorarliste. Den Preis nennen wir vor der Beauftragung'),
    ('bepreisen wir nach Objekt', 'berechnen wir nach Honorarliste'),
    ('kalkulieren wir nach Objekt. Den Festpreis', 'berechnen wir nach Honorarliste. Den Preis'),
    ('wird nach Objekt und Umfang angeboten', 'wird nach Honorarliste angeboten'),
    ('Für Verkehrswertgutachten nennen wir nach dem kostenlosen Erstgespräch einen Festpreis', 'Verkehrswertgutachten berechnen wir nach Honorarliste, den Preis nennen wir nach dem kostenlosen Erstgespräch'),
    ('beim Verkehrswertgutachten nennen wir nach dem kostenlosen Erstgespräch einen Festpreis', 'beim Verkehrswertgutachten gilt die Honorarliste, den Preis nennen wir nach dem kostenlosen Erstgespräch'),
    (' – bei einem Sachverständigen für Immobilienbewertung immer zum vorab vereinbarten Festpreis', ' – der Preis wird immer vorab vereinbart'),
]

def honorarliste(text):
    for alt, neu in WORTE:
        text = text.replace(alt, neu)
    # Der Satz direkt danach sprach noch von einem Festpreis
    text = re.sub(r'(Honorarliste[^<"]{0,110}?)Festpreisangebot', r'\1Angebot', text)
    text = re.sub(r'(Honorarliste[^<"]{0,110}?)verbindlichen Festpreis', r'\1verbindlichen Preis', text)
    text = re.sub(r'(Honorarliste[^<"]{0,110}?)einen Festpreis', r'\1den Preis', text)
    return text.replace('Sie erhalten vorher den Preis.', 'Den Preis nennen wir vorher.')
