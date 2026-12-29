"""Inhalte der Unterseiten von leviva-app.ch: Bereiche, Coaches, Ratgeber.
Gesundheitsaussagen stammen aus der App Leviva und tragen ihre Quelle."""

SRC = {
    "who": ("WHO, Empfehlungen zu Bewegung 2020", "https://www.who.int/initiatives/behealthy/physical-activity"),
    "ding": ("Ding et al., Lancet Public Health 2025 (Universität Sydney)", "https://sydney.edu.au/content/corporate/news-opinion/news/2025/07/24/rethink-the-10000-a-day-step-goal-study-suggests.html"),
    "paluch": ("Paluch et al., Lancet Public Health 2022", None),
    "levine": ("Levine, Mayo Clinic Proceedings 2002", None),
    "aasm": ("AASM und Sleep Research Society, Empfehlung zur Schlafdauer", "https://aasm.org/aasm-and-srs-publish-new-sleep-duration-consensus-statement/"),
    "riemann": ("Riemann et al., Europäische Leitlinie Insomnie 2023", None),
    "drake": ("Drake et al., Journal of Clinical Sleep Medicine 2013", None),
    "sge": ("Schweizerische Gesellschaft für Ernährung (SGE), Lebensmittelpyramide", "https://www.sge-ssn.ch"),
    "blv": ("Bundesamt für Lebensmittelsicherheit und Veterinärwesen (BLV), Schweizer Nährwertdatenbank", "https://naehrwertdaten.ch/de/"),
    "balban": ("Balban et al., Cell Reports Medicine 2023", None),
    "white": ("White et al., Scientific Reports 2019", None),
    "hunter": ("Hunter et al., Frontiers in Psychology 2019", None),
}

BEREICHE = {
    "ernaehrung": dict(
        name="Ernährung", key=0, farbe="#C08A4E", flaeche="#F4ECE1", text="#8A5C26",
        title="Kalorien zählen mit Foto, gratis starten | Leviva",
        desc="Kalorien zählen mit Foto, Stimme oder Suche in rund 8000 Lebensmitteln. Gesund abnehmen ohne strenge Diät, mit Schweizer Nährwerten. Gratis starten.",
        h1="Kalorien zählen mit Foto, in Sekunden statt Minuten",
        lead="Mach ein Foto von deinem Teller, sag ein paar Worte oder such in rund 8000 Lebensmitteln. Leviva rechnet Kalorien und Nährwerte aus, du prüfst und bist fertig.",
        bild="essen-salat-mit-ei", alt="Teller mit Salat und Ei von oben", shot="app-food",
        features=[
            ("Foto, Stimme oder Suche", "Die KI schlägt Lebensmittel und Mengen vor. Du prüfst und passt an, bevor etwas gespeichert wird. Die Mahlzeit bleibt offen, bis du alles eingetragen hast."),
            ("Mengen, wie du sie kennst", "Eine Handvoll Nüsse, ein Deziliter Hafermilch, ein Stück Brot. Du musst nichts abwägen."),
            ("Schweizer Werte", "Die Nährwerte stammen unter anderem aus der Schweizer Nährwertdatenbank des BLV, dazu Markenprodukte aus dem Laden."),
            ("Rezepte und Einkaufsliste", "Rezepte passend zu deinem Tag und eine Einkaufsliste mit den Dingen, die man wirklich braucht. Mit Plus auch als Wochenplan."),
            ("Gesund abnehmen, ohne Diät", "Leviva berechnet deinen Bedarf und zeigt, wann du dein Zielgewicht bei einem gesunden Tempo erreichst. Ohne Verbote und ohne strenge Regeln."),
            ("Gratis starten", "Eintragen, Tageswertung und alle Sicherheitsfunktionen wie Allergie-Warnungen sind gratis. 1 Eintrag mit KI pro Tag ist dabei, mit Plus ohne Limit."),
        ],
        schritte=[("Foto machen", "Teller fotografieren, etwas sagen oder suchen."), ("Prüfen", "Vorschlag anschauen, Menge anpassen."), ("Weiter geniessen", "Fertig. Dein Tag zeigt, was noch Platz hat.")],
        wissen=("Fünf Portionen Gemüse und Früchte am Tag", "Die Schweizer Lebensmittelpyramide empfiehlt 5 Portionen Gemüse und Früchte am Tag, davon 3 Gemüse und 2 Früchte. Eine Portion ist etwa so gross wie deine Hand.", ["sge"]),
        artikel="gesund-abnehmen-wie-viel-pro-woche",
        faq=[
            ("Wie genau ist das Eintragen per Foto?", "Die KI macht einen Vorschlag mit Lebensmitteln und Mengen. Du siehst ihn, bevor etwas gespeichert wird, und kannst jede Angabe ändern."),
            ("Welche Lebensmittel kennt Leviva?", "Rund 8000, darunter die Schweizer Nährwertdatenbank des BLV, viele Markenprodukte und Gerichte. Fehlt etwas, kannst du es selbst anlegen."),
            ("Muss ich jede Kalorie zählen?", "Nein. Du entscheidest, wie genau du eintragen willst. Schon ein Foto pro Mahlzeit gibt dir einen guten Überblick."),
            ("Kann ich mit Leviva abnehmen?", "Ja. Du gibst dein Zielgewicht ein, Leviva berechnet deinen Bedarf und schlägt ein gesundes Tempo vor, etwa 0,5 bis 1 % deines Körpergewichts pro Woche. Leviva ersetzt keine ärztliche Beratung, zum Beispiel bei starkem Übergewicht oder Essstörungen."),
            ("Ist Kalorien zählen mit Leviva gratis?", "Ja. Eintragen per Suche und von Hand ist gratis, dazu 1 Eintrag mit Foto oder Stimme pro Tag. Mit Plus sind es unbegrenzt viele."),
        ]),
    "bewegung": dict(
        name="Bewegung", key=1, farbe="#C2705F", flaeche="#F4E5E1", text="#95483A",
        title="Krafttraining zu Hause und Gym-Tagebuch | Leviva",
        desc="Krafttraining zu Hause mit Videos, auch ohne Geräte, und ein Gym-Tagebuch, das sich jede Übung, jeden Satz und jedes Gewicht merkt. Dazu deine Schritte.",
        h1="Dein Gym-Tagebuch, das sich alles merkt",
        lead="Wie viel Gewicht hattest du letzte Woche an der Brustpresse? Leviva weiss es. Dazu zählen deine Schritte, und für zu Hause gibt es Workouts mit Videos von Roxie und Kilian.",
        bild="coach-ausfallschritt", alt="Coachin macht einen Ausfallschritt mit einem Fuss auf einem Hocker", shot="app-training",
        features=[
            ("Übung eintragen, wie es dir passt", "Fotografiere das Gerät, schreib «Brustpresse 3 × 10 mit 40 kg» oder wähle aus einer Liste mit 40 Geräten. Die Sätze vom letzten Mal sind schon ausgefüllt."),
            ("Fortschritt sehen", "Pro Übung siehst du, wie sich Gewicht und Wiederholungen entwickeln. So weisst du, wann es Zeit für mehr ist."),
            ("Workouts mit Videos", "Kurze Workouts für zu Hause, ohne Geräte oder mit Hanteln. Roxie und Kilian zeigen jede Übung langsam und sauber vor."),
            ("Schritte und Nachtragen", "Schritte kommen aus Apple Health oder Health Connect. Training kannst du auch für gestern oder ein anderes Datum eintragen."),
        ],
        schritte=[("Übung wählen", "Foto vom Gerät, Text oder Liste."), ("Sätze eintragen", "Wiederholungen und Gewicht, vorausgefüllt vom letzten Mal."), ("Weiterkommen", "Kurve anschauen und beim nächsten Mal ein wenig mehr.")],
        wissen=("Wie viel Bewegung braucht es?", "Die WHO empfiehlt Erwachsenen pro Woche 150 bis 300 Minuten mässige Bewegung und an mindestens 2 Tagen Krafttraining. Jede Minute zählt.", ["who"]),
        artikel="krafttraining-zuhause-ohne-geraete",
        faq=[
            ("Brauche ich ein Fitnessabo?", "Nein. Die Workouts funktionieren zu Hause, ohne Geräte oder mit zwei Hanteln. Das Gym-Tagebuch ist für alle, die ins Studio gehen."),
            ("Kann ich ein Training nachtragen?", "Ja. Du wählst Heute, Gestern, Vorgestern oder ein Datum."),
            ("Wer zeigt die Übungen?", "Roxie und Kilian, die Coaches in Leviva. Sie sind mit KI erstellt und zeigen jede Übung in ruhigem Tempo und sauberer Technik."),
        ]),
    "schlaf": dict(
        name="Schlaf und Erholung", key=2, farbe="#9483C0", flaeche="#EEEAF6", text="#63539A",
        title="Besser schlafen: Schlaf und Erholung mit Leviva",
        desc="Schlaf eintragen oder aus Apple Health übernehmen, deine Woche sehen und ruhige Tipps für den Abend bekommen. Mit Atemübungen zum Einschlafen und Quellen.",
        h1="Ruhiger in den Abend, besser in den Tag",
        lead="Trag deinen Schlaf ein oder übernimm ihn aus Apple Health. Du siehst, wie deine Woche lief, und bekommst ruhige Tipps für den Abend, immer mit Quelle.",
        bild="coach-yoga-stand", alt="Coachin steht ruhig und aufrecht auf einer Matte", shot="app-sleep",
        features=[
            ("Schlaf ohne Uhr", "Ein Tipp auf Plus oder Minus reicht. Mit Apple Health oder Health Connect kommt dein Schlaf von selbst dazu."),
            ("Deine Woche auf einen Blick", "Leviva vergleicht deine Werte mit deinem eigenen Schnitt der letzten 30 Tage, nicht mit anderen Menschen."),
            ("Atemübungen zum Einschlafen", "Kurze Übungen mit langem Ausatmen, zum Beispiel 4-7-8, in 2 Minuten."),
            ("Tipps mit Quelle", "Was hilft beim Einschlafen und was stört? Kurz erklärt, immer mit der Studie oder Fachstelle dazu."),
        ],
        schritte=[("Schlaf eintragen", "Von Hand oder aus Apple Health."), ("Woche anschauen", "Wie lief es im Vergleich zu deinem Schnitt?"), ("Abend planen", "Ein Tipp oder eine Atemübung für heute.")],
        wissen=("Wie viel Schlaf brauchst du?", "Erwachsene sollten regelmässig mindestens 7 Stunden pro Nacht schlafen. Für viele sind 7 bis 9 Stunden ideal.", ["aasm"]),
        artikel="nicht-einschlafen-was-hilft",
        faq=[
            ("Brauche ich eine Smartwatch?", "Nein. Du kannst deinen Schlaf von Hand eintragen. Mit einer Uhr und Apple Health geht es automatisch."),
            ("Kann Leviva Schlafprobleme behandeln?", "Nein. Leviva gibt Tipps und Übungen, ersetzt aber keine ärztliche Abklärung. Wenn Schlafprobleme über Wochen anhalten, lohnt sich ein Gespräch mit der Hausärztin oder dem Hausarzt."),
            ("Was ist die 4-7-8-Atmung?", "Du atmest 4 Sekunden ein, hältst 7 Sekunden und atmest 8 Sekunden langsam aus. Das lange Ausatmen hilft vielen, ruhiger zu werden."),
        ]),
    "mental": dict(
        name="Mental", key=3, farbe="#2E7FC0", flaeche="#D5E8F7", text="#1F5F94",
        title="Stress abbauen mit Atemübungen, Meditation und Yoga | Leviva",
        desc="Ein Check-in in 10 Sekunden, Atemübungen, geführte Meditationen und Yoga. Leviva hilft dir, kurz durchzuatmen, mit Übungen, die gut untersucht sind.",
        h1="Kurz durchatmen, wenn der Kopf zu voll ist",
        lead="Ein Check-in in 10 Sekunden, Atemübungen, Meditationen und Yoga. Für die Momente, in denen du kurz zu dir kommen willst.",
        bild="mental-ring", alt="Leuchtender Kreis aus fünf farbigen Bögen auf dunklem Grund", shot="app-mental",
        features=[
            ("Check-in in 10 Sekunden", "Wie war dein Tag, wie viel Stress hattest du? Zwei Tipps, fertig. Mit der Zeit siehst du, was dir guttut."),
            ("Atemübungen", "Von 2 bis 10 Minuten, zum Runterkommen, für mehr Fokus oder vor dem Schlafen."),
            ("Meditationen", "Geführte Meditationen in ruhiger Sprache, für Anfängerinnen und Anfänger gemacht."),
            ("Yoga", "Kurze Abfolgen für jeden Tag. Yoga im Kurs kannst du auch nachtragen, für heute oder gestern."),
        ],
        schritte=[("Einchecken", "Stimmung und Stress in 10 Sekunden."), ("Übung wählen", "Atmen, meditieren oder Yoga."), ("Wirken lassen", "Leviva zeigt dir, was dir in den letzten Wochen geholfen hat.")],
        wissen=("Schon 5 Minuten können helfen", "In Studien senkten schon 5 Minuten langsames Atmen mit langem Ausatmen pro Tag das Stressempfinden. Rund 2 Stunden pro Woche in der Natur sind mit mehr Wohlbefinden verbunden.", ["balban", "white"]),
        artikel="stress-abbauen-im-alltag",
        faq=[
            ("Ist Leviva eine Therapie?", "Nein. Leviva bietet Übungen für den Alltag. Wenn es dir länger nicht gut geht, hol dir Hilfe, zum Beispiel bei deiner Hausärztin oder deinem Hausarzt. In der Schweiz ist die Dargebotene Hand rund um die Uhr unter 143 erreichbar."),
            ("Wie lange dauern die Übungen?", "Die meisten 2 bis 10 Minuten. Du kannst sie jederzeit beenden."),
            ("Brauche ich Erfahrung mit Meditation?", "Nein. Die Übungen sind für Einsteigerinnen und Einsteiger gemacht und erklären jeden Schritt."),
        ]),
}

COACHES = [
    dict(name="Roxie", bild="coach-roxie", aktion="coach-hanteln-laecheln", alt="Roxie im salbeigrünen Shirt mit zwei Kurzhanteln",
         text="Roxie zeigt dir die Übungen für Kraft, Beweglichkeit und Yoga. Ruhig, Schritt für Schritt und so, dass du es zu Hause nachmachen kannst."),
    dict(name="Kilian", bild="coach-kilian", aktion="coach-kilian-bizeps", alt="Kilian im salbeigrünen Shirt beim Bizeps-Curl mit Kurzhanteln",
         text="Kilian zeigt dir die Übungen für Kraft und das Training mit Hanteln. Sauber, in ruhigem Tempo und mit Blick auf die richtige Technik."),
]

ARTIKEL = {
    "wie-viele-schritte-am-tag": dict(
        bereich="bewegung", min=3,
        title="Wie viele Schritte am Tag sind gesund? | Leviva Ratgeber",
        desc="Müssen es 10'000 Schritte sein? Studien zeigen: Schon rund 7000 Schritte am Tag bringen viel. Was die Forschung sagt und wie du mehr Schritte in den Alltag bringst.",
        h1="Wie viele Schritte am Tag sind gesund?",
        kurz="Die 10'000 Schritte sind kein Muss. Eine grosse Auswertung von 57 Studien zeigt: Schon rund 7000 Schritte am Tag senken das Risiko für viele Krankheiten deutlich. Jeder Schritt zählt.",
        teile=[
            ("Woher kommen die 10'000 Schritte?", ["Die Zahl stammt aus einer japanischen Werbung für Schrittzähler, nicht aus der Forschung. Sie ist leicht zu merken, aber für viele Menschen ein hohes Ziel."]),
            ("Was die Forschung zeigt", ["Eine Auswertung von 57 Studien aus dem Jahr 2025 zeigt, dass schon rund 7000 Schritte am Tag das Risiko für viele Krankheiten deutlich senken. Auch frühere grosse Studien fanden, dass das Sterberisiko schon ab etwa 6000 bis 8000 Schritten deutlich sinkt.", "Für Bewegung allgemein empfiehlt die WHO Erwachsenen pro Woche 150 bis 300 Minuten mässige Bewegung und an mindestens 2 Tagen Krafttraining."]),
            ("Warum Alltagsbewegung so viel ausmacht", ["Ein grosser Teil des Energieverbrauchs kommt nicht aus dem Sport, sondern aus dem Alltag: gehen, Treppen steigen, stehen, aufräumen. Zwischen zwei ähnlich grossen Menschen kann sich das um bis zu 2000 kcal pro Tag unterscheiden. Darum bringen regelmässige Schritte über die ganze Woche oft mehr als ein einzelnes hartes Training."]),
            ("Einfache Ideen für mehr Schritte", ["__liste__", "Beim Telefonieren gehen.", "Treppe statt Lift.", "Nach dem Essen 10 Minuten spazieren.", "Eine Haltestelle früher aussteigen."]),
        ],
        quellen=["ding", "paluch", "levine", "who"]),
    "nicht-einschlafen-was-hilft": dict(
        bereich="schlaf", min=3,
        title="Nicht einschlafen können: Was hilft wirklich? | Leviva Ratgeber",
        desc="Du liegst wach und der Schlaf kommt nicht? Diese Regeln aus der wirksamsten Behandlung bei Schlaflosigkeit helfen, und so viel Schlaf brauchen Erwachsene.",
        h1="Nicht einschlafen können: Was hilft wirklich?",
        kurz="Nicht gegen den Schlaf kämpfen. Wenn du nach etwa 20 Minuten noch wach bist, steh auf, mach im Halbdunkel etwas Ruhiges und geh erst wieder ins Bett, wenn die Müdigkeit kommt. Am Morgen trotzdem zur gewohnten Zeit aufstehen.",
        teile=[
            ("Warum Kämpfen nicht hilft", ["Fast alle Menschen kennen Nächte, in denen der Schlaf nicht kommt. Je mehr man versucht einzuschlafen, desto wacher wird man. Darum hilft es, den Druck herauszunehmen."]),
            ("Fünf Regeln, die nachweislich helfen", ["Diese Regeln stammen aus der kognitiven Verhaltenstherapie bei Schlaflosigkeit (KVT-I). Die europäische Leitlinie nennt sie die wirksamste Behandlung.", "__liste__", "Erst ins Bett gehen, wenn du wirklich müde bist.", "Wenn du nach etwa 20 Minuten noch wach bist, aufstehen und in einem anderen Raum bei gedämpftem Licht etwas Ruhiges tun.", "Erst zurück ins Bett, wenn die Müdigkeit kommt.", "Nicht auf die Uhr schauen.", "Am nächsten Morgen trotzdem zur gewohnten Zeit aufstehen."]),
            ("Was am Abend stört", ["Koffein wirkt lange nach. Kaffee am Nachmittag kann den Schlaf am Abend noch spürbar stören. Darum ab dem frühen Nachmittag lieber auf Kaffee verzichten. Auch Alkohol am Abend macht den Schlaf unruhiger."]),
            ("Wie viel Schlaf brauchst du?", ["Erwachsene sollten regelmässig mindestens 7 Stunden pro Nacht schlafen. Für viele sind 7 bis 9 Stunden ideal.", "Wenn Schlafprobleme über Wochen anhalten und den Alltag belasten, lohnt sich ein Gespräch mit der Hausärztin oder dem Hausarzt."]),
        ],
        quellen=["riemann", "drake", "aasm"]),
    "lebensmittelpyramide-schweiz": dict(
        bereich="ernaehrung", min=3,
        title="Die Schweizer Lebensmittelpyramide einfach erklärt | Leviva Ratgeber",
        desc="Wie viel Gemüse, Getreide und Eiweiss am Tag? Die Schweizer Lebensmittelpyramide einfach erklärt, mit Portionen in Handgrösse statt Abwägen.",
        h1="Die Schweizer Lebensmittelpyramide einfach erklärt",
        kurz="Unten steht, was du am meisten brauchst, oben das, was du geniessen darfst, aber nicht täglich in grossen Mengen. Eine Portion ist meist so gross wie deine Hand, so musst du nichts abwägen.",
        teile=[
            ("Die Stufen von unten nach oben", ["__liste__", "Getränke: 1 bis 2 Liter pro Tag, am besten Wasser oder ungesüsster Tee.", "Gemüse und Früchte: 5 Portionen am Tag, davon 3 Gemüse und 2 Früchte.", "Getreide, Kartoffeln, Hülsenfrüchte: 3 Portionen am Tag, die Hälfte davon Vollkorn.", "Milchprodukte, Fleisch, Fisch, Eier, Tofu: 3 Portionen Milchprodukte und 1 Portion eines anderen Eiweisslieferanten.", "Öle, Fette, Nüsse: täglich wenig hochwertiges Öl und eine Handvoll Nüsse.", "Süsses, Salziges, Alkohol: massvoll geniessen."]),
            ("Portionen mit der Hand messen", ["Eine Portion ist meist so gross wie deine Hand. Das macht die Pyramide alltagstauglich: Eine Handvoll Beeren, eine Faust Reis, eine Handfläche Fleisch oder Tofu."]),
            ("So hilft dir Leviva dabei", ["In Leviva siehst du jeden Tag, wie viele Portionen Gemüse und Früchte du schon hast. Mengen trägst du so ein, wie du sie kennst: als Handvoll, Stück oder Deziliter."]),
        ],
        quellen=["sge", "blv"]),
    "stress-abbauen-im-alltag": dict(
        bereich="mental", min=2,
        title="Stress abbauen im Alltag: 5 kleine Dinge, die helfen | Leviva Ratgeber",
        desc="Stress gehört zum Leben. Wichtig ist, dass danach wieder Ruhe kommt. Fünf kleine Dinge, die gut untersucht sind: vom langsamen Atmen bis zur Zeit in der Natur.",
        h1="Stress abbauen im Alltag: 5 kleine Dinge, die helfen",
        kurz="Langsam atmen, raus in die Natur, das Gefühl benennen, sich bewegen und jemandem schreiben. Diese kleinen Dinge sind gut untersucht und passen in jeden Tag.",
        teile=[
            ("Stress ist nicht das Problem", ["Stress gehört zum Leben und kann sogar Energie bringen. Wichtig ist, dass danach wieder Ruhe kommt."]),
            ("Fünf kleine Dinge, die gut untersucht sind", ["__liste__", "Langsam atmen: Schon 5 Minuten am Tag mit langem Ausatmen senken in Studien das Stressempfinden.", "Raus in die Natur: Rund 2 Stunden pro Woche im Grünen sind mit mehr Wohlbefinden verbunden. Schon 20 Minuten im Park senken das Stresshormon Cortisol.", "Gefühl benennen: «Ich bin gerade gestresst» zu sagen, beruhigt messbar.", "Sich bewegen: Ein kurzer Spaziergang hebt die Stimmung.", "Jemandem schreiben: Gute Beziehungen schützen die Gesundheit."]),
            ("Wenn es länger nicht gut geht", ["Hol dir Hilfe, zum Beispiel bei deiner Hausärztin oder deinem Hausarzt. In der Schweiz ist die Dargebotene Hand rund um die Uhr unter 143 erreichbar."]),
        ],
        quellen=["balban", "white", "hunter"]),
}

SRC.update({
    "efsa_protein": ("EFSA, Referenzwerte für Protein 2012", "https://doi.org/10.2903/j.efsa.2012.2557"),
    "cava": ("Cava et al., Advances in Nutrition 2017", None),
    "morton": ("Morton et al., British Journal of Sports Medicine 2018", None),
    "westerterp": ("Westerterp-Plantenga et al., Annual Review of Nutrition 2009", None),
    "hall": ("Hall et al., The Lancet 2011", None),
    "tasali": ("Tasali et al., JAMA Internal Medicine 2022", None),
    "spiegel": ("Spiegel et al., Annals of Internal Medicine 2004", None),
    "nedeltcheva": ("Nedeltcheva et al., Annals of Internal Medicine 2010", None),
    "lally": ("Lally et al., European Journal of Social Psychology 2010", None),
    "gollwitzer": ("Gollwitzer und Sheeran, Advances in Experimental Social Psychology 2006", None),
    "momma": ("Momma et al., British Journal of Sports Medicine 2022", None),
    "mifflin": ("Mifflin et al., American Journal of Clinical Nutrition 1990", None),
})

ARTIKEL.update({
    "gesund-abnehmen-wie-viel-pro-woche": dict(
        bereich="ernaehrung", min=4,
        title="Gesund abnehmen: Wie viel pro Woche ist realistisch? | Leviva Ratgeber",
        desc="Wie viel Kilo pro Woche oder Monat sind gesund? Etwa 0,5 bis 1 % des Körpergewichts pro Woche. Warum langsamer oft besser ist und wie du dabei Muskeln behältst.",
        h1="Gesund abnehmen: Wie viel pro Woche ist realistisch?",
        kurz="Ein gesundes Tempo sind etwa 0,5 bis 1 % deines Körpergewichts pro Woche. Bei 80 kg sind das rund 0,4 bis 0,8 kg. Wer langsam abnimmt, behält eher seine Muskeln und hält das Gewicht leichter.",
        teile=[
            ("Warum langsamer oft besser ist", ["Beim Abnehmen verliert der Körper nicht nur Fett, sondern oft auch Muskeln. Muskeln halten dich kräftig, stützen die Gelenke und verbrauchen auch in Ruhe Energie. Wer viele Muskeln verliert, nimmt später leichter wieder zu. Ein ruhiges Tempo schützt davor."]),
            ("Was beim Abnehmen die Muskeln schützt", ["__liste__", "Krafttraining 2 bis 3 Mal pro Woche. Das ist der wichtigste Punkt.", "Genug Eiweiss, beim Abnehmen etwa 1,2 bis 1,6 g pro kg Körpergewicht und Tag, verteilt auf die Mahlzeiten.", "Langsam abnehmen, etwa 0,5 bis 1 % des Körpergewichts pro Woche.", "Genug schlafen."]),
            ("Die 7000-kcal-Regel stimmt nicht ganz", ["Oft hört man: 7000 kcal weniger ergeben 1 kg weniger. Auf Dauer stimmt das nicht, weil der Körper seinen Verbrauch anpasst. Darum wird das Abnehmen mit der Zeit langsamer. Das ist normal und kein Zeichen, dass etwas falsch läuft."]),
            ("Schlaf hilft mit", ["Nach zu kurzen Nächten steigt der Hunger. In einer Studie assen Menschen, die ihren Schlaf um gut eine Stunde verlängerten, im Schnitt rund 270 kcal weniger pro Tag, ohne bewusst darauf zu achten."]),
            ("Die Waage zeigt nicht alles", ["Wer mit Krafttraining beginnt, verliert manchmal Fett und baut gleichzeitig Muskeln auf. Dann bleibt das Gewicht fast gleich, obwohl sich der Körper verändert. Bessere Zeichen für Fortschritt sind:", "__liste__", "Der Bauchumfang wird kleiner.", "Kleider sitzen lockerer.", "Du wirst kräftiger, etwa mehr Wiederholungen oder mehr Gewicht.", "Fotos im Abstand von einigen Wochen."]),
            ("So hilft dir Leviva", ["Leviva berechnet deinen Bedarf aus Grösse, Gewicht, Alter und Alltag und zeigt dir, wann du dein Zielgewicht bei einem gesunden Tempo erreichen kannst. Ohne strenge Diät und ohne Verbote."]),
        ],
        quellen=["cava", "morton", "hall", "tasali"]),
    "wie-viel-protein-am-tag": dict(
        bereich="ernaehrung", min=3,
        title="Wie viel Protein brauche ich am Tag? | Leviva Ratgeber",
        desc="Wie viel Eiweiss pro Tag und pro kg Körpergewicht? Die EFSA empfiehlt mindestens 0,8 g pro kg. Beim Abnehmen und mit Sport darf es mehr sein. Mit Beispielen aus dem Alltag.",
        h1="Wie viel Protein brauche ich am Tag?",
        kurz="Die EFSA empfiehlt Erwachsenen mindestens 0,8 g Protein pro kg Körpergewicht und Tag. Bei 70 kg sind das rund 56 g. Beim Abnehmen und mit Sport nennen viele Fachleute 1,2 bis 1,6 g pro kg.",
        teile=[
            ("Warum Protein so wichtig ist", ["Protein macht von allen Nährstoffen am längsten satt. Es hilft, Muskeln zu erhalten und aufzubauen, besonders zusammen mit Krafttraining. Das ist auch beim Abnehmen wichtig, damit der Körper nicht an den Muskeln spart."]),
            ("So viel ist in deinem Essen", ["Damit du ein Gefühl für die Mengen bekommst, ein paar Beispiele aus der Schweizer Nährwertdatenbank:", "__liste__", "Ein Ei (rund 55 g): rund 7 g Protein", "100 g Pouletbrust, roh: rund 25 g", "Ein Becher Skyr oder Magerquark, Hüttenkäse und Linsen sind ebenfalls gute Quellen."]),
            ("So klappt es im Alltag", ["__liste__", "Zu jeder Mahlzeit eine Proteinquelle: Eier, Joghurt, Skyr, Hüttenkäse, Fisch, Fleisch, Tofu oder Hülsenfrüchte.", "Ein proteinreicher Snack statt Süssem, zum Beispiel Skyr mit Beeren.", "Hülsenfrüchte wie Linsen bringen Protein und Ballaststoffe zugleich."]),
            ("Wichtig", ["Bei Nierenerkrankungen die Proteinmenge mit der Ärztin oder dem Arzt besprechen."]),
        ],
        quellen=["efsa_protein", "westerterp", "cava", "blv"]),
    "gewohnheiten-aendern-wie-lange": dict(
        bereich="mental", min=3,
        title="Gewohnheiten ändern: Wie lange dauert es wirklich? | Leviva Ratgeber",
        desc="21 Tage für eine neue Gewohnheit? Eine Studie zeigt: Im Schnitt sind es 66 Tage. Und ein ausgelassener Tag schadet kaum. So bleibst du dran.",
        h1="Gewohnheiten ändern: Wie lange dauert es wirklich?",
        kurz="Nicht 21 Tage, sondern im Schnitt 66. So lange dauerte es in einer Studie, bis ein neues Verhalten automatisch lief, je nach Person 18 bis 254 Tage. Einen Tag auszulassen, schadet kaum.",
        teile=[
            ("Der Mythos der 21 Tage", ["Man hört oft, eine neue Gewohnheit brauche 21 Tage. Eine Studie des University College London zeigt etwas anderes: Im Schnitt dauerte es 66 Tage, bis ein neues Verhalten automatisch lief. Je nach Person und Gewohnheit waren es 18 bis 254 Tage."]),
            ("Die gute Nachricht", ["Einen Tag auszulassen, schadet kaum. Wichtig ist, danach einfach weiterzumachen. Wer nach einem schlechten Tag aufgibt, verliert mehr als der Tag selbst."]),
            ("Was hilft", ["__liste__", "Klein anfangen. Lieber 2 Minuten jeden Tag als 1 Stunde einmal.", "Einen Wenn-dann-Plan machen: «Wenn ich nach Hause komme, dann ziehe ich die Turnschuhe an.» Solche Pläne erhöhen in vielen Studien die Chance, dass man es wirklich tut.", "Die neue Gewohnheit an eine bestehende hängen, zum Beispiel nach dem Zähneputzen.", "Freundlich mit sich bleiben, wenn es mal nicht klappt."]),
            ("So hilft dir Leviva", ["In Leviva helfen dir Routinen dabei. Sie erinnern dich und zeigen deine Serie, ohne dich zu tadeln, wenn du einen Tag auslässt."]),
        ],
        quellen=["lally", "gollwitzer"]),
    "krafttraining-zuhause-ohne-geraete": dict(
        bereich="bewegung", min=3,
        title="Krafttraining zu Hause ohne Geräte: 5 Übungen für Anfänger | Leviva Ratgeber",
        desc="Krafttraining geht auch ohne Studio und ohne Geräte. 5 einfache Übungen für Anfängerinnen und Anfänger, wie oft und wie viele Wiederholungen, und warum es sich lohnt.",
        h1="Krafttraining zu Hause ohne Geräte: 5 Übungen für Anfänger",
        kurz="Kniebeugen, Liegestütze an der Wand, Ausfallschritte, Brücke und Unterarmstütz. 2 bis 3 Durchgänge mit je 8 bis 15 Wiederholungen, an mindestens 2 Tagen pro Woche, reichen für den Anfang.",
        teile=[
            ("Warum sich Krafttraining lohnt", ["Ab etwa 30 Jahren verliert der Körper ohne Training jedes Jahrzehnt einen Teil seiner Muskelmasse. Muskeln sind wichtig für Kraft im Alltag, stabile Gelenke, starke Knochen und einen guten Stoffwechsel.", "Die WHO empfiehlt Krafttraining an mindestens 2 Tagen pro Woche. Eine Auswertung von Studien fand: Schon 30 bis 60 Minuten Krafttraining pro Woche gehen mit einem 10 bis 20 % tieferen Sterberisiko einher."]),
            ("5 Übungen ohne Geräte", ["__liste__", "Kniebeugen, zum Beispiel vom Stuhl aufstehen und wieder absitzen.", "Liegestütze an der Wand oder auf den Knien.", "Ausfallschritte.", "Brücke: in Rückenlage das Becken heben.", "Unterarmstütz (Plank)."]),
            ("Wie oft und wie viel", ["2 bis 3 Durchgänge mit je 8 bis 15 Wiederholungen reichen. Wichtig ist, dass die letzten Wiederholungen anstrengend sind. Wenn es leicht wird, mach mehr Wiederholungen oder nimm eine schwerere Variante."]),
            ("So hilft dir Leviva", ["In Leviva zeigen dir Roxie und Kilian jede Übung im Video, langsam und sauber. Du kannst Workouts für zu Hause starten und siehst, wie deine Woche lief."]),
        ],
        quellen=["who", "momma"]),
    "schlaf-und-abnehmen": dict(
        bereich="schlaf", min=3,
        title="Schlaf und Abnehmen: Warum guter Schlaf hilft | Leviva Ratgeber",
        desc="Wer schlecht schläft, isst oft mehr. Was Schlafmangel mit Hunger und Gewicht zu tun hat, was Studien zeigen und wie du besser schläfst.",
        h1="Schlaf und Abnehmen: Warum guter Schlaf hilft",
        kurz="Nach zu kurzen Nächten steigt der Hunger, und der Körper verliert beim Abnehmen mehr Muskeln. Wer seinen Schlaf um gut eine Stunde verlängerte, ass in einer Studie im Schnitt rund 270 kcal weniger pro Tag.",
        teile=[
            ("Keine Willensschwäche, sondern Biologie", ["Nach einer zu kurzen Nacht steigt das Hungerhormon Ghrelin, und das Sättigungshormon Leptin sinkt. Dazu kommt mehr Lust auf Süsses und Fettiges."]),
            ("Was Studien zeigen", ["In einer Studie verloren Teilnehmende bei gleicher Kalorienzufuhr deutlich weniger Fett, wenn sie nur 5,5 statt 8,5 Stunden schliefen. Ein grösserer Teil des Gewichtsverlusts kam aus den Muskeln.", "Eine neuere Studie zeigte umgekehrt: Wenn Menschen mit wenig Schlaf ihre Schlafdauer um gut eine Stunde verlängerten, assen sie im Schnitt etwa 270 kcal weniger pro Tag, ohne bewusst darauf zu achten."]),
            ("So schläfst du besser", ["Erwachsene brauchen meist 7 Stunden Schlaf oder mehr.", "__liste__", "Feste Zeiten, auch am Wochenende.", "Tageslicht am Morgen, gedämpftes Licht am Abend.", "Ab dem frühen Nachmittag keinen Kaffee mehr.", "Alkohol am Abend macht den Schlaf unruhiger.", "Ein kühles, dunkles Schlafzimmer."]),
            ("Wann zur Ärztin oder zum Arzt", ["Wer trotz allem lange schlecht schläft oder laut schnarcht mit Atemaussetzern, sollte das ärztlich abklären lassen."]),
        ],
        quellen=["spiegel", "nedeltcheva", "tasali", "aasm"]),
    "kalorien-app-worauf-achten": dict(
        bereich="ernaehrung", min=3,
        title="Welche Kalorien-App passt zu mir? Darauf solltest du achten | Leviva Ratgeber",
        desc="Kalorien zählen mit App: Worauf du bei der Wahl achten solltest, von Schweizer Lebensmitteln über Datenschutz bis zu den Kosten. Eine Checkliste ohne Werbesprüche.",
        h1="Welche Kalorien-App passt zu mir? Darauf solltest du achten",
        kurz="Die beste App ist die, die du auch nach drei Wochen noch nutzt. Achte darauf, dass das Eintragen schnell geht, die Lebensmittel aus deinem Alltag drin sind, deine Daten geschützt sind und du weisst, was gratis ist.",
        teile=[
            ("1. Wie schnell geht das Eintragen?", ["Wenn das Eintragen mühsam ist, hört man nach ein paar Tagen auf. Hilfreich sind ein Foto vom Teller, Spracheingabe und eine Suche, die auch ungenaue Begriffe versteht."]),
            ("2. Kennt die App deine Lebensmittel?", ["Für die Schweiz zählen Lebensmittel und Produkte aus dem hiesigen Laden. Eine gute Grundlage ist die Schweizer Nährwertdatenbank des BLV. Praktisch sind Mengen, wie man sie kennt, etwa eine Handvoll oder ein Deziliter."]),
            ("3. Was passiert mit deinen Daten?", ["Ernährung, Gewicht und Schlaf sind persönliche Daten. Prüfe, wo sie gespeichert werden, ob du sie exportieren und vollständig löschen kannst und ob sie für Werbung genutzt werden. Die Datenschutzerklärung sollte das verständlich beantworten."]),
            ("4. Was ist gratis, was kostet etwas?", ["Viele Apps sind gratis zum Ausprobieren und verlangen für einzelne Funktionen ein Abo. Schau vorher, was im Gratis-Teil drin ist und ob Sicherheitsfunktionen wie Allergie-Warnungen etwas kosten."]),
            ("5. Macht die App dir Druck?", ["Rote Zahlen, Verbote und Strafen motivieren selten lange. Besser sind Apps, die dir einen nächsten Schritt zeigen und einen ausgelassenen Tag nicht bestrafen."]),
            ("So denkt Leviva darüber", ["Leviva ist nach diesen Punkten gebaut: Eintragen per Foto, Stimme oder Suche, rund 8000 Lebensmittel mit Schweizer Werten, Export und Löschen mit einem Tipp, Sicherheitsfunktionen immer gratis und kein Druck. Ob es zu dir passt, entscheidest du am besten selbst."]),
        ],
        quellen=["blv"]),
})

RECHNER_SRC = ["mifflin", "efsa_protein", "cava"]

SRC.update({
    "liv": ("Verordnung des EDI betreffend die Information über Lebensmittel (LIV)", None),
})

BEREICHE["ernaehrung"]["extra"] = ("Rezepte, Einkauf und Produkt-Check", [
    ("Über 500 Rezepte mit Bildern", "Passend zu deinem Tag, zu deinen Kalorien und zu dem, was du gerne isst. Mit Plus auch als Wochenplan.", "app-recipes"),
    ("Einkaufsliste, die mitdenkt", "Alltagsartikel mit einem Tipp hinzufügen, nach Kategorien sortiert, und im Laden einfach abhaken. Die Suche findet auch alle Lebensmittel aus der App.", "app-shop"),
    ("Produkt-Check im Laden", "Strichcode oder Nährwerttabelle fotografieren und sehen, wie gut ein Produkt zu dir passt, mit besseren Alternativen.", "app-products"),
])
BEREICHE["ernaehrung"]["features"].append(("Ideen aus dem Kühlschrank", "Fotografiere, was im Kühlschrank ist, und Leviva schlägt passende Rezepte vor. Mit Plus."))

BEREICHE["gesundheit"] = dict(
    name="Gesundheit", key=4, farbe="#4E9A9F", flaeche="#E2EFF0", text="#2F6F74",
    title="Allergien, Zyklus und Arzt-Protokoll: Gesundheit mit Leviva",
    desc="Allergie-Warnungen, Protokoll für den Arzttermin, Zyklus und Schwangerschaft und Erinnerungen an Gesundheits-Checks. Sicherheitsfunktionen sind in Leviva immer gratis.",
    h1="Gut vorbereitet für deine Gesundheit",
    lead="Allergie-Warnungen beim Essen, ein Protokoll für den Arzttermin, Zyklus und Schwangerschaft und Erinnerungen an Checks wie den Blutdruck. Die Sicherheitsfunktionen sind immer gratis.",
    bild="coach-roxie", alt="Roxie, Coach in Leviva, steht ruhig und lächelt", shot="app-vorsorge",
    features=[
        ("Allergie-Warnungen, immer gratis", "Wähle deine Allergene aus den 14 Hauptallergenen. Leviva warnt dich, wenn ein eingetragenes Essen sie enthalten könnte. Eine Hilfe, keine Garantie."),
        ("Protokoll für den Arzttermin, immer gratis", "Trag Beschwerden in ein einfaches Tagebuch ein. Daraus entsteht ein übersichtliches Protokoll, das du deiner Ärztin oder deinem Arzt zeigen, ausdrucken oder als PDF senden kannst."),
        ("Zyklus und Schwangerschaft", "Periode, Symptome und Muster im Blick, mit Zielen wie Zyklus verstehen, Kinderwunsch oder Schwangerschaft. Zur Selbstbeobachtung, keine Verhütungsmethode."),
        ("Gesundheits-Checks", "Leviva erinnert dich an Blutdruck, Zahnarzt, Hautcheck und weitere Checks und zeigt, wann du zuletzt dort warst."),
    ],
    schritte=[("Einrichten", "Allergene wählen, Zyklus oder Checks einschalten. Nur was du brauchst."), ("Eintragen", "Beschwerden, Periode oder einen Check mit wenigen Tipps."), ("Vorbereitet sein", "Protokoll und Verlauf zeigen, wenn es darauf ankommt.")],
    wissen=("14 Hauptallergene", "In der Schweiz und der EU müssen 14 Hauptallergene auf verpackten Lebensmitteln gekennzeichnet sein, zum Beispiel Gluten, Milch, Eier, Nüsse und Soja. Genau diese kannst du in Leviva auswählen.", ["liv"]),
    artikel="",
    faq=[
        ("Sind die Sicherheitsfunktionen wirklich gratis?", "Ja. Allergie-Warnungen, Arzt-Protokoll, Notfall-Hinweise und Quellen gibt es für alle, auch ohne Plus."),
        ("Ist der Zyklus-Bereich ein Verhütungsmittel?", "Nein. Der Zyklus-Bereich dient der Selbstbeobachtung. Er ist keine Verhütungsmethode und keine Empfängnishilfe und ersetzt keine medizinische Beratung."),
        ("Wer sieht meine Gesundheitsdaten?", "Nur du. Zyklusdaten bleiben privat. Teilen ist freiwillig, zum Beispiel den Zyklus mit deiner Partnerin oder deinem Partner über einen Code."),
        ("Ersetzt Leviva den Arztbesuch?", "Nein. Leviva hilft dir, gut vorbereitet zu sein. Diagnosen und Behandlungen gehören zu deiner Ärztin oder deinem Arzt. Bei einem Notfall wählst du 144."),
    ])

ZIELE = [
    ("Gesünder leben", "index.html#bereiche", "leviva-v2-icon-gesundheit"),
    ("Abnehmen", "ernaehrung.html", "leviva-v2-icon-ernaehrung"),
    ("Mehr bewegen", "bewegung.html", "leviva-v2-icon-bewegung"),
    ("Besser schlafen", "schlaf.html", "leviva-v2-icon-schlaf"),
    ("Mehr Fokus", "mental.html", "leviva-v2-icon-wohlbefinden"),
]

ARGUMENTE = [
    ("Ein Begleiter für deine Ziele", "Ob gesünder leben, mehr bewegen, besser schlafen, mehr Fokus oder abnehmen: Leviva richtet sich nach deinem Ziel und zeigt dir jeden Tag den nächsten Schritt."),
    ("Alles in einer App", "Essen, Training, Schlaf, Kopf und Gesundheit an einem Ort. Statt fünf Apps, die nichts voneinander wissen."),
    ("Aus der Schweiz", "Entwickelt in Appenzell, mit Schweizer Lebensmitteln und Nährwerten des BLV. Für die Schweiz und die EU gemacht."),
    ("Fundiert mit Quellen", "Jede Empfehlung stützt sich auf Fachstellen wie WHO, SGE, BLV oder EFSA und nennt ihre Quelle. Keine Heilversprechen."),
]

DRANBLEIBEN = [
    ("Tageswertung und Ringe", "Vier Ringe für Ernährung, Bewegung, Erholung und Mental zeigen auf einen Blick, wie dein Tag läuft. Die Tageswertung fasst alles in einer Zahl zusammen.", "app-awards"),
    ("Routinen mit Serien", "Kleine Gewohnheiten wie Dehnen oder 2 Liter Wasser. Leviva erinnert dich und zählt deine Serie, ohne dich zu tadeln, wenn du einen Tag auslässt.", "app-routines"),
    ("Fortschritt und Verlauf", "Wie lief die Woche, der Monat, das Jahr? Gewicht, Schritte, Schlaf und deine Tageswertung im Verlauf, verglichen mit deinem eigenen Schnitt.", "app-progress"),
]
