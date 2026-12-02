# Tankbuch

Web-App fürs Handy zum Erfassen von Diesel, AdBlue, Ölwechseln, Dieselzusätzen und Werkstattbesuchen, mit Auswertung von Verbrauch (l/100 km) und Kosten.

- Belegfoto und Tachofoto werden direkt im Handy gelesen (Tesseract.js), nichts wird hochgeladen.
- Alle Daten bleiben im Browser des Handys. Sicherung und Wiederherstellung als Datei über den Pfeil oben rechts.
- Läuft nach dem ersten Öffnen auch offline.

## Auf den Home-Bildschirm (iPhone)
Link in **Safari** öffnen › **Teilen** › **Zum Home-Bildschirm** › **Hinzufügen**.

## Android
Link in **Chrome** öffnen › Menü (⋮) › **App installieren** bzw. **Zum Startbildschirm hinzufügen**.

Texterkennung: [tesseract.js](https://github.com/naptha/tesseract.js) (Apache-2.0), Lizenzen in `ocr/`.

## Entwicklung
Quelltext in `src/tankbuch.html`; `python3 src/build.py` erzeugt daraus `index.html`.
