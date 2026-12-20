# Mein Vorrat

Vorrat, Kochplan und Einkaufsliste in einer Seite – plant automatisch gesunde, abwechslungsreiche
Gerichte aus 120 bewährten Rezepten (ohne Fleisch, Fisch ca. alle 3 Wochen, meist Pangasius), passend zu dem, was da ist und bald abläuft.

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

## Geräte abgleichen (pro Gerät einmal, ca. 2 Minuten)

Damit alle Geräte denselben Stand haben, legt die App eine **private Ablage (Gist)** in deinem
GitHub-Konto an. Dafür braucht sie einen Schlüssel. So geht's auf jedem Gerät:

1. In der App unten auf **Mehr** tippen → Kasten **„📲 Geräte abgleichen“** (ganz oben).
2. Dort auf **„diesen Link öffnen“** tippen. GitHub öffnet „New personal access token (classic)“.
   Falls gefragt, anmelden – mit demselben Konto wie für Cook.io.
3. „Note“ ist schon ausgefüllt („Mein Vorrat Sync“), nur das Häkchen bei **gist** ist gesetzt – so lassen.
   Bei **Expiration** „No expiration“ wählen (sonst stoppt der Abgleich nach 30 Tagen).
4. Ganz nach unten scrollen → grüner Knopf **Generate token**.
5. Oben erscheint ein grün hinterlegter Code, der mit `ghp_` beginnt. Rechts daneben auf das
   **Kopieren-Symbol** (zwei Kästchen) tippen. GitHub zeigt ihn nur einmal – sonst einfach neu anlegen.
6. Zurück in die App wechseln → ins Feld „Schlüssel oder Verbindungscode“ tippen, gedrückt halten →
   **Einfügen** → **Verbinden**. Fertig, sobald „✓ Abgeglichen um …“ dasteht.

**Weitere Geräte:** genauso Schritt 1–6 (ein eigener Schlüssel pro Gerät ist in Ordnung). Die App findet
die vorhandene Ablage von selbst. Alternativ auf dem ersten Gerät **„Verbindungscode“** tippen, den Code
z. B. per Messenger an dich selbst schicken und auf dem neuen Gerät einfügen → Verbinden.

Hat das neue Gerät schon eigene Einträge, fragt die App einmal nach:
**Zusammenführen** (beides behalten) oder **Nur Stand der Ablage** (Einträge dieses Geräts verwerfen –
richtig, wenn du dasselbe schon auf dem anderen Gerät eingetragen hast).

**iPhone:** Liegt die App auf dem Home-Bildschirm, dort einrichten – nicht in Safari. Beide haben getrennte Speicher.

Danach gleicht die App ganz von selbst ab: kurz nach jeder Änderung, beim Öffnen, alle 2 Minuten, sobald das Netz wieder da ist und sofort, wenn du die App schließt oder wegwischst. Einträge werden dabei zusammengeführt, nie überschrieben. Der Schlüssel darf nur Gists
bearbeiten, liegt nur auf deinen Geräten und **nie** im Repository. Den Verbindungscode nur an eigene Geräte
geben. Widerrufen: GitHub → Settings → Developer settings → Personal access tokens.

## Umzug von der Claude-Seite in die App

In der alten Seite unten bei **„Daten sichern“ → „Sicherung kopieren“**, in der App bei
**„Sicherung wiederherstellen“** einfügen → „Wiederherstellen“.

## Bedienung

- **✓ Heute gekocht** am Gericht → Zutaten raus, Plan neu. Danach erscheint oben **„Verbrauch prüfen“**: Stückzahl mit − / + anpassen (z. B. 2 statt 1 Apfel), bei Packungen „aufgebraucht“, „noch ¼ / ½ / ¾ übrig“ (wird als angebrochen geführt) oder „nicht verwendet“ (bleibt im Bestand) → „✓ Stimmt so“. Später ändern: beim gekochten Gericht „Mengen ändern“. Der Kasten kommt von selbst am Koch- und am Folgetag, danach bis 3 Tage über „Mengen ändern“. Die Bestätigung gilt auf allen Geräten; „gekocht“ rückgängig nimmt die Anpassungen mit
- **📷 Kassenzettel scannen** (Einkauf): Foto vom Bon → Liste prüfen → „Alle eintragen“. Zeilen mit „(?)“ werden erst nach Korrektur übernommen. Beim ersten Scan wird die Texterkennung (ca. 4 MB) geladen.
- **Eingekauft?** Formular oder „Ganzer Einkauf“ (eine Zeile pro Artikel, Zahl = Anzahl; „Tofu 2“ = zwei Packungen)
- Einkaufsliste abhaken → **„Abgehakte als gekauft eintragen“**
- **♥ Lieblingsgericht** (kommt öfter) / **👎 nicht mehr vorschlagen** am Rezept
- **📅 In den Kalender**: Kochtage mit Erinnerung (und Einkaufs-Erinnerung am Vortag), Dauer laut Rezept
- Einkaufsliste **„Einkaufen für“**: nächste *Tage* (z. B. 4), nächste *Gerichte* (1, 2, 3 …) oder *Auswahl* – einzelne Gerichte anhaken
- Einkaufsliste: eigenes Eingabefeld, **Reihenfolge im Laden** einstellbar, **teilen** (WhatsApp, Notizen …)
- **leer** / **−1** / **Hinzufügen** direkt im Bestand, Suche im Bestand, **↷ Anderes Gericht**, **↑ Als Nächstes kochen**
- **Plan, der zum Vorrat passt:** Für die nächsten Kochtage wählt der Planer Gerichte, für die (fast) alles da ist – fehlende Hauptzutaten wiegen schwer. Ersatz wird klar angezeigt (z. B. „Spitzpaprika (statt Paprika) · 2“); zum Füllen braucht es große Paprika
- **Nichts verderben lassen:** Der Plan nimmt zuerst, was bald abläuft – notfalls auch mit Ersatz (frischer statt TK-Brokkoli, jede Nudelsorte). Passt etwas in keinen Kochtag, schlägt die App ein schnelles Extra-Essen vor oder „Heute einfrieren“
- Obst, Gemüse und Frühstückssachen (Brot, Toast, Aufstrich, Aufschnitt, Joghurt …) verschwinden am Tag nach Ablauf von selbst. **Verpackte Ware** (z. B. Kässpatzen, Schupfnudeln, Würstchen) bleibt nach Ablauf im Bestand – Kühlschrank 2 Wochen, Vorrat und Tiefkühler 4 Wochen – mit „seit … Tagen abgelaufen“; kurz prüfen und „noch gut“ (dann wieder eingeplant) oder „leer“ tippen. Angebrochenes und Reste verschwinden 3 Tage nach Ablauf
- Haltbarkeiten sind realistische Haushaltswerte ab Kauf, Obst bei Zimmertemperatur (z. B. Orangen ~10 Tage, Äpfel ~12, Mandarinen ~8, Bananen ~5); mit MHD zählt das aufgedruckte Datum
- Mengen im Bestand: Obst & Gemüse in Stück (beim Bon aus dem Gewicht geschätzt), sonst Dose, Glas, Becher, Beutel oder Packung – ein Rezept mit „2 Paprika“ nimmt 2 Stück
- **Bestand bearbeiten:** auf den Namen tippen → Haltbarkeit, Menge, Ort ändern. Pro Ort steht oben, was zuerst abläuft
- **Zubereitung:** unter der Woche immer nur ein Kochgeschirr – Ofen (eine Form/ein Blech), Pfanne oder Topf, je nachdem was für das Gericht sinnvoller ist; der Wasserkocher hilft. Gerichte mit zwei Töpfen gibt es am Wochenende
- **Fisch:** etwa alle 3 Wochen, fast immer Pangasius; ist er über eine Woche überfällig, bleibt er fest im Plan
- **Angebrochen:** beim Bearbeiten „noch ¾ / ½ / ¼“ tippen → Menge wird angepasst, die Packung als „offen“ markiert und die Haltbarkeit auf die Zeit nach dem Öffnen verkürzt (z. B. Käse 7 Tage, Joghurt 5 Tage, Mozzarella 2 Tage). Offene Dosen und Gläser wandern in den Kühlschrank; bei mehreren (z. B. 2 Dosen Mais) wird nur die geöffnete abgetrennt
- **Selbst hinzufügen:** Die App erkennt Ort und Haltbarkeit (Dosen und Gläser → Vorrat, lange haltbar; Pizza, Pommes → Tiefkühler …) und öffnet gleich das Bearbeiten-Feld zum Prüfen
- **Frühstück-Seite:** Ideen für Frühstück, Abendbrot und zwischendurch aus deinem Bestand – was bald abläuft zuerst. „✓ gegessen“ zieht ganze Stücke ab (z. B. 2 Eier); bei Teilmengen (2 Scheiben, 1 EL) fragt die App kurz, was übrig ist. Fehlende kommen mit einem Tipp auf die Einkaufsliste
- **Extra verbrauchen:** Passt etwas in keinen Kochtag, steht oben im Plan ein Vorschlag – mit aufklappbarem Rezept
- Ist das nächste Gericht auch heute schon ohne Einkauf kochbar, steht es nur einmal da, mit beiden Hinweisen
- Ab und zu **„Sicherung kopieren“** und z. B. in einer Notiz ablegen

## Für Entwickler

`tools/` enthält Datenquelle und Werkzeuge:

- `data.json` – Grundbestand, Rezepte, Snacks, Grundvorrat
- `recipes.py` – Quelle der Rezept-Bibliothek (Anleitungen in `steps_detail*.py`, Zubereitungsart in `methods.py`, Frühstück/Abendbrot in `snacks.py`)
- `template.html` – Seite ohne Daten
- `build.py` – prüft die Daten und baut `index.html` (`python3 tools/build.py`, danach `index.html` aus `tools/` nach oben kopieren)
- `check.js` – spielt den Planer in vielen Szenarien durch (`node tools/check.js index.html`, braucht Playwright)
