# Mein Vorrat

Vorrat, Kochplan und Einkaufsliste in einer Seite – plant automatisch gesunde, abwechslungsreiche
Gerichte aus 92 bewährten Rezepten (ohne Fleisch, Fisch ca. alle 3 Wochen, meist Pangasius), passend zu dem, was da ist und bald abläuft.

Läuft komplett im Browser, ohne Konto und ohne Abo. Alle Einträge (gekocht, eingekauft, leer …)
werden **auf dem Gerät** gespeichert. Funktioniert nach dem ersten Öffnen auch offline.

## Als App aufs Handy

1. Die Seite über GitHub Pages öffnen (Link unten, sobald Pages aktiv ist).
2. **Android / Chrome:** Menü ⋮ → „Zum Startbildschirm hinzufügen“ bzw. „App installieren“.
   **iPhone / Safari:** Teilen-Symbol → „Zum Home-Bildschirm“.

## GitHub Pages einschalten (einmalig)

GitHub Pages ist für **private** Repositories nur mit einem kostenpflichtigen GitHub-Plan möglich.
Kostenlos geht es so:

1. Repository → **Settings → General → Danger Zone → Change visibility → Public**
   (sichtbar wird nur der Grundbestand und die Rezepte – deine Einträge bleiben auf deinem Gerät).
2. **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main`, Ordner `/ (root)` → Save.**
3. Nach 1–2 Minuten ist die App erreichbar unter `https://sin3qz.github.io/Cook.io/`.

## Umzug von der Claude-Seite in die App

In der alten Seite unten bei **„Daten sichern“ → „Sicherung kopieren“**, in der App bei
**„Sicherung wiederherstellen“** einfügen → „Wiederherstellen“.

## Bedienung

- **✓ Heute gekocht** am Gericht → Zutaten raus, Plan neu
- **📷 Kassenzettel scannen** (Einkauf): Foto vom Bon → Liste prüfen → „Alle eintragen“. Zeilen mit „(?)“ werden erst nach Korrektur übernommen. Beim ersten Scan wird die Texterkennung (ca. 4 MB) geladen.
- **Eingekauft?** Formular oder „Ganzer Einkauf“ (eine Zeile pro Artikel, Zahl = Anzahl; „Tofu 2“ = zwei Packungen)
- Einkaufsliste abhaken → **„Abgehakte als gekauft eintragen“**
- **♥ Lieblingsgericht** (kommt öfter) / **👎 nicht mehr vorschlagen** am Rezept
- **📅 In den Kalender**: Kochtage mit Erinnerung (und Einkaufs-Erinnerung am Vortag)
- Einkaufsliste: eigenes Eingabefeld, **Reihenfolge im Laden** einstellbar, **teilen** (WhatsApp, Notizen …)
- **leer** / **−1** / **Hinzufügen** direkt im Bestand, Suche im Bestand, **↷ Anderes Gericht**, **↑ Als Nächstes kochen**
- Obst, Gemüse, Brot verschwinden 3 Tage nach Ablauf von selbst
- Ab und zu **„Sicherung kopieren“** und z. B. in einer Notiz ablegen

## Für Entwickler

`tools/` enthält Datenquelle und Werkzeuge:

- `data.json` – Grundbestand, Rezepte, Snacks, Grundvorrat
- `recipes.py` – Quelle der Rezept-Bibliothek
- `template.html` – Seite ohne Daten
- `build.py` – prüft die Daten und baut `index.html` (`python3 tools/build.py`, danach `index.html` aus `tools/` nach oben kopieren)
- `check.js` – spielt den Planer in vielen Szenarien durch (`node tools/check.js index.html`, braucht Playwright)
