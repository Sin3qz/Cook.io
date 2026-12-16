# Zubereitung überarbeitet: unter der Woche genau EIN Kochgeschirr – Ofen (eine Form/ein Blech), Pfanne oder Topf –,
# je nachdem, was für das Gericht sinnvoller ist. Wasserkocher zählt nicht. Was zwingend zwei Töpfe braucht, ist ein Wochenend-Rezept.
# Wird in recipes.py nach den ausführlichen Anleitungen ausgeführt (überschreibt Titel, Zeit, Typ und Schritte).

METHOD = {
    # ---------- Pfanne statt Ofen: klassische Pfannengerichte, schneller und knuspriger ----------
    "schupfnudel_auflauf": dict(
        ing={"sauerkraut": "1 Beutel à 500 g"},
        t="Schupfnudel-Sauerkraut-Pfanne mit Apfel & veganen Würstchen", time="25 Min. Pfanne",
        steps=["Zwiebel in Streifen schneiden. Apfel vierteln, entkernen und klein würfeln. Würstchen in Scheiben schneiden. Sauerkraut in einem Sieb abtropfen lassen und leicht ausdrücken.",
               "Öl in einer großen Pfanne bei mittlerer bis hoher Hitze erhitzen. Schupfnudeln in einer Lage hineingeben und 6–8 Min. goldbraun braten, nur ab und zu wenden. Herausnehmen.",
               "Würstchen und Zwiebel in derselben Pfanne 3–4 Min. anbraten.",
               "Apfel, Sauerkraut, ½ TL Kümmel und eine Prise Paprikapulver dazugeben und 5 Min. unter gelegentlichem Wenden mitbraten.",
               "Schupfnudeln wieder unterheben, 2 Min. durchschwenken, mit Salz und Pfeffer abschmecken und sofort servieren."]),
    "kaesspatzen_brokkoli": dict(
        t="Kässpatzen mit Röstzwiebeln & Feldsalat", time="20 Min. Pfanne",
        steps=["Zwiebeln halbieren und in dünne Ringe schneiden. Feldsalat waschen und trocken schleudern.",
               "Butter in einer großen Pfanne bei mittlerer Hitze schmelzen, Zwiebeln darin 10–12 Min. goldbraun und knusprig braten, öfter wenden, leicht salzen und herausnehmen.",
               "Kässpatzen in dieselbe Pfanne geben und bei mittlerer Hitze 6–8 Min. braten, dabei ab und zu wenden, bis sie heiß sind und der Käse schmilzt.",
               "Für das Dressing Essig, Öl, Salz und optional Senf in der Salatschüssel verrühren, Feldsalat erst kurz vor dem Essen untermischen (optional Walnüsse darüber).",
               "Kässpatzen mit den Röstzwiebeln obendrauf servieren, Salat dazu."]),
    "spaetzle_pfanne": dict(
        t="Krautspätzle aus der Pfanne mit Weißkohl & Röstzwiebeln", time="30 Min. Pfanne",
        steps=["Gefrorene Spätzle am besten über Nacht im Kühlschrank auftauen lassen (gefroren geht auch, dann 3 Min. länger braten).",
               "Kohl vierteln, den harten Strunk herausschneiden und den Kohl in feine Streifen schneiden. Zwiebeln in Ringe schneiden.",
               "1 EL Butter in einer großen Pfanne erhitzen, Speckwürfel und Zwiebeln 5 Min. kräftig anbraten.",
               "Kohl dazugeben, mit Kümmel und Salz würzen und bei mittlerer Hitze 10–12 Min. braten, bis er weich ist und leicht bräunt. 2–3 EL Wasser dazu, falls er ansetzt.",
               "Restliche Butter und Spätzle dazugeben und 6–8 Min. mitbraten, bis die Spätzle goldbraune Ränder haben. Mit Pfeffer abschmecken."]),
    "wirsing_gnocchi": dict(
        add=[("olivenoel", "1 EL")],
        t="Gnocchi-Wirsing-Pfanne mit Räuchertofu", time="25 Min. Pfanne",
        steps=["Vom Wirsing die äußeren Blätter entfernen, den harten Strunk herausschneiden und den Rest in 1 cm breite Streifen schneiden. Zwiebel in feine Streifen, Räuchertofu in kleine Würfel schneiden.",
               "1 EL Öl in einer großen Pfanne erhitzen, Gnocchi (roh, direkt aus der Packung) darin 6–8 Min. goldbraun braten, ab und zu wenden. Herausnehmen.",
               "Räuchertofu und Zwiebel in derselben Pfanne 4 Min. anbraten. Wirsing dazugeben, mit einer Prise Kümmel und Salz würzen und 5–6 Min. braten, bis er zusammenfällt.",
               "Kochcreme dazugießen, mit Muskat würzen und 2 Min. köcheln lassen.",
               "Gnocchi unterheben, Käse darüberstreuen, Deckel auflegen und 2 Min. ziehen lassen, bis der Käse schmilzt."]),
    "ofen_frittata": dict(
        t="Spanische Tortilla aus der Pfanne mit Kartoffeln & Erbsen", time="30 Min. Pfanne",
        steps=["Kartoffeln schälen und in dünne Scheiben schneiden, Zwiebel in feine Streifen schneiden.",
               "Öl in einer beschichteten Pfanne (ca. 24 cm) erhitzen, Kartoffeln und Zwiebel darin bei mittlerer Hitze 12–15 Min. braten, bis die Kartoffeln weich sind. Gefrorene Erbsen die letzten 3 Min. mitbraten.",
               "Eier mit Salz, Pfeffer und einer Prise Chili verquirlen und gleichmäßig über das Gemüse gießen.",
               "Hitze auf niedrig stellen, Deckel auflegen und 12–15 Min. stocken lassen, bis die Mitte fest ist (Messerprobe: nichts Flüssiges mehr).",
               "Auf ein Brett gleiten lassen, in Stücke schneiden und mit Schwarzbrot servieren."]),
    "shakshuka": dict(type="onepot", time="35 Min. Pfanne"),

    # ---------- Topf statt Ofen: Eintöpfe, Suppen, Chili ----------
    "linseneintopf": dict(
        add=[("olivenoel", "1 EL")],
        t="Linseneintopf mit Karotten, Kartoffeln & veganen Würstchen", time="15 Min. Arbeit · 35 Min. Topf",
        steps=["Karotten und Kartoffeln schälen und würfeln (1 cm), Lauch in Ringe schneiden und waschen, Zwiebel würfeln. Linsen in einem Sieb abspülen. Brühe im Wasserkocher aufkochen.",
               "Etwas Öl in einem großen Topf erhitzen, Zwiebel und Lauch 3 Min. andünsten.",
               "Linsen, Karotten, Kartoffeln, Lorbeer, Majoran und die heiße Brühe dazugeben, aufkochen und zugedeckt bei kleiner Hitze 30 Min. köcheln, bis Linsen und Kartoffeln weich sind.",
               "Würstchen in Scheiben schneiden und die letzten 5 Min. mitziehen lassen.",
               "Lorbeer herausnehmen, mit Essig und Salz abschmecken."]),
    "ofen_minestrone": dict(
        add=[("olivenoel", "1 EL")],
        t="Minestrone mit weißen Bohnen, Nudeln & Pesto", time="15 Min. Arbeit · 30 Min. Topf",
        steps=["Karotten und Zucchini würfeln, Lauch in dünne Ringe schneiden und waschen, Knoblauch hacken. Brühe im Wasserkocher aufkochen.",
               "Etwas Öl in einem großen Topf erhitzen, Karotten, Lauch und Knoblauch 4 Min. andünsten.",
               "Zucchini, abgespülte weiße Bohnen, passierte Tomaten, Oregano und die heiße Brühe dazugeben, aufkochen und 10 Min. köcheln.",
               "Nudeln einrühren und weitere 10–12 Min. köcheln, bis sie weich sind, dabei ab und zu umrühren. Mit Salz abschmecken, bei Bedarf etwas Wasser nachgießen.",
               "In Teller füllen und je einen Klecks Pesto daraufgeben."]),
    "chili_sin_carne": dict(
        add=[("olivenoel", "1 EL")],
        t="Chili sin Carne mit Sojageschnetzeltem & Bulgur", time="15 Min. Arbeit · 30 Min. Topf",
        steps=["Sojageschnetzeltes in einer Schüssel mit der heißen Brühe (Wasserkocher) übergießen und 10 Min. einweichen, dann gut ausdrücken – die Brühe auffangen.",
               "Paprika und Karotten klein würfeln, Zwiebel und Knoblauch hacken, Bohnen und Mais abspülen.",
               "Etwas Öl in einem großen Topf erhitzen, Soja 5 Min. kräftig anbraten. Zwiebel, Knoblauch, Karotten und Paprika 3 Min. mitbraten, Tomatenmark und Chili 1 Min. mitrösten.",
               "Passierte Tomaten, Bohnen, Mais, Bulgur und die aufgefangene Brühe (mit Wasser auf 600 ml aufgefüllt) dazugeben, salzen.",
               "Zugedeckt bei kleiner Hitze 15–20 Min. köcheln, öfter umrühren, bis der Bulgur weich ist. Optional mit Joghurt servieren."]),
    "pastinaken_suppe": dict(
        t="Pastinaken-Karotten-Suppe mit Ingwer & weißen Bohnen", time="15 Min. Arbeit · 25 Min. Topf",
        steps=["Kürbiskerne in einem großen Topf ohne Fett 2–3 Min. rösten, bis sie knacken, herausnehmen.",
               "Pastinaken, Karotten und Zwiebel schälen und würfeln (2 cm), Ingwer schälen und reiben.",
               "Öl im selben Topf erhitzen, Zwiebel 2 Min. andünsten, Pastinaken, Karotten, Ingwer und Curry dazugeben und 5 Min. anrösten, bis das Gemüse leicht Farbe hat.",
               "Brühe und abgetropfte weiße Bohnen dazugeben, aufkochen und zugedeckt 15–20 Min. köcheln, bis das Gemüse weich ist.",
               "Mit dem Pürierstab sehr fein pürieren, mit Salz abschmecken, bei Bedarf mit Wasser verdünnen. Mit Kürbiskernen bestreuen, Vollkornbrot dazu."]),
    "tomatensuppe_bohnen": dict(
        t="Tomaten-Paprika-Suppe mit weißen Bohnen & Knusperbrot", time="10 Min. Arbeit · 25 Min. Topf",
        steps=["Brot in Würfel schneiden und in einem großen Topf mit 1 EL Öl 4–5 Min. knusprig rösten, herausnehmen.",
               "Paprika entkernen und würfeln, Zwiebel würfeln, Knoblauch in Scheiben schneiden.",
               "Restliches Öl im selben Topf erhitzen, Paprika und Zwiebel bei hoher Hitze 6–8 Min. kräftig anbraten, bis sie Röstspuren haben – das bringt den Ofen-Geschmack. Knoblauch 1 Min. mitbraten.",
               "Passierte Tomaten, Brühe, die Hälfte der abgespülten Bohnen, Oregano, eine Prise Zucker und Salz dazugeben und 10 Min. köcheln, dann fein pürieren.",
               "Restliche Bohnen dazugeben und 3 Min. erhitzen. Mit Basilikum, den Brotwürfeln und optional Parmesan servieren."]),
    "kuerbissuppe": dict(
        steps=["Kichererbsen abgießen und trockentupfen. Mit etwas Öl und Salz in einem großen Topf 5–6 Min. knusprig rösten, die Kürbiskerne die letzte Minute mitrösten, beides herausnehmen.",
               "Hokkaido waschen (die Schale kann dranbleiben), halbieren, Kerne herauslöffeln und in Würfel schneiden. Zwiebel und geschälten Ingwer würfeln.",
               "Restliches Öl im selben Topf erhitzen, Zwiebel, Ingwer und Curry 2 Min. anschwitzen, Kürbis dazugeben und kurz mitdünsten.",
               "Brühe dazugießen, aufkochen und zugedeckt 20 Min. köcheln, bis der Kürbis ganz weich ist.",
               "Kokosmilch dazugeben, alles fein pürieren und mit Salz abschmecken. Mit Kichererbsen und Kürbiskernen bestreuen, Vollkornbrot dazu."]),

    # ---------- Ofen bleibt, aber alles in einer Form (kein extra Topf, keine extra Pfanne) ----------
    "kokos_curry": dict(
        time="10 Min. Arbeit · 40 Min. Ofen",
        steps=["Ofen auf 200 °C vorheizen. Brühe im Wasserkocher aufkochen. Zwiebel, Knoblauch und geschälten Ingwer fein würfeln. Kichererbsen abgießen und abspülen.",
               "Reis, Zwiebel, Knoblauch, Ingwer, Öl, Tomatenmark, Curry, Kreuzkümmel und Kurkuma in einer großen Auflaufform verrühren, die kochende Brühe darübergießen.",
               "Form fest mit Deckel oder Alufolie verschließen und 20 Min. backen.",
               "Kichererbsen, gefrorenen Spinat und Kokosmilch untermischen, salzen und abgedeckt weitere 15 Min. backen.",
               "Umrühren und offen 5 Min. backen, bis der Reis weich und die Soße sämig ist. Optional mit Joghurt und Kürbiskernen servieren."],
        ing={"bruehe": "450 ml"}),
    "haehnchen_curry": dict(
        steps=["Ofen auf 200 °C vorheizen. Brühe im Wasserkocher aufkochen. Zwiebel, Ingwer und Knoblauch fein würfeln.",
               "Reis, Zwiebel, Ingwer, Knoblauch, 1 TL Currypulver und die kochende Brühe in einer großen Auflaufform mischen, fest abdecken und 20 Min. backen.",
               "Inzwischen Tofu gut ausdrücken, würfeln und mit Speisestärke, Öl, Salz und etwas Curry mischen. Blumenkohl in kleine Röschen teilen.",
               "Blumenkohl und gefrorene Erbsen unter den Reis heben, Kokosmilch mit Kurkuma und Salz verrühren und darübergießen. Tofu obenauf verteilen.",
               "Offen 20 Min. backen, bis der Blumenkohl weich ist und der Tofu leicht knusprig. Vor dem Servieren umrühren."]),
    "seelachs_senf": dict(
        add=[("olivenoel", "1 EL")],
        t="Pangasius in Senf-Dill-Soße auf Ofenkartoffeln mit Gurkensalat", time="15 Min. Arbeit · 40 Min. Ofen",
        steps=["Ofen auf 220 °C vorheizen. Kartoffeln waschen und in 1 cm dicke Scheiben schneiden, in einer großen Auflaufform mit etwas Öl und Salz mischen und 20 Min. backen.",
               "Inzwischen Kochcreme mit Senf, 2 EL Dill, Zitronensaft und Salz verrühren.",
               "Ofen auf 200 °C herunterschalten. Gefrorene Fischfilets auf die Kartoffeln legen, die Soße darübergießen und 20 Min. backen, bis der Fisch nicht mehr glasig ist.",
               "Gurkensalat: Gurke in dünne Scheiben hobeln, Zwiebel in feine Ringe schneiden, mit Essig, Salz, einer Prise Zucker und restlichem Dill mischen und ziehen lassen.",
               "Fisch und Kartoffeln mit dem Gurkensalat servieren."]),
    "feta_pasta": dict(
        time="10 Min. Arbeit · 40 Min. Ofen",
        steps=["Ofen auf 200 °C vorheizen. Feta als Block in die Mitte einer großen Auflaufform legen, Kirschtomaten und geschälte Knoblauchzehen drumherum verteilen.",
               "Mit Öl beträufeln, mit Oregano, Chili und Salz bestreuen und 20 Min. backen, bis die Tomaten aufplatzen. Inzwischen 600 ml Wasser im Wasserkocher aufkochen.",
               "Feta, Tomaten und Knoblauch in der Form mit einer Gabel zu einer Soße zerdrücken. Nudeln und das kochende Wasser einrühren, sodass alle Nudeln bedeckt sind, leicht salzen.",
               "Form fest abdecken und 15–18 Min. backen, nach 8 Min. einmal umrühren, bis die Nudeln bissfest sind und die Soße cremig ist.",
               "Basilikum zupfen und mit dem Rucola unterheben, sofort servieren."]),
    "quinoa_bowl": dict(
        t="Ofengemüse-Bulgur-Bowl mit Kichererbsen & Hummus", time="15 Min. Arbeit · 30 Min. Ofen",
        steps=["Ofen auf 210 °C vorheizen. Süßkartoffel schälen und in 2 cm große Würfel schneiden, Kichererbsen abgießen und trockentupfen.",
               "Süßkartoffel und Kichererbsen auf einem Blech mit Öl, Paprikapulver, Kreuzkümmel und Salz mischen und 15 Min. rösten. Gefrorenen Brokkoli dazugeben und 15 Min. weiterrösten.",
               "Inzwischen Bulgur in eine Schüssel geben, mit der doppelten Menge kochendem Wasser aus dem Wasserkocher und etwas Salz übergießen, abdecken und 15 Min. quellen lassen.",
               "Bulgur mit einer Gabel auflockern und mit dem Saft einer halben Zitrone mischen.",
               "Bulgur in Schalen verteilen, Ofengemüse daraufgeben und mit dem Hummus beträufeln. Restliche Zitrone dazu."],
        swap={"quinoa": ("bulgur", "150 g", "Bulgur")}, carb="Bulgur"),
    "rote_bete_linsen_ofen": dict(
        time="15 Min. Arbeit · 50 Min. Ofen",
        steps=["Ofen auf 200 °C vorheizen. 600 ml Wasser im Wasserkocher aufkochen. Rote Bete schälen (am besten mit Handschuhen) und in Spalten schneiden, Zwiebel in Spalten schneiden. Linsen abspülen.",
               "Linsen, Rote Bete, Zwiebel, 1 EL Öl, Thymian und Salz in einer großen Auflaufform mischen, das kochende Wasser darübergießen.",
               "Form fest abdecken und 40 Min. backen, bis Linsen und Rote Bete weich sind (mit einem Messer prüfen).",
               "Abdeckung abnehmen, Walnüsse grob hacken und darüberstreuen, offen 8–10 Min. backen, bis die restliche Flüssigkeit verkocht ist.",
               "Essig, restliches Öl, eine Prise Zucker, Salz und Pfeffer verrühren und unterheben. Ziegenkäse darüberbröseln, optional auf Feldsalat servieren."]),

    # ---------- Pfanne/Topf: alles in EINEM Gefäß nacheinander statt Topf + Pfanne ----------
    "pilz_stroganoff": dict(
        t="Pilz-Stroganoff-Reispfanne mit Paprika & Gewürzgurke", time="35 Min. Pfanne",
        steps=["Pilze in Scheiben schneiden, Zwiebel würfeln, Paprika in Streifen, Gewürzgurken in feine Streifen schneiden. Brühe im Wasserkocher aufkochen.",
               "1 EL Öl in einer großen, tiefen Pfanne mit Deckel stark erhitzen, Pilze darin 5 Min. kräftig anbraten, bis sie Farbe haben. Herausnehmen.",
               "Restliches Öl in die Pfanne geben, Zwiebel und Paprika 3 Min. braten, Reis, Tomatenmark und Paprikapulver 1 Min. mitrösten.",
               "Heiße Brühe dazugießen, aufkochen und zugedeckt bei kleiner Hitze 18–20 Min. garen, bis der Reis weich ist.",
               "Pilze, Schmand, Senf und Gewürzgurken unterheben, 2 Min. erhitzen (nicht mehr kochen), mit Salz und Pfeffer abschmecken. Optional mit Petersilie."],
        ing={"bruehe": "450 ml"}),
    "fried_rice": dict(
        time="35 Min. Pfanne",
        steps=["Reis mit 300 ml Wasser und etwas Salz in einer großen Pfanne mit Deckel aufkochen und zugedeckt bei kleiner Hitze 15 Min. garen. Auf einem großen Teller ausbreiten und 10 Min. ausdampfen lassen (Reis vom Vortag ist ideal). Pfanne auswischen.",
               "Karotten in kleine Würfel, Lauch in feine Ringe schneiden, Knoblauch und Ingwer fein hacken. Eier verquirlen.",
               "Öl in der Pfanne stark erhitzen, Karotten und Lauch 4 Min. braten. Knoblauch, Ingwer und gefrorene Erbsen dazugeben und 2 Min. mitbraten.",
               "Gemüse an den Rand schieben, Eier in die Mitte gießen und unter Rühren stocken lassen.",
               "Reis dazugeben und 3–4 Min. bei hoher Hitze braten, mit Sojasauce würzen und mit Sesam bestreuen."]),
    "vorratsreis_ei": dict(
        time="35 Min. Pfanne",
        steps=["Reis mit 300 ml Wasser und etwas Salz in einer großen Pfanne mit Deckel aufkochen und zugedeckt bei kleiner Hitze 15 Min. garen. Auf einem Teller ausbreiten und abkühlen lassen (Reis vom Vortag ist ideal). Pfanne auswischen.",
               "Erbsen & Karotten sowie Bohnen abgießen und gut abtropfen lassen, Bohnen halbieren. Zwiebel und Knoblauch fein würfeln.",
               "Öl in der Pfanne erhitzen, Zwiebel 3 Min. braten, Gemüse und Knoblauch dazu, 3 Min. braten.",
               "Reis und Curry dazugeben und 4 Min. bei hoher Hitze braten, bis er leicht knusprig wird.",
               "Eier in eine freie Stelle der Pfanne schlagen, unter Rühren stocken lassen und untermischen. Mit Salz, Pfeffer und optional Sojasauce abschmecken."]),
    "pilzrahm_nudeln": dict(
        t="One-Pot Champignon-Rahm-Nudeln mit Petersilie", time="25 Min. Topf",
        steps=["Zwiebel fein würfeln, Champignons putzen und in Scheiben schneiden, Petersilie hacken. 600 ml Wasser im Wasserkocher aufkochen.",
               "Öl in einem großen Topf stark erhitzen, Pilze darin 5–6 Min. braten, ohne viel zu rühren – sie sollen braun werden. Zwiebel 2 Min. mitbraten.",
               "Nudeln, das kochende Wasser und Brühe (oder 1 TL Salz) dazugeben, aufkochen und offen 8–10 Min. köcheln, dabei öfter umrühren, bis die Nudeln bissfest sind und fast alles Wasser aufgenommen haben.",
               "Kochcreme einrühren und 2 Min. leise köcheln lassen, bis die Soße bindet. Mit Salz und Pfeffer abschmecken.",
               "Parmesan und Petersilie unterheben und sofort servieren."],
        add=[("bruehe", "1 TL Pulver")]),
    "erdnuss_nudeln": dict(
        time="30 Min. Pfanne",
        steps=["Tofu gut ausdrücken und würfeln. Kohl in feine Streifen schneiden, Zuckerschoten halbieren. 700 ml Wasser im Wasserkocher aufkochen.",
               "Öl in einer großen, tiefen Pfanne erhitzen, Tofu darin rundum goldbraun braten (ca. 6 Min.), herausnehmen.",
               "Nudeln und das kochende Wasser in die Pfanne geben, leicht salzen und offen 8 Min. köcheln, öfter umrühren. Kohl und Zuckerschoten dazugeben und 3–4 Min. mitgaren, bis die Nudeln bissfest sind und nur noch wenig Flüssigkeit übrig ist.",
               "Soße: Erdnussmus, Sojasauce, Saft der Limette, geriebenen Ingwer und gepressten Knoblauch glatt rühren und mit dem Tofu unter die Nudeln mischen.",
               "Kurz durchschwenken, bis alles cremig überzogen ist – bei Bedarf einen Schluck Wasser dazu."]),
    "brokkoli_zitronen_nudeln": dict(
        steps=["Optional Walnüsse grob hacken und in einem großen Topf ohne Fett 2 Min. rösten, herausnehmen. Dann im Topf reichlich Salzwasser aufkochen.",
               "Brokkoli in kleine Röschen teilen, den Stiel schälen und klein würfeln. Zwiebel und Knoblauch fein würfeln.",
               "Nudeln ins kochende Wasser geben. 4 Min. vor Ende der Garzeit den Brokkoli dazugeben und mitkochen. Eine Tasse Nudelwasser abnehmen, dann alles abgießen.",
               "Öl im selben Topf erhitzen, Zwiebel 3 Min. dünsten, Knoblauch und Chiliflocken 1 Min. mitdünsten.",
               "Nudeln und Brokkoli zurück in den Topf geben, abgeriebene Zitronenschale, Zitronensaft und etwas Nudelwasser untermischen. Feta darüberbröseln, mit Pfeffer abschmecken und mit Walnüssen bestreuen."]),
    "ziegenkaese_spinat_pasta": dict(
        steps=["Spinat in einer Schüssel antauen lassen. Zwiebel und Knoblauch fein würfeln. Optional Walnüsse grob hacken und in einem großen Topf ohne Fett 2 Min. rösten, herausnehmen.",
               "Reichlich Salzwasser im Topf aufkochen und die Nudeln darin bissfest kochen. Eine Tasse Nudelwasser abnehmen, Nudeln abgießen.",
               "Öl im selben Topf erhitzen, Zwiebel 3 Min. dünsten, Knoblauch 1 Min. mitdünsten. Spinat dazugeben und 4 Min. mitgaren, mit Muskat, Salz und Pfeffer würzen.",
               "Nudeln zurück in den Topf geben, Ziegenkäse in Stücken, abgeriebene Zitronenschale, etwas Zitronensaft und 3–4 EL Nudelwasser untermischen, bis eine cremige Soße entsteht.",
               "Mit Pfeffer abschmecken und mit den Walnüssen bestreuen."]),
    "avocado_bohnen_bowl": dict(
        steps=["Reis in einem Topf nach Packungsangabe kochen, in eine Schüssel umfüllen und mit dem Saft einer halben Limette und etwas Salz mischen.",
               "Bohnen und Mais abgießen und abspülen. Rote Zwiebel fein würfeln.",
               "Öl im selben Topf erhitzen, die Hälfte der Zwiebel 3 Min. dünsten. Bohnen, Mais, Kreuzkümmel, Chili und 3 EL Wasser dazugeben, salzen und 5 Min. erhitzen.",
               "Tomaten würfeln und mit der restlichen rohen Zwiebel, Salz und etwas Limettensaft mischen. Avocado halbieren, entkernen, in Würfel schneiden und mit Limettensaft beträufeln.",
               "Reis in Schalen verteilen, Bohnen-Mais, Tomaten und Avocado darauf anrichten. Optional mit Joghurt und Koriander."]),

    # ---------- braucht zwei Gefäße: nur am Wochenende ----------
    "polenta_pilze": dict(type="weekend"),
    "quark_nudelauflauf": dict(type="weekend"),
    "veggiehack_paprika": dict(type="weekend"),
}

# Kurztexte passend zur neuen Zubereitung
for _rid, _f, _v in [("kokos_curry", "rest", "Tag 2: mit einem Schuss Wasser aufwärmen."),
                     ("ofen_minestrone", "note", "Wärmende Suppe aus einem Topf – die Nudeln garen gleich mit."),
                     ("pastinaken_suppe", "note", "Kräftiges Anrösten im Topf gibt Tiefe – ein Pürierstab genügt."),
                     ("tomatensuppe_bohnen", "note", "Scharf angebratene Paprika bringen Röstaroma wie aus dem Ofen."),
                     ("haehnchen_curry", "note", "Mildes Curry, alles in einer Form – der Tofu backt obenauf knusprig."),
                     ("fried_rice", "note", "Mit Reis vom Vortag in 20 Minuten fertig."),
                     ("vorratsreis_ei", "note", "Vorratsküche: Gemüse aus Glas und Dose, Reis und Eier – mit Reis vom Vortag in 20 Minuten fertig."),
                     ("schupfnudel_auflauf", "note", "Der schwäbische Klassiker aus einer Pfanne – Sauerkraut bringt Vitamin C, der Apfel eine milde Süße."),
                     ("pilzrahm_nudeln", "note", "Schnell und cremig – die Nudeln garen direkt in der Soße.")]:
    METHOD.setdefault(_rid, {})[_f] = _v

for _rid, _m in METHOD.items():
    _g = get(_rid)
    for _f in ("t", "time", "type", "steps", "carb", "note", "rest"):
        if _f in _m:
            _g[_f] = _m[_f]
    for _k, _a in _m.get("ing", {}).items():
        _ing(_g, _k)["a"] = _a
    for _old, (_k, _a, _n) in _m.get("swap", {}).items():
        _i = _ing(_g, _old)
        _i.update(k=_k, a=_a, n=_n)
    for _k, _a in _m.get("add", []):
        if not any(i["k"] == _k for i in _g["ing"]):
            _g["ing"].append(I(_k, _a))
