# Frühstück, Abendbrot & Snacks – Quelle für data.json["snacks"] (Seite „Frühstück“).
# cat: fruehstueck | abend | snack. Zutaten wie bei Rezepten: k = Bestands-Schlüssel, a = Menge, n/o = Name/Ort für die Einkaufsliste.
OG, KS, TK, VS = "Obst & Gemüse", "Kühlschrank", "Tiefkühler", "Vorratsschrank"
def Z(k, a, n=None, o=None):
    d = {"k": k, "a": a}
    if n: d["n"] = n
    if o: d["o"] = o
    return d

MEALS = [
    # ---------- Frühstück ----------
    dict(cat="fruehstueck", t="Overnight Oats mit Himbeeren, Banane & Walnüssen", w="5 Min. am Vorabend",
         ing=[Z("haferflocken", "50 g", "Haferflocken", VS), Z("hafer_drink", "150 ml", "Haferdrink", VS), Z("tk_beeren", "1 Handvoll", "TK-Himbeeren", TK),
              Z("bananen", "½", "Bananen", OG), Z("walnuesse", "1 EL", "Walnüsse", VS)],
         steps=["Am Vorabend Haferflocken mit Haferdrink und einer Prise Zimt in einem Glas verrühren.",
                "Gefrorene Himbeeren obendrauf geben, Glas verschließen und über Nacht in den Kühlschrank stellen – die Beeren tauen dabei auf.",
                "Morgens umrühren, Banane in Scheiben und gehackte Walnüsse darauf."]),
    dict(cat="fruehstueck", t="Joghurt-Bowl mit TK-Himbeeren & Haferflocken", w="3 Min.",
         ing=[Z("joghurt_honig", "1 Becher", "Joghurt mit Honig", KS), Z("tk_beeren", "1 Handvoll", "TK-Himbeeren", TK), Z("haferflocken", "2 EL", "Haferflocken", VS)],
         steps=["Himbeeren 5 Min. antauen lassen (oder kurz in der Mikrowelle).", "Joghurt in eine Schale geben, Himbeeren und Haferflocken darüberstreuen."]),
    dict(cat="fruehstueck", t="Rührei auf Vollkorntoast mit Paprika", w="10 Min.",
         ing=[Z("eier", "2", "Eier", KS), Z("toast", "2 Scheiben", "Vollkorntoast", VS), Z("paprika", "1", "Paprika (oder 2 Spitzpaprika)", OG), Z("butter", "1 TL")],
         steps=["Paprika klein würfeln und in einer Pfanne mit der Butter 3 Min. andünsten.", "Eier mit Salz und Pfeffer verquirlen, dazugeben und bei kleiner Hitze unter Rühren stocken lassen.",
                "Toast rösten und das Rührei daraufgeben."]),
    dict(cat="fruehstueck", t="Warmer Apfel-Zimt-Porridge", w="10 Min.",
         ing=[Z("haferflocken", "50 g", "Haferflocken", VS), Z("hafer_drink", "250 ml", "Haferdrink", VS), Z("apfel", "1", "Äpfel", OG), Z("walnuesse", "1 EL", "Walnüsse", VS)],
         steps=["Apfel in kleine Würfel schneiden.", "Haferflocken, Haferdrink, Apfel und eine Prise Zimt in einem Topf aufkochen und unter Rühren 3–4 Min. köcheln, bis es cremig ist.",
                "Mit gehackten Walnüssen servieren."]),
    dict(cat="fruehstueck", t="Vollkorntoast mit Frischkäse, Gurke & Tomate", w="5 Min.",
         ing=[Z("toast", "2 Scheiben", "Vollkorntoast", VS), Z("frischkaese", "2 EL", "Frischkäse", KS), Z("gurke", "¼", "Gurke", OG), Z("tomaten", "1", "Tomaten", OG)],
         steps=["Toast rösten und mit Frischkäse bestreichen.", "Mit Gurken- und Tomatenscheiben belegen, salzen und pfeffern."]),
    dict(cat="fruehstueck", t="Mini-Laugen mit veganem Aufschnitt & Frischkäse", w="15 Min. (Aufbacken)",
         ing=[Z("minilaugen", "3–4", "Mini-Laugen (TK)", TK), Z("salami", "3 Scheiben", "Vegane Salami", KS), Z("frischkaese", "1 EL", "Frischkäse", KS)],
         steps=["Mini-Laugen nach Packung aufbacken (meist 10–12 Min. bei 200 °C).", "Aufschneiden, mit Frischkäse bestreichen und mit veganer Salami belegen."]),
    dict(cat="fruehstueck", t="Orangen-Quark mit Haferflocken", w="5 Min.",
         ing=[Z("quark", "150 g", "Magerquark", KS), Z("orangen", "1", "Orangen", OG), Z("haferflocken", "2 EL", "Haferflocken", VS)],
         steps=["Quark mit 2 EL Wasser (oder Haferdrink) glatt rühren.", "Orange schälen, in Stücke schneiden und mit dem Saft unterheben.", "Haferflocken darüberstreuen."]),
    # ---------- Abendbrot ----------
    dict(cat="abend", t="Brotzeit mit veganem Aufschnitt, Gurke & Paprika-Sticks", w="10 Min.",
         ing=[Z("schwarzbrot", "2–3 Scheiben", "Vollkornbrot", KS), Z("lyoner", "3 Scheiben", "Vegane Lyoner", KS), Z("streichcreme", "1 EL", "Vegane Streichcreme", KS),
              Z("gurke", "½", "Gurke", OG), Z("paprika", "1", "Paprika (oder 2 Spitzpaprika)", OG)],
         steps=["Brot mit Streichcreme bestreichen und mit Lyoner belegen.", "Gurke und Paprika in Sticks schneiden und als Rohkost dazu essen."]),
    dict(cat="abend", t="Schwarzbrot mit Avocado & Ei", w="10 Min.",
         ing=[Z("schwarzbrot", "2 Scheiben", "Vollkornbrot", KS), Z("avocado", "½", "Avocado", OG), Z("eier", "1", "Eier", KS)],
         steps=["Ei 8 Min. kochen, kalt abschrecken und pellen.", "Avocado mit einer Gabel zerdrücken, salzen und auf das Brot streichen.", "Ei in Scheiben darauflegen, mit Pfeffer und etwas Chili würzen."]),
    dict(cat="abend", t="Schwarzbrot mit Philadelphia, Gurke & Kresse", w="5 Min.",
         ing=[Z("schwarzbrot", "2 Scheiben", "Vollkornbrot", KS), Z("philadelphia", "2 EL", "Philadelphia", KS), Z("gurke", "¼", "Gurke", OG), Z("kresse", "½ Beet", "Kresse", OG)],
         steps=["Brot mit Philadelphia bestreichen.", "Mit Gurkenscheiben belegen und Kresse darüberschneiden."]),
    dict(cat="abend", t="Strammer Max vegetarisch: Toast mit Spiegelei & Tomate", w="10 Min.",
         ing=[Z("toast", "2 Scheiben", "Vollkorntoast", VS), Z("eier", "2", "Eier", KS), Z("tomaten", "1", "Tomaten", OG), Z("butter", "1 TL")],
         steps=["Toast rösten. Butter in einer Pfanne erhitzen und 2 Spiegeleier bei mittlerer Hitze 4 Min. braten.", "Toast mit Tomatenscheiben belegen, salzen, je ein Spiegelei darauf, pfeffern."]),
    dict(cat="abend", t="Käsetoast mit Tomate aus der Pfanne", w="10 Min.",
         ing=[Z("toast", "2 Scheiben", "Vollkorntoast", VS), Z("kaese", "1 Handvoll", "Geriebener Käse", KS), Z("tomaten", "1", "Tomaten", OG)],
         steps=["Toast mit Tomatenscheiben belegen, salzen und den Käse darauf verteilen.", "In einer Pfanne mit Deckel bei mittlerer Hitze 5 Min. braten, bis der Käse geschmolzen und die Unterseite knusprig ist."]),
    dict(cat="abend", t="Rohkost-Teller mit Hummus & Fladenbrot", w="10 Min.",
         ing=[Z("hummus", "½ Becher", "Hummus", KS), Z("karotten", "2", "Karotten", OG), Z("gurke", "½", "Gurke", OG), Z("paprika", "1", "Paprika (oder 2 Spitzpaprika)", OG),
              Z("wraps", "1", "Wraps/Fladenbrot", VS)],
         steps=["Karotten schälen, Karotten, Gurke und Paprika in Sticks schneiden.", "Fladenbrot kurz in der trockenen Pfanne erwärmen und in Stücke schneiden.", "Alles mit Hummus zum Dippen servieren."]),
    # ---------- Snacks ----------
    dict(cat="snack", t="Orange mit Walnüssen & Zimt", w="3 Min.",
         ing=[Z("orangen", "1", "Orangen", OG), Z("walnuesse", "1 Handvoll", "Walnüsse", VS)],
         steps=["Orange schälen und in Scheiben schneiden.", "Mit einer Prise Zimt bestreuen und mit Walnüssen essen."]),
    dict(cat="snack", t="Apfel mit Quark-Zimt-Dip", w="3 Min.",
         ing=[Z("apfel", "1", "Äpfel", OG), Z("quark", "100 g", "Magerquark", KS)],
         steps=["Quark mit 1 EL Wasser und einer Prise Zimt glatt rühren.", "Apfel in Spalten schneiden und in den Quark dippen."]),
    dict(cat="snack", t="Banane mit Mandelmus & Kürbiskernen", w="2 Min.",
         ing=[Z("bananen", "1", "Bananen", OG), Z("mandelmus", "1 EL", "Mandelmus", VS), Z("kuerbiskerne", "1 EL", "Kürbiskerne", VS)],
         steps=["Banane längs aufschneiden.", "Mit Mandelmus bestreichen und Kürbiskerne darüberstreuen."]),
]
