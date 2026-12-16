# Rezept-Bibliothek – Quelle für data.json["recipes"]. Schlüssel k = Bestands-ID/-Gruppe; n/o = Name/Ort für die Einkaufsliste.
BASICS = {"reis": ("Reis", "Vorratsschrank"), "bruehe": ("Gemüsebrühe", "Vorratsschrank"), "olivenoel": ("Olivenöl", "Vorratsschrank"),
          "gewuerze": ("Gewürze", "Vorratsschrank"), "zwiebeln": ("Zwiebeln", "Obst & Gemüse"), "knoblauch": ("Knoblauch", "Obst & Gemüse"),
          "butter": ("Butter", "Kühlschrank"), "zucker": ("Zucker", "Vorratsschrank")}
def I(k, a, n=None, o=None, **kw):
    if k in BASICS and not n:
        n, o = BASICS[k]
    d = {"k": k, "a": a}
    if n: d["n"] = n
    if o: d["o"] = o
    d.update(kw)
    return d
OG, KS, TK, VS = "Obst & Gemüse", "Kühlschrank", "Tiefkühler", "Vorratsschrank"
BASIS = lambda a="Salz, Pfeffer": I("gewuerze", a)
R = []
def rec(**r): R.append(r)

rec(id="gnocchi_spinat", t="Ofen-Gnocchi mit Rahmspinat & Champignons", type="onepot", time="10 Min. Arbeit · 30 Min. Ofen", cost=2,
    cuisine="italienisch", protein="Käse", carb="Gnocchi", base="Sahne", veg=["Spinat", "Champignons", "Tomate"], h=["gruen"],
    serv="2–3 Portionen", rest="Tag 2: mit 2 EL Wasser abgedeckt aufwärmen.", note="Cremig, schnell, viel Grün.",
    ing=[I("gnocchi", "500 g", "Gnocchi (Kühlregal)", KS, all=True), I("tk_rahmspinat", "450 g", "TK-Rahmspinat", TK, all=True),
         I("champignons", "250 g", "Champignons", OG, all=True, fresh=True), I("tomaten", "3", "Tomaten", OG, all=True, fresh=True),
         I("feta", "100 g", "Feta/Hirtenkäse", KS, all=True), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "50 ml"), BASIS("Salz, Pfeffer, Muskat")],
    steps=["Ofen 200 °C, Rahmspinat antauen lassen.", "Gnocchi roh mit Champignonscheiben, Tomatenwürfeln, Zwiebel und Knoblauch in die Form.",
           "Rahmspinat mit Brühe, Salz, Pfeffer, Muskat verrühren, unterheben.", "Käse drüberbröseln, 25–30 Min. backen."])

rec(id="tofu_ofenreis", t="Ofenreis mit knusprigem Tofu, Brokkoli & Dill-Sahne", type="onepot", time="15 Min. Arbeit · 50 Min. Ofen", cost=2,
    cuisine="europäisch", protein="Tofu", carb="Reis", base="Sahne", veg=["Brokkoli", "Bohnen", "Erbsen", "Karotten", "Gurke"], h=["gruen", "huelsen"],
    serv="2–3 Portionen", rest="Tag 2: Reis mit 2 EL Wasser abgedeckt erwärmen, Gurkensalat kalt dazu.", note="Knuspriger Tofu, viel Gemüse, frischer Salat dazu.",
    ing=[I("reis", "150 g"), I("tofu", "1 Packung", "Tofu natur", KS, all=True), I("staerke", "1 EL", "Speisestärke", VS), I("brokkoli", "1 Kopf", "Brokkoli", OG, all=True, fresh=True),
         I("brechbohnen", "1 Dose", "Brechbohnen", VS, use=1), I("erbsen_karotten", "1 Glas", "Erbsen & Karotten", VS, use=1),
         I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("dill", "2 EL", "TK-Dill", TK), I("feta", "Rest/100 g", "Feta/Hirtenkäse", KS, all=True),
         I("gurke", "1", "Gurke", OG, all=True, fresh=True), I("essig", "2 EL", "Essig", VS), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), I("bruehe", "400 ml"), I("olivenoel", "1 EL")],
    steps=["Ofen 200 °C. Reis, Zwiebelwürfel und 400 ml kochende Brühe in die Form, fest abdecken, 25 Min. backen.",
           "Tofu ausdrücken, würfeln, mit Stärke, Öl, Salz und Paprika mischen.",
           "Brokkoli, Bohnen, Erbsen & Karotten unter den Reis, Tofu obenauf. Kochcreme mit Dill und Knoblauch drumherum gießen, Käse drüber.",
           "10 Min. abgedeckt, dann offen 10–15 Min. backen. Dazu Gurke gehobelt mit Essig, Zucker, Salz und Dill."])

rec(id="schupfnudel_auflauf", t="Schupfnudel-Auflauf mit Süßkartoffel, Spinat & Würstchen", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="deutsch", protein="Würstchen", carb="Schupfnudeln", base="Tomate-Sahne", veg=["Süßkartoffel", "Spinat", "Tomate"], h=["gruen", "orange"],
    serv="3 Portionen", rest="Tag 2: mit etwas Wasser abgedeckt aufwärmen.", note="Deftig, aber mit viel Gemüse.",
    ing=[I("schupfnudeln", "500 g", "Schupfnudeln", KS, all=True), I("wiener", "1 Packung", "Wiener Würstchen", KS, all=True),
         I("suesskartoffel", "1", "Süßkartoffel", OG, all=True), I("tk_spinat", "4 Nocken", "TK-Blattspinat", TK),
         I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("tomatenmark", "1 EL", "Tomatenmark", VS),
         I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), BASIS("Paprika, Oregano, Salz")],
    steps=["Ofen 200 °C. Süßkartoffel in 1-cm-Würfel.", "Mit Schupfnudeln, Würstchenscheiben, Zwiebel, Knoblauch und gefrorenem Spinat in die Form.",
           "Passierte Tomaten, Kochcreme, Tomatenmark, Paprika, Oregano, Salz verrühren, darübergießen.", "20 Min. abgedeckt, umrühren, Käse drüber, 15 Min. offen backen."])

rec(id="lachs_linsen", t="Lachs mit Walnusskruste auf Senf-Linsen & Ofen-Rosenkohl", type="weekend", time="30 Min. Arbeit · 25 Min. Ofen", cost=3,
    cuisine="französisch", protein="Lachs", carb="Linsen", base="Vinaigrette", veg=["Rosenkohl", "Petersilie", "Zwiebel"], h=["fisch", "omega3", "huelsen", "gruen", "nuesse"],
    serv="2 Portionen", rest="Tag 2: Linsensalat kalt mit zerpflücktem Lachs als Bowl.", note="Wochenend-Klassiker mit Omega-3.", prep="Lachs heute Abend aus dem Tiefkühler in den Kühlschrank legen.",
    ing=[I("lachs_tk", "2 Filets", "TK-Lachsfilets", TK, all=True), I("linsen", "150 g", "Linsen (grün/braun)", VS), I("rosenkohl", "400 g", "Rosenkohl", OG, all=True, fresh=True),
         I("walnuesse", "30 g", "Walnüsse", VS), I("petersilie", "1 Bund", "Petersilie", OG, all=True, fresh=True), I("zitrone", "1", "Zitrone", OG, all=True),
         I("senf", "2 TL", "Senf", VS), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), I("butter", "1 EL"), I("essig", "1 EL", "Essig", VS), I("olivenoel", "4 EL"), BASIS("Lorbeer, Salz, Pfeffer")],
    steps=["Ofen 220 °C. Linsen mit Lorbeer 20–25 Min. bissfest kochen.", "Rosenkohl halbieren, mit Öl und Salz aufs Blech, 10 Min. rösten.",
           "Walnüsse, Petersilie, Knoblauch, Zitronenabrieb hacken, mit Butter und Senf verkneten, auf den gesalzenen Lachs drücken, zum Rosenkohl, 12–15 Min. backen.",
           "Linsen warm mit Zwiebel, Senf, Essig, Öl, Salz und restlicher Petersilie mischen. Mit Zitrone servieren."])

rec(id="kaesspatzen_brokkoli", t="Kässpatzen-Brokkoli-Ofen mit Feldsalat, Orange & Walnüssen", type="onepot", time="10 Min. Arbeit · 25 Min. Ofen", cost=2,
    cuisine="schwäbisch", protein="Käse", carb="Spätzle", base="Käse", veg=["Brokkoli", "Feldsalat", "Orange"], h=["gruen", "nuesse"],
    serv="2–3 Portionen", rest="Tag 2: in der Pfanne mit etwas Butter knusprig braten, Salat frisch anmachen.", note="Soulfood mit frischem Salat als Ausgleich.",
    ing=[I("kaesspatzen", "1 Packung", "Kässpatzen", KS, all=True), I("tk_brokkoli", "300 g", "TK-Brokkoli", TK), I("feldsalat", "150 g", "Feldsalat", OG, all=True, fresh=True),
         I("orangen", "1", "Orange", OG), I("walnuesse", "1 Handvoll", "Walnüsse", VS), I("zwiebeln", "2"), I("butter", "1 EL"), I("essig", "1 EL", "Essig", VS), I("olivenoel", "2 EL")],
    steps=["Ofen 200 °C. Zwiebelringe in Butter goldbraun braten.", "Kässpatzen mit gefrorenem Brokkoli mischen, Zwiebeln obendrauf, 20–25 Min. backen.",
           "Feldsalat, Orangenfilets, geröstete Walnüsse; Dressing aus Essig, Öl, Orangensaft, Salz, Prise Zucker."])

rec(id="mex_ofentopf", t="Mexikanischer Ofentopf mit Süßkartoffel, Bohnen & Ei", type="onepot", time="15 Min. Arbeit · 50 Min. Ofen", cost=1,
    cuisine="mexikanisch", protein="Bohnen & Ei", carb="Reis", base="Tomate", veg=["Süßkartoffel", "Paprika", "Mais", "Tomate"], h=["huelsen", "rot", "orange"],
    serv="3 Portionen", rest="Tag 2: aufwärmen oder kalt in Wraps mit Schmand – gut zum Mitnehmen.", note="Günstig, ballaststoffreich, wärmt.",
    ing=[I("suesskartoffel", "1", "Süßkartoffel", OG, all=True), I("paprika", "1", "Paprika", OG, all=True, fresh=True), I("reis", "200 g"),
         I("schwarze_bohnen", "1 Dose", "Schwarze Bohnen", VS, use=1), I("kidney", "1 Dose", "Kidneybohnen", VS, use=1), I("mais", "1 Dose", "Mais", VS, use=1),
         I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("tomatenmark", "2 EL", "Tomatenmark", VS), I("chili", "1–2 TL", "Chili-Gewürz", VS),
         I("eier", "2", "Eier", KS, use=2), I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("wraps", "4", "Wraps", VS), I("schmand", "1 Becher", "Schmand", KS, all=True),
         I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "500 ml")],
    opt=[I("limette", "1", "Limette", OG), I("koriander", "1 Bund", "Koriander", OG, fresh=True)],
    steps=["Ofen 200 °C. Süßkartoffel und Paprika würfeln, mit Reis, Bohnen, Mais, Zwiebel, Knoblauch in die Form.",
           "Passierte Tomaten, Tomatenmark, Brühe, Chili, Kreuzkümmel, Salz verrühren, dazugießen.",
           "40 Min. abgedeckt backen, umrühren, Mulden drücken, Eier hinein, Käse drum, 10–12 Min. offen.", "In Wraps mit Schmand servieren."])

rec(id="kokos_curry", t="Kokos-Kichererbsen-Curry mit Spinat & Ingwer auf Couscous", type="onepot", time="10 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="indisch", protein="Kichererbsen", carb="Couscous", base="Kokos", veg=["Spinat", "Ingwer", "Zwiebel"], h=["huelsen", "gruen"],
    serv="2–3 Portionen", rest="Tag 2: Curry aufwärmen, Couscous frisch übergießen.", note="Nach Art Chana Saag – cremig, vegan möglich.",
    ing=[I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("kokosmilch", "400 ml", "Kokosmilch", VS, all=True), I("tk_spinat", "6 Nocken", "TK-Blattspinat", TK),
         I("ingwer", "1 Stück", "Ingwer", OG), I("couscous", "200 g", "Couscous", VS), I("tomatenmark", "1 EL", "Tomatenmark", VS),
         I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "250 ml"), I("olivenoel", "2 EL"), BASIS("Curry, Kreuzkümmel, Kurkuma")],
    opt=[I("naturjoghurt", "zum Topping", "Naturjoghurt", KS), I("kuerbiskerne", "1 EL", "Kürbiskerne", VS)],
    steps=["Ofen 200 °C. Zwiebel, Ingwer, Knoblauch mit Öl, Tomatenmark und Gewürzen in der Form mischen.",
           "Kichererbsen, Kokosmilch, gefrorenen Spinat dazu, salzen.", "30–35 Min. offen backen, nach 15 Min. umrühren.", "Couscous mit kochender Brühe übergießen, 5 Min. quellen lassen."])

rec(id="shakshuka", t="Shakshuka mit Paprika, Zucchini & Feta", type="weekend", time="35 Min. in der Pfanne", cost=1,
    cuisine="orientalisch", protein="Ei & Feta", carb="Fladenbrot", base="Tomate", veg=["Paprika", "Zucchini", "Tomate"], h=["gruen", "rot"],
    serv="2 Portionen", rest="Tag 2: Soße ohne Eier aufheben, aufkochen, frische Eier darin stocken lassen.", note="Brunch-tauglich, viel Gemüse.",
    ing=[I("eier", "4", "Eier", KS, use=4), I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("paprika", "2", "Paprika", OG, all=True, fresh=True),
         I("zucchini", "1", "Zucchini", OG, all=True, fresh=True), I("feta", "150 g", "Feta", KS, all=True), I("wraps", "3", "Wraps/Fladenbrot", VS),
         I("chili", "1 TL", "Chili-Gewürz", VS), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "2 EL"), BASIS("Kreuzkümmel, Paprika")],
    opt=[I("petersilie", "½ Bund", "Petersilie", OG, fresh=True)],
    steps=["Zwiebel, Paprika, Zucchini in Öl 8–10 Min. weich braten, Knoblauch und Gewürze 1 Min. mitrösten.", "Passierte Tomaten dazu, salzen, 10 Min. köcheln.",
           "Mulden drücken, Eier hinein, Deckel drauf, 6–8 Min. stocken lassen.", "Feta drüber, mit gerösteten Fladen servieren."])

rec(id="linsen_bolo_pasta", t="Ofen-Pasta mit Linsen-Bolognese & Karotten", type="onepot", time="10 Min. Arbeit · 30 Min. Ofen", cost=1,
    cuisine="italienisch", protein="Rote Linsen", carb="Vollkornnudeln", base="Tomate", veg=["Karotten", "Zucchini", "Tomate"], h=["huelsen", "vollkorn", "orange"],
    serv="3 Portionen", rest="Tag 2: mit einem Schuss Wasser aufwärmen – zieht gut durch.", note="Nudeln garen roh in der Soße – kein Topf nötig.",
    ing=[I("vollkornnudeln", "250 g", "Vollkorn-Penne", VS), I("rote_linsen", "100 g", "Rote Linsen", VS), I("passata", "500 g", "Passierte Tomaten", VS, use=1),
         I("karotten", "2", "Karotten", OG, all=True), I("zucchini", "1", "Zucchini", OG, all=True, fresh=True), I("tomatenmark", "2 EL", "Tomatenmark", VS),
         I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "600 ml"), BASIS("Oregano, Salz, Pfeffer")],
    steps=["Ofen 200 °C. Karotten und Zucchini klein würfeln, mit Zwiebel und Knoblauch in die Form.",
           "Nudeln roh und Linsen dazu, passierte Tomaten, Tomatenmark, 600 ml heiße Brühe, Oregano, Salz unterrühren (alles muss bedeckt sein).",
           "Abgedeckt 20 Min. backen, umrühren, Käse drüber, offen 10 Min."])

rec(id="ofengemuese_couscous", t="Ofengemüse mit Kichererbsen, Feta & Zitronen-Couscous", type="onepot", time="15 Min. Arbeit · 30 Min. Ofen", cost=2,
    cuisine="mediterran", protein="Kichererbsen & Feta", carb="Couscous", base="Zitrone-Öl", veg=["Paprika", "Zucchini", "Zwiebel", "Petersilie"], h=["huelsen", "gruen", "rot"],
    serv="2–3 Portionen", rest="Tag 2: kalt als Salat mit einem Spritzer Zitrone – ideal zum Mitnehmen.", note="Bunt, frisch, kalt wie warm gut.",
    ing=[I("couscous", "200 g", "Couscous", VS), I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("paprika", "2", "Paprika", OG, all=True, fresh=True),
         I("zucchini", "1", "Zucchini", OG, all=True, fresh=True), I("feta", "150 g", "Feta", KS, all=True), I("zitrone", "1", "Zitrone", OG, all=True),
         I("petersilie", "½ Bund", "Petersilie", OG, fresh=True), I("zwiebeln", "1 rote"), I("olivenoel", "4 EL"), I("bruehe", "250 ml"), BASIS("Kreuzkümmel, Paprika, Salz")],
    steps=["Ofen 220 °C. Paprika, Zucchini, Zwiebel und Kichererbsen mit Öl und Gewürzen aufs Blech, 20 Min. rösten.",
           "Feta drüberbröseln, 10 Min. weiter.", "Couscous mit kochender Brühe übergießen, mit Zitronensaft, Öl und Petersilie mischen, Gemüse drauf."])

rec(id="ofenkartoffeln_quark", t="Ofenkartoffeln & Brokkoli mit Kräuterquark", type="onepot", time="10 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="deutsch", protein="Quark", carb="Kartoffeln", base="Quark", veg=["Brokkoli", "Kartoffeln", "Gurke"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: Kartoffeln in der Pfanne anbraten, Quark kalt dazu.", note="Günstig, eiweißreich, ein Blech.",
    ing=[I("kartoffeln", "800 g", "Kartoffeln", OG), I("tk_brokkoli", "400 g", "TK-Brokkoli", TK), I("quark", "500 g", "Magerquark", KS, all=True),
         I("gurke", "½", "Gurke", OG, all=True, fresh=True), I("dill", "2 EL", "TK-Kräuter", TK), I("leinsamen", "1 EL", "Leinsamen", VS), I("olivenoel", "3 EL"), I("knoblauch", "1 Zehe"), BASIS("Rosmarin, Salz")],
    steps=["Ofen 220 °C. Kartoffeln vierteln, mit Öl, Rosmarin, Salz aufs Blech, 20 Min.", "Gefrorenen Brokkoli dazu, 15 Min. weiter.",
           "Quark mit Wasser glatt rühren, mit geriebener Gurke, Kräutern, Knoblauch, Salz und Leinsamen mischen."])

rec(id="thai_curry_tofu", t="Rotes Thai-Curry mit Tofu, Paprika & Brokkoli", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="thailändisch", protein="Tofu", carb="Reis", base="Kokos", veg=["Paprika", "Brokkoli", "Karotten"], h=["gruen", "huelsen", "rot"],
    serv="3 Portionen", rest="Tag 2: aufwärmen, Limettensaft frisch drüber.", note="Aromatisch, schnell, viel Gemüse.",
    ing=[I("tofu", "1 Packung", "Tofu natur", KS, all=True), I("kokosmilch", "400 ml", "Kokosmilch", VS, all=True), I("currypaste", "2 EL", "Rote Currypaste", VS),
         I("paprika", "1", "Paprika", OG, all=True, fresh=True), I("tk_brokkoli", "300 g", "TK-Brokkoli", TK), I("karotten", "2", "Karotten", OG, all=True),
         I("reis", "200 g"), I("bruehe", "450 ml"), I("ingwer", "1 Stück", "Ingwer", OG), I("knoblauch", "2 Zehen")],
    opt=[I("limette", "1", "Limette", OG), I("koriander", "1 Bund", "Koriander", OG, fresh=True)],
    steps=["Ofen 200 °C. Reis mit 450 ml kochender Brühe abgedeckt 25 Min. backen.",
           "Kokosmilch mit Currypaste, Ingwer, Knoblauch verrühren. Tofu-, Paprika-, Karottenwürfel und Brokkoli auf den Reis, Soße drüber.", "Offen 15 Min. backen, mit Limette servieren."])

rec(id="ofen_minestrone", t="Ofen-Minestrone mit weißen Bohnen & Pesto", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=1,
    cuisine="italienisch", protein="Weiße Bohnen", carb="Nudeln", base="Brühe", veg=["Karotten", "Zucchini", "Lauch", "Tomate"], h=["huelsen", "gruen"],
    serv="3–4 Portionen", rest="Tag 2: aufwärmen, schmeckt noch besser; Pesto frisch drauf.", note="Wärmende Suppe aus einer Form.",
    ing=[I("weisse_bohnen", "1 Dose", "Weiße Bohnen", VS, all=True), I("karotten", "2", "Karotten", OG, all=True), I("zucchini", "1", "Zucchini", OG, all=True, fresh=True),
         I("lauch", "1 Stange", "Lauch", OG, all=True, fresh=True), I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("vollkornnudeln", "100 g", "Suppennudeln/Vollkorn", VS),
         I("pesto", "2 EL", "Pesto", VS), I("bruehe", "800 ml"), I("knoblauch", "2 Zehen"), BASIS("Oregano, Salz")],
    steps=["Ofen 200 °C. Gemüse klein schneiden, mit Bohnen, Knoblauch und passierten Tomaten in eine große Form.",
           "800 ml kochende Brühe dazu, abgedeckt 25 Min. backen.", "Nudeln einrühren, 12–15 Min. weiter. Mit Pesto servieren."])

rec(id="seelachs_kartoffeln", t="Ofen-Seelachs mit Kartoffeln, Karotten & Senf-Dill-Soße", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=2,
    cuisine="norddeutsch", protein="Seelachs", carb="Kartoffeln", base="Senf-Dill", veg=["Kartoffeln", "Karotten", "Erbsen"], h=["fisch", "gruen"],
    serv="2 Portionen", rest="Tag 2: Fisch und Gemüse abgedeckt bei 160 °C erwärmen.", note="Fisch unter der Woche ohne Aufwand.",
    ing=[I("seelachs_tk", "2 Filets", "TK-Seelachsfilets", TK, all=True), I("kartoffeln", "600 g", "Kartoffeln", OG), I("karotten", "3", "Karotten", OG, all=True),
         I("tk_erbsen", "150 g", "TK-Erbsen", TK), I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("senf", "1 EL", "Senf", VS), I("dill", "2 EL", "TK-Dill", TK), I("olivenoel", "2 EL"), BASIS()],
    steps=["Ofen 200 °C. Kartoffeln und Karotten in Scheiben mit Öl und Salz in die Form, 25 Min.",
           "Erbsen dazu, gefrorenen Fisch salzen und drauflegen.", "Kochcreme mit Senf, Dill, Salz verrühren, drübergießen, 15–18 Min. backen."])

rec(id="rote_linsen_dal", t="Rote-Linsen-Dal mit Spinat & Reis", type="onepot", time="10 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="indisch", protein="Rote Linsen", carb="Reis", base="Tomate-Kokos", veg=["Spinat", "Tomate", "Ingwer"], h=["huelsen", "gruen"],
    serv="3 Portionen", rest="Tag 2: mit Wasser verdünnt aufwärmen, Joghurt drauf.", note="Eisen, Eiweiß, sehr günstig.",
    ing=[I("rote_linsen", "200 g", "Rote Linsen", VS), I("tk_spinat", "6 Nocken", "TK-Blattspinat", TK), I("passata", "250 g", "Passierte Tomaten", VS, use=1),
         I("ingwer", "1 Stück", "Ingwer", OG), I("reis", "150 g"), I("bruehe", "900 ml"), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), BASIS("Curry, Kurkuma, Kreuzkümmel")],
    opt=[I("naturjoghurt", "zum Topping", "Naturjoghurt", KS), I("zitrone", "½", "Zitrone", OG)],
    steps=["Ofen 200 °C. Linsen und Reis abspülen, mit Zwiebel, Ingwer, Knoblauch, Gewürzen in die Form.",
           "Passierte Tomaten, gefrorenen Spinat und 900 ml kochende Brühe dazu.", "Abgedeckt 30–35 Min. backen, einmal umrühren."])

rec(id="pilz_risotto", t="Ofen-Risotto mit Champignons, Erbsen & Parmesan", type="onepot", time="10 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="italienisch", protein="Parmesan", carb="Risottoreis", base="Brühe-Käse", veg=["Champignons", "Erbsen", "Zwiebel"], h=["gruen"],
    serv="2–3 Portionen", rest="Tag 2: zu Risotto-Bratlingen formen und anbraten.", note="Risotto ohne Rühren.",
    ing=[I("risottoreis", "250 g", "Risottoreis", VS), I("champignons", "250 g", "Champignons", OG, all=True, fresh=True), I("tk_erbsen", "200 g", "TK-Erbsen", TK),
         I("parmesan", "50 g", "Parmesan/Hartkäse", KS), I("bruehe", "750 ml"), I("butter", "1 EL"), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), BASIS()],
    steps=["Ofen 200 °C. Reis, Pilzscheiben, Zwiebel, Knoblauch in die Form, 750 ml kochende Brühe dazu.",
           "Abgedeckt 25 Min. backen.", "Erbsen, Butter, Parmesan unterrühren, 8–10 Min. offen."])

rec(id="kuerbis_kichererbsen", t="Ofen-Hokkaido mit Kichererbsen, Feta & Walnüssen", type="onepot", time="15 Min. Arbeit · 30 Min. Ofen", cost=2,
    cuisine="mediterran", protein="Kichererbsen & Feta", carb="Kürbis", base="Honig-Senf", veg=["Hokkaido", "Feldsalat", "Zwiebel"], h=["huelsen", "gruen", "orange", "nuesse"],
    serv="2 Portionen", rest="Tag 2: kalt auf Feldsalat als Salat.", note="Saisonal, süß-salzig, mit Nüssen.",
    ing=[I("hokkaido", "1 kleiner", "Hokkaido-Kürbis", OG, all=True), I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("feta", "150 g", "Feta", KS, all=True),
         I("walnuesse", "1 Handvoll", "Walnüsse", VS), I("feldsalat", "100 g", "Feldsalat", OG, all=True, fresh=True), I("senf", "1 TL", "Senf", VS), I("zwiebeln", "1 rote"), I("olivenoel", "3 EL"), BASIS("Rosmarin, Salz, Honig")],
    steps=["Ofen 210 °C. Kürbis entkernen, mit Schale in Spalten, mit Kichererbsen, Zwiebel, Öl, Rosmarin, Salz aufs Blech, 20 Min.",
           "Feta und Walnüsse drüber, 10 Min. weiter.", "Auf Feldsalat mit Honig-Senf-Dressing servieren."])

rec(id="gefuellte_paprika", t="Gefüllte Paprika mit Couscous, Bohnen & Käse", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="mediterran", protein="Kidneybohnen & Käse", carb="Couscous", base="Tomate", veg=["Paprika", "Mais", "Tomate"], h=["huelsen", "rot"],
    serv="2 Portionen", rest="Tag 2: in der Form abgedeckt aufwärmen.", note="Die Paprika ist der Topf.",
    ing=[I("paprika_gross", "4", "Paprika, groß (zum Füllen)", OG, all=True, fresh=True), I("couscous", "120 g", "Couscous", VS), I("kidney", "1 Dose", "Kidneybohnen", VS, use=1),
         I("mais", "1 Dose", "Mais", VS, use=1), I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("zwiebeln", "1"), BASIS("Paprika, Kreuzkümmel, Salz")],
    steps=["Ofen 200 °C. Couscous mit 150 ml kochendem Wasser 5 Min. quellen lassen, mit Bohnen, Mais, Gewürzen mischen.",
           "Paprika halbieren, füllen, in die Form auf die gewürzten passierten Tomaten setzen.", "Abgedeckt 25 Min., Käse drauf, offen 10 Min."])

rec(id="lauch_quiche", t="Lauch-Feta-Quiche mit Feldsalat", type="weekend", time="25 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="französisch", protein="Ei & Feta", carb="Quicheteig", base="Ei-Sahne", veg=["Lauch", "Feldsalat", "Zwiebel"], h=["gruen"],
    serv="4 Stücke", rest="Tag 2: kalt oder 10 Min. bei 160 °C – perfekt zum Mitnehmen.", note="Wochenend-Backen, hält zwei Tage.",
    ing=[I("quicheteig", "1 Rolle", "Quiche-/Mürbeteig", KS, all=True), I("lauch", "2 Stangen", "Lauch", OG, all=True, fresh=True), I("eier", "3", "Eier", KS, use=3),
         I("feta", "150 g", "Feta", KS, all=True), I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("feldsalat", "100 g", "Feldsalat", OG, all=True, fresh=True), I("butter", "1 EL"), BASIS("Muskat, Salz, Pfeffer")],
    steps=["Ofen 190 °C. Teig in die Form, Lauchringe in Butter 5 Min. dünsten, auf dem Teig verteilen.", "Eier mit Kochcreme, Muskat, Salz verquirlen, drübergießen, Feta drüber.",
           "35 Min. backen. Mit Feldsalat servieren."])

rec(id="bratlinge", t="Kichererbsen-Bratlinge mit Joghurt-Dip & Rohkostsalat", type="weekend", time="40 Min.", cost=1,
    cuisine="orientalisch", protein="Kichererbsen", carb="Fladenbrot", base="Joghurt", veg=["Karotten", "Gurke", "Petersilie"], h=["huelsen", "gruen"],
    serv="2 Portionen (8 Bratlinge)", rest="Tag 2: Bratlinge kalt im Wrap mit Dip.", note="Falafel-Art, ohne Frittieren.",
    ing=[I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("haferflocken", "40 g", "Haferflocken", VS), I("eier", "1", "Eier", KS, use=1),
         I("karotten", "2", "Karotten", OG, all=True), I("gurke", "½", "Gurke", OG, all=True, fresh=True), I("naturjoghurt", "200 g", "Naturjoghurt", KS, all=True),
         I("petersilie", "½ Bund", "Petersilie", OG, fresh=True), I("wraps", "2", "Wraps/Fladenbrot", VS), I("olivenoel", "3 EL"), I("knoblauch", "1 Zehe"), BASIS("Kreuzkümmel, Salz")],
    steps=["Kichererbsen mit Haferflocken, Ei, Knoblauch, Petersilie, Kreuzkümmel, Salz grob pürieren/zerdrücken, 8 Bratlinge formen.",
           "In Öl je Seite 3–4 Min. goldbraun braten.", "Karotten raspeln, mit Zitrone/Essig und Öl anmachen. Joghurt mit Gurke und Salz als Dip."])

rec(id="spaetzle_pfanne", t="Ofen-Spätzle mit Rosenkohl, Champignons & Bergkäse", type="onepot", time="10 Min. Arbeit · 25 Min. Ofen", cost=2,
    cuisine="schwäbisch", protein="Käse", carb="Spätzle", base="Sahne", veg=["Rosenkohl", "Champignons", "Zwiebel"], h=["gruen"],
    serv="2–3 Portionen", rest="Tag 2: in der Pfanne knusprig anbraten.", note="Nutzt die eingefrorenen Spätzle.",
    ing=[I("spaetzle", "500 g", "Spätzle", TK, all=True), I("rosenkohl", "300 g", "Rosenkohl", OG, all=True, fresh=True), I("champignons", "200 g", "Champignons", OG, all=True, fresh=True),
         I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("zwiebeln", "1"), BASIS("Muskat, Salz")],
    steps=["Spätzle über Nacht im Kühlschrank auftauen. Ofen 200 °C.", "Rosenkohl halbieren, Pilze in Scheiben, mit Spätzle und Zwiebel in die Form.",
           "Kochcreme mit Muskat, Salz drüber, Käse drauf, 25 Min. backen."], prep="Spätzle heute Abend aus dem Tiefkühler in den Kühlschrank legen.")

rec(id="ofen_ratatouille", t="Ofen-Ratatouille mit weißen Bohnen & Baguette", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=1,
    cuisine="französisch", protein="Weiße Bohnen", carb="Baguette", base="Tomate", veg=["Zucchini", "Paprika", "Aubergine", "Tomate"], h=["huelsen", "gruen", "rot"],
    serv="3 Portionen", rest="Tag 2: kalt mit Feta oder warm mit Ei obendrauf.", note="Viel Gemüse, wenig Aufwand.",
    ing=[I("zucchini", "1", "Zucchini", OG, all=True, fresh=True), I("paprika", "2", "Paprika", OG, all=True, fresh=True), I("aubergine", "1", "Aubergine", OG, all=True, fresh=True),
         I("weisse_bohnen", "1 Dose", "Weiße Bohnen", VS, all=True), I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("baguette", "1", "Baguette (zum Aufbacken)", VS, all=True),
         I("zwiebeln", "1"), I("knoblauch", "3 Zehen"), I("olivenoel", "3 EL"), BASIS("Kräuter der Provence, Salz")],
    steps=["Ofen 200 °C. Gemüse würfeln, mit Zwiebel, Knoblauch, Öl, Kräutern, Salz in die Form, 25 Min.", "Passierte Tomaten und Bohnen unterrühren, 15 Min. weiter.", "Baguette die letzten 8 Min. mit aufbacken."])

# ---------- Erweiterung: Wintergemüse, günstige One-Pots, Abwechslung ----------
rec(id="rotkohl_linsen", t="Ofen-Rotkohl mit Linsen, Apfel, Feta & Walnüssen", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="deutsch", protein="Linsen & Feta", carb="Kartoffeln", base="Balsamico", veg=["Rotkohl", "Apfel", "Zwiebel"], h=["huelsen", "nuesse"],
    serv="3 Portionen", rest="Tag 2: kalt als Salat oder kurz in der Pfanne erwärmen.", note="Winterlich, süß-säuerlich, sehr günstig.",
    ing=[I("rotkohl", "½ Kopf", "Rotkohl", OG, all=True), I("apfel", "2", "Äpfel", OG, all=True), I("linsen_dose", "1 Dose", "Linsen (Dose)", VS, all=True),
         I("kartoffeln", "500 g", "Kartoffeln", OG), I("feta", "150 g", "Feta", KS, all=True), I("walnuesse", "1 Handvoll", "Walnüsse", VS),
         I("essig", "2 EL", "Essig", VS), I("zwiebeln", "1 rote"), I("olivenoel", "3 EL"), BASIS("Zimt, Salz, Pfeffer")],
    steps=["Ofen 210 °C. Rotkohl in dünne Streifen, Kartoffeln in Würfel, Zwiebel in Spalten.", "Mit Öl, Essig, Prise Zimt und Salz mischen, aufs Blech, 25 Min. rösten.",
           "Apfelspalten und abgespülte Linsen untermischen, Feta und Walnüsse drüber, 10 Min. weiter."])

rec(id="pastinaken_suppe", t="Geröstete Pastinaken-Karotten-Suppe mit Ingwer & weißen Bohnen", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="europäisch", protein="Weiße Bohnen", carb="Brot", base="Suppe", veg=["Pastinaken", "Karotten", "Ingwer"], h=["huelsen", "orange"],
    serv="3 Portionen", rest="Tag 2: aufwärmen, mit Kürbiskernen und Joghurt toppen.", note="Rösten gibt Tiefe – Pürierstab genügt.",
    ing=[I("pastinaken", "400 g", "Pastinaken", OG, all=True), I("karotten", "3", "Karotten", OG, all=True), I("weisse_bohnen", "1 Dose", "Weiße Bohnen", VS, all=True),
         I("ingwer", "1 Stück", "Ingwer", OG), I("bruehe", "800 ml"), I("kuerbiskerne", "2 EL", "Kürbiskerne", VS), I("schwarzbrot", "2 Scheiben", "Vollkornbrot", KS),
         I("zwiebeln", "1"), I("olivenoel", "2 EL"), BASIS("Curry, Salz")],
    steps=["Ofen 210 °C. Pastinaken, Karotten, Zwiebel grob würfeln, mit Öl und Curry 30 Min. rösten.", "In einen Topf mit Bohnen, Ingwer und Brühe, 5 Min. köcheln, fein pürieren.",
           "Mit gerösteten Kürbiskernen und Vollkornbrot servieren."])

rec(id="wirsing_gnocchi", t="Wirsing-Gnocchi-Ofen mit Räuchertofu & Karotten", type="onepot", time="15 Min. Arbeit · 25 Min. Ofen", cost=2,
    cuisine="deutsch", protein="Räuchertofu", carb="Gnocchi", base="Sahne", veg=["Wirsing", "Karotten", "Zwiebel"], h=["gruen", "soja"],
    serv="3 Portionen", rest="Tag 2: in der Pfanne anbraten.", note="Rauchig-cremig, Wintergemüse.",
    ing=[I("wirsing", "½ Kopf", "Wirsing", OG, all=True), I("gnocchi", "500 g", "Gnocchi (Kühlregal)", KS, all=True), I("raeuchertofu", "200 g", "Räuchertofu", KS, all=True),
         I("karotten", "2", "Karotten", OG, all=True), I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("kaese", "1 Handvoll", "Geriebener Käse", KS),
         I("zwiebeln", "1"), BASIS("Muskat, Kümmel, Salz")],
    steps=["Ofen 200 °C. Wirsing in Streifen, Karotten in Scheiben, Räuchertofu würfeln.", "Mit Gnocchi und Zwiebel in die Form, Kochcreme mit Muskat, Prise Kümmel, Salz drüber.",
           "Abgedeckt 15 Min., Käse drauf, offen 10 Min."])

rec(id="chili_sin_carne", t="Chili sin Carne aus dem Ofen mit Sojageschnetzeltem & Bulgur", type="onepot", time="15 Min. Arbeit · 45 Min. Ofen", cost=1,
    cuisine="texmex", protein="Soja", carb="Bulgur", base="Tomate-Chili", veg=["Paprika", "Karotten", "Mais"], h=["huelsen", "soja", "rot"],
    serv="3–4 Portionen", rest="Tag 2: schmeckt durchgezogen besser – mit Joghurt.", note="Eiweißreich, günstig, gut zum Vorkochen.",
    ing=[I("soja", "80 g", "Sojageschnetzeltes", VS, all=True), I("kidney", "1 Dose", "Kidneybohnen", VS, use=1), I("passata", "500 g", "Passierte Tomaten", VS, use=1),
         I("bulgur", "150 g", "Bulgur", VS), I("paprika", "1", "Paprika", OG, all=True, fresh=True), I("karotten", "2", "Karotten", OG, all=True),
         I("mais", "1 Dose", "Mais", VS, use=1), I("chili", "2 TL", "Chili-Gewürz", VS), I("tomatenmark", "2 EL", "Tomatenmark", VS), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "600 ml")],
    opt=[I("naturjoghurt", "zum Topping", "Naturjoghurt", KS)],
    steps=["Soja 10 Min. in heißer Brühe einweichen, ausdrücken.", "Ofen 200 °C. Soja, Gemüsewürfel, Bohnen, Mais, Bulgur, Zwiebel, Knoblauch in die Form.",
           "Passierte Tomaten, Tomatenmark, Chili und 600 ml heiße Brühe drüber, abgedeckt 40–45 Min. backen, einmal umrühren."])

rec(id="bulgur_aubergine", t="Türkischer Bulgur-Ofen mit Aubergine, Tomate & Minz-Joghurt", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=1,
    cuisine="türkisch", protein="Joghurt & Feta", carb="Bulgur", base="Joghurt", veg=["Aubergine", "Paprika", "Tomate"], h=["gruen", "rot"],
    serv="3 Portionen", rest="Tag 2: kalt mit Zitrone als Salat.", note="Würzig, frisch, vegetarisch.",
    ing=[I("aubergine", "1", "Aubergine", OG, all=True, fresh=True), I("paprika", "1", "Paprika", OG, all=True, fresh=True), I("bulgur", "200 g", "Bulgur", VS),
         I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("naturjoghurt", "200 g", "Naturjoghurt", KS, all=True), I("feta", "100 g", "Feta", KS, all=True),
         I("petersilie", "½ Bund", "Petersilie/Minze", OG, fresh=True), I("bruehe", "400 ml"), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "3 EL"), BASIS("Paprikapulver, Kreuzkümmel, Minze")],
    steps=["Ofen 210 °C. Aubergine und Paprika würfeln, mit Öl und Gewürzen 15 Min. rösten.", "Bulgur, passierte Tomaten, Zwiebel, Knoblauch, 400 ml heiße Brühe unterrühren, abgedeckt 20 Min.",
           "Feta drüber, 5 Min. offen. Joghurt mit Knoblauch, Minze, Salz als Dip, Kräuter drüber."])

rec(id="haehnchen_blech", t="Hähnchen-Gemüse-Blech mit Kartoffeln, Paprika & Zitronen-Joghurt", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=2,
    cuisine="mediterran", protein="Hähnchen", carb="Kartoffeln", base="Zitrone-Joghurt", veg=["Paprika", "Zucchini", "Zwiebel"], h=["gruen", "rot"],
    serv="2–3 Portionen", rest="Tag 2: Hähnchen in Streifen in einen Wrap mit dem Gemüse.", note="Ein Blech, alles gart zusammen.",
    ing=[I("haehnchen", "400 g", "Hähnchenschenkel oder -brust", KS, all=True, fresh=True), I("kartoffeln", "600 g", "Kartoffeln", OG), I("paprika", "2", "Paprika", OG, all=True, fresh=True),
         I("zucchini", "1", "Zucchini", OG, all=True, fresh=True), I("naturjoghurt", "150 g", "Naturjoghurt", KS, all=True), I("zitrone", "1", "Zitrone", OG, all=True),
         I("zwiebeln", "1 rote"), I("knoblauch", "3 Zehen"), I("olivenoel", "3 EL"), BASIS("Paprika, Oregano, Salz")],
    steps=["Ofen 220 °C. Kartoffeln in Spalten mit Öl, Salz 15 Min. vorbacken.", "Hähnchen, Paprika, Zucchini, Zwiebel mit Öl, Knoblauch, Gewürzen, Zitronenabrieb mischen, dazulegen.",
           "25 Min. backen, bis das Hähnchen durch ist (kein rosa Saft). Joghurt mit Zitronensaft und Salz als Dip."])

rec(id="ofen_frittata", t="Ofen-Frittata mit Spinat, Paprika & Feta", type="onepot", time="10 Min. Arbeit · 25 Min. Ofen", cost=1,
    cuisine="italienisch", protein="Ei", carb="Brot", base="Ei", veg=["Spinat", "Paprika", "Zwiebel"], h=["gruen", "rot"],
    serv="2 Portionen", rest="Tag 2: kalt in Stücken – perfekt zum Mitnehmen.", note="In 35 Min. fertig, eiweißreich.",
    ing=[I("eier", "6", "Eier", KS, use=6), I("tk_spinat", "4 Nocken", "TK-Blattspinat", TK), I("paprika", "1", "Paprika", OG, all=True, fresh=True),
         I("feta", "100 g", "Feta", KS, all=True), I("schwarzbrot", "2–4 Scheiben", "Vollkornbrot", KS), I("zwiebeln", "1"), I("olivenoel", "1 EL"), BASIS("Salz, Pfeffer, Chili")],
    steps=["Ofen 190 °C. Spinat antauen, gut ausdrücken. Paprika und Zwiebel würfeln.", "Eier verquirlen, salzen, Gemüse und Feta unterheben, in eine geölte Form.", "20–25 Min. backen, bis die Mitte gestockt ist. Mit Brot servieren."])

rec(id="gemuese_lasagne", t="Gemüse-Linsen-Lasagne", type="weekend", time="35 Min. Arbeit · 40 Min. Ofen", cost=2,
    cuisine="italienisch", protein="Linsen & Käse", carb="Lasagne", base="Tomate-Béchamel", veg=["Zucchini", "Karotten", "Spinat", "Tomate"], h=["huelsen", "gruen", "vollkorn"],
    serv="4 Portionen", rest="Tag 2–3: Stücke abgedeckt aufwärmen – lässt sich gut einfrieren.", note="Wochenend-Projekt, reicht lange.",
    ing=[I("lasagneplatten", "250 g", "Vollkorn-Lasagneplatten", VS), I("rote_linsen", "150 g", "Rote Linsen", VS), I("passata", "500 g", "Passierte Tomaten", VS, use=1),
         I("zucchini", "1", "Zucchini", OG, all=True, fresh=True), I("karotten", "2", "Karotten", OG, all=True), I("tk_spinat", "4 Nocken", "TK-Blattspinat", TK),
         I("kochcreme", "400 ml", "Kochcreme/Milch für Béchamel", KS, all=True), I("kaese", "100 g", "Geriebener Käse", KS), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "300 ml"), BASIS("Oregano, Muskat")],
    steps=["Zwiebel, Karotten, Zucchini fein würfeln, 5 Min. anbraten, Linsen, passierte Tomaten, Brühe dazu, 15 Min. köcheln.",
           "Ofen 190 °C. Spinat antauen. Kochcreme mit Muskat, Salz würzen (schnelle Béchamel).", "Abwechselnd Soße, Platten, Spinat, Creme schichten, oben Creme und Käse.", "40 Min. backen, 10 Min. ruhen lassen."])

rec(id="gigantes", t="Griechische Ofenbohnen (Gigantes) mit Feta & Brot", type="onepot", time="10 Min. Arbeit · 40 Min. Ofen", cost=1,
    cuisine="griechisch", protein="Weiße Bohnen & Feta", carb="Brot", base="Tomate-Dill", veg=["Tomate", "Karotten", "Petersilie"], h=["huelsen", "gruen"],
    serv="3 Portionen", rest="Tag 2: lauwarm mit Brot – noch besser.", note="Griechischer Klassiker, minimaler Aufwand.",
    ing=[I("weisse_bohnen", "2 Dosen", "Weiße Riesenbohnen", VS, all=True), I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("karotten", "2", "Karotten", OG, all=True),
         I("feta", "150 g", "Feta", KS, all=True), I("dill", "2 EL", "TK-Dill", TK), I("schwarzbrot", "4 Scheiben", "Brot", KS), I("zwiebeln", "1"), I("knoblauch", "3 Zehen"), I("olivenoel", "4 EL"), BASIS("Oregano, Zimt, Salz")],
    steps=["Ofen 190 °C. Zwiebel, Karotten fein würfeln, mit Knoblauch, Öl in die Form.", "Bohnen, passierte Tomaten, Dill, Oregano, Prise Zimt, Salz unterrühren.",
           "35–40 Min. backen, bis es sämig ist. Feta drüberbröseln, mit Brot servieren."])

rec(id="kuerbis_gnocchi", t="Kürbis-Gnocchi aus dem Ofen mit Salbei, Spinat & Parmesan", type="onepot", time="10 Min. Arbeit · 30 Min. Ofen", cost=2,
    cuisine="italienisch", protein="Parmesan", carb="Gnocchi", base="Butter-Salbei", veg=["Hokkaido", "Spinat", "Zwiebel"], h=["gruen", "orange", "nuesse"],
    serv="2–3 Portionen", rest="Tag 2: in der Pfanne knusprig braten.", note="Herbst-Winter-Liebling.",
    ing=[I("hokkaido", "½", "Hokkaido-Kürbis", OG, all=True), I("gnocchi", "500 g", "Gnocchi (Kühlregal)", KS, all=True), I("tk_spinat", "4 Nocken", "TK-Blattspinat", TK),
         I("parmesan", "40 g", "Parmesan/Hartkäse", KS), I("walnuesse", "1 Handvoll", "Walnüsse", VS), I("butter", "2 EL"), I("zwiebeln", "1"), BASIS("Salbei, Salz")],
    steps=["Ofen 210 °C. Kürbis mit Schale würfeln, mit Gnocchi, Zwiebel, Butterflocken, Salbei, Salz in die Form.", "20 Min. backen, Spinat-Nocken dazwischen, 10 Min. weiter.", "Parmesan und Walnüsse drüber."])

rec(id="aloo_gobi", t="Kartoffel-Blumenkohl-Curry (Aloo Gobi) mit Erbsen & Joghurt", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=1,
    cuisine="indisch", protein="Erbsen & Joghurt", carb="Kartoffeln", base="Gewürz-Tomate", veg=["Blumenkohl", "Kartoffeln", "Erbsen", "Tomate"], h=["gruen"],
    serv="3 Portionen", rest="Tag 2: aufwärmen, Joghurt frisch drauf.", note="Würzig geröstet statt gekocht.",
    ing=[I("blumenkohl", "1 Kopf", "Blumenkohl", OG, all=True, fresh=True), I("kartoffeln", "500 g", "Kartoffeln", OG), I("tk_erbsen", "200 g", "TK-Erbsen", TK),
         I("passata", "250 g", "Passierte Tomaten", VS, use=1), I("naturjoghurt", "200 g", "Naturjoghurt", KS, all=True), I("ingwer", "1 Stück", "Ingwer", OG),
         I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "3 EL"), BASIS("Curry, Kurkuma, Kreuzkümmel, Garam Masala")],
    steps=["Ofen 220 °C. Blumenkohlröschen und Kartoffelwürfel mit Öl und Gewürzen 25 Min. rösten.", "Passierte Tomaten mit Ingwer, Knoblauch, Zwiebel verrühren, mit den Erbsen untermischen.",
           "15 Min. weiter backen. Mit Joghurt servieren."])

rec(id="teriyaki_tofu", t="Teriyaki-Tofu-Blech mit Brokkoli, Karotten & Sesamreis", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="japanisch", protein="Tofu", carb="Reis", base="Teriyaki", veg=["Brokkoli", "Karotten", "Frühlingszwiebel"], h=["gruen", "soja", "huelsen"],
    serv="2–3 Portionen", rest="Tag 2: kalt als Bowl mit Gurke.", note="Süß-salzig, knusprig.",
    ing=[I("tofu", "1 Packung", "Tofu natur", KS, all=True), I("tk_brokkoli", "300 g", "TK-Brokkoli", TK), I("karotten", "2", "Karotten", OG, all=True),
         I("sojasauce", "4 EL", "Sojasauce", VS), I("sesam", "1 EL", "Sesam", VS), I("reis", "200 g"), I("bruehe", "450 ml"), I("staerke", "1 EL", "Speisestärke", VS),
         I("ingwer", "1 Stück", "Ingwer", OG), I("knoblauch", "1 Zehe"), I("zucker", "1 EL")],
    steps=["Ofen 200 °C. Reis mit 450 ml kochender Brühe abgedeckt 25 Min. backen.", "Tofu würfeln, mit Stärke mischen, mit Brokkoli und Karotten auf ein Blech, 20 Min. rösten.",
           "Sojasauce, Zucker, Ingwer, Knoblauch, 3 EL Wasser verrühren, über Tofu und Gemüse, 5 Min. weiter. Mit Sesam auf dem Reis."])

rec(id="linseneintopf", t="Schwäbischer Linseneintopf mit Karotten, Kartoffeln & Würstchen", type="onepot", time="15 Min. Arbeit · 50 Min. Ofen", cost=1,
    cuisine="schwäbisch", protein="Linsen & Würstchen", carb="Kartoffeln", base="Essig-Brühe", veg=["Karotten", "Lauch", "Kartoffeln"], h=["huelsen", "gruen"],
    serv="3–4 Portionen", rest="Tag 2–3: wird jeden Tag besser.", note="Hausmannskost, viel Ballaststoff.",
    ing=[I("linsen", "200 g", "Linsen (grün/braun)", VS), I("karotten", "2", "Karotten", OG, all=True), I("lauch", "1 Stange", "Lauch", OG, all=True, fresh=True),
         I("kartoffeln", "400 g", "Kartoffeln", OG), I("wiener", "2–4", "Wiener Würstchen (oder vegan)", KS, all=True), I("essig", "2 EL", "Essig", VS),
         I("bruehe", "1,2 l"), I("zwiebeln", "1"), BASIS("Lorbeer, Majoran, Salz")],
    steps=["Ofen 200 °C (oder Herd). Gemüse würfeln, mit Linsen, Lorbeer, Majoran in einen Bräter.", "1,2 l kochende Brühe dazu, abgedeckt 45 Min. garen.",
           "Würstchen in Scheiben die letzten 10 Min. mitgaren, mit Essig und Salz abschmecken."])

rec(id="fisch_gratin", t="Ofen-Fischgratin mit Spinat, Tomate & Kartoffeln", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=2,
    cuisine="deutsch", protein="Seelachs", carb="Kartoffeln", base="Tomate-Sahne", veg=["Spinat", "Tomate", "Kartoffeln"], h=["fisch", "gruen"],
    serv="2 Portionen", rest="Tag 2: abgedeckt bei 160 °C erwärmen.", note="Wie Schlemmerfilet – nur selbst gemacht.",
    ing=[I("seelachs_tk", "2 Filets", "TK-Seelachsfilets", TK, all=True), I("kartoffeln", "500 g", "Kartoffeln", OG), I("tk_spinat", "6 Nocken", "TK-Blattspinat", TK),
         I("passata", "250 g", "Passierte Tomaten", VS, use=1), I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("knoblauch", "1 Zehe"), BASIS()],
    steps=["Ofen 200 °C. Kartoffeln dünn schneiden, mit Salz in die Form, 20 Min. vorbacken.", "Spinat und gefrorenen Fisch darauf, salzen.",
           "Passierte Tomaten mit Kochcreme, Knoblauch verrühren, drübergießen, Käse drauf, 20 Min. backen."])

rec(id="quinoa_bowl", t="Ofengemüse-Quinoa-Bowl mit Kichererbsen & Hummus", type="onepot", time="15 Min. Arbeit · 30 Min. Ofen", cost=2,
    cuisine="orientalisch", protein="Kichererbsen & Hummus", carb="Quinoa", base="Hummus-Zitrone", veg=["Süßkartoffel", "Brokkoli", "Rotkohl"], h=["huelsen", "gruen", "orange"],
    serv="2 Portionen", rest="Tag 2: kalt als Lunch-Bowl.", note="Bunte Bowl, viel Ballaststoff.",
    ing=[I("quinoa", "150 g", "Quinoa", VS), I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("suesskartoffel", "1", "Süßkartoffel", OG, all=True),
         I("tk_brokkoli", "200 g", "TK-Brokkoli", TK), I("hummus", "1 Becher", "Hummus", KS, all=True), I("zitrone", "1", "Zitrone", OG, all=True), I("olivenoel", "2 EL"), BASIS("Paprika, Kreuzkümmel, Salz")],
    steps=["Ofen 210 °C. Süßkartoffelwürfel und Kichererbsen mit Öl und Gewürzen 15 Min. rösten, Brokkoli dazu, 15 Min. weiter.",
           "Quinoa abspülen, mit doppelter Menge Wasser 15 Min. köcheln.", "In Schalen anrichten, Hummus mit Zitronensaft verdünnt drüber."])

rec(id="vollkorn_pizza", t="Vollkorn-Blechpizza mit Gemüse & Mozzarella", type="weekend", time="30 Min. Arbeit · 20 Min. Ofen", cost=2,
    cuisine="italienisch", protein="Mozzarella", carb="Pizzateig", base="Tomate", veg=["Paprika", "Champignons", "Spinat", "Tomate"], h=["gruen", "rot"],
    serv="2–3 Portionen", rest="Tag 2: kalt oder 5 Min. in der heißen Pfanne – knusprig.", note="Pizzaabend mit viel Gemüse.",
    ing=[I("pizzateig", "1 Rolle", "Pizzateig (Vollkorn, Kühlregal)", KS, all=True), I("passata", "250 g", "Passierte Tomaten", VS, use=1), I("mozzarella", "2 Kugeln", "Mozzarella", KS, all=True),
         I("paprika", "1", "Paprika", OG, all=True, fresh=True), I("champignons", "200 g", "Champignons", OG, all=True, fresh=True), I("tk_spinat", "3 Nocken", "TK-Blattspinat", TK),
         I("olivenoel", "1 EL"), BASIS("Oregano, Salz")],
    steps=["Ofen 230 °C. Teig aufs Blech, passierte Tomaten mit Oregano und Salz drauf.", "Gemüse in Scheiben, angetauten Spinat, Mozzarella verteilen.", "15–20 Min. backen."])

rec(id="lauch_bohnen_gratin", t="Lauch-Bohnen-Gratin mit Zitrone & Parmesan-Bröseln", type="onepot", time="10 Min. Arbeit · 30 Min. Ofen", cost=1,
    cuisine="französisch", protein="Weiße Bohnen", carb="Brot", base="Sahne-Zitrone", veg=["Lauch", "Spinat", "Zitrone"], h=["huelsen", "gruen"],
    serv="2–3 Portionen", rest="Tag 2: aufwärmen, Brot frisch dazu.", note="Cremig, grün, schnell.",
    ing=[I("lauch", "2 Stangen", "Lauch", OG, all=True, fresh=True), I("weisse_bohnen", "1 Dose", "Weiße Bohnen", VS, all=True), I("tk_spinat", "3 Nocken", "TK-Blattspinat", TK),
         I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("parmesan", "30 g", "Parmesan/Hartkäse", KS), I("zitrone", "1", "Zitrone", OG, all=True),
         I("schwarzbrot", "2 Scheiben", "Brot (für Brösel + dazu)", KS), I("knoblauch", "2 Zehen"), BASIS()],
    steps=["Ofen 200 °C. Lauch in Ringe, mit Bohnen, Spinat, Knoblauch in die Form.", "Kochcreme mit Zitronenabrieb, Salz, Pfeffer drüber.",
           "Brot zerbröseln, mit Parmesan drüberstreuen, 25–30 Min. backen. Zitronensaft drüber."])


# ---------- Klassiker statt Bestands-Kombinationen (ersetzen gleichnamige IDs) ----------
def replace(**r):
    for n, old in enumerate(R):
        if old["id"] == r["id"]:
            R[n] = r
            return
    raise KeyError(r["id"])

replace(id="tofu_ofenreis", t="Brokkoli-Reis-Auflauf mit Tofu, Feta & Zitronen-Dill-Sahne", type="onepot", time="15 Min. Arbeit · 50 Min. Ofen", cost=2,
    cuisine="griechisch", protein="Tofu & Feta", carb="Reis", base="Sahne", veg=["Brokkoli", "Erbsen", "Zwiebel"], h=["gruen", "soja", "huelsen"],
    serv="2–3 Portionen", rest="Tag 2: mit 2 EL Wasser abgedeckt erwärmen.", note="Klassischer Gemüse-Reis-Auflauf, frisch durch Zitrone und Dill.",
    ing=[I("reis", "150 g"), I("tofu", "1 Packung", "Tofu natur", KS, all=True), I("brokkoli", "1 Kopf", "Brokkoli", OG, all=True, fresh=True),
         I("tk_erbsen", "150 g", "TK-Erbsen", TK), I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("feta", "100 g", "Feta/Hirtenkäse", KS, all=True),
         I("dill", "2 EL", "TK-Dill", TK), I("zitrone", "½", "Zitrone", OG), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), I("bruehe", "400 ml"), I("olivenoel", "1 EL")],
    steps=["Ofen 200 °C. Reis, Zwiebelwürfel und 400 ml kochende Brühe in die Form, fest abdecken, 25 Min. backen.",
           "Tofu würfeln, mit Öl, Salz, Paprika mischen. Brokkoliröschen und Erbsen unter den Reis, Tofu obenauf.",
           "Kochcreme mit Dill, Zitronenabrieb, Knoblauch, Salz verrühren, drübergießen, Feta drüberbröseln.", "10 Min. abgedeckt, dann 10–15 Min. offen backen."])

replace(id="schupfnudel_auflauf", t="Schupfnudel-Sauerkraut-Pfanne aus dem Ofen mit Würstchen", type="onepot", time="10 Min. Arbeit · 30 Min. Ofen", cost=1,
    cuisine="schwäbisch", protein="Würstchen", carb="Schupfnudeln", base="Sauerkraut", veg=["Sauerkraut", "Zwiebel", "Apfel"], h=["gruen"],
    serv="2–3 Portionen", rest="Tag 2: in der Pfanne knusprig braten.", note="Der schwäbische Klassiker – Sauerkraut bringt Vitamin C und gute Bakterien.",
    ing=[I("schupfnudeln", "500 g", "Schupfnudeln", KS, all=True), I("sauerkraut", "1 Dose/Beutel (500 g)", "Sauerkraut", VS, all=True),
         I("wiener", "1 Packung", "Wiener Würstchen (oder vegan)", KS, all=True), I("apfel", "1", "Apfel", OG, all=True), I("zwiebeln", "1"),
         I("butter", "1 EL"), I("olivenoel", "1 EL"), BASIS("Kümmel, Paprika, Salz")],
    steps=["Ofen 210 °C. Sauerkraut abtropfen, mit Zwiebelstreifen, Apfelwürfeln und Kümmel mischen.",
           "Mit Schupfnudeln und Würstchenscheiben in die Form, Öl und Butterflöckchen drüber.", "25–30 Min. backen, nach 15 Min. umrühren, bis die Schupfnudeln goldbraun sind."])

replace(id="kaesspatzen_brokkoli", t="Kässpatzen mit Röstzwiebeln & Feldsalat", type="onepot", time="10 Min. Arbeit · 20 Min. Ofen", cost=2,
    cuisine="schwäbisch", protein="Käse", carb="Spätzle", base="Käse", veg=["Feldsalat", "Zwiebel"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: in der Pfanne mit etwas Butter aufbraten, Salat frisch.", note="Klassiker – der Salat sorgt für das Grün.",
    ing=[I("kaesspatzen", "1 Packung", "Kässpatzen (Kühlregal)", KS, all=True), I("feldsalat", "150 g", "Feldsalat", OG, all=True, fresh=True),
         I("zwiebeln", "2"), I("butter", "1 EL"), I("essig", "1 EL", "Essig", VS), I("olivenoel", "2 EL")],
    opt=[I("senf", "1 TL", "Senf", VS), I("walnuesse", "1 Handvoll", "Walnüsse", VS)],
    steps=["Ofen 200 °C. Zwiebelringe in Butter goldbraun braten.", "Kässpatzen in die Form, Röstzwiebeln drauf, 15–20 Min. backen.",
           "Feldsalat mit Vinaigrette (Essig, Öl, Salz, Prise Zucker, optional Senf) anmachen."])

replace(id="spaetzle_pfanne", t="Krautspätzle mit Spitzkohl & Röstzwiebeln", type="onepot", time="15 Min. Arbeit · 25 Min. Ofen", cost=1,
    cuisine="schwäbisch", protein="Ei & Käse", carb="Spätzle", base="Butter-Kümmel", veg=["Spitzkohl", "Zwiebel"], h=["gruen"],
    serv="2–3 Portionen", rest="Tag 2: in der Pfanne anbraten.", note="Schwäbisches Arme-Leute-Essen, herrlich einfach.", prep="Spätzle heute Abend aus dem Tiefkühler in den Kühlschrank legen.",
    ing=[I("spaetzle", "500 g", "Spätzle", TK, all=True), I("weisskohl", "½ Kopf", "Spitzkohl/Weißkohl", OG, all=True), I("eier", "2", "Eier", KS, use=2),
         I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("zwiebeln", "2"), I("butter", "2 EL"), BASIS("Kümmel, Salz, Pfeffer")],
    steps=["Ofen 200 °C. Kohl in feine Streifen, mit Zwiebelringen, Butterflöckchen, Kümmel und Salz in der Form 15 Min. backen.",
           "Aufgetaute Spätzle untermischen, Eier verquirlt drübergießen, Käse drauf.", "10 Min. backen, bis alles goldbraun ist."])

replace(id="mex_ofentopf", t="Mexikanischer Reis-Bohnen-Auflauf mit Süßkartoffel & Käse", type="onepot", time="15 Min. Arbeit · 50 Min. Ofen", cost=1,
    cuisine="mexikanisch", protein="Bohnen", carb="Reis", base="Tomate", veg=["Süßkartoffel", "Paprika", "Mais", "Tomate"], h=["huelsen", "rot", "orange"],
    serv="3 Portionen", rest="Tag 2: aufwärmen, Schmand frisch drauf.", note="Günstig, ballaststoffreich, wärmt.",
    ing=[I("suesskartoffel", "1", "Süßkartoffel", OG, all=True), I("paprika", "1", "Paprika", OG, all=True, fresh=True), I("reis", "200 g"),
         I("schwarze_bohnen", "1 Dose", "Schwarze Bohnen", VS, use=1), I("kidney", "1 Dose", "Kidneybohnen", VS, use=1), I("mais", "1 Dose", "Mais", VS, use=1),
         I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("tomatenmark", "2 EL", "Tomatenmark", VS), I("chili", "1–2 TL", "Chili-Gewürz", VS),
         I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("schmand", "1 Becher", "Schmand", KS, all=True), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "500 ml")],
    opt=[I("limette", "1", "Limette", OG), I("koriander", "1 Bund", "Koriander", OG, fresh=True)],
    steps=["Ofen 200 °C. Süßkartoffel und Paprika würfeln, mit Reis, Bohnen, Mais, Zwiebel, Knoblauch in die Form.",
           "Passierte Tomaten, Tomatenmark, Brühe, Chili, Kreuzkümmel, Salz verrühren, dazugießen.",
           "40 Min. abgedeckt backen, umrühren, Käse drüber, 10 Min. offen.", "Mit Schmand, optional Limette und Koriander servieren."])

# ---------- Neue Klassiker ----------
rec(id="feta_pasta", t="Ofen-Feta-Pasta mit Kirschtomaten & Spinat", type="onepot", time="10 Min. Arbeit · 30 Min. Ofen", cost=2,
    cuisine="griechisch", protein="Feta", carb="Nudeln", base="Tomate-Feta", veg=["Kirschtomaten", "Spinat", "Knoblauch"], h=["gruen", "rot"],
    serv="2–3 Portionen", rest="Tag 2: mit einem Schuss Wasser aufwärmen.", note="Der Klassiker aus dem Ofen – Feta schmilzt zur Soße.",
    ing=[I("feta", "200 g", "Feta (Block)", KS, all=True), I("kirschtomaten", "400 g", "Kirschtomaten", OG, all=True, fresh=True), I("tk_spinat", "4 Nocken", "TK-Blattspinat", TK),
         I("vollkornnudeln", "250 g", "Vollkorn-Nudeln", VS), I("knoblauch", "3 Zehen"), I("olivenoel", "4 EL"), BASIS("Oregano, Chili, Salz")],
    steps=["Ofen 200 °C. Feta in die Mitte der Form, Kirschtomaten und Knoblauch drumherum, mit Öl, Oregano, Chili beträufeln, 30 Min. backen.",
           "Nudeln kochen, Spinat die letzten 2 Min. mitkochen.", "Feta und Tomaten zerdrücken, mit Nudeln, Spinat und etwas Nudelwasser mischen."])

rec(id="kartoffel_lauch_suppe", t="Kartoffel-Lauch-Suppe mit Würstchen oder Räuchertofu", type="onepot", time="15 Min. Arbeit · 25 Min. Topf", cost=1,
    cuisine="deutsch", protein="Würstchen/Räuchertofu", carb="Kartoffeln", base="Suppe", veg=["Lauch", "Kartoffeln", "Karotten"], h=["gruen"],
    serv="3–4 Portionen", rest="Tag 2–3: wird jeden Tag besser.", note="Omas Suppe – ein Topf, wenig Arbeit.",
    ing=[I("kartoffeln", "600 g", "Kartoffeln", OG), I("lauch", "2 Stangen", "Lauch", OG, all=True, fresh=True), I("karotten", "2", "Karotten", OG, all=True),
         I("raeuchertofu", "200 g", "Räuchertofu oder Würstchen", KS, all=True), I("kochcreme", "100 ml", "Kochcreme", KS, all=True), I("bruehe", "1 l"), I("butter", "1 EL"), BASIS("Majoran, Muskat, Salz")],
    steps=["Lauch in Ringe, Kartoffeln und Karotten würfeln, in Butter 5 Min. andünsten.", "1 l Brühe dazu, 20 Min. köcheln, die Hälfte pürieren.",
           "Räuchertofu- oder Würstchenwürfel 5 Min. mitziehen lassen, mit Kochcreme, Majoran, Muskat abschmecken."])

rec(id="erbsensuppe", t="Erbseneintopf mit Kartoffeln, Karotten & Würstchen", type="onepot", time="15 Min. Arbeit · 60 Min. Topf", cost=1,
    cuisine="norddeutsch", protein="Erbsen & Würstchen", carb="Kartoffeln", base="Eintopf", veg=["Erbsen", "Karotten", "Lauch"], h=["huelsen", "gruen"],
    serv="4 Portionen", rest="Tag 2–3: aufwärmen, ggf. Wasser dazu – lässt sich einfrieren.", note="Deftiger Klassiker, sehr eiweiß- und ballaststoffreich.",
    ing=[I("schaelerbsen", "250 g", "Getrocknete Schälerbsen", VS), I("kartoffeln", "400 g", "Kartoffeln", OG), I("karotten", "2", "Karotten", OG, all=True),
         I("lauch", "1 Stange", "Lauch", OG, all=True, fresh=True), I("wiener", "4", "Wiener Würstchen (oder vegan)", KS, all=True), I("bruehe", "1,5 l"), I("zwiebeln", "1"), BASIS("Majoran, Lorbeer, Salz")],
    steps=["Schälerbsen abspülen, mit Zwiebel, Lorbeer und 1,5 l Brühe 40 Min. köcheln.", "Kartoffeln, Karotten, Lauch klein schneiden, dazu, 20 Min. weiter.",
           "Würstchen in Scheiben 5 Min. erhitzen, mit Majoran und Salz abschmecken."])

rec(id="kuerbissuppe", t="Kürbissuppe mit Ingwer, Kokos & Kürbiskernen", type="onepot", time="15 Min. Arbeit · 25 Min. Topf", cost=1,
    cuisine="europäisch", protein="Kürbiskerne & Kichererbsen", carb="Brot", base="Kokos", veg=["Hokkaido", "Karotten", "Ingwer"], h=["orange", "huelsen", "nuesse"],
    serv="3 Portionen", rest="Tag 2: aufwärmen, Kerne frisch rösten.", note="Herbst-Winter-Klassiker, Hokkaido muss nicht geschält werden.",
    ing=[I("hokkaido", "1 kleiner", "Hokkaido-Kürbis", OG, all=True), I("karotten", "2", "Karotten", OG, all=True), I("kokosmilch", "400 ml", "Kokosmilch", VS, all=True),
         I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("ingwer", "1 Stück", "Ingwer", OG), I("kuerbiskerne", "2 EL", "Kürbiskerne", VS),
         I("schwarzbrot", "2 Scheiben", "Vollkornbrot", KS), I("bruehe", "600 ml"), I("zwiebeln", "1"), BASIS("Curry, Salz")],
    steps=["Kürbis entkernen, mit Karotten, Zwiebel, Ingwer würfeln, mit Curry kurz anschwitzen.", "Brühe dazu, 20 Min. köcheln, Kokosmilch dazu, fein pürieren.",
           "Kichererbsen mit etwas Öl und Salz in der Pfanne knusprig rösten, mit Kürbiskernen auf die Suppe."])

rec(id="tomatensuppe_bohnen", t="Ofen-Tomatensuppe mit weißen Bohnen & Basilikum", type="onepot", time="10 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="italienisch", protein="Weiße Bohnen", carb="Brot", base="Tomate", veg=["Tomate", "Paprika", "Zwiebel"], h=["huelsen", "rot"],
    serv="3 Portionen", rest="Tag 2: aufwärmen, Brot frisch rösten.", note="Geröstet schmeckt Tomatensuppe viel tiefer.",
    ing=[I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("paprika", "2", "Paprika", OG, all=True, fresh=True), I("weisse_bohnen", "1 Dose", "Weiße Bohnen", VS, all=True),
         I("schwarzbrot", "4 Scheiben", "Brot", KS), I("zwiebeln", "1"), I("knoblauch", "3 Zehen"), I("olivenoel", "3 EL"), I("bruehe", "400 ml"), BASIS("Basilikum, Oregano, Zucker, Salz")],
    opt=[I("parmesan", "zum Bestreuen", "Parmesan/Hartkäse", KS)],
    steps=["Ofen 220 °C. Paprika, Zwiebel, Knoblauch grob schneiden, mit Öl 20 Min. rösten.", "Mit passierten Tomaten, Bohnen (die Hälfte) und Brühe pürieren, aufkochen.",
           "Restliche Bohnen dazu, mit Basilikum, Prise Zucker, Salz abschmecken, mit geröstetem Brot."])

rec(id="haehnchen_curry", t="Hähnchen-Curry mit Paprika, Erbsen & Reis", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=2,
    cuisine="indisch", protein="Hähnchen", carb="Reis", base="Kokos-Curry", veg=["Paprika", "Erbsen", "Zwiebel"], h=["gruen", "rot"],
    serv="3 Portionen", rest="Tag 2: aufwärmen, ggf. Wasser dazu.", note="Mildes Curry, alles in einer Form.",
    ing=[I("haehnchen", "400 g", "Hähnchenbrust", KS, all=True, fresh=True), I("kokosmilch", "400 ml", "Kokosmilch", VS, all=True), I("paprika", "1", "Paprika", OG, all=True, fresh=True),
         I("tk_erbsen", "150 g", "TK-Erbsen", TK), I("reis", "200 g"), I("bruehe", "400 ml"), I("ingwer", "1 Stück", "Ingwer", OG), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), BASIS("Currypulver, Kurkuma, Salz")],
    steps=["Ofen 200 °C. Reis, Zwiebel, Ingwer, Knoblauch, Currypulver und 400 ml kochende Brühe in die Form, abgedeckt 20 Min.",
           "Hähnchenwürfel, Paprika, Erbsen unterheben, Kokosmilch drüber.", "Abgedeckt 15 Min., offen 5 Min., bis das Hähnchen durch ist."])

rec(id="fajitas_blech", t="Hähnchen-Fajitas vom Blech mit Paprika & Joghurt-Dip", type="weekend", time="20 Min. Arbeit · 25 Min. Ofen", cost=2,
    cuisine="texmex", protein="Hähnchen", carb="Wraps", base="Joghurt", veg=["Paprika", "Zwiebel", "Avocado"], h=["rot", "gruen"],
    serv="2 Portionen", rest="Tag 2: Füllung kalt im Wrap mitnehmen.", note="Gemeinsam am Tisch selbst füllen.",
    ing=[I("haehnchen", "400 g", "Hähnchenbrust", KS, all=True, fresh=True), I("paprika", "3", "Paprika (bunt)", OG, all=True, fresh=True), I("wraps", "6", "Wraps", VS),
         I("naturjoghurt", "200 g", "Naturjoghurt", KS, all=True), I("avocado", "1", "Avocado", OG, all=True, fresh=True), I("limette", "1", "Limette", OG, all=True),
         I("zwiebeln", "1 rote"), I("olivenoel", "2 EL"), BASIS("Paprika, Kreuzkümmel, Chili, Salz")],
    steps=["Ofen 220 °C. Hähnchen und Paprika in Streifen, Zwiebel in Spalten, mit Öl und Gewürzen aufs Blech, 20–25 Min.",
           "Avocado mit Limette und Salz zerdrücken, Joghurt mit Salz und Limettenabrieb verrühren.", "Wraps kurz erwärmen, am Tisch füllen."])

rec(id="cannelloni", t="Spinat-Ricotta-Cannelloni in Tomatensoße", type="weekend", time="30 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="italienisch", protein="Ricotta & Käse", carb="Cannelloni", base="Tomate", veg=["Spinat", "Tomate", "Zwiebel"], h=["gruen"],
    serv="3–4 Portionen", rest="Tag 2–3: abgedeckt aufwärmen, lässt sich einfrieren.", note="Wochenend-Klassiker zum Füllen.",
    ing=[I("cannelloni", "250 g", "Cannelloni", VS), I("ricotta", "250 g", "Ricotta", KS, all=True), I("tk_spinat", "8 Nocken", "TK-Blattspinat", TK),
         I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("kaese", "100 g", "Geriebener Käse/Mozzarella", KS), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), BASIS("Muskat, Oregano, Salz")],
    steps=["Spinat auftauen, gut ausdrücken, hacken, mit Ricotta, Muskat, Salz mischen.", "Passierte Tomaten mit Zwiebel, Knoblauch, Oregano würzen, die Hälfte in die Form.",
           "Cannelloni füllen, in die Form legen, restliche Soße und Käse drüber.", "Abgedeckt 25 Min., offen 10 Min. bei 190 °C backen."])

rec(id="gemuese_paella", t="Gemüse-Paella aus dem Ofen mit Erbsen & Paprika", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=2,
    cuisine="spanisch", protein="Kichererbsen", carb="Reis", base="Tomate-Paprika", veg=["Paprika", "Erbsen", "Tomate"], h=["huelsen", "gruen", "rot"],
    serv="3 Portionen", rest="Tag 2: in der Pfanne mit etwas Öl knusprig braten.", note="Spanischer Klassiker ohne Rühren.",
    ing=[I("risottoreis", "250 g", "Paella-/Risottoreis", VS), I("paprika", "2", "Paprika", OG, all=True, fresh=True), I("tk_erbsen", "150 g", "TK-Erbsen", TK),
         I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("passata", "250 g", "Passierte Tomaten", VS, use=1), I("zitrone", "1", "Zitrone", OG, all=True),
         I("bruehe", "700 ml"), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "3 EL"), BASIS("Paprika edelsüß, Kurkuma, Salz")],
    steps=["Ofen 200 °C. Zwiebel, Knoblauch, Paprikastreifen, Reis, Gewürze mit Öl in die Form.", "Passierte Tomaten, Kichererbsen, 700 ml kochende Brühe dazu, abgedeckt 25 Min.",
           "Erbsen drüber, offen 10–15 Min. backen. Mit Zitronenspalten servieren."])

rec(id="pilzrahm_nudeln", t="Champignon-Rahm mit Bandnudeln & Petersilie", type="onepot", time="25 Min. im Topf", cost=1,
    cuisine="deutsch", protein="Käse", carb="Bandnudeln", base="Sahne", veg=["Champignons", "Zwiebel", "Petersilie"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: mit einem Schuss Milch/Wasser aufwärmen.", note="Schnell, cremig, Kindheitsessen.",
    ing=[I("champignons", "400 g", "Champignons", OG, all=True, fresh=True), I("bandnudeln", "250 g", "Bandnudeln (Vollkorn)", VS), I("kochcreme", "200 ml", "Kochcreme", KS, all=True),
         I("petersilie", "½ Bund", "Petersilie", OG, fresh=True), I("parmesan", "30 g", "Parmesan/Hartkäse", KS), I("zwiebeln", "1"), I("butter", "1 EL"), BASIS()],
    steps=["Nudeln kochen.", "Pilze in Scheiben in Butter scharf anbraten, Zwiebel dazu, salzen.", "Kochcreme angießen, 3 Min. köcheln, mit Nudeln, Parmesan, Petersilie mischen."])

rec(id="bauernauflauf", t="Bauernfrühstück-Auflauf mit Kartoffeln, Lauch & Ei", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="deutsch", protein="Ei", carb="Kartoffeln", base="Ei", veg=["Lauch", "Kartoffeln", "Gurke"], h=["gruen"],
    serv="2–3 Portionen", rest="Tag 2: in Stücken in der Pfanne aufbraten.", note="Deftig, günstig, mit Gewürzgurke klassisch.",
    ing=[I("kartoffeln", "700 g", "Kartoffeln (festkochend)", OG), I("eier", "5", "Eier", KS, use=5), I("lauch", "1 Stange", "Lauch", OG, all=True, fresh=True),
         I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("gewuerzgurken", "3", "Gewürzgurken", VS), I("zwiebeln", "1"), I("olivenoel", "2 EL"), BASIS("Majoran, Salz, Pfeffer")],
    steps=["Ofen 210 °C. Kartoffeln in dünnen Scheiben mit Öl und Salz 20 Min. backen.", "Lauch und Zwiebel in Ringen dazu, 5 Min.",
           "Eier mit Majoran, Salz verquirlen, drübergießen, Käse drauf, 10 Min. stocken lassen. Gewürzgurken dazu."])

rec(id="moussaka", t="Linsen-Moussaka mit Aubergine & Kartoffeln", type="weekend", time="40 Min. Arbeit · 40 Min. Ofen", cost=2,
    cuisine="griechisch", protein="Linsen", carb="Kartoffeln", base="Tomate-Béchamel", veg=["Aubergine", "Tomate", "Zwiebel"], h=["huelsen", "gruen"],
    serv="4 Portionen", rest="Tag 2–3: Stücke aufwärmen – schmeckt durchgezogen am besten.", note="Wochenend-Projekt, reicht lange.",
    ing=[I("aubergine", "2", "Aubergine", OG, all=True, fresh=True), I("linsen", "150 g", "Linsen (grün/braun)", VS), I("kartoffeln", "400 g", "Kartoffeln", OG),
         I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("kochcreme", "400 ml", "Kochcreme/Milch", KS, all=True), I("kaese", "80 g", "Geriebener Käse", KS),
         I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "4 EL"), BASIS("Zimt, Oregano, Muskat, Salz")],
    steps=["Ofen 220 °C. Aubergine und Kartoffeln in Scheiben mit Öl 20 Min. rösten.", "Linsen mit Zwiebel, Knoblauch, passierten Tomaten, Zimt, Oregano 25 Min. köcheln.",
           "Schichten: Kartoffeln, Linsensoße, Aubergine. Kochcreme mit Muskat drüber, Käse drauf.", "Bei 190 °C 35–40 Min. backen, 10 Min. ruhen lassen."])

rec(id="fisch_curry", t="Fisch-Curry mit Kokos, Spinat & Reis", type="onepot", time="10 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="thailändisch", protein="Seelachs", carb="Reis", base="Kokos-Curry", veg=["Spinat", "Paprika", "Ingwer"], h=["fisch", "gruen"],
    serv="2–3 Portionen", rest="Tag 2: vorsichtig erwärmen.", note="Günstiger Fisch, mildes Curry.",
    ing=[I("seelachs_tk", "2 Filets", "TK-Seelachsfilets", TK, all=True), I("kokosmilch", "400 ml", "Kokosmilch", VS, all=True), I("tk_spinat", "4 Nocken", "TK-Blattspinat", TK),
         I("paprika", "1", "Paprika", OG, all=True, fresh=True), I("reis", "200 g"), I("currypaste", "1 EL", "Rote Currypaste", VS), I("ingwer", "1 Stück", "Ingwer", OG), I("bruehe", "400 ml"), I("knoblauch", "1 Zehe")],
    opt=[I("limette", "1", "Limette", OG)],
    steps=["Ofen 200 °C. Reis mit 400 ml kochender Brühe abgedeckt 20 Min. backen.", "Kokosmilch mit Currypaste, Ingwer, Knoblauch verrühren. Spinat, Paprikastreifen und gefrorenen Fisch auf den Reis, Soße drüber.",
           "Abgedeckt 15–18 Min., bis der Fisch zerfällt. Mit Limette servieren."])

rec(id="hack_lauch_auflauf", t="Hackfleisch-Lauch-Auflauf mit Kartoffeln", type="onepot", time="20 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="deutsch", protein="Hackfleisch", carb="Kartoffeln", base="Käse-Sahne", veg=["Lauch", "Kartoffeln", "Zwiebel"], h=["gruen"],
    serv="3 Portionen", rest="Tag 2: abgedeckt aufwärmen.", note="Klassischer Familienauflauf (geht auch mit Soja-Hack).",
    ing=[I("hack", "400 g", "Rinderhack (oder Soja-Hack)", KS, all=True, fresh=True), I("lauch", "2 Stangen", "Lauch", OG, all=True, fresh=True), I("kartoffeln", "600 g", "Kartoffeln", OG),
         I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("kaese", "100 g", "Geriebener Käse", KS), I("zwiebeln", "1"), I("olivenoel", "1 EL"), BASIS("Paprika, Muskat, Salz")],
    steps=["Ofen 200 °C. Hack mit Zwiebel krümelig braten, würzen.", "Kartoffeln in dünnen Scheiben, Lauch in Ringen, mit Hack in die Form schichten.",
           "Kochcreme mit Muskat, Salz drüber, Käse drauf, abgedeckt 25 Min., offen 10 Min. backen."])

rec(id="flammkuchen", t="Flammkuchen mit Lauch, Feta & Feldsalat", type="onepot", time="15 Min. Arbeit · 15 Min. Ofen", cost=1,
    cuisine="elsässisch", protein="Feta & Schmand", carb="Flammkuchenteig", base="Schmand", veg=["Lauch", "Zwiebel", "Feldsalat"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: kalt oder 5 Min. in der heißen Pfanne.", note="In 30 Min. fertig, Salat dazu.",
    ing=[I("flammkuchenteig", "1 Rolle", "Flammkuchenteig (Kühlregal)", KS, all=True), I("schmand", "1 Becher", "Schmand/Crème fraîche", KS, all=True),
         I("lauch", "1 Stange", "Lauch", OG, all=True, fresh=True), I("feta", "100 g", "Feta", KS, all=True), I("feldsalat", "100 g", "Feldsalat", OG, all=True, fresh=True),
         I("zwiebeln", "1 rote"), I("olivenoel", "2 EL"), I("essig", "1 EL", "Essig", VS), BASIS("Muskat, Salz")],
    steps=["Ofen 230 °C. Teig aufs Blech, mit gewürztem Schmand bestreichen.", "Lauch und Zwiebel in feinen Ringen, Feta drüber.", "12–15 Min. backen. Feldsalat mit Essig und Öl dazu."])

rec(id="pasta_fagioli", t="Pasta e Fagioli – italienischer Bohnen-Nudel-Eintopf", type="onepot", time="10 Min. Arbeit · 25 Min. Topf", cost=1,
    cuisine="italienisch", protein="Borlotti-/Kidneybohnen", carb="Nudeln", base="Tomate-Brühe", veg=["Karotten", "Sellerie", "Tomate"], h=["huelsen", "orange"],
    serv="3 Portionen", rest="Tag 2: Nudeln ziehen nach – mit Brühe verlängern.", note="Italienisches Arme-Leute-Essen, sehr sättigend.",
    ing=[I("kidney", "1 Dose", "Borlotti- oder Kidneybohnen", VS, use=1), I("vollkornnudeln", "150 g", "Kleine Nudeln", VS), I("passata", "250 g", "Passierte Tomaten", VS, use=1),
         I("karotten", "2", "Karotten", OG, all=True), I("sellerie", "2 Stangen", "Staudensellerie", OG, all=True, fresh=True), I("bruehe", "1 l"), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "2 EL"), BASIS("Rosmarin, Salz")],
    opt=[I("parmesan", "zum Bestreuen", "Parmesan/Hartkäse", KS)],
    steps=["Zwiebel, Karotten, Sellerie, Knoblauch fein würfeln, in Öl 5 Min. andünsten.", "Passierte Tomaten, Bohnen, Rosmarin, Brühe dazu, 10 Min. köcheln, ein Viertel zerdrücken.",
           "Nudeln einrühren, 10 Min. garen, mit Olivenöl und Parmesan servieren."])

rec(id="ofen_gemuese_halloumi", t="Ofengemüse mit Halloumi, Kartoffeln & Kräuterjoghurt", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="mediterran", protein="Halloumi", carb="Kartoffeln", base="Joghurt", veg=["Brokkoli", "Rote Zwiebel", "Karotten"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: kalt als Salat oder kurz aufbacken.", note="Ein Blech, viel Gemüse.",
    ing=[I("halloumi", "250 g", "Halloumi", KS, all=True), I("kartoffeln", "500 g", "Kartoffeln", OG), I("tk_brokkoli", "300 g", "TK-Brokkoli", TK),
         I("karotten", "3", "Karotten", OG, all=True), I("naturjoghurt", "150 g", "Naturjoghurt", KS, all=True), I("dill", "1 EL", "TK-Kräuter", TK),
         I("zwiebeln", "1 rote"), I("olivenoel", "3 EL"), BASIS("Rosmarin, Paprika, Salz")],
    steps=["Ofen 220 °C. Kartoffeln und Karotten in Spalten mit Öl und Gewürzen 20 Min. rösten.", "Brokkoli, Zwiebelspalten und Halloumi-Scheiben dazu, 15 Min. weiter.", "Joghurt mit Kräutern, Salz verrühren, dazu servieren."])


# ---------- Mehr Vielfalt: Spinat, Tomate, Karotte, Paprika nur dort, wo sie zum Gericht gehören ----------
def get(rid):
    return next(r for r in R if r["id"] == rid)
def swap(rid, old_k, new=None, **fields):
    r = get(rid)
    r["ing"] = [x for x in r["ing"] if x["k"] != old_k] if new is None else [new if x["k"] == old_k else x for x in r["ing"]]
    r.update(fields)

swap("feta_pasta", "tk_spinat", I("rucola", "1 Handvoll", "Rucola", OG, all=True, fresh=True),
     t="Ofen-Feta-Pasta mit Kirschtomaten, Basilikum & Rucola", veg=["Kirschtomaten", "Rucola", "Knoblauch"],
     steps=["Ofen 200 °C. Feta in die Mitte der Form, Kirschtomaten und Knoblauch drumherum, mit Öl, Oregano, Chili beträufeln, 30 Min. backen.",
            "Nudeln kochen.", "Feta und Tomaten zerdrücken, mit Nudeln und etwas Nudelwasser mischen, Basilikum und Rucola unterheben."])
swap("vollkorn_pizza", "tk_spinat", I("rucola", "1 Handvoll", "Rucola", OG, all=True, fresh=True), veg=["Champignons", "Zwiebel", "Rucola", "Tomate"])
swap("vollkorn_pizza", "paprika", I("zwiebeln", "1 rote"), steps=["Ofen 230 °C. Teig aufs Blech, passierte Tomaten mit Oregano und Salz drauf.",
     "Champignons und rote Zwiebel in Scheiben, Mozzarella verteilen.", "15–20 Min. backen, Rucola frisch drüber."])
swap("ofen_frittata", "tk_spinat", I("tk_erbsen", "150 g", "TK-Erbsen", TK))
swap("ofen_frittata", "paprika", I("kartoffeln", "300 g", "Kartoffeln (gekocht vom Vortag ideal)", OG),
     t="Spanische Ofen-Tortilla mit Kartoffeln, Erbsen & Feta", cuisine="spanisch", carb="Kartoffeln", veg=["Kartoffeln", "Erbsen", "Zwiebel"], h=["gruen"],
     steps=["Ofen 190 °C. Kartoffeln in dünnen Scheiben mit Zwiebel in Öl 10 Min. weich braten.", "Eier verquirlen, salzen, Kartoffeln, Erbsen und Feta unterheben, in eine geölte Form.",
            "20–25 Min. backen, bis die Mitte gestockt ist. Mit Brot servieren."])
swap("gemuese_lasagne", "tk_spinat", I("champignons", "250 g", "Champignons", OG, all=True, fresh=True), t="Gemüse-Linsen-Lasagne mit Zucchini & Pilzen", veg=["Zucchini", "Champignons", "Karotten", "Tomate"])
get("gemuese_lasagne")["steps"][2] = "Abwechselnd Soße, Platten, Pilzscheiben, Creme schichten, oben Creme und Käse."
get("gemuese_lasagne")["steps"][1] = "Ofen 190 °C. Kochcreme mit Muskat, Salz würzen (schnelle Béchamel)."
swap("kuerbis_gnocchi", "tk_spinat", I("rosenkohl", "250 g", "Rosenkohl", OG, all=True, fresh=True), t="Kürbis-Gnocchi aus dem Ofen mit Salbei, Rosenkohl & Parmesan", veg=["Hokkaido", "Rosenkohl", "Zwiebel"])
get("kuerbis_gnocchi")["steps"][1] = "Rosenkohl halbieren, dazu, 20 Min. backen, einmal wenden."
swap("lauch_bohnen_gratin", "tk_spinat", None, veg=["Lauch", "Petersilie", "Zitrone"])
swap("lauch_bohnen_gratin", "zitrone", I("zitrone", "1", "Zitrone", OG, all=True))
get("lauch_bohnen_gratin")["ing"].append(I("petersilie", "½ Bund", "Petersilie", OG, fresh=True))
get("lauch_bohnen_gratin")["steps"][0] = "Ofen 200 °C. Lauch in Ringe, mit Bohnen und Knoblauch in die Form."
swap("fisch_gratin", "tk_spinat", I("lauch", "1 Stange", "Lauch", OG, all=True, fresh=True))
swap("fisch_gratin", "passata", I("schwarzbrot", "1 Scheibe", "Brot für die Kräuterkruste", KS),
     t="Fischfilet mit Kräuterkruste auf Lauch-Kartoffeln", base="Kräuter-Senf", veg=["Lauch", "Kartoffeln", "Petersilie"],
     steps=["Ofen 200 °C. Kartoffeln dünn schneiden, mit Lauchringen, Salz und Öl in die Form, 20 Min. vorbacken.",
            "Gefrorenen Fisch salzen und drauflegen, Kochcreme drumherum gießen.", "Brot zerbröseln, mit Käse, Petersilie, etwas Butter mischen, auf den Fisch drücken, 20 Min. backen."])
get("fisch_gratin")["ing"].append(I("petersilie", "½ Bund", "Petersilie", OG, fresh=True))
swap("fisch_curry", "tk_spinat", I("zuckerschoten", "150 g", "TK-Zuckerschoten", TK))
swap("fisch_curry", "paprika", I("tk_brokkoli", "200 g", "TK-Brokkoli", TK), veg=["Zuckerschoten", "Brokkoli", "Ingwer"])
get("fisch_curry")["steps"][1] = "Kokosmilch mit Currypaste, Ingwer, Knoblauch verrühren. Zuckerschoten, Brokkoli und gefrorenen Fisch auf den Reis, Soße drüber."
swap("bulgur_aubergine", "passata", I("tomatenmark", "2 EL", "Tomatenmark (oder Paprikamark)", VS), base="Tomatenmark-Joghurt")
get("bulgur_aubergine")["steps"][1] = "Bulgur, 2 EL Tomatenmark, Zwiebel, Knoblauch, 450 ml heiße Brühe unterrühren, abgedeckt 20 Min."
swap("gemuese_paella", "passata", I("tomatenmark", "1 EL", "Tomatenmark", VS))
get("gemuese_paella")["steps"][1] = "1 EL Tomatenmark, Kichererbsen, 750 ml kochende Brühe dazu, abgedeckt 25 Min."
swap("haehnchen_curry", "paprika", I("blumenkohl", "½ Kopf", "Blumenkohl", OG, all=True, fresh=True), t="Hähnchen-Curry mit Blumenkohl, Erbsen & Reis", veg=["Blumenkohl", "Erbsen", "Zwiebel"])
get("haehnchen_curry")["steps"][1] = "Hähnchenwürfel, Blumenkohlröschen, Erbsen unterheben, Kokosmilch drüber."
swap("haehnchen_blech", "paprika", I("fenchel", "1 Knolle", "Fenchel", OG, all=True, fresh=True), t="Zitronen-Hähnchen vom Blech mit Kartoffeln, Fenchel & Zucchini", veg=["Fenchel", "Zucchini", "Zwiebel"])
get("haehnchen_blech")["steps"][1] = "Hähnchen, Fenchelspalten, Zucchini, Zwiebel mit Öl, Knoblauch, Oregano, Zitronenabrieb mischen, dazulegen."
swap("thai_curry_tofu", "karotten", I("zuckerschoten", "150 g", "TK-Zuckerschoten", TK), veg=["Paprika", "Brokkoli", "Zuckerschoten"])
get("thai_curry_tofu")["steps"][1] = "Kokosmilch mit Currypaste, Ingwer, Knoblauch verrühren. Tofu, Paprika, Zuckerschoten und Brokkoli auf den Reis, Soße drüber."
swap("teriyaki_tofu", "karotten", I("pak_choi", "2", "Pak Choi (oder Spitzkohl)", OG, all=True, fresh=True), veg=["Brokkoli", "Pak Choi", "Frühlingszwiebel"])
get("teriyaki_tofu")["steps"][1] = "Tofu würfeln, mit Stärke mischen, mit Brokkoli aufs Blech, 15 Min. rösten, Pak Choi halbiert dazu, 5 Min. weiter."
swap("ofen_gemuese_halloumi", "karotten", I("rote_bete", "3", "Rote Bete (roh)", OG, all=True), t="Ofengemüse mit Halloumi, Roter Bete & Kräuterjoghurt", veg=["Rote Bete", "Brokkoli", "Rote Zwiebel"])
get("ofen_gemuese_halloumi")["steps"][0] = "Ofen 220 °C. Kartoffeln und Rote Bete in Spalten mit Öl und Gewürzen 20 Min. rösten."
swap("bratlinge", "karotten", I("rotkohl", "¼ Kopf", "Rotkohl", OG, all=True), veg=["Rotkohl", "Gurke", "Petersilie"])
get("bratlinge")["steps"][2] = "Rotkohl fein hobeln, mit Essig, Öl, Salz kräftig kneten. Joghurt mit Gurke und Salz als Dip."
swap("wirsing_gnocchi", "karotten", None, veg=["Wirsing", "Zwiebel"])
get("wirsing_gnocchi")["steps"][0] = "Ofen 200 °C. Wirsing in Streifen, Räuchertofu würfeln."
swap("kuerbissuppe", "karotten", None, veg=["Hokkaido", "Ingwer", "Zwiebel"])
get("kuerbissuppe")["steps"][0] = "Kürbis entkernen, mit Zwiebel und Ingwer würfeln, mit Curry kurz anschwitzen."

swap("flammkuchen", "feta", I("speckwuerfel", "100 g", "(Vegane) Speckwürfel", KS, all=True),
     t="Flammkuchen mit Lauch, Zwiebeln & Speckwürfeln", protein="Speck & Schmand")
swap("lauch_quiche", "feta", I("kaese", "100 g", "Bergkäse/Gouda gerieben", KS), t="Lauch-Käse-Quiche mit Feldsalat", protein="Ei & Bergkäse")
get("lauch_quiche")["steps"][1] = "Eier mit Kochcreme, Muskat, Salz verquirlen, drübergießen, Käse drüber."
swap("ofen_frittata", "feta", None, protein="Ei")

get("ofen_frittata").update(t="Spanische Ofen-Tortilla mit Kartoffeln & Erbsen")
get("ofen_frittata")["steps"][1] = "Eier verquirlen, salzen, Kartoffeln und Erbsen unterheben, in eine geölte Form."
get("wirsing_gnocchi").update(t="Wirsing-Gnocchi-Ofen mit Räuchertofu")
get("teriyaki_tofu").update(t="Teriyaki-Tofu-Blech mit Brokkoli, Pak Choi & Sesamreis")
get("fisch_curry").update(t="Fisch-Curry mit Kokos, Zuckerschoten, Brokkoli & Reis")
get("bratlinge").update(t="Kichererbsen-Bratlinge mit Joghurt-Dip & Rotkohl-Salat")

get("flammkuchen")["steps"][1] = "Lauch und Zwiebel in feinen Ringen, Speckwürfel drüber."
get("tofu_ofenreis")["steps"][1] = "Tofu würfeln, mit Öl, Salz, Paprikapulver mischen. Brokkoliröschen und Erbsen unter den Reis, Tofu obenauf."

# Butter nur, wo sie zum Gericht gehört – sonst Öl
for rid in ("schupfnudel_auflauf", "pilzrahm_nudeln", "kartoffel_lauch_suppe", "lauch_quiche"):
    r = get(rid)
    had_oil = any(i["k"] == "olivenoel" for i in r["ing"])
    r["ing"] = [i for i in r["ing"] if i["k"] != "butter"] if had_oil else [I("olivenoel", "1–2 EL") if i["k"] == "butter" else i for i in r["ing"]]
    r["steps"] = [st.replace("Butterflöckchen", "etwas Öl").replace("in Butter", "in Öl").replace("Öl und Butterflöckchen", "Öl") for st in r["steps"]]

# ---------- Inhaltliche Durchsicht: jedes Rezept in sich stimmig ----------
g = get("gnocchi_spinat"); g["ing"] = [I("kaese", "1 Handvoll", "Geriebener Käse (Mozzarella/Gouda)", KS) if i["k"] == "feta" else i for i in g["ing"]]
g["protein"] = "Käse"
g = get("tofu_ofenreis")
g.update(t="Brokkoli-Reis-Auflauf mit Feta, Erbsen & Zitronen-Dill", protein="Feta & Erbsen", h=["gruen", "huelsen"], cuisine="griechisch",
         note="Klassischer Gemüse-Reis-Auflauf, frisch durch Zitrone und Dill.")
g["ing"] = [i for i in g["ing"] if i["k"] != "tofu"]
g["steps"][1] = "Brokkoliröschen und Erbsen unter den Reis heben."
get("schupfnudel_auflauf")["steps"][1] = "Mit Schupfnudeln und Würstchenscheiben in die Form, etwas Öl drüber."
g = get("spaetzle_pfanne")
g["ing"] = [i for i in g["ing"] if i["k"] not in ("eier", "kaese")] + [I("speckwuerfel", "100 g", "(Vegane) Speckwürfel", KS, all=True)]
g.update(protein="Speck", steps=["Spätzle über Nacht im Kühlschrank auftauen. Ofen 200 °C.",
         "Kohl in feine Streifen, mit Zwiebelringen, Speckwürfeln, Butterflöckchen, Kümmel und Salz in der Form 15 Min. backen.",
         "Spätzle untermischen, 10–12 Min. backen, bis sie an den Rändern goldbraun sind. Pfeffern."])
g = get("rotkohl_linsen")
g["ing"] = [I("schwarzbrot", "2–4 Scheiben", "Vollkornbrot", KS) if i["k"] == "kartoffeln" else i for i in g["ing"]]
g.update(t="Warmer Rotkohl-Linsen-Salat mit Apfel, Feta & Walnüssen", carb="Brot",
         steps=["Ofen 210 °C. Rotkohl in dünne Streifen, Zwiebel in Spalten, mit Öl, 1 EL Essig, Prise Zimt und Salz aufs Blech, 20 Min. rösten.",
                "Apfelspalten und abgespülte Linsen untermischen, 10 Min. weiter.", "Mit restlichem Essig und Öl abschmecken, Feta und Walnüsse drüber, mit Brot servieren."])
g = get("kokos_curry")
g["ing"] = [I("reis", "150 g") if i["k"] == "couscous" else i for i in g["ing"]]
g.update(t="Kokos-Kichererbsen-Curry mit Spinat & Ingwer (Chana Saag) mit Reis", carb="Reis")
g["steps"][3] = "Reis nach Packung kochen und dazu servieren."
get("linseneintopf").update(t="Linseneintopf mit Karotten, Kartoffeln & Würstchen", cuisine="deutsch")
g = get("fisch_gratin"); g["ing"].append(I("olivenoel", "1 EL"))
g["steps"][2] = "Brot zerbröseln, mit Käse, Petersilie und etwas Öl mischen, auf den Fisch drücken, 20 Min. backen."
get("kuerbissuppe")["ing"].append(I("olivenoel", "1 EL"))
get("feta_pasta")["ing"].append(I("basilikum", "½ Bund", "Basilikum", OG, all=True, fresh=True))
g = get("bratlinge"); g["ing"].append(I("essig", "1 EL", "Essig", VS))
g["steps"].append("Bratlinge mit Salat und Dip im warmen Fladenbrot servieren.")
g = get("bulgur_aubergine"); g["ing"] = [dict(i, a="450 ml") if i["k"] == "bruehe" else i for i in g["ing"]]
g = get("gemuese_paella"); g["ing"] = [dict(i, a="750 ml") if i["k"] == "bruehe" else i for i in g["ing"]]

# deftig = verarbeitetes Fleisch, viel Käse oder Speck: höchstens eins in vier Gerichten
for rid in ("schupfnudel_auflauf", "kaesspatzen_brokkoli", "spaetzle_pfanne", "flammkuchen", "hack_lauch_auflauf", "erbsensuppe", "linseneintopf", "kartoffel_lauch_suppe", "gnocchi_spinat", "bauernauflauf"):
    get(rid)["h"] = list(dict.fromkeys(get(rid)["h"] + ["deftig"]))

# ---------- Weitere Klassiker (Runde 3): neue Getreide, Fisch, Küchen, seltenere Gemüse ----------
rec(id="lachs_gruene_bohnen", t="Ofenlachs mit Kartoffeln, grünen Bohnen & Zitronen-Dill", type="onepot", time="10 Min. Arbeit · 35 Min. Ofen", cost=3,
    cuisine="skandinavisch", protein="Lachs", carb="Kartoffeln", base="Zitrone-Dill", veg=["Grüne Bohnen", "Kartoffeln", "Zitrone"], h=["fisch", "omega3", "gruen"],
    serv="2 Portionen", rest="Tag 2: Lachs kalt zerpflückt mit den Kartoffeln als Salat.", note="Alles auf einem Blech, Omega-3 ohne Aufwand.",
    ing=[I("lachs_tk", "2 Filets", "TK-Lachsfilets", TK, all=True), I("kartoffeln", "600 g", "Kartoffeln (klein)", OG), I("gruene_bohnen", "300 g", "TK-Brechbohnen/grüne Bohnen", TK),
         I("zitrone", "1", "Zitrone", OG, all=True), I("dill", "2 EL", "TK-Dill", TK), I("olivenoel", "3 EL"), I("knoblauch", "1 Zehe"), BASIS()],
    steps=["Ofen 220 °C. Kartoffeln halbieren, mit 2 EL Öl und Salz aufs Blech, 20 Min.", "Grüne Bohnen dazu, gefrorenen Lachs salzen und auflegen, Zitronenscheiben drauf, 15–18 Min.",
           "Restliches Öl mit Dill, Zitronensaft und Knoblauch verrühren, über Fisch und Gemüse träufeln."])

rec(id="fisch_mediterran", t="Mediterraner Ofenfisch mit Tomaten, Oliven & Kapern auf Kartoffeln", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=2,
    cuisine="mediterran", protein="Seelachs", carb="Kartoffeln", base="Tomate-Oliven", veg=["Tomate", "Oliven", "Zwiebel", "Petersilie"], h=["fisch", "rot"],
    serv="2 Portionen", rest="Tag 2: abgedeckt bei 160 °C erwärmen.", note="Fisch nach Art Livornese – würzig und leicht.",
    ing=[I("seelachs_tk", "2 Filets", "TK-Seelachsfilets", TK, all=True), I("kartoffeln", "500 g", "Kartoffeln", OG), I("tomaten_dose", "1 Dose (400 g)", "Gehackte Tomaten (Dose)", VS, all=True),
         I("oliven", "1 Handvoll", "Schwarze Oliven", VS), I("kapern", "1 EL", "Kapern", VS), I("petersilie", "½ Bund", "Petersilie", OG, fresh=True), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "3 EL"), BASIS("Oregano, Salz, Chili")],
    steps=["Ofen 200 °C. Kartoffeln in dünnen Scheiben mit 2 EL Öl und Salz in die Form, 20 Min.", "Gehackte Tomaten mit Zwiebel, Knoblauch, Oliven, Kapern, Oregano mischen, über die Kartoffeln.",
           "Gefrorenen Fisch salzen und hineinlegen, 18–20 Min. backen, Petersilie drüber."])

rec(id="brokkoli_pesto_pasta", t="Vollkorn-Spaghetti mit Brokkoli-Walnuss-Pesto", type="onepot", time="25 Min. im Topf", cost=1,
    cuisine="italienisch", protein="Walnüsse & Parmesan", carb="Spaghetti", base="Pesto", veg=["Brokkoli", "Knoblauch", "Zitrone"], h=["gruen", "nuesse", "vollkorn"],
    serv="2 Portionen", rest="Tag 2: kalt als Nudelsalat oder mit Wasser aufwärmen.", note="Der Brokkoli wird mitgekocht und zum Pesto püriert.",
    ing=[I("spaghetti", "250 g", "Vollkorn-Spaghetti", VS), I("tk_brokkoli", "400 g", "TK-Brokkoli", TK), I("walnuesse", "40 g", "Walnüsse", VS), I("parmesan", "40 g", "Parmesan/Hartkäse", KS),
         I("zitrone", "½", "Zitrone", OG), I("knoblauch", "1 Zehe"), I("olivenoel", "4 EL"), BASIS()],
    steps=["Spaghetti in Salzwasser kochen, Brokkoli die letzten 5 Min. mitkochen.", "Ein Drittel vom Brokkoli mit Walnüssen, Parmesan, Knoblauch, Zitronensaft, Öl und etwas Nudelwasser pürieren.",
           "Pesto mit Nudeln und restlichem Brokkoli mischen, pfeffern."])

rec(id="shepherds_pie", t="Linsen-Shepherd's-Pie mit Süßkartoffel-Haube", type="weekend", time="35 Min. Arbeit · 30 Min. Ofen", cost=1,
    cuisine="britisch", protein="Linsen", carb="Süßkartoffel", base="Bratensoße", veg=["Süßkartoffel", "Erbsen", "Pilze", "Zwiebel"], h=["huelsen", "gruen", "orange"],
    serv="4 Portionen", rest="Tag 2–3: Stücke aufwärmen – lässt sich einfrieren.", note="Britischer Klassiker, vegetarisch und herzhaft.",
    ing=[I("linsen", "200 g", "Linsen (grün/braun)", VS), I("suesskartoffel", "2", "Süßkartoffeln", OG, all=True), I("tk_erbsen", "150 g", "TK-Erbsen", TK),
         I("champignons", "200 g", "Champignons", OG, all=True, fresh=True), I("tomatenmark", "2 EL", "Tomatenmark", VS), I("sojasauce", "2 EL", "Sojasauce", VS),
         I("bruehe", "500 ml"), I("butter", "1 EL"), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), BASIS("Thymian, Salz, Pfeffer")],
    steps=["Süßkartoffeln schälen, würfeln, 15 Min. kochen, mit Butter und Salz stampfen.", "Zwiebel, Pilze anbraten, Tomatenmark, Linsen, Thymian, Sojasauce, Brühe dazu, 25 Min. köcheln, Erbsen unterrühren.",
           "Ofen 200 °C. Linsen in die Form, Püree drauf, mit der Gabel Rillen ziehen, 25–30 Min. backen."])

rec(id="erdnuss_nudeln", t="Erdnuss-Nudeln mit Tofu, Spitzkohl & Zuckerschoten", type="onepot", time="25 Min. Pfanne", cost=2,
    cuisine="asiatisch", protein="Tofu & Erdnüsse", carb="Vollkornnudeln", base="Erdnuss", veg=["Spitzkohl", "Zuckerschoten", "Frühlingszwiebel"], h=["gruen", "soja", "nuesse", "huelsen"],
    serv="2 Portionen", rest="Tag 2: kalt als Nudelsalat mit Limette – sehr gut.", note="Cremige Soße ohne Sahne, viel Gemüse.",
    ing=[I("tofu", "1 Packung", "Tofu natur", KS, all=True), I("vollkornnudeln", "200 g", "Vollkorn- oder Mie-Nudeln", VS), I("erdnussmus", "3 EL", "Erdnussmus", VS),
         I("weisskohl", "¼ Kopf", "Spitzkohl", OG, all=True), I("zuckerschoten", "150 g", "TK-Zuckerschoten", TK), I("sojasauce", "3 EL", "Sojasauce", VS),
         I("limette", "1", "Limette", OG, all=True), I("ingwer", "1 Stück", "Ingwer", OG), I("knoblauch", "1 Zehe"), I("olivenoel", "1 EL")],
    steps=["Nudeln kochen. Tofu würfeln und in Öl goldbraun braten.", "Spitzkohl in Streifen und Zuckerschoten 3 Min. mitbraten.",
           "Erdnussmus, Sojasauce, Limettensaft, Ingwer, Knoblauch und 6 EL Nudelwasser verrühren, alles mischen."])

rec(id="gefuellte_suesskartoffel", t="Gefüllte Ofen-Süßkartoffeln mit schwarzen Bohnen & Joghurt", type="onepot", time="10 Min. Arbeit · 45 Min. Ofen", cost=1,
    cuisine="mexikanisch", protein="Schwarze Bohnen", carb="Süßkartoffel", base="Joghurt-Limette", veg=["Süßkartoffel", "Mais", "Frühlingszwiebel"], h=["huelsen", "orange"],
    serv="2 Portionen", rest="Tag 2: aufwärmen, Joghurt frisch drauf.", note="Die Süßkartoffel ist der Teller.",
    ing=[I("suesskartoffel", "2", "Süßkartoffeln", OG, all=True), I("schwarze_bohnen", "1 Dose", "Schwarze Bohnen", VS, use=1), I("mais", "1 Dose", "Mais", VS, use=1),
         I("naturjoghurt", "150 g", "Naturjoghurt", KS, all=True), I("limette", "1", "Limette", OG, all=True), I("chili", "1 TL", "Chili-Gewürz", VS), I("olivenoel", "1 EL"), BASIS("Kreuzkümmel, Salz")],
    steps=["Ofen 200 °C. Süßkartoffeln mit Gabel einstechen, 40–45 Min. backen, bis sie weich sind.", "Bohnen und Mais mit Öl, Chili, Kreuzkümmel und Salz die letzten 10 Min. in einer Form mitwärmen.",
           "Süßkartoffeln aufschneiden, füllen, mit Limetten-Joghurt servieren."])

rec(id="rote_bete_risotto", t="Rote-Bete-Risotto aus dem Ofen mit Ziegenkäse & Walnüssen", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="italienisch", protein="Ziegenkäse & Walnüsse", carb="Risottoreis", base="Brühe-Käse", veg=["Rote Bete", "Zwiebel", "Rucola"], h=["gruen", "nuesse"],
    serv="2–3 Portionen", rest="Tag 2: in der Pfanne zu knusprigen Risotto-Talern braten.", note="Leuchtend pink, erdig, winterlich.",
    ing=[I("risottoreis", "250 g", "Risottoreis", VS), I("rote_bete", "3 (roh oder vorgegart)", "Rote Bete", OG, all=True), I("ziegenkaese", "100 g", "Ziegenfrischkäse", KS, all=True),
         I("walnuesse", "1 Handvoll", "Walnüsse", VS), I("rucola", "1 Handvoll", "Rucola", OG, all=True, fresh=True), I("bruehe", "750 ml"), I("zwiebeln", "1"), BASIS("Thymian, Salz")],
    steps=["Ofen 200 °C. Rote Bete fein reiben, mit Reis, Zwiebel, Thymian in die Form, 750 ml kochende Brühe dazu.", "Abgedeckt 30 Min. backen, umrühren.",
           "Ziegenkäse in Flöckchen drauf, Walnüsse und Rucola drüber."])

rec(id="taboule", t="Taboulé mit Kichererbsen, Gurke & viel Petersilie", type="onepot", time="20 Min., ohne Herd außer Wasserkocher", cost=1,
    cuisine="libanesisch", protein="Kichererbsen", carb="Bulgur", base="Zitrone-Öl", veg=["Petersilie", "Gurke", "Tomate", "Minze"], h=["huelsen", "gruen"],
    serv="3 Portionen", rest="Tag 2–3: zieht durch und wird besser – ideal zum Mitnehmen.", note="Frisch, kein Ofen, hält sich gut.",
    ing=[I("bulgur", "150 g", "Bulgur", VS), I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("petersilie", "2 Bund", "Petersilie", OG, all=True, fresh=True),
         I("gurke", "1", "Gurke", OG, all=True, fresh=True), I("kirschtomaten", "250 g", "Tomaten/Kirschtomaten", OG, all=True, fresh=True), I("minze", "½ Bund", "Minze (frisch oder TK)", OG, fresh=True),
         I("zitrone", "2", "Zitronen", OG, all=True), I("olivenoel", "4 EL"), BASIS("Salz, Pfeffer, Piment")],
    steps=["Bulgur mit 200 ml kochendem Wasser übergießen, 15 Min. quellen lassen.", "Petersilie und Minze fein hacken, Gurke und Tomaten würfeln, Kichererbsen abspülen.",
           "Alles mit Zitronensaft, Öl, Salz und Pfeffer mischen, 10 Min. ziehen lassen."])

rec(id="bohneneintopf", t="Grüner Bohneneintopf mit Kartoffeln & Bohnenkraut", type="onepot", time="15 Min. Arbeit · 30 Min. Topf", cost=1,
    cuisine="deutsch", protein="Bohnen & Räuchertofu", carb="Kartoffeln", base="Eintopf", veg=["Grüne Bohnen", "Kartoffeln", "Zwiebel"], h=["gruen", "huelsen"],
    serv="3–4 Portionen", rest="Tag 2–3: aufwärmen – schmeckt am zweiten Tag am besten.", note="Omas Bohneneintopf, vegetarisch mit Räuchertofu.",
    ing=[I("gruene_bohnen", "500 g", "TK-Brechbohnen/grüne Bohnen", TK), I("kartoffeln", "500 g", "Kartoffeln", OG), I("raeuchertofu", "200 g", "Räuchertofu (oder Würstchen)", KS, all=True),
         I("weisse_bohnen", "1 Dose", "Weiße Bohnen", VS, all=True), I("bruehe", "1 l"), I("zwiebeln", "1"), I("olivenoel", "1 EL"), BASIS("Bohnenkraut, Salz, Pfeffer")],
    steps=["Zwiebel und Räuchertofu-Würfel in Öl anbraten.", "Kartoffelwürfel, grüne Bohnen, Bohnenkraut und 1 l Brühe dazu, 20 Min. köcheln.", "Weiße Bohnen dazu, 5 Min. ziehen lassen, abschmecken."])

rec(id="polenta_pilze", t="Ofen-Polenta mit Pilzragout & Parmesan", type="onepot", time="15 Min. Arbeit · 30 Min. Ofen", cost=1,
    cuisine="italienisch", protein="Parmesan", carb="Polenta", base="Tomate-Pilze", veg=["Champignons", "Tomate", "Rucola"], h=["gruen"],
    serv="2–3 Portionen", rest="Tag 2: Polenta in Scheiben in der Pfanne knusprig braten.", note="Polenta gart im Ofen ohne Rühren.",
    ing=[I("polenta", "200 g", "Polenta (Maisgrieß)", VS), I("champignons", "400 g", "Champignons", OG, all=True, fresh=True), I("tomaten_dose", "1 Dose (400 g)", "Gehackte Tomaten (Dose)", VS, all=True),
         I("parmesan", "40 g", "Parmesan/Hartkäse", KS), I("rucola", "1 Handvoll", "Rucola", OG, all=True, fresh=True), I("bruehe", "800 ml"), I("butter", "1 EL"), I("knoblauch", "2 Zehen"), I("olivenoel", "2 EL"), BASIS("Thymian, Salz")],
    steps=["Ofen 200 °C. Polenta mit 800 ml kochender Brühe und Butter in die Form rühren, abgedeckt 25 Min. backen.",
           "Pilze in Öl scharf anbraten, Knoblauch, Thymian und gehackte Tomaten dazu, 10 Min. köcheln.", "Polenta mit Parmesan glatt rühren, Ragout darauf, Rucola drüber."])

rec(id="graupen_risotto", t="Graupen-Risotto mit Wirsing & Bergkäse", type="onepot", time="10 Min. Arbeit · 45 Min. Ofen", cost=1,
    cuisine="deutsch", protein="Bergkäse", carb="Graupen", base="Brühe-Käse", veg=["Wirsing", "Lauch", "Zwiebel"], h=["gruen", "vollkorn"],
    serv="3 Portionen", rest="Tag 2: mit etwas Brühe aufwärmen.", note="Heimisches Getreide statt Reis, nussig und sättigend.",
    ing=[I("graupen", "200 g", "Perlgraupen", VS), I("weisskohl", "¼ Kopf", "Wirsing/Spitzkohl", OG, all=True), I("lauch", "1 Stange", "Lauch", OG, all=True, fresh=True),
         I("kaese", "60 g", "Bergkäse/geriebener Käse", KS), I("bruehe", "900 ml"), I("zwiebeln", "1"), I("butter", "1 EL"), BASIS("Muskat, Salz")],
    steps=["Ofen 200 °C. Graupen, Zwiebel und Lauch in die Form, 900 ml kochende Brühe dazu, abgedeckt 30 Min.", "Kohl in feinen Streifen unterrühren, abgedeckt 15 Min. weiter.", "Butter und Käse unterrühren, mit Muskat abschmecken."])

rec(id="hirse_auflauf", t="Hirse-Gemüse-Auflauf mit Zucchini, Lauch & Käse", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="europäisch", protein="Ei & Käse", carb="Hirse", base="Ei-Käse", veg=["Zucchini", "Lauch", "Petersilie"], h=["gruen", "vollkorn"],
    serv="3 Portionen", rest="Tag 2: in Stücken kalt oder aufgewärmt.", note="Hirse liefert Eisen und Magnesium.",
    ing=[I("hirse", "200 g", "Hirse", VS), I("zucchini", "1", "Zucchini", OG, all=True, fresh=True), I("lauch", "1 Stange", "Lauch", OG, all=True, fresh=True),
         I("eier", "2", "Eier", KS, use=2), I("kaese", "80 g", "Geriebener Käse", KS), I("petersilie", "½ Bund", "Petersilie", OG, fresh=True), I("bruehe", "450 ml"), BASIS("Muskat, Salz")],
    steps=["Ofen 200 °C. Hirse heiß abspülen, mit 450 ml kochender Brühe, Lauchringen und Zucchiniwürfeln in die Form, abgedeckt 20 Min.",
           "Eier mit Petersilie, Muskat, Salz verquirlen, unterrühren.", "Käse drüber, offen 15 Min. backen."])

rec(id="blumenkohl_tahini", t="Ofen-Blumenkohl mit Tahini-Zitronen-Soße & Kichererbsen", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="orientalisch", protein="Kichererbsen & Tahini", carb="Fladenbrot", base="Tahini", veg=["Blumenkohl", "Petersilie", "Zwiebel"], h=["huelsen", "gruen"],
    serv="2 Portionen", rest="Tag 2: kalt als Salat mit Zitrone.", note="Geröstet wird Blumenkohl nussig-süß.",
    ing=[I("blumenkohl", "1 Kopf", "Blumenkohl", OG, all=True, fresh=True), I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("tahin", "3 EL", "Tahin (Sesammus)", VS),
         I("zitrone", "1", "Zitrone", OG, all=True), I("petersilie", "½ Bund", "Petersilie", OG, fresh=True), I("wraps", "2", "Fladenbrot/Wraps", VS), I("zwiebeln", "1 rote"), I("olivenoel", "3 EL"), BASIS("Kreuzkümmel, Paprika, Salz")],
    steps=["Ofen 220 °C. Blumenkohl in Röschen, mit Kichererbsen, Zwiebel, Öl und Gewürzen aufs Blech, 30–35 Min. rösten.",
           "Tahin mit Zitronensaft, Salz und 4–5 EL Wasser cremig rühren.", "Soße drüber, Petersilie drauf, mit warmem Fladenbrot."])

rec(id="gyros_pita", t="Hähnchen-Gyros vom Blech mit Tzatziki, Rotkohl & Pita", type="onepot", time="20 Min. Arbeit · 25 Min. Ofen", cost=2,
    cuisine="griechisch", protein="Hähnchen", carb="Fladenbrot", base="Tzatziki", veg=["Rotkohl", "Gurke", "Zwiebel"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: Fleisch kalt in Pita, Tzatziki frisch.", note="Gyros-Gewürz macht's – ohne Fritteuse.",
    ing=[I("haehnchen", "400 g", "Hähnchenbrust/-schenkel", KS, all=True, fresh=True), I("naturjoghurt", "250 g", "Naturjoghurt (griechisch)", KS, all=True),
         I("gurke", "½", "Gurke", OG, all=True, fresh=True), I("rotkohl", "¼ Kopf", "Rotkohl", OG, all=True), I("wraps", "4", "Pita/Fladenbrot", VS),
         I("zwiebeln", "1 rote"), I("knoblauch", "2 Zehen"), I("essig", "1 EL", "Essig", VS), I("olivenoel", "2 EL"), BASIS("Gyros-Gewürz oder Oregano, Paprika, Kreuzkümmel, Salz")],
    steps=["Ofen 220 °C. Hähnchen in Streifen mit Öl und Gewürzen und Zwiebelspalten aufs Blech, 20–25 Min., bis durch.",
           "Tzatziki: Joghurt mit geriebener, ausgedrückter Gurke, Knoblauch, Salz.", "Rotkohl fein hobeln, mit Essig und Salz kneten. Pita warm machen, füllen."])

rec(id="miso_suppe", t="Miso-Nudelsuppe mit Tofu, Pilzen & Pak Choi", type="onepot", time="20 Min. Topf", cost=2,
    cuisine="japanisch", protein="Tofu", carb="Udon-Nudeln", base="Miso", veg=["Pak Choi", "Champignons", "Frühlingszwiebel"], h=["gruen", "soja", "huelsen"],
    serv="2 Portionen", rest="Tag 2: Brühe getrennt aufwärmen, Nudeln erst dann dazu.", note="Wärmend, leicht, in 20 Minuten.",
    ing=[I("tofu", "1 Packung", "Tofu natur", KS, all=True), I("udon", "2 Packungen", "Udon-Nudeln", VS), I("miso", "2 EL", "Miso-Paste", KS),
         I("pak_choi", "2", "Pak Choi", OG, all=True, fresh=True), I("champignons", "150 g", "Champignons", OG, all=True, fresh=True), I("sojasauce", "1 EL", "Sojasauce", VS),
         I("ingwer", "1 Stück", "Ingwer", OG), I("bruehe", "1 l"), I("sesam", "1 TL", "Sesam", VS)],
    steps=["Brühe mit Ingwerscheiben aufkochen, Pilze und Tofuwürfel 5 Min. darin ziehen lassen.", "Pak Choi und Nudeln dazu, 3 Min. garen.", "Topf vom Herd, Miso und Sojasauce einrühren (nicht mehr kochen), mit Sesam servieren."])


# ---------- Weitere Klassiker (Runde 4): Winterküche, Türkei, Korea, Indien, Ungarn, Süddeutschland ----------
rec(id="gruenkohl_kartoffeln", t="Grünkohl-Topf mit Kartoffeln, Senf & Würstchen", type="onepot", time="15 Min. Arbeit · 35 Min. Topf", cost=1,
    cuisine="norddeutsch", protein="Würstchen", carb="Kartoffeln", base="Brühe-Senf", veg=["Grünkohl", "Zwiebel"], h=["gruen", "deftig"],
    serv="3 Portionen", rest="Tag 2: schmeckt aufgewärmt noch besser – mit einem Schuss Brühe.", note="Der Winterklassiker, mit TK-Grünkohl ohne Putzen.",
    ing=[I("gruenkohl", "450 g", "TK-Grünkohl", TK, all=True), I("kartoffeln", "600 g", "Kartoffeln", OG), I("wiener", "1 Packung", "Wiener Würstchen (oder vegan)", KS, all=True),
         I("senf", "2 TL", "Senf", VS), I("zwiebeln", "2"), I("bruehe", "400 ml"), I("olivenoel", "1 EL"), BASIS("Piment oder Muskat, Salz, Pfeffer")],
    steps=["Zwiebeln würfeln, im großen Topf in Öl glasig dünsten.", "Gefrorenen Grünkohl, Brühe und Gewürze dazu, zugedeckt 15 Min. köcheln.",
           "Kartoffeln in 2-cm-Würfeln dazu, 15–20 Min. weich garen.", "Würstchen in Scheiben 5 Min. mitziehen lassen, mit Senf abschmecken."])

rec(id="mercimek_koefte", t="Mercimek Köftesi – türkische Linsen-Bulgur-Bällchen mit Gurke & Salat", type="onepot", time="30 Min., ein Topf", cost=1,
    cuisine="türkisch", protein="Rote Linsen", carb="Bulgur", base="Tomatenmark-Zitrone", veg=["Gurke", "Petersilie", "Zwiebel"], h=["huelsen", "gruen", "vollkorn"],
    serv="3 Portionen", rest="Tag 2: kalt aus dem Kühlschrank – so werden sie auch serviert.", note="Türkischer Alltagsklassiker: viel Eiweiß, wenig Geld, ohne Backofen.",
    ing=[I("rote_linsen", "200 g", "Rote Linsen", VS), I("bulgur", "150 g", "Bulgur", VS), I("tomatenmark", "2 EL", "Tomatenmark", VS),
         I("petersilie", "1 Bund", "Petersilie", OG, all=True, fresh=True), I("gurke", "1", "Gurke", OG, all=True, fresh=True), I("zitrone", "1", "Zitrone", OG, all=True),
         I("zwiebeln", "1"), I("olivenoel", "3 EL"), BASIS("Kreuzkümmel, Paprika edelsüß, Chiliflocken, Salz")],
    opt=[I("feldsalat", "1 Handvoll", "Salat (z. B. Feldsalat)", OG)],
    steps=["Linsen mit 500 ml Wasser 15 Min. weich kochen, bis das Wasser fast weg ist.", "Herd aus, Bulgur unterrühren, Deckel drauf, 15 Min. quellen lassen.",
           "Zwiebel fein würfeln, in Öl mit Tomatenmark und Gewürzen 3 Min. anrösten, mit gehackter Petersilie und Zitronensaft unter die Masse kneten.",
           "Mit nassen Händen längliche Bällchen formen. Mit Gurkenscheiben, Zitrone und Salat essen."])

rec(id="pasta_norma", t="Pasta alla Norma aus dem Ofen – Aubergine, Tomate & Ricotta", type="onepot", time="15 Min. Arbeit · 30 Min. Ofen", cost=2,
    cuisine="italienisch", protein="Ricotta", carb="Vollkorn-Penne", base="Tomate", veg=["Aubergine", "Tomate", "Basilikum"], h=["vollkorn", "rot"],
    serv="3 Portionen", rest="Tag 2: kalt oder mit einem Schuss Wasser erwärmt.", note="Siziliens Klassiker – die Aubergine wird im Ofen cremig.",
    ing=[I("aubergine", "2", "Aubergine", OG, all=True, fresh=True), I("vollkornnudeln", "250 g", "Vollkorn-Penne", VS), I("passata", "500 g", "Passierte Tomaten", VS, use=1),
         I("ricotta", "200 g", "Ricotta", KS, all=True), I("basilikum", "1 Topf", "Basilikum", OG, all=True, fresh=True), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"),
         I("olivenoel", "3 EL"), BASIS("Oregano, Chili, Salz")],
    opt=[I("parmesan", "1 Handvoll", "Parmesan/Hartkäse", KS)],
    steps=["Ofen 220 °C. Auberginen würfeln, mit Öl und Salz aufs Blech, 15 Min. rösten.", "Rohe Nudeln, Passata, 400 ml Wasser, Zwiebel, Knoblauch und Gewürze in die Form, Aubergine unterheben.",
           "Abgedeckt 20 Min. backen, umrühren, Ricotta in Klecksen drauf, 10 Min. offen backen.", "Mit frischem Basilikum servieren."])

rec(id="frikassee", t="Hühnerfrikassee mit Erbsen, Karotten, Champignons & Reis", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="deutsch", protein="Hähnchen", carb="Reis", base="Sahne-Zitrone", veg=["Erbsen", "Karotte", "Champignons"], h=["gruen"],
    serv="3 Portionen", rest="Tag 2: mit etwas Wasser abgedeckt erwärmen.", note="Omas Frikassee – als Ofenreis ohne Mehlschwitze.",
    ing=[I("haehnchen", "400 g", "Hähnchenbrust/-schenkel", KS, all=True, fresh=True), I("reis", "200 g"), I("karotten", "2", "Karotten", OG, all=True),
         I("champignons", "200 g", "Champignons", OG, all=True, fresh=True), I("tk_erbsen", "150 g", "TK-Erbsen", TK), I("kochcreme", "200 ml", "Kochcreme", KS, all=True),
         I("zitrone", "½", "Zitrone", OG), I("zwiebeln", "1"), I("bruehe", "500 ml"), BASIS("Lorbeer, Muskat, Salz, Pfeffer")],
    steps=["Ofen 200 °C. Reis, Zwiebelwürfel, Karottenscheiben und 500 ml kochende Brühe in die Form, Hähnchenwürfel obenauf, abgedeckt 25 Min. backen.",
           "Champignons und Erbsen unterheben, Kochcreme mit Muskat, Zitronensaft und Salz verrühren, drübergießen.", "Offen 10 Min. backen, bis das Hähnchen durch ist."])

rec(id="spitzkohl_pfanne", t="Spitzkohl-Kartoffel-Pfanne mit Räuchertofu & Kümmel", type="onepot", time="30 Min. Pfanne", cost=1,
    cuisine="deutsch", protein="Räuchertofu", carb="Kartoffeln", base="Senf-Schmand", veg=["Spitzkohl", "Zwiebel", "Petersilie"], h=["gruen", "soja"],
    serv="2 Portionen", rest="Tag 2: in der Pfanne kurz anbraten.", note="Herzhaft, schnell, Kohl in Bestform.",
    ing=[I("weisskohl", "½ Spitzkohl", "Spitzkohl/Weißkohl", OG, all=True), I("kartoffeln", "500 g", "Kartoffeln", OG), I("raeuchertofu", "200 g", "Räuchertofu", KS, all=True),
         I("schmand", "2 EL", "Schmand", KS, all=True), I("senf", "1 TL", "Senf", VS), I("zwiebeln", "1"), I("olivenoel", "2 EL"), BASIS("Kümmel, Salz, Pfeffer")],
    opt=[I("petersilie", "½ Bund", "Petersilie", OG, fresh=True)],
    steps=["Kartoffeln in kleinen Würfeln mit Öl zugedeckt 10 Min. braten, wenden.", "Räuchertofu und Zwiebel würfeln, dazu, 5 Min. offen braten.",
           "Spitzkohl in Streifen mit Kümmel dazu, 6–8 Min. bissfest braten.", "Schmand mit Senf verrühren, unterziehen, salzen, pfeffern."])

rec(id="gefuellte_zucchini", t="Gefüllte Ofen-Zucchini mit Bulgur, Tomate & Feta", type="onepot", time="15 Min. Arbeit · 30 Min. Ofen", cost=1,
    cuisine="türkisch", protein="Feta", carb="Bulgur", base="Tomate", veg=["Zucchini", "Tomate", "Petersilie"], h=["gruen", "vollkorn"],
    serv="2 Portionen", rest="Tag 2: kalt oder 10 Min. im Ofen.", note="Sommerklassiker – Bulgur gart in der Tomatensoße mit.",
    ing=[I("zucchini", "2 große", "Zucchini", OG, all=True, fresh=True), I("bulgur", "100 g", "Bulgur", VS), I("passata", "500 g", "Passierte Tomaten", VS, use=1),
         I("feta", "150 g", "Feta/Hirtenkäse", KS, all=True), I("petersilie", "½ Bund", "Petersilie", OG, fresh=True), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"),
         I("olivenoel", "2 EL"), BASIS("Paprika, Minze getrocknet, Salz")],
    steps=["Ofen 200 °C. Zucchini längs halbieren, aushöhlen, Fruchtfleisch hacken.", "Fruchtfleisch, Bulgur, Zwiebel, Knoblauch, Gewürze, die Hälfte Feta und 3 EL Passata mischen, in die Zucchini füllen.",
           "Restliche Passata mit 150 ml Wasser in die Form, Zucchini hinein, Öl drüber.", "Abgedeckt 20 Min., dann mit restlichem Feta offen 10 Min. backen, Petersilie drauf."])

rec(id="rosenkohl_auflauf", t="Rosenkohl-Kartoffel-Auflauf mit Walnüssen & Bergkäse", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=2,
    cuisine="deutsch", protein="Käse", carb="Kartoffeln", base="Sahne-Senf", veg=["Rosenkohl", "Zwiebel"], h=["gruen", "nuesse"],
    serv="3 Portionen", rest="Tag 2: 15 Min. im Ofen aufbacken.", note="Winterlich, nussig – auch für Rosenkohl-Skeptiker.",
    ing=[I("rosenkohl", "500 g", "Rosenkohl", OG, all=True, fresh=True), I("kartoffeln", "600 g", "Kartoffeln", OG), I("kochcreme", "200 ml", "Kochcreme", KS, all=True),
         I("kaese", "1 Handvoll", "Geriebener Käse (Bergkäse/Gouda)", KS), I("walnuesse", "40 g", "Walnüsse", VS), I("senf", "1 TL", "Senf", VS),
         I("zwiebeln", "1"), I("bruehe", "100 ml"), BASIS("Muskat, Salz, Pfeffer")],
    steps=["Ofen 200 °C. Kartoffeln in dünne Scheiben, Rosenkohl halbieren, Zwiebel in Ringe – alles in die Form.",
           "Kochcreme mit Brühe, Senf, Muskat, Salz und Pfeffer verrühren, drübergießen.", "Abgedeckt 25 Min. backen, Käse und grob gehackte Walnüsse drüber, 15 Min. offen goldbraun backen."])

rec(id="bibimbap", t="Bibimbap-Bowl mit Tofu, Spinat, Karotte & Spiegelei", type="weekend", time="35 Min.", cost=2,
    cuisine="koreanisch", protein="Tofu & Ei", carb="Reis", base="Soja-Sesam", veg=["Spinat", "Karotte", "Gurke", "Champignons"], h=["gruen", "soja", "orange"],
    serv="2 Portionen", rest="Tag 2: Reis und Gemüse warm, Ei frisch braten.", note="Bunte Schüssel aus Korea – jedes Gemüse kurz für sich.",
    ing=[I("reis", "150 g"), I("tofu", "1 Packung", "Tofu natur", KS, all=True), I("eier", "2", "Eier", KS, use=2), I("tk_spinat", "4 Nocken", "TK-Blattspinat", TK),
         I("karotten", "2", "Karotten", OG, all=True), I("gurke", "½", "Gurke", OG, all=True, fresh=True), I("champignons", "150 g", "Champignons", OG, all=True, fresh=True),
         I("sojasauce", "3 EL", "Sojasauce", VS), I("sesam", "1 EL", "Sesam", VS), I("knoblauch", "1 Zehe"), I("olivenoel", "2 EL")],
    opt=[I("gochujang", "1 EL", "Gochujang (oder Sriracha)", VS)],
    steps=["Reis kochen. Tofu würfeln, mit 1 EL Sojasauce marinieren und in Öl knusprig braten.",
           "In derselben Pfanne nacheinander kurz braten: Karottenstifte, Pilze, aufgetauten Spinat mit Knoblauch – jeweils mit etwas Sojasauce.",
           "Gurke in Stifte schneiden. Zwei Spiegeleier braten.", "Reis in Schüsseln, Gemüse und Tofu im Kreis darauf, Ei in die Mitte, Sesam und optional Gochujang drüber."])

rec(id="ribollita", t="Ribollita – toskanischer Wirsing-Bohnen-Eintopf mit Brot", type="onepot", time="15 Min. Arbeit · 35 Min. Topf", cost=1,
    cuisine="italienisch", protein="Weiße Bohnen", carb="Vollkornbrot", base="Tomate-Brühe", veg=["Wirsing", "Karotte", "Sellerie", "Tomate"], h=["huelsen", "gruen", "vollkorn"],
    serv="3 Portionen", rest="Tag 2: „ribollita“ heißt „aufgekocht“ – am zweiten Tag am besten.", note="Bauernküche aus der Toskana: satt, günstig, gesund.",
    ing=[I("wirsing", "½ Kopf", "Wirsing", OG, all=True), I("weisse_bohnen", "1 Dose", "Weiße Bohnen", VS, all=True), I("karotten", "2", "Karotten", OG, all=True),
         I("sellerie", "2 Stangen", "Staudensellerie", OG, all=True, fresh=True), I("tomaten_dose", "1 Dose", "Gehackte Tomaten (Dose)", VS, all=True),
         I("schwarzbrot", "2 Scheiben", "Vollkornbrot (altbacken)", KS), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "800 ml"), I("olivenoel", "3 EL"), BASIS("Rosmarin, Chili, Salz")],
    opt=[I("parmesan", "1 Handvoll", "Parmesan/Hartkäse", KS)],
    steps=["Zwiebel, Karotten und Sellerie würfeln, in 2 EL Öl 5 Min. dünsten, Knoblauch dazu.", "Wirsing in Streifen, Tomaten, Bohnen samt Flüssigkeit, Brühe und Rosmarin dazu, 25 Min. köcheln.",
           "Brot in Stücke zupfen, unterrühren, 5 Min. ziehen lassen, bis es sämig wird.", "Mit Olivenöl beträufeln, optional Parmesan."])

rec(id="biryani", t="Gemüse-Biryani aus dem Ofen mit Blumenkohl, Erbsen & Joghurt", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=1,
    cuisine="indisch", protein="Kichererbsen & Joghurt", carb="Reis", base="Gewürz-Joghurt", veg=["Blumenkohl", "Erbsen", "Karotte", "Zwiebel"], h=["huelsen", "gruen"],
    serv="3 Portionen", rest="Tag 2: mit 2 EL Wasser abgedeckt erwärmen.", note="Duftender Gewürzreis – milder als Curry, alles in einer Form.",
    ing=[I("reis", "200 g"), I("blumenkohl", "½ Kopf", "Blumenkohl", OG, all=True, fresh=True), I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1),
         I("tk_erbsen", "100 g", "TK-Erbsen", TK), I("karotten", "1", "Karotten", OG, all=True), I("naturjoghurt", "150 g", "Naturjoghurt", KS), I("ingwer", "1 Stück", "Ingwer", OG),
         I("zwiebeln", "2"), I("knoblauch", "2 Zehen"), I("bruehe", "450 ml"), I("olivenoel", "2 EL"), BASIS("Garam Masala, Kurkuma, Kreuzkümmel, Salz")],
    opt=[I("koriander", "½ Bund", "Koriander", OG, fresh=True)],
    steps=["Ofen 200 °C. Eine Zwiebel in Ringe, mit Öl aufs obere Drittel der Form legen – wird knusprig.",
           "Reis, Blumenkohlröschen, Kichererbsen, Karottenwürfel, zweite Zwiebel, Ingwer, Knoblauch, Gewürze und 450 ml kochende Brühe in die Form, fest abdecken, 30 Min. backen.",
           "Erbsen unterheben, offen 10 Min. backen.", "Mit Joghurt (und optional Koriander) servieren."])

rec(id="semmelknoedel_pilze", t="Semmelknödel mit Champignon-Rahm & Feldsalat", type="weekend", time="35 Min. Arbeit · 20 Min. Garen", cost=1,
    cuisine="bayrisch", protein="Ei", carb="Knödelbrot", base="Sahne", veg=["Champignons", "Feldsalat", "Petersilie", "Zwiebel"], h=["gruen"],
    serv="3 Portionen", rest="Tag 2: Knödel in Scheiben in der Pfanne anbraten – fast besser als frisch.", note="Bayerischer Sonntagsklassiker, vegetarisch.",
    ing=[I("knoedelbrot", "250 g", "Knödelbrot (Semmelwürfel)", VS), I("hafer_drink", "250 ml", "Haferdrink oder Milch", VS), I("eier", "2", "Eier", KS, use=2),
         I("champignons", "400 g", "Champignons", OG, all=True, fresh=True), I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("petersilie", "1 Bund", "Petersilie", OG, all=True, fresh=True),
         I("feldsalat", "150 g", "Feldsalat", OG, all=True, fresh=True), I("essig", "2 EL", "Essig", VS), I("zwiebeln", "2"), I("butter", "1 EL"), I("olivenoel", "2 EL"), BASIS("Muskat, Salz, Pfeffer")],
    steps=["Milch warm über das Knödelbrot gießen. Eine Zwiebel fein würfeln, in Butter dünsten, mit Eiern, halber Petersilie, Salz und Muskat zum Brot, verkneten, 10 Min. ruhen lassen.",
           "Mit nassen Händen 6 Knödel formen, in siedendem Salzwasser 20 Min. ziehen lassen (nicht kochen).",
           "Champignons in Scheiben mit der zweiten Zwiebel in Öl braten, Kochcreme dazu, 5 Min. einköcheln, salzen, pfeffern, Rest Petersilie.",
           "Feldsalat mit Essig, Öl und Salz anmachen, dazu servieren."])

rec(id="szegediner", t="Szegediner Krautgulasch mit Sojageschnetzeltem, Paprika & Kartoffeln", type="onepot", time="15 Min. Arbeit · 40 Min. Topf", cost=1,
    cuisine="ungarisch", protein="Soja", carb="Kartoffeln", base="Paprika-Tomate", veg=["Sauerkraut", "Paprika", "Zwiebel"], h=["soja", "rot", "deftig"],
    serv="3 Portionen", rest="Tag 2: Gulasch zieht durch – aufgewärmt noch besser.", note="Würziges Sauerkraut-Gulasch: Ballaststoffe, Vitamin C, Eiweiß.",
    ing=[I("soja", "100 g", "Sojageschnetzeltes", VS, all=True), I("sauerkraut", "1 Dose/Beutel (500 g)", "Sauerkraut", VS, all=True), I("paprika", "1", "Paprika", OG, all=True, fresh=True),
         I("kartoffeln", "500 g", "Kartoffeln", OG), I("tomatenmark", "2 EL", "Tomatenmark", VS), I("schmand", "3 EL", "Schmand", KS, all=True),
         I("zwiebeln", "2"), I("knoblauch", "2 Zehen"), I("bruehe", "700 ml"), I("olivenoel", "2 EL"), BASIS("Paprika edelsüß, Kümmel, Majoran, Salz")],
    steps=["Soja 10 Min. in heißer Brühe einweichen, ausdrücken (Brühe aufheben).", "Zwiebeln und Soja in Öl kräftig anbraten, Tomatenmark und Paprikapulver kurz mitrösten.",
           "Sauerkraut, Paprikastreifen, Kartoffelwürfel, Knoblauch, Kümmel, Majoran und die Brühe dazu, zugedeckt 30 Min. köcheln.", "Mit einem Klecks Schmand servieren."])

# Gerichtsfamilien: ähnliche Gerichte nicht kurz hintereinander
FAM = {"cremesuppe": ["kuerbissuppe", "pastinaken_suppe", "tomatensuppe_bohnen"],
       "eintopf": ["ribollita", "gruenkohl_kartoffeln", "szegediner", "bohneneintopf", "erbsensuppe", "linseneintopf", "kartoffel_lauch_suppe", "ofen_minestrone", "pasta_fagioli"],
       "curry": ["kokos_curry", "rote_linsen_dal", "thai_curry_tofu", "haehnchen_curry", "fisch_curry", "aloo_gobi"],
       "gnocchi": ["gnocchi_spinat", "wirsing_gnocchi", "kuerbis_gnocchi"],
       "spaetzle": ["kaesspatzen_brokkoli", "spaetzle_pfanne", "schupfnudel_auflauf"],
       "kartoffelauflauf": ["rosenkohl_auflauf", "shepherds_pie", "hack_lauch_auflauf", "bauernauflauf", "fisch_gratin", "seelachs_kartoffeln", "ofen_frittata"],
       "ofenpasta": ["pasta_norma", "brokkoli_pesto_pasta", "linsen_bolo_pasta", "feta_pasta", "pilzrahm_nudeln", "gemuese_lasagne", "cannelloni"],
       "reisauflauf": ["frikassee", "biryani", "rote_bete_risotto", "tofu_ofenreis", "mex_ofentopf", "gemuese_paella", "pilz_risotto"],
       "blech": ["gefuellte_zucchini", "gefuellte_suesskartoffel", "blumenkohl_tahini", "ofengemuese_couscous", "ofen_gemuese_halloumi", "haehnchen_blech", "ofenkartoffeln_quark", "kuerbis_kichererbsen", "quinoa_bowl", "rotkohl_linsen"],
       "teig": ["flammkuchen", "vollkorn_pizza", "lauch_quiche"],
       "bohnenofen": ["gigantes", "lauch_bohnen_gratin", "ofen_ratatouille", "chili_sin_carne"],
       "asia": ["bibimbap", "erdnuss_nudeln", "miso_suppe", "teriyaki_tofu"],
       "getreide": ["mercimek_koefte", "graupen_risotto", "hirse_auflauf", "polenta_pilze", "taboule"],
       "fischblech": ["lachs_gruene_bohnen", "fisch_mediterran", "lachs_linsen"],
       "wrap": ["gyros_pita", "fajitas_blech"],
       "kohlpfanne": ["spitzkohl_pfanne", "semmelknoedel_pilze"]}
for fam, ids in FAM.items():
    for rid in ids:
        get(rid)["fam"] = fam

g = get("tofu_ofenreis"); g["ing"] = [i for i in g["ing"] if i["k"] != "zitrone"]; g["opt"] = [I("zitrone", "½ (Abrieb)", "Zitrone", OG)]
g["steps"][2] = "Kochcreme mit Dill, Knoblauch, Salz (und optional Zitronenabrieb) verrühren, drübergießen, Feta drüberbröseln."

g = get("tofu_ofenreis"); g["ing"] = [i for i in g["ing"] if i["k"] != "tk_erbsen"]; g["opt"] = [I("tk_erbsen", "150 g", "TK-Erbsen", TK)] + g["opt"]
g.update(t="Brokkoli-Reis-Auflauf mit Feta & Dill-Sahne", protein="Feta", h=["gruen"], veg=["Brokkoli", "Zwiebel", "Dill"])
g["steps"][1] = "Brokkoliröschen (optional Erbsen) unter den Reis heben."


# ---------- Pescetarisch: Fisch ja, Fleisch nein (Würstchen/Speck nur vegan) ----------
def _ing(g, k): return next(i for i in g["ing"] if i["k"] == k)
def _drop(g, k): g["ing"] = [i for i in g["ing"] if i["k"] != k]

g = get("haehnchen_blech"); _drop(g, "haehnchen")
g["ing"][0:0] = [I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("feta", "100 g", "Feta/Hirtenkäse", KS, all=True)]
g.update(t="Zitronen-Kichererbsen vom Blech mit Kartoffeln, Fenchel, Zucchini & Feta", protein="Kichererbsen & Feta", h=["gruen", "huelsen"],
         rest="Tag 2: kalt als Salat oder im Wrap mit dem Joghurt-Dip.", note="Ein Blech, alles gart zusammen – die Kichererbsen werden knusprig.")
g["steps"] = ["Ofen 220 °C. Kartoffeln in Spalten mit Öl und Salz 15 Min. vorbacken.",
              "Kichererbsen abtropfen und trockentupfen, mit Fenchelspalten, Zucchini, Zwiebel, Öl, Knoblauch, Oregano, Paprika und Zitronenabrieb mischen, dazulegen.",
              "20 Min. backen, Feta drüberbröseln, 5 Min. weiter. Joghurt mit Zitronensaft und Salz als Dip."]

g = get("haehnchen_curry"); _drop(g, "haehnchen")
g["ing"][0:0] = [I("tofu", "1 Packung", "Tofu natur", KS, all=True), I("staerke", "1 EL", "Speisestärke", VS)]
g.update(t="Mildes Tofu-Curry mit Blumenkohl, Erbsen & Reis", protein="Tofu", h=["gruen", "soja"], note="Mildes Curry, alles in einer Form – der Tofu wird vorher knusprig.")
g["steps"] = ["Ofen 200 °C. Reis, Zwiebel, Ingwer, Knoblauch, Currypulver und 400 ml kochende Brühe in die Form, abgedeckt 20 Min.",
              "Tofu ausdrücken, würfeln, mit Stärke, Salz und etwas Curry mischen, in einer Pfanne mit wenig Öl knusprig braten.",
              "Blumenkohlröschen und Erbsen unter den Reis, Kokosmilch drüber, abgedeckt 15 Min. backen, Tofu obenauf, offen 5 Min."]
g["ing"].append(I("olivenoel", "1 EL"))

g = get("fajitas_blech"); _drop(g, "haehnchen")
g["ing"][0:0] = [I("soja", "100 g", "Sojageschnetzeltes", VS, all=True), I("bruehe", "300 ml")]
g.update(t="Soja-Fajitas vom Blech mit Paprika & Joghurt-Dip", protein="Soja", h=["rot", "gruen", "soja"])
g["steps"] = ["Sojageschnetzeltes 10 Min. in heißer Brühe einweichen, gut ausdrücken.", "Ofen 220 °C. Soja, Paprikastreifen und Zwiebelspalten mit Öl und Gewürzen aufs Blech, 20–25 Min., bis das Soja Röstaromen hat.",
              "Avocado mit Limette und Salz zerdrücken, Joghurt mit Salz und Limettenabrieb verrühren.", "Wraps kurz erwärmen, am Tisch füllen."]

g = get("gyros_pita"); _drop(g, "haehnchen")
g["ing"][0:0] = [I("soja", "100 g", "Sojageschnetzeltes", VS, all=True), I("bruehe", "300 ml")]
g.update(t="Soja-Gyros vom Blech mit Tzatziki, Rotkohl & Pita", protein="Soja", h=["gruen", "soja"], rest="Tag 2: Gyros kalt in Pita, Tzatziki frisch.",
         note="Gyros-Gewürz macht's – Sojageschnetzeltes wird knusprig wie vom Spieß.")
g["steps"] = ["Sojageschnetzeltes 10 Min. in heißer Brühe einweichen, gut ausdrücken.", "Ofen 220 °C. Soja mit Öl und Gewürzen mischen, mit Zwiebelspalten aufs Blech, 20–25 Min., zwischendurch wenden.",
              "Tzatziki: Joghurt mit geriebener, ausgedrückter Gurke, Knoblauch, Salz.", "Rotkohl fein hobeln, mit Essig und Salz kneten. Pita warm machen, füllen."]

g = get("frikassee"); _drop(g, "haehnchen")
g["ing"][0:0] = [I("tofu", "1 Packung", "Tofu natur", KS, all=True)]
g.update(t="Tofu-Frikassee mit Erbsen, Karotten, Champignons & Reis", protein="Tofu", h=["gruen", "soja"], note="Frikassee wie bei Oma – vegetarisch und als Ofenreis ohne Mehlschwitze.")
g["steps"] = ["Ofen 200 °C. Reis, Zwiebelwürfel, Karottenscheiben und 500 ml kochende Brühe in die Form, abgedeckt 25 Min. backen.",
              "Tofu ausdrücken und würfeln. Mit Champignons und Erbsen unter den Reis heben, Kochcreme mit Muskat, Zitronensaft und Salz verrühren, drübergießen.",
              "Offen 10 Min. backen."]

g = get("hack_lauch_auflauf"); _drop(g, "hack")
g["ing"][0:0] = [I("sojahack", "100 g Granulat oder 250 g Veggie-Hack", "Veggie-Hack (Kühlregal) oder Sojagranulat", KS, all=True), I("bruehe", "250 ml")]
g.update(t="Soja-Hack-Lauch-Auflauf mit Kartoffeln", protein="Soja-Hack", h=["gruen", "soja", "deftig"], note="Klassischer Familienauflauf – mit Soja-Hack.")
g["steps"] = ["Ofen 200 °C. Veggie-Hack direkt mit der Zwiebel in Öl krümelig braten (Sojagranulat vorher 10 Min. in heißer Brühe einweichen und ausdrücken), mit Paprikapulver und Salz würzen.",
              "Kartoffeln in dünnen Scheiben, Lauch in Ringen, mit dem Soja-Hack in die Form schichten.", "Kochcreme mit Muskat und Salz drüber, Käse drauf, abgedeckt 25 Min., offen 10 Min. backen."]

for rid in ("schupfnudel_auflauf", "linseneintopf", "erbsensuppe", "gruenkohl_kartoffeln"):
    g = get(rid); w = _ing(g, "wiener"); w["n"] = "Vegane Würstchen"
    g["t"] = g["t"].replace("mit Würstchen", "mit veganen Würstchen").replace("& Würstchen", "& veganen Würstchen")
    g["protein"] = g["protein"].replace("Würstchen", "vegane Würstchen")
for rid in ("spaetzle_pfanne", "flammkuchen"):
    g = get(rid); _ing(g, "speckwuerfel")["n"] = "Vegane Speckwürfel (oder Räuchertofu)"
    g["protein"] = g["protein"].replace("Speck", "Vegane Speckwürfel")
get("flammkuchen")["t"] = "Flammkuchen mit Lauch, Zwiebeln & veganen Speckwürfeln"
g = get("kartoffel_lauch_suppe"); g.update(t="Kartoffel-Lauch-Suppe mit Räuchertofu", protein="Räuchertofu"); _ing(g, "raeuchertofu")["n"] = "Räuchertofu"
g["steps"][2] = "Räuchertofu-Würfel 5 Min. mitziehen lassen, mit Kochcreme, Majoran, Muskat abschmecken."
_ing(get("bohneneintopf"), "raeuchertofu")["n"] = "Räuchertofu"


# ---------- Schritte präzisiert: jede Zutat kommt in den Schritten vor ----------
get("ofen_minestrone")["steps"][0] = "Ofen 200 °C. Karotten, Zucchini und Lauch klein schneiden, mit Bohnen, Knoblauch, Oregano und passierten Tomaten in eine große Form."
get("ofen_ratatouille")["steps"][0] = "Ofen 200 °C. Zucchini, Paprika und Aubergine würfeln, mit Zwiebel, Knoblauch, Öl, Kräutern der Provence und Salz in die Form, 25 Min."
get("chili_sin_carne")["steps"][1] = "Ofen 200 °C. Soja, Paprika- und Karottenwürfel, Bohnen, Mais, Bulgur, Zwiebel und Knoblauch in die Form."
get("linseneintopf")["steps"][0] = "Ofen 200 °C (oder Herd). Karotten, Lauch, Kartoffeln und Zwiebel würfeln, mit Linsen, Lorbeer und Majoran in einen Bräter."
get("lauch_bohnen_gratin")["steps"][2] = "Brot zerbröseln, mit Parmesan drüberstreuen, 25–30 Min. backen. Mit Zitronensaft und gehackter Petersilie servieren."
get("kuerbissuppe")["steps"][2] = "Kichererbsen mit etwas Öl und Salz in der Pfanne knusprig rösten, mit Kürbiskernen auf die Suppe. Vollkornbrot dazu."


# ---------- Gemüseliste = was wirklich drin ist; Süßkartoffel-Rezept überarbeitet ----------
for _rid, _drop_v in {"lauch_quiche": ["Zwiebel"], "gigantes": ["Petersilie"], "teriyaki_tofu": ["Frühlingszwiebel"], "quinoa_bowl": ["Rotkohl"],
                      "erdnuss_nudeln": ["Frühlingszwiebel"], "miso_suppe": ["Frühlingszwiebel"]}.items():
    get(_rid)["veg"] = [v for v in get(_rid)["veg"] if v not in _drop_v]
get("ofen_gemuese_halloumi")["veg"] = ["Zwiebel" if v == "Rote Zwiebel" else v for v in get("ofen_gemuese_halloumi")["veg"]]

replace(id="gefuellte_suesskartoffel", t="Gefüllte Ofen-Süßkartoffeln mit schwarzen Bohnen, Spinat, Feta & Limetten-Joghurt", type="onepot",
    time="15 Min. Arbeit · 40 Min. Ofen", cost=1, cuisine="mexikanisch", protein="Schwarze Bohnen & Feta", carb="Süßkartoffel", base="Joghurt-Limette",
    veg=["Süßkartoffel", "Spinat", "Mais", "Zwiebel"], h=["huelsen", "orange", "gruen"], serv="2 Portionen",
    rest="Tag 2: Süßkartoffel und Füllung abgedeckt 10 Min. im Ofen, Joghurt und Zwiebeln frisch drauf.",
    note="Halbiert gebacken werden die Süßkartoffeln karamellig – die Füllung bringt Eiweiß, Grün und Frische.",
    ing=[I("suesskartoffel", "2", "Süßkartoffeln", OG, all=True), I("schwarze_bohnen", "1 Dose", "Schwarze Bohnen", VS, use=1), I("mais", "½ Dose", "Mais", VS, use=1),
         I("tk_spinat", "3 Nocken", "TK-Blattspinat", TK), I("feta", "60 g", "Feta/Hirtenkäse", KS, all=True), I("naturjoghurt", "150 g", "Naturjoghurt", KS, all=True),
         I("limette", "1", "Limette", OG, all=True), I("zwiebeln", "1 rote"), I("knoblauch", "1 Zehe"), I("chili", "1 TL", "Chili-Gewürz", VS), I("olivenoel", "2 EL"),
         BASIS("Kreuzkümmel, Paprika edelsüß, Salz")],
    opt=[I("koriander", "½ Bund", "Koriander", OG, fresh=True), I("gurke", "½", "Gurke (für Gurken-Limetten-Salsa)", OG, fresh=True), I("avocado", "1", "Avocado", OG)],
    steps=["Ofen 200 °C. Süßkartoffeln längs halbieren, Schnittflächen mit Öl und Salz einreiben, mit der Schnittfläche nach unten aufs Blech, 35–40 Min. backen, bis sie weich und karamellig sind.",
           "Rote Zwiebel fein würfeln, mit dem Saft einer halben Limette und einer Prise Salz mischen – wird in 15 Min. zur schnellen Pickle-Zwiebel.",
           "Bohnen und Mais abtropfen, mit gefrorenem Spinat, Knoblauch, Chili, Kreuzkümmel und Paprika in eine kleine Form, die letzten 15 Min. mitbacken, einmal umrühren.",
           "Joghurt mit restlichem Limettensaft und Salz verrühren. Süßkartoffeln umdrehen, das Innere mit der Gabel auflockern, Füllung drauf, Feta drüberbröseln, mit Pickle-Zwiebeln und Limetten-Joghurt servieren.",
           "Optional: Gurke würfeln, mit Limette, Salz und Koriander zur Salsa mischen – frisch und knackig dazu."])
get("gefuellte_suesskartoffel")["fam"] = "blech"


# ---------- Weitere Klassiker (Runde 5): Spanien, Russland, Griechenland, Mexiko, Asien, Norddeutschland ----------
rec(id="espinacas_garbanzos", t="Espinacas con garbanzos – spanischer Kichererbsen-Spinat-Topf mit Brot", type="onepot", time="25 Min., ein Topf", cost=1,
    cuisine="spanisch", protein="Kichererbsen", carb="Vollkornbrot", base="Tomate-Paprikapulver", veg=["Spinat", "Tomate", "Zwiebel"], h=["huelsen", "gruen"],
    serv="2 Portionen", rest="Tag 2: aufwärmen, schmeckt durchgezogen noch besser.", note="Tapas-Klassiker aus Sevilla – geräuchertes Paprikapulver macht's.",
    ing=[I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("tk_spinat", "6 Nocken", "TK-Blattspinat", TK), I("tomaten_dose", "1 Dose", "Gehackte Tomaten (Dose)", VS, all=True),
         I("schwarzbrot", "2 Scheiben", "Vollkornbrot", KS), I("essig", "1 EL", "Essig", VS), I("zwiebeln", "1"), I("knoblauch", "3 Zehen"), I("olivenoel", "3 EL"),
         BASIS("Paprikapulver geräuchert, Kreuzkümmel, Salz")],
    steps=["Brotwürfel in 2 EL Öl knusprig rösten, herausnehmen.", "Zwiebel und Knoblauch im restlichen Öl dünsten, Paprikapulver und Kreuzkümmel kurz mitrösten.",
           "Tomaten, Kichererbsen samt etwas Flüssigkeit und gefrorenen Spinat dazu, 12 Min. köcheln.", "Die Hälfte der Brotwürfel mit Essig zerdrücken, unterrühren (bindet die Soße), Rest obendrauf."])

rec(id="pilz_stroganoff", t="Pilz-Stroganoff mit Paprika, Gewürzgurke & Reis", type="onepot", time="25 Min. Pfanne", cost=1,
    cuisine="russisch", protein="Schmand & Pilze", carb="Reis", base="Schmand-Senf", veg=["Champignons", "Paprika", "Zwiebel", "Petersilie"], h=["rot"],
    serv="2 Portionen", rest="Tag 2: mit einem Schuss Wasser erwärmen, nicht kochen.", note="Klassiker ohne Fleisch – Pilze und Paprika tragen das Gericht.",
    ing=[I("champignons", "400 g", "Champignons", OG, all=True, fresh=True), I("paprika", "1", "Paprika", OG, all=True, fresh=True), I("reis", "150 g"),
         I("schmand", "1 Becher", "Schmand", KS, all=True), I("senf", "1 TL", "Senf", VS), I("gewuerzgurken", "2", "Gewürzgurken", VS), I("tomatenmark", "1 EL", "Tomatenmark", VS),
         I("zwiebeln", "1"), I("bruehe", "150 ml"), I("olivenoel", "2 EL"), BASIS("Paprikapulver, Salz, Pfeffer")],
    opt=[I("petersilie", "½ Bund", "Petersilie", OG, fresh=True)],
    steps=["Reis kochen.", "Pilze in Scheiben in Öl kräftig anbraten, bis sie Farbe haben, Zwiebel und Paprikastreifen dazu, 5 Min.",
           "Tomatenmark und Paprikapulver kurz mitrösten, Brühe angießen, 3 Min. köcheln.", "Herd klein, Schmand, Senf und Gewürzgurken in Streifen unterrühren, abschmecken, mit Reis (und Petersilie) servieren."])

rec(id="spanakopita", t="Spanakopita – griechischer Spinat-Feta-Strudel aus Blätterteig", type="weekend", time="25 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="griechisch", protein="Feta & Ei", carb="Blätterteig", base="Spinat-Feta", veg=["Spinat", "Zwiebel", "Dill", "Gurke"], h=["gruen"],
    serv="3 Portionen", rest="Tag 2: kalt als Mittagessen oder 10 Min. im Ofen aufknuspern.", note="Wochenend-Backen: knusprig außen, saftig-würzig innen. Gurkensalat dazu.",
    ing=[I("blaetterteig", "1 Rolle", "Blätterteig (Kühlregal)", KS, all=True), I("tk_spinat", "450 g", "TK-Blattspinat", TK), I("feta", "200 g", "Feta/Hirtenkäse", KS, all=True),
         I("eier", "2", "Eier", KS, use=2), I("dill", "3 EL", "TK-Dill", TK), I("gurke", "1", "Gurke", OG, all=True, fresh=True), I("essig", "1 EL", "Essig", VS),
         I("zwiebeln", "1"), I("olivenoel", "1 EL"), BASIS("Muskat, Pfeffer")],
    steps=["Spinat auftauen und sehr gut ausdrücken. Zwiebel fein würfeln, in Öl dünsten.", "Ofen 200 °C. Spinat, Zwiebel, zerbröselten Feta, 1½ Eier, Dill, Muskat und Pfeffer mischen.",
           "Füllung auf den Blätterteig streichen (Rand frei), aufrollen, mit der Naht nach unten aufs Blech, mit restlichem Ei bestreichen, einritzen. 30–35 Min. backen.",
           "Dazu Gurke in Scheiben mit Essig, Salz und etwas Dill."])

rec(id="enchilada_auflauf", t="Enchilada-Auflauf mit Kidneybohnen, Mais, Paprika & Käse", type="onepot", time="15 Min. Arbeit · 25 Min. Ofen", cost=2,
    cuisine="mexikanisch", protein="Kidneybohnen & Käse", carb="Wraps", base="Tomate-Chili", veg=["Paprika", "Mais", "Zwiebel"], h=["huelsen", "rot"],
    serv="3 Portionen", rest="Tag 2: abgedeckt 15 Min. im Ofen, Joghurt frisch drauf.", note="Wie Lasagne, nur mexikanisch – Wraps statt Platten.",
    ing=[I("wraps", "4", "Wraps", VS), I("kidney", "1 Dose", "Kidneybohnen", VS, use=1), I("mais", "1 Dose", "Mais", VS, use=1), I("paprika", "1", "Paprika", OG, all=True, fresh=True),
         I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("naturjoghurt", "150 g", "Naturjoghurt", KS, all=True),
         I("chili", "1 TL", "Chili-Gewürz", VS), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "1 EL"), BASIS("Kreuzkümmel, Oregano, Salz")],
    opt=[I("avocado", "1", "Avocado", OG), I("koriander", "½ Bund", "Koriander", OG, fresh=True)],
    steps=["Ofen 200 °C. Zwiebel, Knoblauch und Paprikawürfel in Öl 5 Min. dünsten, Bohnen, Mais, Chili, Kreuzkümmel und die Hälfte der Passata dazu.",
           "Restliche Passata mit Oregano und Salz verrühren, etwas davon in die Form.", "Abwechselnd Wraps und Füllung schichten, mit Tomatensoße und Käse abschließen.",
           "25 Min. backen. Mit Joghurt (und Avocado, Koriander) servieren."])

rec(id="fried_rice", t="Gebratener Gemüsereis mit Ei, Erbsen, Karotten & Sesam", type="onepot", time="20 Min. Pfanne", cost=1,
    cuisine="chinesisch", protein="Ei", carb="Reis", base="Soja-Sesam", veg=["Erbsen", "Karotte", "Lauch"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: in der Pfanne nochmal anbraten – dafür ist das Gericht gemacht.", note="Ideal mit Reis vom Vortag; in 20 Minuten fertig.",
    ing=[I("reis", "150 g"), I("eier", "3", "Eier", KS, use=3), I("tk_erbsen", "150 g", "TK-Erbsen", TK), I("karotten", "2", "Karotten", OG, all=True),
         I("lauch", "1 Stange", "Lauch", OG, all=True, fresh=True), I("sojasauce", "3 EL", "Sojasauce", VS), I("sesam", "1 EL", "Sesam", VS), I("ingwer", "1 Stück", "Ingwer", OG),
         I("knoblauch", "2 Zehen"), I("olivenoel", "2 EL")],
    steps=["Reis kochen und auf einem Teller ausdampfen lassen (oder Reis vom Vortag nehmen).", "Karottenwürfel und Lauchringe in Öl 4 Min. scharf anbraten, Knoblauch, Ingwer und Erbsen dazu.",
           "Gemüse zur Seite schieben, Eier in die Pfanne schlagen, stocken lassen, zerteilen.", "Reis dazu, 3–4 Min. braten, mit Sojasauce würzen, Sesam drüber."])

rec(id="seelachs_senf", t="Seelachs in Senf-Dill-Soße mit Salzkartoffeln & Gurkensalat", type="onepot", time="15 Min. Arbeit · 25 Min. Ofen", cost=2,
    cuisine="norddeutsch", protein="Seelachs", carb="Kartoffeln", base="Senf-Dill", veg=["Gurke", "Dill", "Zwiebel"], h=["fisch", "omega3"],
    serv="2 Portionen", rest="Tag 2: Fisch kurz abgedeckt erwärmen, Kartoffeln in der Pfanne braten.", note="Norddeutscher Klassiker, mild und frisch.",
    ing=[I("seelachs_tk", "2 Filets", "TK-Seelachsfilets", TK, all=True), I("kartoffeln", "600 g", "Kartoffeln", OG), I("senf", "2 EL", "Senf", VS),
         I("kochcreme", "200 ml", "Kochcreme", KS, all=True), I("dill", "3 EL", "TK-Dill", TK), I("gurke", "1", "Gurke", OG, all=True, fresh=True), I("essig", "2 EL", "Essig", VS),
         I("zitrone", "½", "Zitrone", OG), I("zwiebeln", "1"), BASIS("Salz, Pfeffer, Prise Zucker")],
    prep="Seelachs heute Abend aus dem Tiefkühler in den Kühlschrank legen.",
    steps=["Kartoffeln schälen, in Salzwasser 20 Min. kochen.", "Ofen 200 °C. Kochcreme mit Senf, 2 EL Dill, Zitronensaft, Salz verrühren, in eine Form, Fisch hinein, mit Soße bedecken, 18–20 Min. backen.",
           "Gurke hobeln, mit Zwiebelringen, Essig, Salz, Zucker und Dill mischen.", "Alles zusammen servieren, Soße über die Kartoffeln."])

rec(id="kartoffelpuffer", t="Kartoffelpuffer mit Apfelmus, Kräuterquark & Feldsalat", type="weekend", time="40 Min. Pfanne", cost=1,
    cuisine="deutsch", protein="Quark & Ei", carb="Kartoffeln", base="Quark", veg=["Kartoffeln", "Zwiebel", "Feldsalat", "Apfel"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: Puffer im Ofen bei 200 °C 8 Min. aufknuspern.", note="Rummelplatz-Klassiker zuhause – mit Salat und Quark zur vollen Mahlzeit.",
    ing=[I("kartoffeln", "800 g", "Kartoffeln (festkochend)", OG), I("eier", "1", "Eier", KS, use=1), I("haferflocken", "3 EL", "Haferflocken", VS),
         I("quark", "250 g", "Magerquark", KS, all=True), I("apfel", "2", "Äpfel", OG, all=True), I("feldsalat", "100 g", "Feldsalat", OG, all=True, fresh=True),
         I("dill", "2 EL", "TK-Dill oder Kräuter", TK), I("essig", "1 EL", "Essig", VS), I("zwiebeln", "1"), I("olivenoel", "6 EL"), BASIS("Salz, Muskat, Zimt")],
    steps=["Äpfel würfeln, mit 3 EL Wasser und Zimt 10 Min. weich köcheln, grob zerdrücken – fertig ist das Apfelmus.",
           "Kartoffeln und Zwiebel fein reiben, in einem Tuch kräftig ausdrücken, mit Ei, Haferflocken, Salz und Muskat mischen.",
           "Portionsweise flach in reichlich heißem Öl von jeder Seite 4 Min. goldbraun braten, auf Küchenpapier abtropfen.",
           "Quark mit Kräutern, Salz und etwas Wasser glatt rühren, Feldsalat mit Essig und Öl anmachen, alles zusammen servieren."])

rec(id="pasta_ceci", t="Pasta e ceci – römische Kichererbsen-Nudeln mit Rosmarin", type="onepot", time="25 Min., ein Topf", cost=1,
    cuisine="italienisch", protein="Kichererbsen", carb="Vollkorn-Nudeln", base="Tomate-Rosmarin", veg=["Karotte", "Sellerie", "Zwiebel", "Tomate"], h=["huelsen", "vollkorn"],
    serv="3 Portionen", rest="Tag 2: dickt nach – mit einem Schuss Wasser erwärmen.", note="Cucina povera: aus Vorratsschrank-Zutaten ein sämiger Nudeltopf.",
    ing=[I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("vollkornnudeln", "200 g", "Vollkorn-Nudeln (kurz)", VS), I("karotten", "1", "Karotten", OG, all=True),
         I("sellerie", "1 Stange", "Staudensellerie", OG, all=True, fresh=True), I("tomatenmark", "2 EL", "Tomatenmark", VS), I("parmesan", "1 Handvoll", "Parmesan/Hartkäse", KS),
         I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "900 ml"), I("olivenoel", "3 EL"), BASIS("Rosmarin, Chiliflocken, Salz")],
    steps=["Zwiebel, Karotte und Sellerie fein würfeln, in 2 EL Öl 6 Min. dünsten, Knoblauch, Rosmarin und Tomatenmark kurz mitrösten.",
           "Kichererbsen dazu, ein Drittel davon mit dem Löffel zerdrücken, Brühe angießen, aufkochen.",
           "Nudeln direkt im Topf 10–12 Min. garen, öfter umrühren, bis es sämig ist.", "Mit Parmesan, Chiliflocken und einem Schuss Öl servieren."])

rec(id="gnocchi_mozzarella", t="Ofen-Gnocchi mit Kirschtomaten, Zucchini & Mozzarella", type="onepot", time="10 Min. Arbeit · 25 Min. Ofen", cost=2,
    cuisine="italienisch", protein="Mozzarella", carb="Gnocchi", base="Tomate", veg=["Kirschtomaten", "Zucchini", "Basilikum"], h=["gruen", "rot"],
    serv="2 Portionen", rest="Tag 2: kurz im Ofen aufwärmen.", note="Gnocchi werden im Ofen außen knusprig, die Tomaten platzen zur Soße.",
    ing=[I("gnocchi", "500 g", "Gnocchi (Kühlregal)", KS, all=True), I("kirschtomaten", "250 g", "Kirschtomaten", OG, all=True, fresh=True), I("zucchini", "1", "Zucchini", OG, all=True, fresh=True),
         I("mozzarella", "1 Kugel", "Mozzarella", KS, all=True), I("basilikum", "1 Topf", "Basilikum", OG, all=True, fresh=True), I("knoblauch", "2 Zehen"), I("olivenoel", "3 EL"), BASIS("Oregano, Salz, Pfeffer")],
    steps=["Ofen 220 °C. Gnocchi, Kirschtomaten, Zucchiniwürfel und Knoblauch mit Öl, Oregano und Salz in einer Form mischen.",
           "20 Min. backen, einmal umrühren, bis die Tomaten aufplatzen.", "Mozzarella zerzupft drauf, 5 Min. weiter, mit Basilikum servieren."])

for _rid, _fam in {"espinacas_garbanzos": "eintopf", "pasta_ceci": "eintopf", "pilz_stroganoff": "kohlpfanne", "spanakopita": "teig", "enchilada_auflauf": "wrap",
                   "fried_rice": "asia", "seelachs_senf": "fischblech", "kartoffelpuffer": "kohlpfanne", "gnocchi_mozzarella": "gnocchi"}.items():
    get(_rid)["fam"] = _fam


# ---------- Weniger Fisch, überwiegend Pangasius (günstig, mild) – Lachs bleibt für Abwechslung ----------
for _rid in ("seelachs_kartoffeln", "fisch_gratin", "fisch_curry", "fisch_mediterran", "seelachs_senf"):
    g = get(_rid)
    for i in g["ing"]:
        if i["k"] == "seelachs_tk":
            i.update(k="pangasius_tk", n="TK-Pangasiusfilets")
    g["t"] = g["t"].replace("Seelachs", "Pangasius")
    g["protein"] = "Pangasius"
    g["steps"] = [x.replace("Seelachs", "Pangasius") for x in g["steps"]]
    if g.get("prep"): g["prep"] = g["prep"].replace("Seelachs", "Pangasius")
    g["h"] = [h for h in g["h"] if h != "omega3"]


# Abwechslung: ein Gericht mit Seelachs statt Lachs (fast nur Pangasius, aber nicht nur)
g = get("lachs_gruene_bohnen")
for i in g["ing"]:
    if i["k"] == "lachs_tk":
        i.update(k="seelachs_tk", n="TK-Seelachsfilets")
g.update(t="Ofen-Seelachs mit Kartoffeln, grünen Bohnen & Zitronen-Dill", protein="Seelachs", h=[h for h in g["h"] if h != "omega3"],
         note="Alles auf einem Blech, mild und leicht.", rest="Tag 2: Fisch kalt zerpflückt mit den Kartoffeln als Salat.")
g["steps"] = [x.replace("gefrorenen Lachs", "gefrorenen Seelachs") for x in g["steps"]]



# ---------- Vorratsküche: fast nur haltbare Vorräte – damit es (fast) immer etwas ohne Einkauf gibt ----------
rec(id="linsen_tomaten_reis", t="Linsen-Tomaten-Topf mit Reis", type="onepot", time="10 Min. Arbeit · 35 Min. Topf", cost=1,
    cuisine="orientalisch", protein="Linsen", carb="Reis", base="Tomate", veg=["Tomate", "Zwiebel"], h=["huelsen"],
    serv="3 Portionen", rest="Tag 2: mit einem Schuss Wasser aufwärmen – wird noch würziger.", note="Vorratsküche: Linsen, Reis und Tomaten aus dem Schrank, satt und eiweißreich.",
    ing=[I("linsen", "150 g", "Linsen (grün/braun)", VS), I("reis", "100 g"), I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("tomatenmark", "1 EL", "Tomatenmark", VS),
         I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "700 ml"), I("olivenoel", "2 EL"), BASIS("Kreuzkümmel, Paprikapulver, Salz, Pfeffer")],
    opt=[I("naturjoghurt", "2 EL", "Naturjoghurt", KS)],
    steps=["Zwiebel und Knoblauch fein würfeln. Linsen in einem Sieb abspülen.",
           "Öl in einem Topf erhitzen, Zwiebel 3 Min. glasig dünsten, Knoblauch, Tomatenmark, Kreuzkümmel und Paprikapulver 1 Min. mitrösten.",
           "Linsen, Reis, passierte Tomaten und 700 ml Brühe dazugeben, aufkochen und zugedeckt bei kleiner Hitze 30–35 Min. köcheln, ab und zu umrühren.",
           "Fertig, wenn Linsen und Reis weich sind und es dick wie ein Eintopf ist – sonst etwas Wasser zugeben. Mit Salz und Pfeffer abschmecken, optional mit einem Klecks Joghurt."])

rec(id="bohnen_quesadillas", t="Bohnen-Käse-Quesadillas aus der Pfanne mit Tomatensalsa", type="onepot", time="20 Min. Pfanne", cost=1,
    cuisine="mexikanisch", protein="Kidneybohnen & Käse", carb="Wraps", base="Tomate-Chili", veg=["Zwiebel", "Tomate", "Mais"], h=["huelsen"],
    serv="2 Portionen", rest="Tag 2: in der trockenen Pfanne wieder knusprig braten.", note="Vorratsküche in 20 Minuten – Wraps, Bohnen und Käse.",
    ing=[I("wraps", "4", "Wraps", VS), I("kidney", "1 Dose", "Kidneybohnen", VS, use=1), I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("passata", "250 g", "Passierte Tomaten", VS, use=1),
         I("chili", "1 TL", "Chili-Gewürz", VS), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), I("olivenoel", "1 EL"), BASIS("Kreuzkümmel, Salz")],
    opt=[I("mais", "½ Dose", "Mais", VS), I("avocado", "1", "Avocado", OG)],
    steps=["Zwiebel fein würfeln. Kidneybohnen abgießen, abspülen und mit einer Gabel grob zerdrücken.",
           "Öl in einer Pfanne erhitzen, die Hälfte der Zwiebel 3 Min. braten, Bohnen, Chili, Kreuzkümmel und 3 EL passierte Tomaten dazu, 3 Min. braten, salzen (optional Mais unterheben).",
           "Salsa: restliche passierte Tomaten mit der übrigen rohen Zwiebel, gepresstem Knoblauch und Salz verrühren.",
           "Pfanne auswischen. Je einen Wrap hineinlegen, eine Hälfte mit Bohnenmasse und Käse belegen, zuklappen und bei mittlerer Hitze je Seite 2–3 Min. braten, bis er knusprig und der Käse geschmolzen ist.",
           "In Dreiecke schneiden und mit der Salsa servieren."])

rec(id="spaetzle_spinat_rahm", t="Spätzle in Spinat-Rahm mit Käse", type="onepot", time="20 Min. Pfanne", cost=1,
    cuisine="schwäbisch", protein="Käse", carb="Spätzle", base="Sahne", veg=["Spinat", "Zwiebel"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: in der Pfanne mit einem Schuss Wasser erwärmen.", note="Vorratsküche: TK-Spätzle und TK-Spinat werden in 20 Minuten zu einem cremigen Pfannengericht.",
    ing=[I("spaetzle", "500 g", "Spätzle", TK, all=True), I("tk_spinat", "6 Nocken", "TK-Blattspinat", TK), I("kochcreme", "200 ml", "Kochcreme", KS, all=True),
         I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), I("olivenoel", "1 EL"), BASIS("Muskat, Salz, Pfeffer")],
    steps=["Zwiebel und Knoblauch fein würfeln. Spinat in einer Schüssel antauen lassen.",
           "Öl in einer großen Pfanne erhitzen, Spätzle gefroren hineingeben und 5–6 Min. braten, bis sie heiß und leicht gebräunt sind.",
           "Zwiebel und Knoblauch dazu, 2 Min. mitbraten. Spinat und Kochcreme dazugeben, mit Muskat, Salz und Pfeffer würzen, 3 Min. köcheln.",
           "Käse unterrühren, bis er geschmolzen ist, und sofort servieren."])

rec(id="kichererbsen_couscous", t="Kichererbsen-Spinat-Couscous mit Kreuzkümmel", type="onepot", time="20 Min., ein Topf", cost=1,
    cuisine="orientalisch", protein="Kichererbsen", carb="Couscous", base="Tomate-Kreuzkümmel", veg=["Spinat", "Tomate", "Zwiebel"], h=["huelsen", "gruen"],
    serv="2 Portionen", rest="Tag 2: kalt als Salat oder kurz in der Pfanne.", note="Vorratsküche: in 20 Minuten aus dem Schrank, viel Eiweiß und Grün.",
    ing=[I("couscous", "150 g", "Couscous", VS), I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("tk_spinat", "4 Nocken", "TK-Blattspinat", TK),
         I("tomatenmark", "1 EL", "Tomatenmark", VS), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), I("bruehe", "250 ml"), I("olivenoel", "2 EL"), BASIS("Kreuzkümmel, Paprikapulver, Salz")],
    opt=[I("zitrone", "½", "Zitrone", OG), I("naturjoghurt", "3 EL", "Naturjoghurt", KS)],
    steps=["Zwiebel und Knoblauch fein würfeln, Kichererbsen abgießen und abspülen.",
           "Öl in einem Topf erhitzen, Zwiebel 3 Min. dünsten, Knoblauch, Tomatenmark, Kreuzkümmel und Paprikapulver 1 Min. mitrösten.",
           "Kichererbsen, gefrorenen Spinat und 250 ml Brühe dazu, aufkochen, bis der Spinat aufgetaut ist (3–4 Min.).",
           "Topf vom Herd, Couscous einrühren, Deckel drauf und 5 Min. quellen lassen.",
           "Mit einer Gabel auflockern, salzen, optional mit Zitronensaft und Joghurt servieren."])

rec(id="vorratsreis_ei", t="Gebratener Vorratsreis mit Erbsen, Karotten, Bohnen & Ei", type="onepot", time="25 Min. Pfanne", cost=1,
    cuisine="asiatisch", protein="Ei", carb="Reis", base="Curry", veg=["Erbsen", "Karotte", "Bohnen", "Zwiebel"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: in der Pfanne nochmal anbraten.", note="Vorratsküche: Gemüse aus Glas und Dose, Reis und Eier – fertig in 25 Minuten.",
    ing=[I("reis", "150 g"), I("erbsen_karotten", "1 Glas", "Erbsen & Karotten", VS, use=1), I("brechbohnen", "1 Dose", "Brechbohnen", VS, use=1), I("eier", "2", "Eier", KS, use=2),
         I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), I("olivenoel", "2 EL"), BASIS("Curry, Salz, Pfeffer")],
    opt=[I("sojasauce", "2 EL", "Sojasauce", VS)],
    steps=["Reis kochen und auf einem Teller etwas abkühlen lassen (Reis vom Vortag ist ideal).",
           "Erbsen & Karotten sowie Bohnen abgießen und gut abtropfen lassen, Bohnen halbieren. Zwiebel und Knoblauch fein würfeln.",
           "Öl in einer großen Pfanne erhitzen, Zwiebel 3 Min. braten, Gemüse und Knoblauch dazu, 3 Min. braten.",
           "Gemüse zur Seite schieben, Eier in die freie Stelle schlagen, unter Rühren stocken lassen und zerteilen.",
           "Reis dazugeben, mit Curry, Salz und Pfeffer (optional Sojasauce) würzen und 4 Min. braten, bis er heiß und leicht knusprig ist."])

rec(id="tomaten_kichererbsen_suppe", t="Schnelle Tomaten-Kichererbsen-Suppe mit Pesto", type="onepot", time="20 Min. Topf", cost=1,
    cuisine="italienisch", protein="Kichererbsen", carb="Brot", base="Tomate", veg=["Tomate", "Zwiebel"], h=["huelsen"],
    serv="2 Portionen", rest="Tag 2: aufwärmen, Pesto frisch drauf.", note="Vorratsküche: wärmend, schnell, sättigend.",
    ing=[I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("pesto", "2 EL", "Pesto", VS),
         I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "400 ml"), I("olivenoel", "1 EL"), BASIS("Oregano, Salz, Pfeffer, Prise Zucker")],
    opt=[I("schwarzbrot", "2 Scheiben", "Vollkornbrot", KS), I("kochcreme", "50 ml", "Kochcreme", KS)],
    steps=["Zwiebel und Knoblauch fein würfeln, Kichererbsen abgießen und abspülen.",
           "Öl in einem Topf erhitzen, Zwiebel 3 Min. dünsten, Knoblauch 1 Min. mitdünsten.",
           "Passierte Tomaten, 400 ml Brühe, Oregano und eine Prise Zucker dazu, aufkochen. Kichererbsen hinein und 10 Min. köcheln.",
           "Ein Drittel der Suppe pürieren (oder Kichererbsen mit dem Löffel am Topfrand zerdrücken) – so wird sie sämig.",
           "Mit Salz und Pfeffer abschmecken, in Teller füllen, je 1 EL Pesto darauf, optional mit Brot."])

rec(id="bohnen_chili_reis", t="Schnelles Zwei-Bohnen-Chili mit Reis", type="onepot", time="10 Min. Arbeit · 25 Min. Topf", cost=1,
    cuisine="texmex", protein="Bohnen", carb="Reis", base="Tomate-Chili", veg=["Tomate", "Zwiebel", "Bohnen"], h=["huelsen", "rot"],
    serv="3 Portionen", rest="Tag 2: schmeckt durchgezogen besser – einfrieren geht auch.", note="Vorratsküche: zwei Dosen Bohnen und passierte Tomaten.",
    ing=[I("kidney", "1 Dose", "Kidneybohnen", VS, use=1), I("schwarze_bohnen", "1 Dose", "Schwarze Bohnen", VS, use=1), I("passata", "500 g", "Passierte Tomaten", VS, use=1),
         I("reis", "150 g"), I("chili", "2 TL", "Chili-Gewürz", VS), I("tomatenmark", "1 EL", "Tomatenmark", VS), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "1 EL"),
         BASIS("Kreuzkümmel, Salz, etwas Kakao oder Zimt")],
    opt=[I("schmand", "2 EL", "Schmand", KS), I("mais", "½ Dose", "Mais", VS)],
    steps=["Reis kochen. Zwiebel und Knoblauch fein würfeln, Kidneybohnen und schwarze Bohnen abgießen und abspülen.",
           "Öl in einem Topf erhitzen, Zwiebel 3 Min. dünsten, Knoblauch, Tomatenmark, Chili und Kreuzkümmel 1 Min. mitrösten.",
           "Bohnen, passierte Tomaten und eine Prise Kakao oder Zimt dazu, 15–20 Min. offen köcheln, bis es dick ist.",
           "Mit Salz abschmecken und mit Reis servieren, optional einen Klecks Schmand drauf."])
for _rid, _fam in {"linsen_tomaten_reis": "eintopf", "tomaten_kichererbsen_suppe": "cremesuppe", "bohnen_chili_reis": "bohnenofen", "bohnen_quesadillas": "wrap",
                   "spaetzle_spinat_rahm": "spaetzle", "kichererbsen_couscous": "getreide", "vorratsreis_ei": "asia"}.items():
    get(_rid)["fam"] = _fam

# ---------- Rettungsrezepte: für Zutaten, die bisher nur in einem Rezept vorkamen (Veggie-Hack, Brokkoli, Schupfnudeln, Kässpatzen, Oliven …) ----------
rec(id="veggiehack_bolo", t="One-Pot-Nudeln Bolognese mit Veggie-Hack, Karotten & Zucchini", type="onepot", time="10 Min. Arbeit · 20 Min. Topf", cost=1,
    cuisine="italienisch", protein="Veggie-Hack", carb="Nudeln", base="Tomate", veg=["Karotte", "Zucchini", "Tomate", "Zwiebel"], h=["soja", "gruen", "rot"],
    serv="3 Portionen", rest="Tag 2: mit einem Schuss Wasser in der Pfanne aufwärmen.", note="Die Nudeln garen direkt in der Soße – nur ein Topf, schnell und kindheitsklassisch.",
    ing=[I("sojahack", "250 g", "Veggie-Hack (Kühlregal oder haltbar)", KS, all=True), I("vollkornnudeln", "250 g", "Vollkorn-Penne", VS), I("passata", "500 g", "Passierte Tomaten", VS, use=1),
         I("karotten", "2", "Karotten", OG, fresh=True), I("zucchini", "1", "Zucchini", OG, all=True, fresh=True), I("tomatenmark", "1 EL", "Tomatenmark", VS),
         I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("bruehe", "600 ml"), I("olivenoel", "2 EL"), BASIS("Oregano, Salz, Pfeffer, Prise Zucker")],
    opt=[I("parmesan", "2 EL", "Parmesan/Hartkäse", KS)],
    steps=["Zwiebel und Knoblauch fein würfeln. Karotten schälen und fein raspeln oder würfeln, Zucchini in kleine Würfel schneiden.",
           "Öl in einem großen Topf erhitzen, Veggie-Hack (trockenes aus der haltbaren Packung vorher 10 Min. in heißer Brühe einweichen und gut ausdrücken) darin 5 Min. krümelig und braun anbraten. Zwiebel und Karotten dazu, 3 Min. mitbraten.",
           "Knoblauch und Tomatenmark 1 Min. mitrösten. Passierte Tomaten, 600 ml Brühe, Oregano und eine Prise Zucker dazugeben und aufkochen.",
           "Nudeln roh in die Soße geben, umrühren und offen 10–12 Min. köcheln, dabei alle 2 Min. umrühren, damit nichts ansetzt. Ist es zu dick, einen Schuss Wasser dazu.",
           "Zucchini in den letzten 4 Min. mitgaren. Mit Salz und Pfeffer abschmecken, optional mit Parmesan servieren."])

rec(id="veggiehack_paprika", t="Gefüllte Ofen-Paprika mit Veggie-Hack, Reis & Tomatensoße", type="onepot", time="20 Min. Arbeit · 35 Min. Ofen", cost=2,
    cuisine="ungarisch", protein="Veggie-Hack", carb="Reis", base="Tomate", veg=["Paprika", "Zucchini", "Tomate", "Zwiebel"], h=["soja", "rot", "gruen"],
    serv="2–3 Portionen", rest="Tag 2: abgedeckt bei 180 °C 15 Min. oder in der Mikrowelle.", note="Klassiker aus Omas Küche – mit Veggie-Hack und alles in einer Form.",
    ing=[I("paprika_gross", "4", "Paprika, groß (zum Füllen)", OG, all=True, fresh=True), I("sojahack", "250 g", "Veggie-Hack (Kühlregal oder haltbar)", KS, all=True), I("reis", "80 g"), I("zucchini", "1 kleine", "Zucchini", OG, all=True, fresh=True),
         I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"),
         I("bruehe", "150 ml"), I("olivenoel", "1 EL"), BASIS("Paprikapulver, Majoran, Salz, Pfeffer")],
    opt=[I("schmand", "2 EL", "Schmand", KS)],
    steps=["Ofen auf 200 °C vorheizen. Reis 10 Min. in Salzwasser vorkochen und abgießen (er gart im Ofen fertig).",
           "Zwiebel, Knoblauch und Zucchini fein würfeln. Öl in einer Pfanne erhitzen, Veggie-Hack (trockenes aus der haltbaren Packung vorher 10 Min. in heißer Brühe einweichen und gut ausdrücken) 5 Min. krümelig anbraten, Zwiebel, Knoblauch und Zucchini 3 Min. mitbraten, mit Paprikapulver, Majoran, Salz und Pfeffer kräftig würzen.",
           "Hack-Mischung mit dem Reis und 3 EL passierten Tomaten verrühren.",
           "Von den Paprika einen Deckel abschneiden, Kerne entfernen. Paprika füllen, aufrecht in eine Auflaufform stellen. Restliche passierte Tomaten mit 150 ml Brühe verrühren und drumherum gießen.",
           "Deckel wieder auflegen, 25 Min. backen. Deckel abnehmen, Käse auf die Füllung streuen und 10 Min. weiterbacken, bis die Paprika weich sind. Optional mit Schmand servieren."])

rec(id="veggiehack_bauernpfanne", t="Bauernpfanne mit Veggie-Hack, Kartoffeln, Paprika & Schmand", type="onepot", time="30 Min. Pfanne", cost=1,
    cuisine="deutsch", protein="Veggie-Hack", carb="Kartoffeln", base="Schmand", veg=["Paprika", "Gurke", "Zwiebel"], h=["soja", "rot", "gruen", "deftig"],
    serv="2 Portionen", rest="Tag 2: in der Pfanne knusprig aufbraten.", note="Alles in einer Pfanne – verbraucht Veggie-Hack und Schmand.",
    ing=[I("sojahack", "250 g", "Veggie-Hack (Kühlregal oder haltbar)", KS, all=True), I("kartoffeln", "600 g", "Kartoffeln", OG), I("paprika", "1", "Paprika", OG, all=True, fresh=True),
         I("schmand", "1 Becher", "Schmand", KS, all=True), I("gurke", "1", "Gurke", OG, all=True, fresh=True), I("essig", "2 EL", "Essig", VS), I("zwiebeln", "1"), I("olivenoel", "3 EL"), BASIS("Paprikapulver, Kümmel, Dill, Salz, Pfeffer, Prise Zucker")],
    opt=[I("petersilie", "½ Bund", "Petersilie", OG)],
    steps=["Kartoffeln waschen, ungeschält in 1 cm große Würfel schneiden. Paprika und Zwiebel würfeln. Gurke in dünne Scheiben hobeln, mit Essig, Salz, einer Prise Zucker und Dill mischen und ziehen lassen.",
           "2 EL Öl in einer großen Pfanne erhitzen, Kartoffeln mit Deckel 10 Min. bei mittlerer Hitze garen, dann ohne Deckel 8 Min. knusprig braten, ab und zu wenden.",
           "Kartoffeln an den Rand schieben, 1 EL Öl in die Mitte, Veggie-Hack (trockenes aus der haltbaren Packung vorher 10 Min. in heißer Brühe einweichen und gut ausdrücken) darin 5 Min. krümelig braten. Zwiebel und Paprika dazu, 3 Min. mitbraten.",
           "Mit Paprikapulver, Kümmel, Salz und Pfeffer würzen und alles vermengen.",
           "Schmand mit 2 EL Wasser glatt rühren und als Klecks auf jede Portion geben, optional Petersilie drüber. Den Gurkensalat dazu servieren."])

rec(id="veggiehack_lasagne", t="Lasagne mit Veggie-Hack-Bolognese & Spinat", type="weekend", time="30 Min. Arbeit · 40 Min. Ofen", cost=2,
    cuisine="italienisch", protein="Veggie-Hack", carb="Lasagne", base="Tomate-Sahne", veg=["Spinat", "Karotte", "Tomate", "Zwiebel"], h=["soja", "gruen"],
    serv="3 Portionen", rest="Tag 2: in Stücken abgedeckt bei 180 °C 15 Min. – schmeckt aufgewärmt noch besser.", note="Wochenend-Klassiker: Bolognese mit Veggie-Hack, eine Lage Spinat, cremig überbacken.",
    ing=[I("lasagneplatten", "9–12", "Vollkorn-Lasagneplatten", VS), I("sojahack", "250 g", "Veggie-Hack (Kühlregal oder haltbar)", KS, all=True), I("passata", "500 g", "Passierte Tomaten", VS, use=1),
         I("tk_spinat", "6 Nocken", "TK-Blattspinat", TK), I("karotten", "1", "Karotten", OG, fresh=True), I("kochcreme", "250 ml", "Kochcreme", KS, all=True),
         I("kaese", "2 Handvoll", "Geriebener Käse", KS), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "2 EL"), BASIS("Oregano, Muskat, Salz, Pfeffer")],
    steps=["Ofen auf 190 °C vorheizen. Spinat in einer Schüssel antauen lassen. Zwiebel, Knoblauch und Karotte fein würfeln.",
           "Öl in einem Topf erhitzen, Veggie-Hack (trockenes aus der haltbaren Packung vorher 10 Min. in heißer Brühe einweichen und gut ausdrücken) 5 Min. krümelig braten, Zwiebel und Karotte 3 Min. mitbraten, Knoblauch 1 Min. Passierte Tomaten und 150 ml Wasser dazu, mit Oregano, Salz und Pfeffer würzen, 10 Min. köcheln.",
           "Kochcreme mit Muskat, Salz und der Hälfte des Käses verrühren. Spinat gut ausdrücken und salzen.",
           "In die Form schichten: etwas Bolognese, Lasagneplatten, Bolognese, Spinat, etwas Sahnesoße, Platten – so weiter, bis alles verbraucht ist. Oben Platten, darauf Sahnesoße und restlicher Käse.",
           "40 Min. backen, bis die Oberfläche goldbraun ist und ein Messer leicht durch die Platten geht. 5 Min. ruhen lassen, dann schneiden."])

rec(id="brokkoli_kartoffel_gratin", t="Brokkoli-Kartoffel-Gratin mit Käse", type="onepot", time="15 Min. Arbeit · 45 Min. Ofen", cost=1,
    cuisine="deutsch", protein="Käse & Ei", carb="Kartoffeln", base="Sahne", veg=["Brokkoli", "Zwiebel"], h=["gruen"],
    serv="3 Portionen", rest="Tag 2: abgedeckt bei 180 °C 15 Min. aufwärmen.", note="Kartoffeln und Brokkoli garen zusammen in der Eier-Sahne – mild und sättigend.",
    ing=[I("brokkoli", "1 Kopf", "Brokkoli", OG, all=True, fresh=True), I("kartoffeln", "700 g", "Kartoffeln", OG), I("kochcreme", "250 ml", "Kochcreme", KS, all=True),
         I("eier", "2", "Eier", KS, use=2), I("kaese", "2 Handvoll", "Geriebener Käse", KS), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), BASIS("Muskat, Salz, Pfeffer")],
    steps=["Ofen auf 200 °C vorheizen. Kartoffeln schälen und in 3 mm dünne Scheiben hobeln oder schneiden. Zwiebel in dünne Ringe schneiden.",
           "Brokkoli in kleine Röschen teilen, den Stiel schälen und in Scheiben schneiden.",
           "Kartoffelscheiben, Zwiebel und Brokkoli in einer Auflaufform mischen und leicht salzen.",
           "Kochcreme mit Eiern, gepresstem Knoblauch, Muskat, Salz, Pfeffer und der Hälfte des Käses verquirlen und darübergießen. Die Form abdecken (Deckel oder Alufolie).",
           "30 Min. abgedeckt backen, dann restlichen Käse darüberstreuen und offen 15 Min. backen, bis die Kartoffeln weich sind (mit einem Messer prüfen) und die Oberfläche goldbraun ist."])

rec(id="brokkoli_zitronen_nudeln", t="Brokkoli-Zitronen-Nudeln mit Feta & Walnüssen", type="onepot", time="20 Min. Topf", cost=1,
    cuisine="italienisch", protein="Feta", carb="Nudeln", base="Zitrone-Öl", veg=["Brokkoli", "Zwiebel"], h=["gruen", "nuesse"],
    serv="2 Portionen", rest="Tag 2: kalt als Nudelsalat mit etwas Zitronensaft.", note="Schnell und frisch: Brokkoli gart mit den Nudeln im selben Topf.",
    ing=[I("vollkornnudeln", "250 g", "Vollkorn-Penne", VS), I("brokkoli", "1 Kopf", "Brokkoli", OG, all=True, fresh=True), I("feta", "150 g", "Feta/Hirtenkäse", KS, all=True),
         I("zitrone", "1", "Zitrone", OG), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"), I("olivenoel", "3 EL"), BASIS("Chiliflocken, Salz, Pfeffer")],
    opt=[I("walnuesse", "1 Handvoll", "Walnüsse", VS)],
    steps=["Einen großen Topf Salzwasser aufkochen. Brokkoli in kleine Röschen teilen, den Stiel schälen und klein würfeln. Zwiebel und Knoblauch fein würfeln.",
           "Nudeln ins kochende Wasser geben. 4 Min. vor Ende der Garzeit den Brokkoli dazugeben und mitkochen.",
           "Währenddessen Öl in einer Pfanne erhitzen, Zwiebel 3 Min. dünsten, Knoblauch und Chiliflocken 1 Min. mitdünsten (optional Walnüsse grob hacken und mitrösten).",
           "Eine Tasse Nudelwasser abnehmen, dann Nudeln und Brokkoli abgießen und in die Pfanne geben.",
           "Zitronenschale fein abreiben, Saft auspressen. Beides mit 3–4 EL Nudelwasser unterrühren, Feta drüberbröseln, mit Salz und Pfeffer abschmecken."])

rec(id="brokkoli_kichererbsen_curry", t="Brokkoli-Kichererbsen-Curry mit Kokos, Ingwer & Reis", type="onepot", time="10 Min. Arbeit · 20 Min. Topf", cost=1,
    cuisine="indisch", protein="Kichererbsen", carb="Reis", base="Kokos-Curry", veg=["Brokkoli", "Zwiebel", "Tomate"], h=["gruen", "huelsen"],
    serv="3 Portionen", rest="Tag 2: aufwärmen, schmeckt durchgezogen noch besser.", note="Mild-würziges Curry, das Brokkoli und Ingwer verbraucht.",
    ing=[I("brokkoli", "1 Kopf", "Brokkoli", OG, all=True, fresh=True), I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("kokosmilch", "1 Dose", "Kokosmilch", VS, all=True),
         I("ingwer", "1 daumengroßes Stück", "Ingwer", OG), I("tomatenmark", "1 EL", "Tomatenmark", VS), I("reis", "150 g"), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"),
         I("olivenoel", "1 EL"), BASIS("Currypulver, Kurkuma, Salz")],
    opt=[I("limette", "½", "Limette", OG), I("koriander", "½ Bund", "Koriander", OG)],
    steps=["Reis nach Packung kochen. Zwiebel, Knoblauch und geschälten Ingwer fein würfeln. Brokkoli in Röschen teilen, Kichererbsen abgießen und abspülen.",
           "Öl in einem Topf erhitzen, Zwiebel 3 Min. dünsten. Knoblauch, Ingwer, Tomatenmark, 2 TL Currypulver und ½ TL Kurkuma 1 Min. mitrösten.",
           "Kokosmilch und 150 ml Wasser dazugeben, aufkochen. Kichererbsen und Brokkoli hineingeben, zugedeckt 8–10 Min. köcheln, bis der Brokkoli bissfest ist.",
           "Mit Salz abschmecken (optional Limettensaft und Koriander) und mit dem Reis servieren."])

rec(id="schupfnudeln_rahmspinat", t="Schupfnudeln mit Rahmspinat & Käse aus der Pfanne", type="onepot", time="20 Min. Pfanne", cost=1,
    cuisine="schwäbisch", protein="Käse", carb="Schupfnudeln", base="Sahne", veg=["Spinat", "Zwiebel"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: in der Pfanne mit einem Schuss Wasser erwärmen.", note="Schnell aus der Pfanne – Schupfnudeln werden knusprig, Spinat macht's grün.",
    ing=[I("schupfnudeln", "500 g", "Schupfnudeln", KS, all=True), I("tk_spinat", "6 Nocken", "TK-Blattspinat", TK), I("kochcreme", "150 ml", "Kochcreme", KS, all=True),
         I("kaese", "1 Handvoll", "Geriebener Käse", KS), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), I("olivenoel", "2 EL"), BASIS("Muskat, Salz, Pfeffer")],
    steps=["Spinat in einer Schüssel antauen lassen. Zwiebel und Knoblauch fein würfeln.",
           "Öl in einer großen Pfanne erhitzen, Schupfnudeln darin 6–8 Min. rundum goldbraun braten, dann herausnehmen.",
           "Zwiebel in der Pfanne 3 Min. dünsten, Knoblauch 1 Min. mitdünsten. Spinat und Kochcreme dazu, mit Muskat, Salz und Pfeffer würzen und 3 Min. köcheln.",
           "Schupfnudeln zurück in die Pfanne geben, Käse darüberstreuen, Deckel drauf und 2 Min. schmelzen lassen."])

rec(id="kaesspatzen_spinat", t="Kässpatzen-Pfanne mit Spinat & Röstzwiebeln", type="onepot", time="20 Min. Pfanne", cost=1,
    cuisine="schwäbisch", protein="Käse", carb="Spätzle", base="Käse", veg=["Spinat", "Zwiebel"], h=["gruen"],
    serv="2 Portionen", rest="Tag 2: in der Pfanne mit einem Schuss Wasser erwärmen.", note="Fertige Kässpatzen aus dem Kühlregal, mit Spinat aufgewertet – in 20 Minuten.",
    ing=[I("kaesspatzen", "1 Packung", "Kässpatzen (Kühlregal)", KS, all=True), I("tk_spinat", "4 Nocken", "TK-Blattspinat", TK), I("zwiebeln", "2"),
         I("butter", "1 EL"), I("olivenoel", "1 EL"), BASIS("Muskat, Salz, Pfeffer")],
    opt=[I("feldsalat", "100 g", "Feldsalat", OG)],
    steps=["Spinat in einer Schüssel antauen lassen. Zwiebeln in feine Ringe schneiden.",
           "Öl in einer Pfanne erhitzen, Zwiebelringe bei mittlerer Hitze 10 Min. goldbraun und knusprig rösten, herausnehmen und leicht salzen.",
           "Butter in die Pfanne geben, Kässpatzen darin 5 Min. braten, bis sie heiß sind und der Käse schmilzt.",
           "Spinat gut ausdrücken, unterheben und 2 Min. mitbraten, mit Muskat und Pfeffer würzen.",
           "Mit den Röstzwiebeln obendrauf servieren, optional mit Feldsalat."])

rec(id="oliven_ofennudeln", t="Ofen-Nudeln mit Oliven, Feta, Tomaten & Zucchini", type="onepot", time="10 Min. Arbeit · 30 Min. Ofen", cost=2,
    cuisine="griechisch", protein="Feta", carb="Nudeln", base="Tomate", veg=["Zucchini", "Tomate", "Zwiebel"], h=["gruen"],
    serv="3 Portionen", rest="Tag 2: aufwärmen oder kalt als Nudelsalat.", note="Alles roh in die Form – die Nudeln garen in der Tomatensoße. Verbraucht offene Oliven.",
    ing=[I("vollkornnudeln", "250 g", "Vollkorn-Penne", VS), I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("oliven", "1 Glas oder Rest", "Oliven", KS, all=True),
         I("feta", "150 g", "Feta/Hirtenkäse", KS, all=True), I("zucchini", "1", "Zucchini", OG, all=True, fresh=True), I("zwiebeln", "1"), I("knoblauch", "2 Zehen"),
         I("bruehe", "400 ml"), I("olivenoel", "2 EL"), BASIS("Oregano, Salz, Pfeffer")],
    opt=[I("kapern", "1 EL", "Kapern", VS)],
    steps=["Ofen auf 200 °C vorheizen. Zwiebel in Streifen, Knoblauch in Scheiben, Zucchini in Würfel schneiden. Oliven abtropfen lassen und halbieren.",
           "Nudeln roh mit Zwiebel, Knoblauch, Zucchini und Oliven in einer Auflaufform verteilen.",
           "Passierte Tomaten mit 400 ml heißer Brühe, Öl, Oregano und Pfeffer verrühren und darübergießen. Alle Nudeln müssen bedeckt sein.",
           "Abgedeckt 20 Min. backen, einmal umrühren, Feta drüberbröseln und offen 10 Min. weiterbacken, bis die Nudeln weich sind. Optional Kapern drüber."])

rec(id="wuerstchen_gulasch", t="Paprika-Kartoffel-Gulasch mit veganen Würstchen", type="onepot", time="10 Min. Arbeit · 30 Min. Topf", cost=1,
    cuisine="ungarisch", protein="vegane Würstchen", carb="Kartoffeln", base="Tomate-Paprika", veg=["Paprika", "Zwiebel", "Tomate"], h=["rot", "deftig"],
    serv="3 Portionen", rest="Tag 2: schmeckt aufgewärmt noch besser – einfrieren geht auch.", note="Deftiger Eintopf, der vegane Würstchen verbraucht.",
    ing=[I("wiener", "1 Packung", "Vegane Würstchen", KS, all=True), I("kartoffeln", "700 g", "Kartoffeln", OG), I("paprika", "2", "Paprika", OG, all=True, fresh=True),
         I("passata", "500 g", "Passierte Tomaten", VS, use=1), I("tomatenmark", "1 EL", "Tomatenmark", VS), I("zwiebeln", "2"), I("knoblauch", "1 Zehe"),
         I("bruehe", "600 ml"), I("olivenoel", "1 EL"), BASIS("Paprika edelsüß, Kümmel, Majoran, Salz")],
    opt=[I("schmand", "2 EL", "Schmand", KS)],
    steps=["Zwiebeln würfeln, Kartoffeln schälen und in 2 cm große Würfel schneiden, Paprika in Stücke schneiden, Würstchen in Scheiben.",
           "Öl in einem Topf erhitzen, Zwiebeln 4 Min. goldgelb braten. Tomatenmark und 1 EL Paprikapulver 1 Min. mitrösten (nicht zu heiß, sonst wird Paprika bitter).",
           "Kartoffeln, Paprika, passierte Tomaten, 600 ml Brühe, Kümmel und Majoran dazu, aufkochen und zugedeckt 20 Min. köcheln.",
           "Würstchen und gepressten Knoblauch dazugeben, 5 Min. ziehen lassen. Mit Salz abschmecken, optional mit einem Klecks Schmand."])

rec(id="suesskartoffel_linsen_suppe", t="Süßkartoffel-Linsen-Suppe mit Ingwer & Kokos", type="onepot", time="10 Min. Arbeit · 25 Min. Topf", cost=1,
    cuisine="orientalisch", protein="Rote Linsen", carb="Brot", base="Kokos", veg=["Süßkartoffel", "Zwiebel", "Karotte"], h=["huelsen", "orange"],
    serv="3 Portionen", rest="Tag 2: mit einem Schuss Wasser aufwärmen – dickt nach.", note="Samtige Suppe, die Süßkartoffeln und Ingwer verbraucht.",
    ing=[I("suesskartoffel", "2", "Süßkartoffel", OG, all=True, fresh=True), I("rote_linsen", "150 g", "Rote Linsen", VS), I("kokosmilch", "1 Dose", "Kokosmilch", VS, all=True),
         I("ingwer", "1 daumengroßes Stück", "Ingwer", OG), I("karotten", "1", "Karotten", OG, fresh=True), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"),
         I("bruehe", "700 ml"), I("olivenoel", "1 EL"), BASIS("Currypulver, Kreuzkümmel, Salz")],
    opt=[I("schwarzbrot", "2 Scheiben", "Vollkornbrot", KS), I("limette", "½", "Limette", OG)],
    steps=["Süßkartoffeln und Karotte schälen und in 2 cm große Würfel schneiden. Zwiebel, Knoblauch und geschälten Ingwer fein würfeln. Linsen in einem Sieb abspülen.",
           "Öl in einem Topf erhitzen, Zwiebel 3 Min. dünsten, Knoblauch, Ingwer, 1 TL Currypulver und ½ TL Kreuzkümmel 1 Min. mitrösten.",
           "Süßkartoffeln, Karotte, Linsen und 700 ml Brühe dazugeben, aufkochen und zugedeckt 20 Min. köcheln, bis alles weich ist.",
           "Kokosmilch dazugeben und alles fein pürieren. Ist die Suppe zu dick, etwas Wasser zugeben. Mit Salz (optional Limettensaft) abschmecken, mit Brot servieren."])

for _rid, _fam in {"veggiehack_bolo": "ofenpasta", "veggiehack_paprika": "blech", "veggiehack_bauernpfanne": "kartoffelauflauf", "veggiehack_lasagne": "ofenpasta",
                   "brokkoli_kartoffel_gratin": "kartoffelauflauf", "brokkoli_zitronen_nudeln": "ofenpasta", "brokkoli_kichererbsen_curry": "curry",
                   "schupfnudeln_rahmspinat": "spaetzle", "kaesspatzen_spinat": "spaetzle", "oliven_ofennudeln": "ofenpasta", "wuerstchen_gulasch": "eintopf",
                   "suesskartoffel_linsen_suppe": "cremesuppe"}.items():
    get(_rid)["fam"] = _fam

# ---------- Spontan-Einkauf: Rezepte für frische Zutaten, die bisher in höchstens 2 Rezepten vorkamen ----------
rec(id="fenchel_orangen_couscous", t="Couscous-Salat mit Fenchel, Orange, Kichererbsen & Feta", type="onepot", time="20 Min., ohne Ofen", cost=1,
    cuisine="orientalisch", protein="Kichererbsen & Feta", carb="Couscous", base="Zitrone-Öl", veg=["Fenchel", "Orange", "Petersilie"], h=["gruen", "huelsen"],
    serv="2 Portionen", rest="Tag 2: kalt als Salat, schmeckt durchgezogen noch besser.", note="Frisch und schnell – verbraucht Fenchel und Orangen.",
    ing=[I("couscous", "150 g", "Couscous", VS), I("fenchel", "1 Knolle", "Fenchel", OG, all=True, fresh=True), I("orangen", "2", "Orangen", OG, all=True),
         I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("feta", "100 g", "Feta/Hirtenkäse", KS, all=True), I("zitrone", "1", "Zitrone", OG),
         I("petersilie", "½ Bund", "Petersilie", OG, fresh=True), I("bruehe", "200 ml"), I("olivenoel", "3 EL"), BASIS("Kreuzkümmel, Salz, Pfeffer")],
    steps=["Brühe aufkochen. Couscous in eine Schüssel geben, mit der kochenden Brühe übergießen, abdecken und 5 Min. quellen lassen, dann mit einer Gabel auflockern und etwas abkühlen lassen.",
           "Fenchel halbieren, den harten Strunk keilförmig herausschneiden und den Fenchel in sehr dünne Streifen hobeln oder schneiden. Das Fenchelgrün hacken und aufheben.",
           "Orangen schälen, dabei auch die weiße Haut entfernen, und in Stücke schneiden. Kichererbsen abgießen und abspülen.",
           "Saft der Zitrone mit Öl, Kreuzkümmel, Salz und Pfeffer verrühren.",
           "Couscous mit Fenchel, Orangen, Kichererbsen, gehackter Petersilie und dem Dressing mischen. Feta darüberbröseln und mit dem Fenchelgrün bestreuen."])

rec(id="ofen_fenchel_bohnen", t="Ofen-Fenchel mit Kartoffeln, weißen Bohnen, Zitrone & Parmesan", type="onepot", time="15 Min. Arbeit · 40 Min. Ofen", cost=1,
    cuisine="italienisch", protein="Weiße Bohnen & Parmesan", carb="Kartoffeln", base="Zitrone-Öl", veg=["Fenchel", "Zwiebel", "Tomate"], h=["gruen", "huelsen"],
    serv="2–3 Portionen", rest="Tag 2: bei 200 °C 10 Min. aufwärmen.", note="Ein Blech: Fenchel wird im Ofen süß und weich.",
    ing=[I("fenchel", "2 Knollen", "Fenchel", OG, all=True, fresh=True), I("kartoffeln", "600 g", "Kartoffeln", OG), I("weisse_bohnen", "1 Dose", "Weiße Bohnen", VS, all=True),
         I("parmesan", "40 g", "Parmesan/Hartkäse", KS), I("zitrone", "1", "Zitrone", OG), I("zwiebeln", "1"), I("knoblauch", "3 Zehen"), I("olivenoel", "3 EL"),
         BASIS("Oregano, Chiliflocken, Salz, Pfeffer")],
    opt=[I("kirschtomaten", "200 g", "Kirschtomaten", OG)],
    steps=["Ofen auf 220 °C vorheizen. Kartoffeln waschen und in Spalten schneiden, mit 1 EL Öl und Salz aufs Blech geben und 15 Min. vorbacken.",
           "Fenchel halbieren, Strunk herausschneiden und in Spalten schneiden. Zwiebel in Spalten schneiden, Knoblauchzehen andrücken. Bohnen abgießen und abspülen.",
           "Fenchel, Zwiebel, Knoblauch und Bohnen (optional Kirschtomaten) mit dem restlichen Öl, Oregano, Chiliflocken, Salz und abgeriebener Zitronenschale mischen und zu den Kartoffeln aufs Blech geben.",
           "25 Min. backen, bis der Fenchel weich ist und an den Rändern bräunt. Nach der Hälfte einmal wenden.",
           "Mit Zitronensaft beträufeln und Parmesan darüberhobeln."])

rec(id="ziegenkaese_spinat_pasta", t="Spinat-Pasta mit Ziegenfrischkäse, Zitrone & Walnüssen", type="onepot", time="20 Min. Topf", cost=2,
    cuisine="französisch", protein="Ziegenfrischkäse", carb="Nudeln", base="Käsesahne", veg=["Spinat", "Zwiebel"], h=["gruen", "nuesse"],
    serv="2 Portionen", rest="Tag 2: in der Pfanne mit einem Schuss Wasser erwärmen.", note="Cremig ohne Sahne – der Ziegenfrischkäse schmilzt zur Soße.",
    ing=[I("vollkornnudeln", "250 g", "Vollkorn-Penne", VS), I("ziegenkaese", "150 g", "Ziegenfrischkäse", KS, all=True), I("tk_spinat", "6 Nocken", "TK-Blattspinat", TK),
         I("zitrone", "½", "Zitrone", OG), I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), I("olivenoel", "1 EL"), BASIS("Muskat, Salz, Pfeffer")],
    opt=[I("walnuesse", "1 Handvoll", "Walnüsse", VS)],
    steps=["Spinat in einer Schüssel antauen lassen. Zwiebel und Knoblauch fein würfeln. Reichlich Salzwasser aufkochen und die Nudeln darin bissfest kochen.",
           "Öl in einer großen Pfanne erhitzen, Zwiebel 3 Min. dünsten, Knoblauch 1 Min. mitdünsten. Spinat dazugeben und 4 Min. mitgaren, mit Muskat, Salz und Pfeffer würzen.",
           "Eine Tasse Nudelwasser abnehmen, Nudeln abgießen und in die Pfanne geben.",
           "Ziegenfrischkäse in Stücken und 4–5 EL Nudelwasser dazugeben und unterrühren, bis eine cremige Soße entsteht. Mit Zitronenabrieb und etwas Saft abschmecken.",
           "Optional grob gehackte Walnüsse in einer trockenen Pfanne kurz rösten und darüberstreuen."])

rec(id="quark_nudelauflauf", t="Nudelauflauf mit Quark, Spinat & Tomaten", type="onepot", time="15 Min. Arbeit · 30 Min. Ofen", cost=1,
    cuisine="deutsch", protein="Quark & Käse", carb="Nudeln", base="Quark", veg=["Spinat", "Tomate", "Zwiebel"], h=["gruen"],
    serv="3 Portionen", rest="Tag 2: in Stücken bei 180 °C 15 Min. aufwärmen.", note="Viel Eiweiß dank Quark – verbraucht Quark und frische Tomaten.",
    ing=[I("vollkornnudeln", "250 g", "Vollkorn-Penne", VS), I("quark", "250 g", "Magerquark", KS, all=True), I("tk_spinat", "6 Nocken", "TK-Blattspinat", TK),
         I("tomaten", "3", "Tomaten", OG, all=True, fresh=True), I("eier", "2", "Eier", KS, use=2), I("kaese", "1 Handvoll", "Geriebener Käse", KS),
         I("zwiebeln", "1"), I("knoblauch", "1 Zehe"), BASIS("Muskat, Oregano, Salz, Pfeffer")],
    steps=["Ofen auf 200 °C vorheizen. Nudeln in Salzwasser 2 Min. kürzer als auf der Packung kochen und abgießen. Spinat antauen lassen und gut ausdrücken.",
           "Zwiebel und Knoblauch fein würfeln. Tomaten in Scheiben schneiden.",
           "Quark mit Eiern, Zwiebel, Knoblauch, Muskat, Salz und Pfeffer glatt rühren, Spinat untermischen.",
           "Nudeln mit der Quarkmasse mischen und in eine Auflaufform geben. Tomatenscheiben darauflegen, mit Oregano und etwas Salz würzen und den Käse darüberstreuen.",
           "30 Min. backen, bis die Masse gestockt und der Käse goldbraun ist. 5 Min. stehen lassen, dann servieren."])

rec(id="panzanella_bohnen", t="Brotsalat (Panzanella) mit Tomaten, Gurke, weißen Bohnen & Basilikum", type="onepot", time="20 Min., ohne Ofen", cost=1,
    cuisine="italienisch", protein="Weiße Bohnen", carb="Brot", base="Essig-Öl", veg=["Tomate", "Gurke", "Zwiebel"], h=["gruen", "huelsen"],
    serv="2 Portionen", rest="Am besten frisch – Brot und Dressing getrennt aufbewahren.", note="Verwertet Brot vom Vortag, Tomaten und Gurke.",
    ing=[I("schwarzbrot", "4 Scheiben", "Vollkornbrot", KS, all=True), I("tomaten", "4", "Tomaten", OG, all=True, fresh=True), I("gurke", "1", "Gurke", OG, all=True, fresh=True),
         I("weisse_bohnen", "1 Dose", "Weiße Bohnen", VS, all=True), I("basilikum", "1 Topf", "Basilikum", OG, fresh=True), I("essig", "2 EL", "Essig", VS),
         I("zwiebeln", "1 rote"), I("knoblauch", "1 Zehe"), I("olivenoel", "4 EL"), BASIS("Salz, Pfeffer")],
    opt=[I("feta", "100 g", "Feta/Hirtenkäse", KS)],
    steps=["Brot in 2 cm große Würfel schneiden. 2 EL Öl in einer Pfanne erhitzen und die Brotwürfel darin 5 Min. rundum knusprig rösten.",
           "Tomaten grob würfeln, Gurke längs halbieren und in Scheiben schneiden, rote Zwiebel in feine Ringe schneiden. Bohnen abgießen und abspülen.",
           "Essig mit restlichem Öl, gepresstem Knoblauch, Salz und Pfeffer verrühren.",
           "Tomaten, Gurke, Zwiebel, Bohnen und Dressing mischen und 5 Min. ziehen lassen – die Tomaten geben Saft ab.",
           "Kurz vor dem Essen Brotwürfel und Basilikumblätter unterheben, optional Feta darüberbröseln."])

rec(id="rote_bete_linsen_ofen", t="Ofen-Rote-Bete mit Linsen, Ziegenfrischkäse & Walnüssen", type="onepot", time="15 Min. Arbeit · 45 Min. Ofen", cost=2,
    cuisine="europäisch", protein="Linsen & Ziegenfrischkäse", carb="Linsen", base="Balsamico-Öl", veg=["Rote Bete", "Zwiebel", "Feldsalat"], h=["huelsen", "rot", "nuesse"],
    serv="2–3 Portionen", rest="Tag 2: kalt als Salat oder kurz aufwärmen.", note="Erdig-süß aus dem Ofen – verbraucht Rote Bete und Ziegenfrischkäse.",
    ing=[I("rote_bete", "4", "Rote Bete (roh)", OG, all=True, fresh=True), I("linsen", "150 g", "Linsen (grün/braun)", VS), I("ziegenkaese", "150 g", "Ziegenfrischkäse", KS, all=True),
         I("walnuesse", "1 Handvoll", "Walnüsse", VS), I("essig", "2 EL", "Essig", VS), I("zwiebeln", "1 rote"), I("olivenoel", "3 EL"), BASIS("Thymian, Salz, Pfeffer, Prise Zucker")],
    opt=[I("feldsalat", "100 g", "Feldsalat", OG)],
    steps=["Ofen auf 200 °C vorheizen. Rote Bete schälen (am besten mit Handschuhen) und in Spalten schneiden, Zwiebel in Spalten schneiden.",
           "Rote Bete und Zwiebel auf einem Blech mit 2 EL Öl, Thymian und Salz mischen und 40–45 Min. rösten, bis sie weich sind (mit einem Messer prüfen).",
           "Inzwischen die Linsen abspülen und in reichlich Wasser 20–25 Min. bissfest kochen, abgießen.",
           "Linsen noch warm mit Essig, restlichem Öl, Salz, Pfeffer und einer Prise Zucker mischen.",
           "Linsen auf Teller geben, Rote Bete daraufsetzen, Ziegenfrischkäse in Klecksen darauf verteilen und mit grob gehackten Walnüssen bestreuen. Optional mit Feldsalat."])

rec(id="halloumi_wraps", t="Halloumi-Wraps mit Paprika, Gurke & Joghurt-Minz-Dip", type="onepot", time="20 Min. Pfanne", cost=2,
    cuisine="griechisch", protein="Halloumi", carb="Wraps", base="Joghurt", veg=["Paprika", "Gurke", "Zwiebel"], h=["gruen", "rot"],
    serv="2 Portionen", rest="Am besten frisch – Halloumi wird kalt fest.", note="Schnell aus der Pfanne – verbraucht Halloumi, Paprika und Gurke.",
    ing=[I("halloumi", "1 Packung (225 g)", "Halloumi", KS, all=True), I("wraps", "4", "Wraps", VS), I("paprika", "2", "Paprika", OG, all=True, fresh=True),
         I("gurke", "½", "Gurke", OG, fresh=True), I("naturjoghurt", "150 g", "Naturjoghurt", KS), I("zitrone", "½", "Zitrone", OG), I("zwiebeln", "1 rote"),
         I("knoblauch", "1 Zehe"), I("olivenoel", "1 EL"), BASIS("Minze getrocknet, Paprikapulver, Salz")],
    opt=[I("minze", "½ Bund", "Minze (frisch oder TK)", OG)],
    steps=["Paprika in Streifen, rote Zwiebel in Ringe schneiden. Gurke grob raspeln und leicht ausdrücken.",
           "Joghurt mit Gurke, gepresstem Knoblauch, Minze, einem Spritzer Zitronensaft und Salz zum Dip verrühren.",
           "Halloumi in 1 cm dicke Scheiben schneiden. Öl in einer Pfanne erhitzen, Paprika und Zwiebel 5 Min. braten, mit Paprikapulver und Salz würzen, herausnehmen.",
           "Halloumi in derselben Pfanne ohne weiteres Öl je Seite 2 Min. goldbraun braten.",
           "Wraps kurz in der trockenen Pfanne erwärmen, mit Dip bestreichen und mit Paprika, Zwiebel und Halloumi füllen."])

rec(id="wurzelgemuese_kraeuterquark", t="Ofen-Wurzelgemüse mit Pastinaken, Karotten, Kichererbsen & Kräuterquark", type="onepot", time="15 Min. Arbeit · 35 Min. Ofen", cost=1,
    cuisine="deutsch", protein="Kichererbsen & Quark", carb="Kartoffeln", base="Kräuterquark", veg=["Pastinaken", "Karotte", "Zwiebel", "Petersilie"], h=["gruen", "huelsen", "orange"],
    serv="2–3 Portionen", rest="Tag 2: Gemüse bei 200 °C aufbacken, Quark kalt dazu.", note="Ein Blech Wintergemüse – verbraucht Pastinaken, Karotten und Quark.",
    ing=[I("pastinaken", "3", "Pastinaken", OG, all=True, fresh=True), I("karotten", "3", "Karotten", OG, fresh=True), I("kartoffeln", "400 g", "Kartoffeln", OG),
         I("kichererbsen", "1 Dose", "Kichererbsen", VS, use=1), I("quark", "250 g", "Magerquark", KS, all=True), I("petersilie", "½ Bund", "Petersilie", OG, fresh=True),
         I("zwiebeln", "1 rote"), I("knoblauch", "1 Zehe"), I("olivenoel", "3 EL"), BASIS("Paprikapulver, Kreuzkümmel, Salz, Pfeffer")],
    steps=["Ofen auf 210 °C vorheizen. Pastinaken, Karotten und Kartoffeln schälen und in gleich große Stifte schneiden, Zwiebel in Spalten. Kichererbsen abgießen und trockentupfen.",
           "Alles auf einem Blech mit Öl, Paprikapulver, Kreuzkümmel und Salz mischen und gleichmäßig verteilen.",
           "30–35 Min. rösten, nach der Hälfte einmal wenden, bis das Gemüse weich ist und Röstspuren hat und die Kichererbsen knusprig sind.",
           "Quark mit gehackter Petersilie, gepresstem Knoblauch, Salz, Pfeffer und 2–3 EL Wasser glatt rühren.",
           "Ofengemüse mit dem Kräuterquark servieren."])

rec(id="avocado_bohnen_bowl", t="Bohnen-Bowl mit Avocado, Mais, Tomaten & Limettenreis", type="onepot", time="25 Min., ein Topf", cost=1,
    cuisine="mexikanisch", protein="Schwarze Bohnen", carb="Reis", base="Limette", veg=["Avocado", "Tomate", "Mais", "Zwiebel"], h=["huelsen", "gruen"],
    serv="2 Portionen", rest="Tag 2: Reis und Bohnen aufwärmen, Avocado frisch.", note="Bunte Bowl – verbraucht Avocado und frische Tomaten.",
    ing=[I("reis", "150 g"), I("schwarze_bohnen", "1 Dose", "Schwarze Bohnen", VS, use=1), I("avocado", "1", "Avocado", OG, all=True, fresh=True),
         I("mais", "1 Dose", "Mais", VS, use=1), I("tomaten", "2", "Tomaten", OG, all=True, fresh=True), I("limette", "1", "Limette", OG),
         I("zwiebeln", "1 rote"), I("olivenoel", "1 EL"), BASIS("Kreuzkümmel, Chili, Salz")],
    opt=[I("naturjoghurt", "3 EL", "Naturjoghurt", KS), I("koriander", "½ Bund", "Koriander", OG)],
    steps=["Reis nach Packungsangabe kochen und mit dem Saft einer halben Limette und etwas Salz mischen.",
           "Bohnen und Mais abgießen und abspülen. Rote Zwiebel fein würfeln, die Hälfte davon in einer kleinen Pfanne mit dem Öl 3 Min. dünsten.",
           "Bohnen, Mais, Kreuzkümmel, Chili und 3 EL Wasser zur Zwiebel geben, salzen und 5 Min. erhitzen.",
           "Tomaten würfeln und mit der restlichen rohen Zwiebel, Salz und etwas Limettensaft mischen. Avocado halbieren, entkernen, in Würfel schneiden und mit Limettensaft beträufeln.",
           "Reis in Schalen verteilen, Bohnen-Mais, Tomaten und Avocado darauf anrichten. Optional mit Joghurt und Koriander."])

for _rid, _fam in {"fenchel_orangen_couscous": "getreide", "ofen_fenchel_bohnen": "blech", "ziegenkaese_spinat_pasta": "ofenpasta", "quark_nudelauflauf": "ofenpasta",
                   "panzanella_bohnen": "salat", "rote_bete_linsen_ofen": "blech", "halloumi_wraps": "wrap", "wurzelgemuese_kraeuterquark": "blech",
                   "avocado_bohnen_bowl": "bowl"}.items():
    get(_rid)["fam"] = _fam

# ---------- Anleitungen ausführlicher (die 30 knappsten) ----------
exec(open(__import__("os").path.join(__import__("os").path.dirname(__file__), "steps_detail.py"), encoding="utf-8").read())
for _rid, _st in STEPS.items():
    get(_rid)["steps"] = _st
# zweite Runde: alle bisher knappen Anleitungen ausführlich (steps_detail2.py)
exec(open(__import__("os").path.join(__import__("os").path.dirname(__file__), "steps_detail2.py"), encoding="utf-8").read())
for _rid, _st in STEPS2.items():
    get(_rid)["steps"] = _st
# Zubereitung: unter der Woche ein Kochgeschirr – Ofen, Pfanne oder Topf, je nachdem was sinnvoller ist (methods.py)
exec(open(__import__("os").path.join(__import__("os").path.dirname(__file__), "methods.py"), encoding="utf-8").read())
for _rid in ("gemuese_lasagne", "teriyaki_tofu", "shepherds_pie"):   # Anleitung brät in Öl an
    if not any(i["k"] == "olivenoel" for i in get(_rid)["ing"]):
        get(_rid)["ing"].append(I("olivenoel", "1 EL"))

# Tage, die ein Gericht reicht (aus der Portionenzahl, für eine Person: 2–3 Tage)
import re as _re
for _r in R:
    _n = int(_re.match(r"\d+", _r["serv"]).group())
    _r["days"] = max(2, min(3, _n))

# Frühstück, Abendbrot & Snacks (Seite „Frühstück“)
exec(open(__import__("os").path.join(__import__("os").path.dirname(__file__), "snacks.py"), encoding="utf-8").read())
