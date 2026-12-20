#!/usr/bin/env python3
"""Mein Vorrat – Daten prüfen und Seite bauen.
  python3 build.py                     prüfen (+ Datenhygiene) und index.html aus template.html bauen
  python3 build.py --apply events.json Klicks (db 'events') fest übernehmen, dann bauen
  python3 build.py --extract index.html data.json (+ template.html) aus einer veröffentlichten Seite zurückgewinnen
Danach: node check.js (prüft den Planer in vielen Szenarien).
"""
import json, sys, datetime as dt, re, pathlib

HERE = pathlib.Path(__file__).parent
ORTE = {"Obst & Gemüse", "Kühlschrank", "Tiefkühler", "Vorratsschrank"}
SHOP_ORTE = ORTE | {"Sonstiges"}
H_TAGS = {"gruen", "huelsen", "fisch", "omega3", "nuesse", "rot", "orange", "vollkorn", "soja", "deftig"}
MENTIONS = {"Feta": {"feta"}, "Spinat": {"tk_spinat", "tk_rahmspinat"}, "Karotte": {"karotten", "erbsen_karotten"}, "Paprika": {"paprika", "paprika_gross", "spitzpaprika"},
            "Brokkoli": {"brokkoli", "tk_brokkoli"}, "Zucchini": {"zucchini"}, "Aubergine": {"aubergine"}, "Kichererbsen": {"kichererbsen"},
            "Lachs": {"lachs_tk"}, "Seelachs": {"seelachs_tk"}, "Pangasius": {"pangasius_tk"}, "Hähnchen": {"haehnchen"}, "Tofu": {"tofu", "raeuchertofu"}, "Champignons": {"champignons"},
            "Rosenkohl": {"rosenkohl"}, "Kürbis": {"hokkaido"}, "Halloumi": {"halloumi"}, "Ricotta": {"ricotta"}, "Mozzarella": {"mozzarella"},
            "Butter": {"butter"}, "Öl": {"olivenoel"}, "Basilikum": {"basilikum"}, "Essig": {"essig"}, "Speck": {"speckwuerfel"},
            "Ei": {"eier"}, "Eier": {"eier"}, "Reis": {"reis", "risottoreis"}, "Couscous": {"couscous"}, "Joghurt": {"naturjoghurt", "joghurt_honig"}}
REC_FIELDS = ("id", "t", "type", "time", "cost", "cuisine", "protein", "carb", "base", "veg", "h", "serv", "rest", "note", "ing", "steps")


def d(s):
    return dt.date.fromisoformat(s)


def key(x):
    return x.get("k") or x["id"]


# Obst, Gemüse und Frühstückssachen: genau bis zum Datum, am Tag danach weg (gleiche Regel wie isShort in template.html)
FRUEHK = {"toast", "schwarzbrot", "broetchen", "croissant", "baguette", "frischkaese", "philadelphia", "streichcreme", "lyoner", "salami", "aufschnitt",
          "joghurt_honig", "naturjoghurt", "skyr", "milch", "quark"}
FRUEHRX = re.compile(r"toast|brot|broetchen|croissant|aufstrich|streichcreme|aufschnitt|salami|lyoner|frischkaese|philadelphia|joghurt|skyr|(^| )milch")
NOFRUEH = re.compile(r"knoedel|semmelbroesel|paniermehl")


def nrm(s):
    s = str(s or "").lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    return re.sub(r"[^a-z0-9]+", " ", s)


def short(x):
    return bool(x) and not x.get("basic") and (x.get("o") == "Obst & Gemüse" or (x.get("k") or x["id"]) in FRUEHK
                                                or (FRUEHRX.search(nrm(x.get("n"))) is not None and not NOFRUEH.search(nrm(x.get("n")))))


def eff(x):
    if x.get("d") is None:
        return None
    return d(x["b"]) + dt.timedelta(days=x["d"] + (x.get("p", 0) if x.get("mhd") and not short(x) else 0))


ALTF = {"paprika": {"spitzpaprika": 2}, "tomaten_dose": {"tomaten": 4}}   # 1 Paprika entspricht etwa 2 Spitzpaprika
# Ersatz aus dem Bestand (gleiche Liste wie ALT in template.html)
ALT = {"paprika": ["spitzpaprika"], "paprika_gross": ["paprika"], "tk_brokkoli": ["brokkoli"], "brokkoli": ["tk_brokkoli"], "gruene_bohnen": ["brechbohnen"], "tomaten_dose": ["passata", "tomaten"], "weisskohl": ["wirsing"], "wirsing": ["weisskohl"], "pak_choi": ["weisskohl"], "pastinaken": ["karotten"], "karotten": ["pastinaken"], "feta": ["ziegenkaese"], "passata": ["tomaten_dose"],
       "vollkornnudeln": ["spaghetti", "bandnudeln"], "spaghetti": ["vollkornnudeln", "bandnudeln"], "bandnudeln": ["vollkornnudeln", "spaghetti"],
       "kaese": ["raclette", "mozzarella"], "tomaten": ["kirschtomaten"], "kirschtomaten": ["tomaten"], "soja": ["sojahack"], "sojahack": ["soja"]}


def find(stock, k, day, use=None):
    fx = lambda x: ALTF.get(k, {}).get(key(x), 1)   # Ersatz mit Verhältnis: 4 Tomaten = 1 Dose
    c = [x for x in stock if (key(x) == k or key(x) in ALT.get(k, [])) and (x.get("c") is None or x["c"] >= fx(x))
         and (eff(x) is None or eff(x) >= day)]
    c.sort(key=lambda x: eff(x) or dt.date.max)
    if not c or (use or 1) <= 1:
        return c[0] if c else None
    # mehrere Stück: alle Einträge derselben Zutat zählen zusammen (gleiche Regel wie in template.html)
    return c[0] if any(x.get("c") is None for x in c) or sum(x["c"] / fx(x) for x in c) >= use else None


LEAD = re.compile(r"^(\d+|½|¼|¾)(?!\s*(g|kg|ml|l|EL|TL|cm)(\b|$))(?![\d,.])")


def lead_count(a):
    """Stückzahl aus der Menge: „2“, „1 Dose“, „½ Dose“ (=1), „2–4“ (=2) – keine Gewichte (gleiche Regel wie leadCount in template.html)."""
    m = LEAD.match(str(a or "").strip())
    return (int(m.group(1)) if m.group(1).isdigit() else 1) if m else 0


def consume(stock, i, x):
    if not x or x.get("basic"):
        return False
    n_use = (i.get("use") or (lead_count(i.get("a")) if i.get("all") and x.get("c") is not None else 0)) * ALTF.get(i.get("k"), {}).get(key(x), 1)
    if x.get("c") is not None and n_use:
        need, cur = n_use, x
        while need > 0 and cur is not None:
            t = min(need, cur["c"])
            cur["c"] -= t
            need -= t
            if cur["c"] <= 0:
                stock.remove(cur)
            if need > 0:
                rest = sorted([y for y in stock if y.get("c") is not None and y["c"] > 0 and key(y) == key(x)], key=lambda y: eff(y) or dt.date.max)
                cur = rest[0] if rest else None
        return True
    if i.get("all"):
        stock.remove(x)
        return True
    return False


# Haltbarkeit nach dem Öffnen und Packungsart (gleiche Tabelle wie OPEND/packUnit in template.html)
OPEND = {"kaese": 7, "feta": 5, "ziegenkaese": 5, "frischkaese": 7, "philadelphia": 7, "mozzarella": 2, "ricotta": 3, "halloumi": 5, "raclette": 5, "parmesan": 21, "quark": 4, "naturjoghurt": 5, "joghurt_honig": 5, "skyr": 5, "schmand": 5, "kochcreme": 4, "hafer_drink": 5, "tofu": 4, "raeuchertofu": 7, "hummus": 4, "pesto": 14, "tomatenmark": 14, "passata": 4, "tomaten_dose": 3, "kokosmilch": 3, "mais": 3, "kidney": 3, "schwarze_bohnen": 3, "weisse_bohnen": 3, "kichererbsen": 3, "brechbohnen": 3, "erbsen_karotten": 3, "oliven": 14, "kapern": 30, "sauerkraut": 5, "salami": 4, "lyoner": 4, "aufschnitt": 4, "streichcreme": 7, "schwarzbrot": 5, "toast": 5, "wraps": 7, "gnocchi": 3, "schupfnudeln": 3, "kaesspatzen": 2, "spaetzle": 3, "wiener": 4, "sojahack": 3, "dosenwurst": 3, "senf": 60, "butter": 30}
PACKU = ["Dose", "Glas", "Becher", "Packung", "Beutel", "Flasche", "Tube", "Netz", "Box", "Schale", "Tüte"]


def open_days(x):
    k = key(x)
    if k in OPEND:
        return OPEND[k]
    return 4 if x.get("o") == "Kühlschrank" else 2 if x.get("o") == "Obst & Gemüse" else None


def pack_unit(x):
    q = str(x.get("q") or "")
    for u in PACKU:
        if re.search(r"(^|[^a-zäöü])" + u, q, re.I):
            return u
    return "Stück" if re.match(r"^\s*(\d+\s*)?Stück\b", q) else "Packung"


def exp_d(x):
    return None if x.get("d") is None else d(x["b"]) + dt.timedelta(days=x["d"])


def validate(db):
    err, warn = [], []
    meta, stock, recs = db["meta"], db["stock"], db["recipes"]
    for k in ("updated", "lastCooked", "rhythmDays", "graceDays", "fishEveryDays", "horizon"):
        if k not in meta:
            err.append(f"meta.{k} fehlt")
    ids = [x["id"] for x in stock]
    for i in {i for i in ids if ids.count(i) > 1}:
        err.append(f"doppelte Bestands-ID {i}")
    for x in stock:
        for f in ("id", "n", "o", "q"):
            if f not in x:
                err.append(f"Bestand {x.get('id')}: {f} fehlt")
        if x.get("o") not in ORTE:
            err.append(f"Bestand {x['id']}: Ort {x.get('o')} unbekannt")
        if x.get("d") is not None:
            if "b" not in x:
                err.append(f"Bestand {x['id']}: d ohne b")
            else:
                d(x["b"])
        if x.get("mhd") and x.get("d") != 0:
            err.append(f"Bestand {x['id']}: mhd braucht d=0 (b = MHD-Datum)")
    keys = {key(x) for x in stock}
    rids = [r["id"] for r in recs]
    for i in {i for i in rids if rids.count(i) > 1}:
        err.append(f"doppelte Rezept-ID {i}")
    for r in recs:
        for f in REC_FIELDS:
            if r.get(f) in (None, "", []):
                err.append(f"Rezept {r.get('id')}: {f} fehlt")
        if r.get("type") not in ("onepot", "weekend"):
            err.append(f"Rezept {r['id']}: type onepot/weekend")
        if len(r.get("veg", [])) < 2:
            err.append(f"Rezept {r['id']}: weniger als 2 Gemüse – nicht gesund genug")
        if not set(r.get("h", [])) & {"gruen", "huelsen", "fisch"}:
            warn.append(f"Rezept {r['id']}: weder Grünes noch Hülsenfrüchte noch Fisch")
        meat = {i["k"] for i in r["ing"] + r.get("opt", [])} & {"haehnchen", "hack", "rind", "schwein", "schinken", "pute"}
        txt = " ".join([r["t"], r["protein"]] + r["steps"] + [i.get("n", "") for i in r["ing"] + r.get("opt", [])])
        if meat or re.search(r"Hähnchen|Hühn|\bHuhn|Rinder|Schwein|Hackfleisch|\bFleisch|Puten|(?<!vegane )(?<!veganen )Wiener Würstchen", txt):
            err.append(f"Rezept {r['id']}: enthält Fleisch (nur Fisch erlaubt)")
        if set(r.get("h", [])) - H_TAGS:
            err.append(f"Rezept {r['id']}: unbekannte h-Tags {set(r['h']) - H_TAGS}")
        for i in r["ing"] + r.get("opt", []):
            if not i.get("k") or not i.get("a"):
                err.append(f"Rezept {r['id']}: Zutat ohne k oder Menge: {i}")
            if i.get("all") and i.get("use"):
                err.append(f"Rezept {r['id']}: {i['k']} hat all und use")
            if i.get("k") not in keys and not (i.get("n") and i.get("o") in SHOP_ORTE):
                err.append(f"Rezept {r['id']}: {i.get('k')} weder im Bestand noch mit Name+Ort zum Einkaufen")
        # Titel und Schritte dürfen nur Hauptzutaten nennen, die im Rezept stehen
        keys = {i["k"] for i in r["ing"] + r.get("opt", [])}
        for word, need in MENTIONS.items():
            text = r["t"] + " " + " ".join(r.get("steps", []))
            listed = " ".join(f"{i.get('n','')} {i['a']}" for i in r["ing"] + r.get("opt", []))
            if re.search(r"\b" + word + r"(?![a-zäöüß])", text) and not keys & need and not re.search(r"\b" + word, listed):
                err.append(f"Rezept {r['id']}: nennt „{word}“, aber Zutat fehlt")
        if len(r.get("steps", [])) < 3:
            warn.append(f"Rezept {r['id']}: nur {len(r.get('steps', []))} Schritte")
    for p in meta.get("pin", []):
        if p not in rids:
            err.append(f"meta.pin: unbekanntes Rezept {p}")
    for g in db["done"]:
        d(g["date"])
    for rid, until in meta.get("skip", {}).items():
        if rid not in rids:
            err.append(f"meta.skip: unbekanntes Rezept {rid}")
        d(until)
    for sn in db.get("snacks", []):
        if not sn.get("steps"):
            err.append(f"Snack '{sn['t']}': Schritte fehlen")
        for i in sn["ing"]:
            if not i.get("k") or not i.get("a"):
                err.append(f"Snack '{sn['t']}': Zutat ohne k/Menge")
    for st in db.get("staples", []):
        for f in ("buy", "k", "o", "a", "why"):
            if f not in st:
                err.append(f"Grundvorrat {st.get('buy')}: {f} fehlt")
    for l in db["log"]:
        d(l["d"])
    if len({r["protein"] for r in recs}) < 8:
        warn.append("Bibliothek: weniger als 8 Eiweißquellen")
    if sum(r["type"] == "weekend" for r in recs) < 3:
        warn.append("Bibliothek: weniger als 3 Wochenend-Rezepte")
    return err, warn


def packed(x):
    """Verpackt und ungeöffnet in Kühlschrank, Vorrat oder Tiefkühler (gleiche Regel wie PACKED in template.html)."""
    return (not x.get("basic") and not short(x) and x.get("d") is not None and x.get("gr") is None and not x.get("open")
            and not re.search(r"\b(rest|offen)\b", f"{x.get('n', '')} {x.get('q', '')}", re.I)
            and x.get("o") in ("Kühlschrank", "Vorratsschrank", "Tiefkühler"))


def prune(db):
    """Sachen mit Datum, die seit > 14 Tagen ausgetragen sind, aus den Daten entfernen."""
    today, grace = dt.date.today(), db["meta"].get("graceDays", 3)
    keep, gone = [], []
    for x in db["stock"]:
        e = eff(x)
        if not e or x.get("basic"):
            keep.append(x)
            continue
        end = e + dt.timedelta(days=1 if short(x) else max(1, x["gr"] if x.get("gr") is not None else grace))
        if packed(x):   # verpackt: bleibt nach Ablauf im Bestand (gleiche Regel wie PACKED/KEEPD in template.html)
            end = max(end, d(x["b"]) + dt.timedelta(days=x["d"] + (14 if x.get("o") == "Kühlschrank" else 30)))
        if (today - end).days > 14:
            gone.append(x["n"])
        else:
            keep.append(x)
    if gone:
        db["stock"] = keep
        print("BEREINIGT:", ", ".join(gone))
    return bool(gone)


def lint_comments(html):
    """Ein Kommentar ohne Zeilenumbruch verschluckt den Code dahinter – das ist zweimal passiert, daher hier abgelehnt."""
    err = []
    for n, line in enumerate(html.split("\n"), 1):
        for m in re.finditer(r"(?<![:\"'\\])//(?!/)(.*)$", line):
            if re.search(r"(document\.|const |let |function |window\.|=>|\bif\(|return |\);)", m.group(1)):
                err.append(f"template.html Zeile {n}: Code steht hinter einem //-Kommentar und wird nie ausgeführt: {m.group(1)[:80]}")
    return err


def syntax_check(html):
    """Ein einziger Tippfehler im Skript legt die ganze App lahm – darum vor dem Schreiben mit node prüfen (falls vorhanden)."""
    import shutil, subprocess, tempfile
    node = shutil.which("node")
    if not node:
        return []
    err = []
    html = re.sub(r"<!--.*?-->", lambda m: re.sub(r"[^\n]", " ", m.group(0)), html, flags=re.S)
    for i, m in enumerate(re.finditer(r"<script(?![^>]*\b(?:src|type)=)[^>]*>(.*?)</script>", html, re.S)):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
            f.write(m.group(1))
        r = subprocess.run([node, "--check", f.name], capture_output=True, text=True)
        pathlib.Path(f.name).unlink()
        if r.returncode:
            line = html[: m.start(1)].count("\n")
            msg = "\n".join(x for x in r.stderr.splitlines() if x.strip() and not x.startswith("    at "))[-400:]
            err.append(f"Skript {i + 1} (ab Zeile {line + 1}) hat einen Syntaxfehler:\n{msg}")
    return err


def build():
    db = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
    if prune(db):
        (HERE / "data.json").write_text(json.dumps(db, ensure_ascii=False, indent=2), encoding="utf-8")
    err, warn = validate(db)
    for w in warn:
        print("HINWEIS:", w)
    for e in err:
        print("FEHLER:", e)
    if err:
        sys.exit(1)
    js = json.dumps(db, ensure_ascii=False, indent=1).replace("<", "\\u003c")
    tpl = (HERE / "template.html").read_text(encoding="utf-8")
    lerr = lint_comments(tpl)
    for e in lerr:
        print("FEHLER:", e)
    if lerr:
        sys.exit(1)
    assert tpl.count("/*DATA*/") == 1
    out = tpl.replace("/*DATA*/", js)
    serr = syntax_check(out)
    for e in serr:
        print("FEHLER:", e)
    if serr:
        sys.exit(1)
    (HERE / "index.html").write_text(out, encoding="utf-8")
    print(f"OK: {len(db['stock'])} Bestand, {len(db['recipes'])} Rezepte, {len(db['done'])} gekocht -> index.html")


def apply_events(path):
    """Klicks fest übernehmen – gleiche Logik wie applyEvents() in der Seite."""
    evs = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    db = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
    recs = {r["id"]: r for r in db["recipes"]}
    applied = db["meta"].setdefault("applied", [])
    adj = {}   # nach dem Kochen angepasst: tatsächlich verbrauchte Menge je Zutat (gleiche Logik wie in der Seite)
    for e in sorted((e for e in evs if e.get("type") == "adj"), key=lambda e: e.get("at", 0)):
        adj.setdefault(e["ref"], {})[e["k"]] = e
    for e in sorted(evs, key=lambda e: e.get("at", 0)):
        if e["id"] in applied or e["type"] == "adj":
            continue
        if e["type"] == "cooked":
            r = recs.get(e["ref"])
            if not r:
                print("übersprungen (unbekanntes Rezept):", e)
                continue
            day, used, seen, aj = d(e["date"]), [], set(), adj.get(e["id"], {})
            for i in r["ing"]:
                n_need = i.get("use") or (lead_count(i.get("a")) if i.get("all") else 0) or None
                x = find(db["stock"], i["k"], day, n_need) or find(db["stock"], i["k"], dt.date.min, n_need)   # auch Abgelaufenes im Bestand
                if not x or x.get("basic") or i["k"] in seen:
                    continue
                seen.add(i["k"])
                a, kx = aj.get(i["k"]), key(x)
                if x.get("c") is not None:
                    avail = sum(y["c"] for y in db["stock"] if key(y) == kx and y.get("c") is not None)
                    dflt = min(avail, (i.get("use") or (lead_count(i.get("a")) if i.get("all") else 0)) * ALTF.get(i["k"], {}).get(kx, 1))
                    n = max(0, min(avail, round(float(a["use"])))) if a and a.get("use") is not None else dflt
                    if n > 0:
                        consume(db["stock"], {"k": kx, "use": n, "all": True, "a": ""}, x)
                        used.append((f"{n}× " if n > 1 else "") + x["n"])
                else:
                    left = float(a["left"]) if a and a.get("left") is not None else (0 if i.get("all") else 1)
                    if left <= 0:
                        db["stock"].remove(x)
                        used.append(x["n"])
                    elif left < 1:
                        t = {0.25: "¼", 0.5: "½", 0.75: "¾"}.get(left, "Rest")
                        od, cur = open_days(x), exp_d(x)
                        x["q"] = f"{t} {pack_unit(x)} (offen)"[:40]
                        x["open"], x["part"] = True, left
                        if od is not None:
                            nu = day + dt.timedelta(days=od)
                            if not cur or nu < cur:
                                x.update(b=nu.isoformat(), d=0)
                                x.pop("mhd", None)
                                x.pop("p", None)
                            if x.get("o") == "Vorratsschrank":
                                x["o"] = "Kühlschrank"
                        used.append("Teil von " + x["n"] if t == "Rest" else {0.5: "½", 0.75: "¼", 0.25: "¾"}[left] + " " + x["n"])
            for n in db["meta"].get("notes", []):   # einmalige Extras (gleiche Logik wie in der Seite)
                if n.get("dish") == r["id"] and e["date"] <= n.get("until", ""):
                    for sid in n.get("uses", []):
                        x = next((s for s in db["stock"] if s["id"] == sid), None)
                        if x:
                            db["stock"].remove(x)
                            used.append(x["n"])
            db["done"].append({"id": r["id"], "t": r["t"], "date": e["date"], "used": ", ".join(used) or "–", "h": r["h"]})
            db["meta"]["lastCooked"] = max(db["meta"]["lastCooked"], e["date"])
            db["meta"]["pin"] = [p for p in db["meta"].get("pin", []) if p != r["id"]]
            db["log"].insert(0, {"d": e["date"], "t": f"Gekocht: {r['t']}. Verbraucht: {', '.join(used) or '–'}."})
        elif e["type"] == "add" and e.get("item"):
            it = e["item"]
            x = {"id": "add-" + e["id"], "n": str(it["n"])[:80], "o": it.get("o") if it.get("o") in ORTE else "Vorratsschrank", "q": str(it.get("q") or "1")[:40]}
            if it.get("k"):
                x["k"] = str(it["k"])
            if it.get("c"):
                x["c"] = int(it["c"])
            if it.get("mhd"):
                x.update(b=it["mhd"], d=0, mhd=True, p=3)
            elif it.get("d") not in (None, ""):
                x.update(b=e["date"], d=int(it["d"]))
            db["stock"].append(x)
            db["log"].insert(0, {"d": e["date"], "t": f"Eingekauft: {x['n']}."})
        elif e["type"] == "pin" and e["ref"] in recs:
            db["meta"]["pin"] = [e["ref"]] + [p for p in db["meta"].get("pin", []) if p != e["ref"]]
            db["meta"].get("skip", {}).pop(e["ref"], None)
            if db["meta"].get("rate", {}).get(e["ref"]) == -1:
                db["meta"]["rate"].pop(e["ref"])
            db["log"].insert(0, {"d": e["date"], "t": f"Als Nächstes gewünscht: {recs[e['ref']]['t']}."})
        elif e["type"] == "skip" and e["ref"] in recs:
            db["meta"].setdefault("skip", {})[e["ref"]] = (d(e["date"]) + dt.timedelta(days=14)).isoformat()
            db["meta"]["pin"] = [p for p in db["meta"].get("pin", []) if p != e["ref"]]
            db["log"].insert(0, {"d": e["date"], "t": f"2 Wochen pausiert: {recs[e['ref']]['t']}."})
        elif e["type"] == "rate" and e["ref"] in recs:
            v = int(e.get("val") or 0)
            rate = db["meta"].setdefault("rate", {})
            if v in (1, -1):
                rate[e["ref"]] = v
            else:
                rate.pop(e["ref"], None)
            if v == -1:
                db["meta"]["pin"] = [p for p in db["meta"].get("pin", []) if p != e["ref"]]
            db["log"].insert(0, {"d": e["date"], "t": f"{recs[e['ref']]['t']}: " + ("♥ Lieblingsgericht." if v == 1 else "👎 nicht mehr vorschlagen." if v == -1 else "Bewertung entfernt.")})
        elif e["type"] == "edit":
            x = next((s for s in db["stock"] if s["id"] == e["ref"]), None)
            if x and e.get("split") and (x.get("c") or 0) > 1:   # eine von mehreren angebrochen: eigener Eintrag
                x["c"] -= 1
                y = {k: v for k, v in x.items() if k != "c"}
                y["id"] = "open-" + e["id"]
                db["stock"].insert(db["stock"].index(x) + 1, y)
                x = y
            if x:
                u = e.get("until")
                if isinstance(u, str):
                    if not u:
                        for f in ("b", "d", "mhd", "p", "gr"):
                            x.pop(f, None)
                    else:
                        x.update(b=u, d=0)
                        if e.get("mhd"):
                            x["mhd"] = True
                            x["p"] = x.get("p") or 3
                        else:
                            x.pop("mhd", None)
                            x.pop("p", None)
                if isinstance(e.get("q"), str) and e["q"]:
                    x["q"] = e["q"][:40]
                if e.get("c") is not None and x.get("c") is not None and not e.get("split"):
                    x["c"] = max(0, int(e["c"]))
                    if not x["c"]:
                        db["stock"].remove(x)
                if e.get("o") in ORTE:
                    x["o"] = e["o"]
                if e.get("open"):
                    x["open"] = True
                if e.get("part"):
                    x["part"] = float(e["part"])
                x["edited"] = True
                db["log"].insert(0, {"d": e["date"], "t": f"{x['n']} geändert."})
        elif e["type"] == "freeze":
            x = next((s for s in db["stock"] if s["id"] == e["ref"]), None)
            if x:
                x["o"] = "Tiefkühler"
                for f in ("d", "b", "mhd", "p", "gr"):
                    x.pop(f, None)
                if "eingefroren" not in x["n"]:
                    x["n"] += " (eingefroren)"
                db["log"].insert(0, {"d": e["date"], "t": f"{x['n']} eingefroren."})
        elif e["type"] == "use":
            x = next((s for s in db["stock"] if s["id"] == e["ref"]), None)
            if x and x.get("c") is not None:
                x["c"] -= 1
                if x["c"] <= 0:
                    db["stock"].remove(x)
                db["log"].insert(0, {"d": e["date"], "t": f"1 × {x['n']} verbraucht."})
        elif e["type"] == "gone":
            x = next((s for s in db["stock"] if s["id"] == e["ref"]), None)
            if x:
                db["stock"].remove(x)
                db["log"].insert(0, {"d": e["date"], "t": f"{x['n']} leer."})
        applied.append(e["id"])
        print("übernommen:", e["type"], e["ref"], e["date"])
    db["meta"]["applied"] = applied[-300:]
    (HERE / "data.json").write_text(json.dumps(db, ensure_ascii=False, indent=2), encoding="utf-8")


def extract(path):
    html = pathlib.Path(path).read_text(encoding="utf-8")
    m = re.search(r'(<script type="application/json" id="db">)(.*?)(</script>)', html, re.S)
    db = json.loads(m.group(2))
    (HERE / "data.json").write_text(json.dumps(db, ensure_ascii=False, indent=2), encoding="utf-8")
    (HERE / "template.html").write_text(html[:m.start(2)] + "/*DATA*/" + html[m.end(2):], encoding="utf-8")
    print("data.json und template.html zurückgewonnen")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--extract":
        extract(sys.argv[2])
    elif len(sys.argv) > 2 and sys.argv[1] == "--apply":
        apply_events(sys.argv[2])
        build()
    else:
        build()
