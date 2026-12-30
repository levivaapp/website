#!/usr/bin/env python3
"""Baut die Webseite leviva-app.ch aus Entwurf C: alle Seiten, CSS-Datei, robots, sitemap, .htaccess."""
import os, re, shutil, html, json
import build_drafts as bd

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
E = html.escape
HEUTE = "2026-12-30"


def saubere_adressen(text):
    """https://leviva-app.ch/kontakt.html -> https://leviva-app.ch/kontakt, .../index.html -> .../"""
    text = re.sub(re.escape(bd.SITE) + r'((?:[a-z0-9-]+/)*)index\.html', bd.SITE + r'\1', text)
    return re.sub(re.escape(bd.SITE) + r'((?:[a-z0-9-]+/)*[a-z0-9-]+)\.html', bd.SITE + r'\1', text)


# ---------- gemeinsame Teile ----------
EXTRA_CSS = """
.einfach{background:var(--leinen)}
.schmal{max-width:760px}
.seite{padding:40px 0 72px;overflow-wrap:break-word;hyphens:auto;-webkit-hyphens:auto}
.seite h1{font-size:clamp(1.9rem,6vw,2.8rem);margin-top:.3em}
.seite h2{font-size:1.35rem;margin-top:1.8em}
.seite h3{font-size:1.05rem;margin-top:1.2em}
.seite p,.seite li{max-width:42em}
.seite address{font-style:normal;line-height:1.7}
.hinweis{background:#fff;border:1px solid var(--linie);border-left:3px solid #C08A4E;border-radius:12px;padding:14px 16px;font-size:.92rem;margin:20px 0}
.meldung{text-align:center;padding:72px 0}
.meldung .symbol{width:72px;height:72px;margin:0 auto 18px}
form.kf{display:grid;gap:14px;max-width:560px;margin-top:20px}
form.kf label{font-weight:600;font-size:.95rem;display:grid;gap:6px}
form.kf input,form.kf textarea{font:inherit;font-size:16px;border:1px solid var(--linie);border-radius:14px;padding:12px 14px;background:#fff;color:var(--dunkel);min-height:48px}
form.kf textarea{min-height:160px;resize:vertical}
.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.wl-msg{margin-top:10px;font-weight:600;min-height:1.5em}
footer{padding:28px 0 22px;font-size:.88rem;border-top:1px solid var(--linie)}
.fgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px 16px}
.fmarke{grid-column:1/-1;display:flex;align-items:center;gap:12px;margin-bottom:8px}
.fmarke p{margin:0;color:var(--grau);font-size:.85rem}
.fcol{display:flex;flex-direction:column}
.fcol b{font-size:.75rem;letter-spacing:.08em;text-transform:uppercase;color:var(--grau);font-weight:600;margin:6px 0 2px}
footer .fcol a{color:var(--dunkel);text-decoration:none;min-height:34px;display:flex;align-items:center}
footer .fcol a:hover{color:var(--wald);text-decoration:underline}
.fklein{grid-column:1/-1;margin:14px 0 0;font-size:.76rem;color:var(--grau);line-height:1.5}
@media(min-width:860px){.fgrid{grid-template-columns:1.4fr 1fr 1fr 1fr}.fmarke{grid-column:auto;flex-direction:column;align-items:flex-start;gap:6px;margin:6px 0 0}}
form.wl input{min-width:0;width:100%}
.seite address a{display:inline-block;padding:4px 0}
"""

NAV = [("Bereiche", "index.html#bereiche"), ("Coaches", "coaches.html"), ("Ratgeber", "ratgeber/index.html"), ("Preise", "index.html#preise"), ("Fragen", "index.html#fragen")]

SCRIPT = """<script>
{
  for (const f of document.querySelectorAll('form[data-ajax]')) {
    f.addEventListener('submit', async (ev) => {
      ev.preventDefault();
      const msg = f.parentElement.querySelector('.wl-msg');
      const btn = f.querySelector('button');
      btn.disabled = true;
      try {
        const r = await fetch('/', {method: 'POST', headers: {'Content-Type': 'application/x-www-form-urlencoded'}, body: new URLSearchParams(new FormData(f)).toString()});
        if (!r.ok) throw new Error(r.status);
        msg.textContent = f.dataset.ok;
        f.reset();
      } catch (e) {
        msg.textContent = 'Das hat nicht geklappt. Bitte versuch es später noch einmal.';
      }
      btn.disabled = false;
    });
  }
}
</script>"""


def head(title, desc, path, noindex=False, extra="", p=""):
    canon = bd.SITE + path
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{robots}
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#F2EFEA">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_CH">
<meta property="og:site_name" content="Leviva">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{bd.SITE}assets/img/teilen.jpg">
<link rel="icon" href="{p}assets/img/leviva-v2-symbol.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/img/apple-touch-icon.png">
<link rel="preload" href="{p}assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/seite.css">
{extra}
</head>"""


def header(p=""):
    return f"""<a class="skip" href="#inhalt">Zum Inhalt</a>
<header class="top"><div class="wrap">
<a href="{p}index.html" aria-label="Leviva Startseite"><img src="{p}assets/img/leviva-logo-horizontal.svg" alt="Leviva" width="150" height="34"></a>
<nav aria-label="Hauptnavigation">{"".join(f'<a href="{p}{h}">{t}</a>' for t, h in NAV)}</nav>
<a class="btn btn-p" href="{p}index.html#warteliste">Warteliste</a>
</div></header>"""


def footer(_logo=None, p=""):
    return f"""<footer><div class="wrap fgrid">
<div class="fmarke"><img src="{p}assets/img/leviva-logo-horizontal.svg" alt="Leviva" width="110" height="25" loading="lazy">
<p>For a better balance.</p></div>
<nav class="fcol" aria-label="Bereiche"><b>Bereiche</b><a href="{p}ernaehrung.html">Ernährung</a><a href="{p}bewegung.html">Bewegung</a><a href="{p}schlaf.html">Schlaf</a><a href="{p}mental.html">Mental</a></nav>
<nav class="fcol" aria-label="Leviva"><b>Leviva</b><a href="{p}gesundheit.html">Gesundheit</a><a href="{p}coaches.html">Coaches</a><a href="{p}ratgeber/index.html">Ratgeber</a><a href="{p}rechner.html">Rechner</a><a href="{p}kontakt.html">Kontakt</a></nav>
<nav class="fcol" aria-label="Rechtliches"><b>Rechtliches</b><a href="{p}impressum.html">Impressum</a><a href="{p}datenschutz.html">Datenschutz</a></nav>
<p class="fklein">© 2026 Leviva, ein Angebot der Breitenmoser Appenzeller Fleischspezialitäten AG, Appenzell. Kein Medizinprodukt, ersetzt keine ärztliche Beratung. Bilder teilweise mit KI erstellt.</p>
</div></footer>"""


def warteliste(_dark=False, p=""):
    return f"""<form class="wl" name="warteliste" method="post" action="/warteliste-danke.html" data-netlify="true" netlify-honeypot="website" data-ajax data-ok="Danke, du bist auf der Warteliste. Wir melden uns zum Start.">
<input type="hidden" name="form-name" value="warteliste">
<label class="skip" for="wl-mail">E-Mail-Adresse</label>
<input id="wl-mail" type="email" name="email" placeholder="Deine E-Mail-Adresse" autocomplete="email" required>
<div class="hp" aria-hidden="true"><label>Webseite <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<button class="btn btn-p" type="submit">Auf die Warteliste</button>
</form>
<p class="wl-msg" role="status" aria-live="polite"></p>
<p class="klein">Wir nutzen deine Adresse nur für eine E-Mail zum Start von Leviva und löschen sie danach. Mehr dazu in der <a href="{p}datenschutz.html#warteliste">Datenschutzerklärung</a>.</p>"""


def seite(title, desc, path, body, noindex=False, p="", extra="", breit=False):
    return head(title, desc, path, noindex, extra, p) + f"""
<body>
{header(p)}
<main id="inhalt" class="seite"><div class="wrap{"" if breit else " schmal"}">
{body}
</div></main>
{footer(p=p)}
{SCRIPT}
</body></html>"""


def meldung(title, h1, text, path):
    body = f"""<div class="meldung"><img class="symbol" src="assets/img/leviva-v2-symbol.svg" alt="" width="72" height="72">
<h1>{E(h1)}</h1>{text}<p><a class="btn btn-p" href="index.html">Zur Startseite</a></p></div>"""
    return seite(title + " | Leviva", h1, path, body, noindex=True)


# ---------- Inhalte der Unterseiten ----------
IMPRESSUM = """<span class="rubrik">Rechtliches</span>
<h1>Impressum</h1>
<h2>Anbieterin</h2>
<address>Breitenmoser Appenzeller Fleischspezialitäten AG<br>
Sägehüslistrasse 13<br>
9050 Appenzell Steinegg<br>
Schweiz</address>
<p>Sitz: Schwende-Rüte<br>UID: CHE-109.386.574 MWST</p>
<h2>Verantwortlich für Leviva</h2>
<p>Roman Ehrbar, Mitglied der Geschäftsleitung</p>
<h2>Kontakt</h2>
<p>E-Mail: <a href="mailto:info@leviva-app.ch">info@leviva-app.ch</a><br>
Kontaktformular: <a href="kontakt.html">leviva-app.ch/kontakt</a></p>
<h2>Kein Medizinprodukt</h2>
<p>Leviva ist eine App für Gesundheit und Fitness. Sie stellt keine Diagnosen und ersetzt keine ärztliche Beratung. Bei Beschwerden wende dich an eine Fachperson.</p>
<h2>Haftung</h2>
<p>Wir prüfen die Inhalte dieser Webseite sorgfältig. Für Richtigkeit, Vollständigkeit und Aktualität übernehmen wir keine Gewähr. Für Inhalte fremder Webseiten, auf die wir verlinken, sind deren Betreiber verantwortlich.</p>
<h2>Bilder und Rechte</h2>
<p>Texte, Logo und Gestaltung gehören der Breitenmoser Appenzeller Fleischspezialitäten AG. Ein Teil der Bilder ist mit künstlicher Intelligenz erstellt. Die Bildschirme der App zeigen Beispieldaten.</p>"""

DATENSCHUTZ = """<span class="rubrik">Rechtliches</span>
<h1>Datenschutzerklärung für leviva-app.ch</h1>
<p class="hinweis"><b>Entwurf zur rechtlichen Prüfung.</b> Dieser Text ist noch nicht freigegeben und muss vor dem Start von einer Fachperson geprüft werden.</p>
<p>Stand: 30. Dezember 2026</p>
<p>Hier steht, welche Personendaten wir auf dieser Webseite bearbeiten, wozu und welche Rechte du hast. Sie gilt für die Webseite leviva-app.ch. Für die App Leviva gibt es eine eigene Datenschutzerklärung, die wir mit dem Start der App veröffentlichen.</p>
<p>Wir richten uns nach dem Schweizer Datenschutzgesetz (DSG) und, soweit anwendbar, nach der Datenschutz-Grundverordnung der EU (DSGVO).</p>

<h2>1. Verantwortlich</h2>
<address>Breitenmoser Appenzeller Fleischspezialitäten AG<br>Sägehüslistrasse 13, 9050 Appenzell Steinegg, Schweiz<br>
E-Mail: <a href="mailto:info@leviva-app.ch">info@leviva-app.ch</a></address>
<p>Ansprechperson für Fragen zum Datenschutz: Roman Ehrbar.</p>

<h2>2. Was wir nicht tun</h2>
<ul>
<li>Wir setzen auf dieser Webseite keine Cookies.</li>
<li>Wir nutzen keine Werbe- oder Analysedienste wie Google Analytics.</li>
<li>Wir binden keine fremden Inhalte ein, etwa Karten, Videos oder Schriften von Google. Die Schrift Inter wird zusammen mit der Webseite ausgeliefert.</li>
</ul>
<p>Unser Hoster Netlify blendet unten auf der Seite ein Logo ein. Wenn du es ausblendest, merkt sich dein Browser diese Wahl. Es werden dabei keine Daten übermittelt.</p>

<h2>3. Hosting und Server-Protokolle</h2>
<p>Die Webseite liegt bei Netlify, Inc. in den USA. Netlify ist nach dem EU-US und dem Swiss-US Data Privacy Framework zertifiziert. Damit gilt für die Übermittlung in die USA ein angemessener Datenschutz nach DSG und DSGVO. Die Bedingungen von Netlify enthalten einen Vertrag über die Auftragsbearbeitung.</p>
<p>Bei jedem Aufruf speichert der Server automatisch technische Angaben, zum Beispiel IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browser und Betriebssystem. Das braucht es, damit die Webseite sicher und zuverlässig läuft. Die Protokolle werden nach kurzer Zeit gelöscht. Rechtsgrundlage nach DSGVO ist unser berechtigtes Interesse (Art. 6 Abs. 1 lit. f).</p>

<h2 id="warteliste">4. Warteliste</h2>
<p>Wenn du dich auf die Warteliste einträgst, speichern wir deine E-Mail-Adresse und den Zeitpunkt der Anmeldung.</p>
<ul>
<li><b>Zweck:</b> Wir schicken dir eine E-Mail, sobald Leviva im App Store und bei Google Play erscheint. Andere E-Mails schicken wir dir nicht.</li>
<li><b>Rechtsgrundlage:</b> deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). Du kannst sie jederzeit widerrufen, mit einer Nachricht an info@leviva-app.ch.</li>
<li><b>Speicherdauer:</b> bis zum Start von Leviva, danach löschen wir die Liste. Wenn du dich vorher abmeldest, löschen wir deine Adresse sofort.</li>
<li><b>Ort:</b> Die Einträge speichert Netlify für uns (Netlify Forms, siehe Ziffer 3). Zusätzlich bekommen wir eine Benachrichtigung an info@leviva-app.ch. Netlify prüft die Einträge automatisch auf Spam und kann dafür technische Angaben wie die IP-Adresse bearbeiten. Wir nutzen keinen Newsletter-Dienst.</li>
</ul>

<h2>5. Kontaktformular und E-Mail</h2>
<p>Wenn du uns über das Kontaktformular oder per E-Mail schreibst, bearbeiten wir deinen Namen, deine E-Mail-Adresse und deine Nachricht, um dir zu antworten. Das Formular wird über Netlify Forms übermittelt und dort gespeichert, und wir bekommen die Nachricht per E-Mail an info@leviva-app.ch. Wir löschen die Nachrichten bei Netlify und im Postfach, wenn deine Anfrage erledigt ist, ausser wir müssen sie von Gesetzes wegen aufbewahren. Rechtsgrundlage ist unser berechtigtes Interesse, deine Anfrage zu beantworten, oder die Vorbereitung eines Vertrags (Art. 6 Abs. 1 lit. b und f DSGVO).</p>

<h2>6. Weitergabe</h2>
<p>Wir verkaufen keine Personendaten und geben sie nicht für Werbung weiter. Empfänger sind nur unsere Dienstleister, die uns beim Betrieb helfen, hier Netlify (USA) für Webseite und Formulare und Infomaniak Network SA (Genf, Schweiz) für E-Mail. Sie bearbeiten die Daten nur in unserem Auftrag.</p>

<h2>7. Deine Rechte</h2>
<p>Du kannst Auskunft über deine Daten verlangen, sie berichtigen oder löschen lassen, die Bearbeitung einschränken, eine Kopie erhalten und einer Bearbeitung widersprechen. Schreib uns dafür an info@leviva-app.ch.</p>
<p>Du kannst dich auch bei einer Aufsichtsbehörde beschweren. In der Schweiz ist das der Eidgenössische Datenschutz- und Öffentlichkeitsbeauftragte (EDÖB), in der EU die Behörde deines Wohnsitzlandes.</p>

<h2>8. Sicherheit</h2>
<p>Die Webseite ist verschlüsselt (HTTPS). Die Formulardaten sind nur für uns im geschützten Bereich von Netlify einsehbar.</p>

<h2>9. Änderungen</h2>
<p>Wir passen diese Datenschutzerklärung an, wenn sich die Webseite oder das Recht ändert. Es gilt die Fassung, die hier veröffentlicht ist.</p>"""

KONTAKT = """<span class="rubrik">Kontakt</span>
<h1>Schreib uns</h1>
<p class="lead">Fragen zu Leviva, eine Idee oder ein Fehler? Wir lesen jede Nachricht und antworten in der Regel innert zwei Arbeitstagen.</p>
<form class="kf" name="kontakt" method="post" action="/kontakt-danke.html" data-netlify="true" netlify-honeypot="website" data-ajax data-ok="Danke für deine Nachricht. Wir melden uns so bald wie möglich.">
<input type="hidden" name="form-name" value="kontakt">
<label>Name<input type="text" name="name" autocomplete="name" required maxlength="120"></label>
<label>E-Mail-Adresse<input type="email" name="email" autocomplete="email" required></label>
<label>Nachricht<textarea name="nachricht" required minlength="5" maxlength="5000"></textarea></label>
<div class="hp" aria-hidden="true"><label>Webseite <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<p class="klein">Wir nutzen deine Angaben nur, um dir zu antworten. Mehr dazu in der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>
<div><button class="btn btn-p" type="submit">Nachricht senden</button></div>
</form>
<p class="wl-msg" role="status" aria-live="polite"></p>
<h2>Oder per E-Mail</h2>
<p><a href="mailto:info@leviva-app.ch">info@leviva-app.ch</a></p>"""


def build_index():
    bd.footer = footer
    bd.warteliste = warteliste
    bd.header = lambda logo="": header()
    import seiten
    bd.chips = seiten.ziele_chips
    orig = bd.bereich_text
    bd.bereich_text = lambda b, link=True: orig(b, True).replace('<a class="mehr" href="#"', f'<a class="mehr" href="{b["id"]}.html"')
    doc = bd.entwurf_c()
    doc = doc.replace("../assets/", "assets/")
    # Inline-Styles durch die gemeinsame CSS-Datei ersetzen
    doc = re.sub(r"<style>.*?</style>", '<link rel="stylesheet" href="assets/css/seite.css">', doc, flags=re.S)
    doc = doc.replace('<link rel="icon"', '<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">\n<link rel="icon"')
    doc = doc.replace('assets/img/coach-hanteln-laecheln.webp">', 'assets/img/teilen.jpg">', 1)
    doc = doc.replace('<meta property="og:locale" content="de_CH">', '<meta property="og:locale" content="de_CH">\n<meta property="og:site_name" content="Leviva">')
    doc = doc.replace("</body>", SCRIPT + "\n</body>")
    import seiten
    doc = doc.replace('<section id="preise"', seiten.index_zusatz() + '<section id="preise"', 1)
    doc = doc.replace('<section id="bereiche"', seiten.fuer_dich_section() + '<section id="bereiche"', 1)
    doc = doc.replace('<section class="so" id="so-geht-es"', seiten.argumente_section() + '<section class="so" id="so-geht-es"', 1)
    doc = doc.replace('<section id="daten"', seiten.dranbleiben_section() + seiten.gemeinsam_section() + '<section id="daten"', 1)
    doc = doc.replace('Wo möchtest du anfangen?', 'Was ist dein Ziel?')
    doc = doc.replace('<a class="frage" href="#so-geht-es">Und wie viel Aufwand ist das?</a>', seiten.gesundheit_hinweis() + '<a class="frage" href="#so-geht-es">Und wie viel Aufwand ist das?</a>', 1)
    doc = doc.replace('<a class="frage" href="#daten">Und was passiert mit meinen Daten?</a>', '<a class="frage" href="#dranbleiben">Und wie bleibe ich dran?</a>', 1)
    doc = doc.replace('</div><a class="frage" href="#bereiche">Wie sieht so ein kleiner Schritt aus?</a></section>',
                      '</div><a class="frage" href="#fuer-dich">Ist Leviva etwas für mich?</a></section>', 1)
    alt_lead = '<p class="lead">Ernährung, Bewegung, Schlaf und Kopf in einer ruhigen App. Leviva zeigt dir jeden Tag einen kleinen nächsten Schritt.</p>'
    assert alt_lead in doc
    doc = doc.replace(alt_lead, '<p class="lead"><b>Dein Begleiter für ein gesundes Leben.</b> Die App für Essen, Training, Schlaf und Kopf, aus der Schweiz. Jeden Tag ein kleiner Schritt, der dir guttut. Gratis starten.</p>'
        '<ul class="heropunkte"><li>Kalorien zählen mit Foto, in Sekunden</li><li>Gym-Tagebuch und Workouts mit Videos</li><li>Besser schlafen und Stress abbauen</li></ul>', 1)
    alt_k = '<p class="klein">Gratis starten. Aus der Schweiz. Bald für iPhone und Android.</p>'
    doc = doc.replace(alt_k, '<span class="bald">Bald im App Store und bei Google Play</span>', 1)
    doc = doc.replace('<title>' + E(bd.TITLE) + '</title>', '<title>Leviva: Gesundheits-App für Essen, Training und Schlaf</title>', 1)
    doc = doc.replace('content="' + E(bd.TITLE) + '"', 'content="Leviva: Gesundheits-App für Essen, Training und Schlaf"')
    return doc


def main():
    if os.path.isdir(os.path.join(OUT, "assets")):
        shutil.rmtree(os.path.join(OUT, "assets"))
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"),
                    ignore=shutil.ignore_patterns("leviva-logo-horizontal-dunkel.svg", "leviva-v2-logo*.svg"))
    os.makedirs(os.path.join(OUT, "assets", "css"), exist_ok=True)
    open(os.path.join(OUT, "assets/css/seite.css"), "w").write(
        '@font-face{font-family:Inter;src:url(../fonts/inter.woff2) format("woff2");font-weight:100 900;font-display:swap}\n'
        + bd.BASE_CSS + bd.CSS_C + EXTRA_CSS + __import__('seiten').CSS)

    pages = {
        "index.html": build_index(),
        "impressum.html": seite("Impressum | Leviva", "Impressum von Leviva, einem Angebot der Breitenmoser Appenzeller Fleischspezialitäten AG, Appenzell.", "impressum.html", IMPRESSUM),
        "datenschutz.html": seite("Datenschutzerklärung | Leviva", "Welche Daten leviva-app.ch bearbeitet, wozu und welche Rechte du hast. Keine Cookies, keine Analysedienste.", "datenschutz.html", DATENSCHUTZ),
        "kontakt.html": seite("Kontakt | Leviva", "Schreib dem Team von Leviva: Fragen, Ideen oder Rückmeldungen zur App für Ernährung, Bewegung, Schlaf und Kopf.", "kontakt.html", KONTAKT),
        "warteliste-danke.html": meldung("Danke", "Du bist auf der Warteliste", "<p>Danke. Wir melden uns, sobald Leviva im App Store und bei Google Play erscheint.</p>", "warteliste-danke.html"),
        "kontakt-danke.html": meldung("Danke", "Danke für deine Nachricht", "<p>Wir melden uns so bald wie möglich bei dir.</p>", "kontakt-danke.html"),
        "404.html": meldung("Seite nicht gefunden", "Diese Seite gibt es nicht", "<p>Vielleicht hat sich die Adresse geändert. Auf der Startseite findest du alles zu Leviva.</p>", "404.html"),
    }
    import seiten
    from inhalte import BEREICHE, ARTIKEL
    for k in BEREICHE:
        pages[f"{k}.html"] = seiten.bereich_seite(k)
    pages["coaches.html"] = seiten.coaches_seite()
    pages["rechner.html"] = seiten.rechner_seite()
    pages["ratgeber/index.html"] = seiten.ratgeber_index()
    for k in ARTIKEL:
        pages[f"ratgeber/{k}.html"] = seiten.artikel_seite(k)
    os.makedirs(os.path.join(OUT, "ratgeber"), exist_ok=True)
    # 404 wird unter jeder Adresse ausgeliefert, darum absolute Pfade
    # Eine einzige Adresse pro Seite für Google: ohne .html (canonical, og:url, strukturierte Daten, Sitemap)
    pages = {n: saubere_adressen(d) for n, d in pages.items()}
    pages["404.html"] = re.sub(r'(href|src|action)="(?!https?:|#|mailto:|/)', r'\1="/', pages["404.html"])
    for name, doc in pages.items():
        open(os.path.join(OUT, name), "w").write(doc)

    open(os.path.join(OUT, "robots.txt"), "w").write(
        "User-agent: *\nAllow: /\n\nSitemap: https://leviva-app.ch/sitemap.xml\n")
    urls = [("", "1.0")] + [(f"{k}.html", "0.9") for k in BEREICHE] + [("coaches.html", "0.7"), ("rechner.html", "0.8"), ("ratgeber/index.html", "0.8")] \
        + [(f"ratgeber/{k}.html", "0.8") for k in ARTIKEL] + [("kontakt.html", "0.5"), ("impressum.html", "0.3"), ("datenschutz.html", "0.3")]
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{saubere_adressen(bd.SITE + u)}</loc><lastmod>{HEUTE}</lastmod><priority>{p}</priority></url>\n" for u, p in urls)
        + "</urlset>\n")
    # Nicht verwendete Bilder und Icons entfernen
    texte = ""
    for dp, _, fs in os.walk(OUT):
        for f in fs:
            if f.endswith((".html", ".css")):
                texte += open(os.path.join(dp, f)).read()
    for sub in ("assets/img", "assets/icons"):
        for f in os.listdir(os.path.join(OUT, sub)):
            if f not in texte:
                os.remove(os.path.join(OUT, sub, f))
    print("ok", sorted(pages))


HTACCESS = r"""# leviva-app.ch
Options -Indexes
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
RewriteEngine On
# Immer HTTPS und ohne www
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} ^www\. [NC]
RewriteRule ^ https://leviva-app.ch%{REQUEST_URI} [L,R=301]
# Saubere Adressen: /kontakt statt /kontakt.html
RewriteCond %{REQUEST_FILENAME}.html -f
RewriteRule ^([a-z0-9-]+)/?$ $1.html [L]
RewriteCond %{THE_REQUEST} \s/+index\.html[\s?] [NC]
RewriteRule ^ / [R=301,L]
</IfModule>

# Keine internen Dateien ausliefern
<FilesMatch "\.(sqlite|log|py|md)$">
Require all denied
</FilesMatch>
<Files "lib.php">
Require all denied
</Files>

<IfModule mod_headers.c>
Header always set X-Content-Type-Options "nosniff"
Header always set Referrer-Policy "strict-origin-when-cross-origin"
Header always set X-Frame-Options "SAMEORIGIN"
Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
Header always set Strict-Transport-Security "max-age=31536000"
</IfModule>

<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/webp "access plus 1 year"
ExpiresByType image/svg+xml "access plus 1 year"
ExpiresByType image/jpeg "access plus 1 year"
ExpiresByType image/png "access plus 1 year"
ExpiresByType font/woff2 "access plus 1 year"
ExpiresByType text/css "access plus 1 week"
ExpiresByType text/html "access plus 0 seconds"
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/json text/plain application/xml
</IfModule>
"""

if __name__ == "__main__":
    main()
