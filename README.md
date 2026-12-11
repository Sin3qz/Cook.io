# Mein Vorrat

Vorrat, Kochplan und Einkaufsliste in einer Seite – plant automatisch gesunde, abwechslungsreiche
Gerichte aus 99 bewährten Rezepten (ohne Fleisch, Fisch ca. alle 3 Wochen, meist Pangasius), passend zu dem, was da ist und bald abläuft.

Läuft komplett im Browser, ohne Abo. Alle Einträge (gekocht, eingekauft, leer, Einstellungen …)
werden auf dem Gerät gespeichert und – wenn eingerichtet – über eine private GitHub-Ablage
zwischen Handy, Tablet und Laptop abgeglichen. Funktioniert nach dem ersten Öffnen auch offline.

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

## Geräte abgleichen (einmalig, ca. 2 Minuten)

Damit alle Geräte denselben Stand haben, legt die App eine **private Ablage (Gist)** in deinem
GitHub-Konto an. Dafür braucht sie einmal einen Schlüssel:

1. Am Handy oder Laptop bei GitHub angemeldet diesen Link öffnen:
   <https://github.com/settings/tokens/new?scopes=gist&description=Mein%20Vorrat%20Sync>
   → Ablauf z. B. „No expiration“ → ganz unten **Generate token** → Schlüssel (`ghp_…`) kopieren.
2. **Erstes Gerät:** App → **Mehr → Geräte abgleichen** → Schlüssel einfügen → **„Neue Ablage anlegen“**.
3. Dort **„Verbindungscode für weiteres Gerät“** → Code kopieren (z. B. per Notiz/Messenger an dich selbst).
4. **Jedes weitere Gerät:** Mehr → Geräte abgleichen → Code einfügen → **„Verbinden“**.

Danach gleicht die App bei jeder Änderung, beim Öffnen und alle 2 Minuten automatisch ab.
Der Schlüssel darf nur Gists bearbeiten, liegt nur auf deinen Geräten und **nie** im Repository.
Den Verbindungscode nur an eigene Geräte geben. Widerrufen: GitHub → Settings → Developer settings → Tokens.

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
- **Bestand bearbeiten:** auf den Namen tippen → Haltbarkeit, Menge, Ort ändern
- Ab und zu **„Sicherung kopieren“** und z. B. in einer Notiz ablegen

## Für Entwickler

`tools/` enthält Datenquelle und Werkzeuge:

- `data.json` – Grundbestand, Rezepte, Snacks, Grundvorrat
- `recipes.py` – Quelle der Rezept-Bibliothek
- `template.html` – Seite ohne Daten
- `build.py` – prüft die Daten und baut `index.html` (`python3 tools/build.py`, danach `index.html` aus `tools/` nach oben kopieren)
- `check.js` – spielt den Planer in vielen Szenarien durch (`node tools/check.js index.html`, braucht Playwright)
