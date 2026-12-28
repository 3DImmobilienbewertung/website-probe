"""Seiten des Umbaus 2027 (Formular im Kopfbereich, leads-2027.css).

Aeltere Tests pruefen Bausteine, die es dort bewusst nicht mehr gibt
(Diashow, Laufband, alte Fusszeile). Diese Seiten prueft leads-2027.py.
"""
REBUILT = {'index.html', 'restnutzungsdauergutachten-hannover.html', 'lp-haus-bewerten-hannover.html',
           'wohnungsbewertung-hannover.html', 'immobilienbewertung-erbschaft.html', 'immobilienbewertung-scheidung.html'}
NEW = {'verkehrswertgutachten.html'}
THANKS = {'danke.html'}
LEADS = REBUILT | NEW | THANKS
