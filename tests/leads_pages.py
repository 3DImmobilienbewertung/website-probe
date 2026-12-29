"""Seiten des Umbaus 2027 (Formular im Kopfbereich, leads-2027.css).

Aeltere Tests pruefen Bausteine, die es dort bewusst nicht mehr gibt
(Diashow, Laufband, alte Fusszeile). Diese Seiten prueft leads-2027.py.
"""
REBUILT = {'index.html', 'restnutzungsdauergutachten-hannover.html', 'lp-haus-bewerten-hannover.html',
           'wohnungsbewertung-hannover.html', 'immobilienbewertung-erbschaft.html', 'immobilienbewertung-scheidung.html'}
# 29.12.2026: Ortsseiten und die uebrigen Landingpages im selben Aufbau
TOWNS = {'immobilienbewertung-barsinghausen.html', 'immobilienbewertung-burgdorf.html', 'immobilienbewertung-burgwedel.html',
         'immobilienbewertung-celle.html', 'immobilienbewertung-garbsen.html', 'immobilienbewertung-gehrden.html',
         'immobilienbewertung-hemmingen.html', 'immobilienbewertung-isernhagen.html', 'immobilienbewertung-laatzen.html',
         'immobilienbewertung-langenhagen.html', 'immobilienbewertung-lehrte.html', 'immobilienbewertung-neustadt-am-ruebenberge.html',
         'immobilienbewertung-pattensen.html', 'immobilienbewertung-ronnenberg.html', 'immobilienbewertung-schwarmstedt.html',
         'immobilienbewertung-seelze.html', 'immobilienbewertung-sehnde.html', 'immobilienbewertung-uetze.html',
         'immobilienbewertung-wedemark.html', 'immobilienbewertung-wennigsen.html', 'immobilienbewertung-wunstorf.html'}
REBUILT |= TOWNS | {'immobilienbewertung-kauf-verkauf.html', 'immobilienbewertung-zwangsversteigerung.html', 'lp-immobilienbewertung-hannover.html', 'ueber-uns.html'}
NEW = {'verkehrswertgutachten.html'}
THANKS = {'danke.html', '404.html'}
LEADS = REBUILT | NEW | THANKS
