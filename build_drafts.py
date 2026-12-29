#!/usr/bin/env python3
"""Baut drei Entwürfe der Leviva-Startseite aus demselben Inhalt."""
import json, html, os

OUT = os.path.join(os.path.dirname(__file__), "entwuerfe")
os.makedirs(OUT, exist_ok=True)
E = html.escape

SITE = "https://leviva-app.ch/"
TITLE = "Leviva: Gesünder leben, ein kleiner Schritt nach dem anderen"
DESC = ("Leviva begleitet dich bei Ernährung, Bewegung, Schlaf und Kopf. Kleine Schritte statt strenger Regeln, "
        "mit Quellen, aus der Schweiz. Jetzt auf die Warteliste.")

BEREICHE = [
    dict(id="ernaehrung", name="Ernährung", icon="ernaehrung", col="#C08A4E", flaeche="#F4ECE1", text="#8A5C26",
         sub="Essen eintragen in Sekunden",
         body="Mach ein Foto von deinem Teller, sag ein paar Worte oder such in rund 8000 Lebensmitteln. Dazu Rezepte für jeden Abend und eine Einkaufsliste, die mitdenkt.",
         punkte=["Foto, Stimme oder Suche", "Rezepte passend zu deinem Tag", "Einkaufsliste mit Alltagsartikeln"],
         shot="app-food", bild="essen-salat-mit-ei", alt="Teller mit Salat und Ei von oben"),
    dict(id="bewegung", name="Bewegung", icon="bewegung", col="#C2705F", flaeche="#F4E5E1", text="#95483A",
         sub="Schritte, Training und dein Gym-Tagebuch",
         body="Leviva merkt sich jede Übung, jeden Satz und jedes Gewicht. So weisst du im Gym immer, wo du letztes Mal aufgehört hast. Für zu Hause gibt es kurze Workouts mit Videos.",
         punkte=["Gym-Tagebuch mit Sätzen und Gewicht", "Workouts mit Videos für zu Hause", "Auch für gestern nachtragen"],
         shot="app-training", bild="coach-ausfallschritt", alt="Coach macht einen Ausfallschritt mit einem Fuss auf einem Hocker"),
    dict(id="schlaf", name="Schlaf und Erholung", icon="schlaf", col="#9483C0", flaeche="#EEEAF6", text="#63539A",
         sub="Ruhiger in den Abend",
         body="Trag deinen Schlaf ein oder übernimm ihn aus Apple Health. Du siehst, wie deine Woche lief, und bekommst ruhige Tipps für den Abend, immer mit Quelle.",
         punkte=["Schlaf von Hand oder aus Apple Health", "Deine Woche auf einen Blick", "Tipps für den Abend mit Quelle"],
         shot="app-sleep", bild="coach-yoga-stand", alt="Coach steht ruhig und aufrecht auf einer Matte"),
    dict(id="mental", name="Mental", icon="wohlbefinden", col="#2E7FC0", flaeche="#D5E8F7", text="#1F5F94",
         sub="Wenn der Kopf zu voll ist",
         body="Ein Check-in in 10 Sekunden, Atemübungen, Meditationen und Yoga. Für die Momente, in denen du kurz durchatmen willst.",
         punkte=["Check-in in 10 Sekunden", "Atemübungen und Meditationen", "Yoga für jeden Tag"],
         shot="app-mental", bild="essen-joghurt-beeren", alt="Glas mit Joghurt und Beeren auf einem Holztisch"),
]

SCHRITTE = [
    ("Ziel wählen", "Mehr Energie, besser schlafen oder sich wohler fühlen. Du wählst, was dir gerade wichtig ist."),
    ("Kurz eintragen", "Ein Foto, ein paar Worte oder ein Tipp. Werte aus Apple Health oder Health Connect kommen von selbst dazu."),
    ("Den nächsten Schritt sehen", "Leviva zeigt dir jeden Tag einen kleinen nächsten Schritt. Nicht zehn."),
]

VERTRAUEN = [
    ("Du entscheidest", "Apple Health und Health Connect verbindest du nur mit deiner Einwilligung, für jeden Wert einzeln."),
    ("Mit Quellen", "Jede Empfehlung verweist auf eine Quelle, zum Beispiel WHO, EFSA oder das Bundesamt für Lebensmittelsicherheit (BLV)."),
    ("Sicherheit ist gratis", "Allergie-Warnungen, Notfall-Hinweise und Quellen kosten nie etwas."),
    ("Deine Daten gehören dir", "Du kannst alles als CSV oder PDF exportieren und mit einem Tipp vollständig löschen."),
]

PREISE = [
    dict(name="Gratis", preis="CHF 0", note="für immer",
         punkte=["Alles eintragen: Essen, Bewegung, Schlaf, Kopf", "Tageswertung und Ringe", "1 Eintrag mit KI pro Tag", "Alle Sicherheitsfunktionen"]),
    dict(name="Plus", preis="CHF 19", note="im ersten Jahr (Gründerpreis), danach CHF 29 pro Jahr oder CHF 3.90 pro Monat", hl=True,
         punkte=["Alles aus Gratis", "Einträge mit KI ohne Limit", "Rezepte und Wochenplan", "Ideen aus dem Kühlschrank", "Kurse und Auswertungen"]),
    dict(name="Duo", preis="CHF 29", note="im ersten Jahr, danach CHF 45 pro Jahr",
         punkte=["Plus für zwei Personen", "Jede Person mit eigenen, getrennten Daten"]),
]

FAQ = [
    ("Ab wann gibt es Leviva?",
     "Leviva erscheint bald im App Store und bei Google Play, für die Schweiz und die EU. Trag dich auf die Warteliste ein, dann melden wir uns zum Start."),
    ("Was passiert mit meinen Gesundheitsdaten?",
     "Du entscheidest, welche Werte Leviva lesen darf. Du kannst alles exportieren und jederzeit vollständig löschen. Die Einzelheiten stehen in der Datenschutzerklärung."),
    ("Ich habe schon viele Apps aufgegeben. Warum Leviva?",
     "Leviva verlangt nicht alles auf einmal. Du startest mit einem Bereich und siehst jeden Tag einen kleinen nächsten Schritt. Wenn du einen Tag auslässt, geht es am nächsten einfach weiter."),
    ("Wie viel Zeit brauche ich pro Tag?",
     "Ein Foto pro Mahlzeit und ein Check-in von 10 Sekunden reichen. Werte aus Apple Health oder Health Connect kommen von selbst dazu."),
    ("Funktioniert Leviva mit Apple Health?",
     "Ja. Auf dem iPhone mit Apple Health, auf Android mit Health Connect. Ohne Verbindung kannst du alles auch von Hand eintragen."),
    ("Ist Leviva ein Medizinprodukt?",
     "Nein. Leviva ist eine App für Gesundheit und Fitness. Sie stellt keine Diagnosen und ersetzt keine ärztliche Beratung."),
    ("Ab welchem Alter kann ich Leviva nutzen?", "Ab 16 Jahren."),
]

NAV = [("Bereiche", "#bereiche"), ("So geht es", "#so-geht-es"), ("Preise", "#preise"), ("Fragen", "#fragen")]


def jsonld():
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "Leviva",
           "url": SITE, "logo": SITE + "assets/img/leviva-v2-symbol.svg",
           "parentOrganization": {"@type": "Organization", "name": "Breitenmoser Appenzeller Fleischspezialitäten AG"}}
    app = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Leviva",
           "applicationCategory": "HealthApplication", "operatingSystem": "iOS, Android",
           "inLanguage": "de-CH", "description": DESC, "url": SITE,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CHF"}}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    return "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (org, app, faq))


def head(css):
    return f"""<!DOCTYPE html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<link rel="canonical" href="{SITE}">
<meta name="theme-color" content="#F2EFEA">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_CH">
<meta property="og:title" content="{E(TITLE)}">
<meta property="og:description" content="{E(DESC)}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}assets/img/coach-hanteln-laecheln.webp">
<link rel="icon" href="../assets/img/leviva-v2-symbol.svg" type="image/svg+xml">
<link rel="preload" href="../assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
{jsonld()}
<style>
@font-face{{font-family:Inter;src:url(../assets/fonts/inter.woff2) format("woff2");font-weight:100 900;font-display:swap}}
{BASE_CSS}
{css}
</style>
</head>"""


BASE_CSS = """
:root{--leinen:#F2EFEA;--salbei:#DCE5D6;--dunkel:#1E2A1F;--wald:#2F6420;--mint:#A8DDBF;--grau:#5E675F;--linie:#DCD5C8;--weiss:#fff}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;font-family:Inter,system-ui,sans-serif;color:var(--dunkel);background:var(--leinen);font-size:17px;line-height:1.55}
img{max-width:100%;height:auto;display:block}a{color:var(--wald)}
h1,h2,h3{line-height:1.15;margin:0 0 .5em;font-weight:600;letter-spacing:-.01em}
h1{font-size:clamp(2.1rem,7vw,3.6rem)}h2{font-size:clamp(1.6rem,5vw,2.4rem)}h3{font-size:1.2rem}
p{margin:0 0 1em}.wrap{width:min(1120px,100% - 40px);margin-inline:auto}
.rubrik{font-size:.78rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--wald);margin-bottom:.9em;display:block}
.lead{font-size:1.15rem;font-weight:300;max-width:34em}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 24px;border-radius:999px;font-weight:600;text-decoration:none;font-size:1rem;border:1.5px solid var(--wald);cursor:pointer;font-family:inherit}
.btn-p{background:var(--wald);color:#fff}.btn-s{background:transparent;color:var(--wald)}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin:24px 0 12px}
.klein{font-size:.88rem;color:var(--grau)}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:#fff;padding:8px 12px;z-index:9}
header.top{position:sticky;top:0;z-index:5;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;min-height:64px;gap:16px}
header.top img{height:34px;width:auto}
header.top nav{display:none;gap:24px}header.top nav a{text-decoration:none;color:inherit;font-size:.95rem}
header.top .btn{min-height:40px;padding:0 18px;font-size:.92rem}
@media(min-width:860px){header.top nav{display:flex}}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}
.chip{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px 0 8px;border-radius:999px;background:#fff;border:1px solid var(--linie);text-decoration:none;color:var(--dunkel);font-size:.95rem}
.chip img{width:28px;height:28px}
.frage{display:flex;align-items:center;gap:12px;width:fit-content;max-width:100%;margin:32px auto 0;padding:10px 12px 10px 20px;min-height:48px;border:1px solid var(--linie);border-radius:999px;background:#fff;font-weight:600;font-size:.95rem;color:var(--wald);text-decoration:none;text-align:left}
.frage::after{content:"";flex:none;width:28px;height:28px;border-radius:50%;background:var(--wald) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 5v14M6 13l6 6 6-6'/%3E%3C/svg%3E") center/16px no-repeat}
.frage:hover{border-color:var(--wald)}
section{padding:72px 0}
.phone{border-radius:34px;padding:8px;background:#1E2A1F;box-shadow:0 20px 50px -24px rgba(30,42,31,.45);max-width:260px}
.phone img{border-radius:27px}
.schritte{list-style:none;padding:0;margin:32px 0 0;display:grid;gap:24px;counter-reset:s}
.schritte li{counter-increment:s;padding-top:18px;border-top:1px solid var(--linie)}
.schritte li::before{content:counter(s);display:block;font-size:2.4rem;font-weight:300;color:var(--wald);line-height:1;margin-bottom:10px}
@media(min-width:760px){.schritte{grid-template-columns:repeat(3,1fr)}}
.vertrauen{display:grid;gap:20px;margin-top:28px}@media(min-width:760px){.vertrauen{grid-template-columns:repeat(2,1fr)}}
.vertrauen div{padding:22px 0;border-top:1px solid var(--linie)}
.vertrauen h3{font-size:1.05rem}
.preise{display:grid;gap:16px;margin-top:32px}@media(min-width:860px){.preise{grid-template-columns:repeat(3,1fr)}}
.preis{background:#fff;border:1px solid var(--linie);border-radius:20px;padding:26px}
.preis.hl{border:1.5px solid var(--wald)}
.preis .p{font-size:2rem;font-weight:600;margin:.1em 0 .1em}
.preis ul{padding:0;list-style:none;margin:16px 0 0}.preis li{padding:8px 0 8px 26px;border-top:1px solid var(--linie);position:relative;font-size:.95rem}
.preis li::before{content:"";position:absolute;left:4px;top:15px;width:10px;height:6px;border-left:1.5px solid var(--wald);border-bottom:1.5px solid var(--wald);transform:rotate(-45deg)}
.faq{margin-top:24px;max-width:760px}
.faq details{border-top:1px solid var(--linie);padding:4px 0}.faq details:last-child{border-bottom:1px solid var(--linie)}
.faq summary{list-style:none;cursor:pointer;padding:16px 36px 16px 0;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary h3{display:inline;font-size:1.05rem;font-weight:600}
.faq summary::after{content:"";position:absolute;right:8px;top:24px;width:10px;height:10px;border-right:1.5px solid var(--wald);border-bottom:1.5px solid var(--wald);transform:rotate(45deg);transition:transform .2s}
.faq details[open] summary::after{transform:rotate(-135deg);top:28px}
.faq details p{padding-right:24px;color:var(--grau)}
form.wl{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px;max-width:520px}
form.wl input{flex:1 1 220px;min-height:50px;border-radius:999px;border:1px solid var(--linie);padding:0 20px;font:inherit;background:#fff;color:var(--dunkel)}
form.wl .btn{flex:0 0 auto}
.wl-ok{margin-top:10px;font-weight:600}
footer{padding:48px 0 40px;font-size:.9rem}
footer .fl{display:flex;flex-wrap:wrap;gap:8px 20px;margin:16px 0}
footer a{color:inherit}
footer .fl a{display:inline-flex;align-items:center;min-height:44px}
header.top nav a{padding:10px 0}
.mehr{display:inline-flex;align-items:center;min-height:44px}
form.wl+.wl-ok+.klein a,.klein a{display:inline-block;padding:6px 0}
:focus-visible{outline:2px solid var(--wald);outline-offset:3px}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""


def bild(name, alt, w, h, lazy=True, cls=""):
    return (f'<img src="../assets/img/{name}.webp" alt="{E(alt)}" width="{w}" height="{h}"'
            f'{" loading=\"lazy\" decoding=\"async\"" if lazy else " fetchpriority=\"high\""}{f" class=\"{cls}\"" if cls else ""}>')


def shot(name, alt):
    return f'<div class="phone">{bild(name, alt, 600, 1298)}</div>'


def chips():
    return '<div class="chips" aria-label="Wo möchtest du anfangen?">' + "".join(
        f'<a class="chip" href="#{b["id"]}"><img src="../assets/icons/leviva-v2-icon-{b["icon"]}.svg" alt="" width="28" height="28">{E(b["name"])}</a>'
        for b in BEREICHE) + "</div>"


def header(logo="leviva-logo-horizontal"):
    return f"""<a class="skip" href="#inhalt">Zum Inhalt</a>
<header class="top"><div class="wrap">
<a href="#" aria-label="Leviva Startseite"><img src="../assets/img/{logo}.svg" alt="Leviva" width="150" height="34"></a>
<nav aria-label="Hauptnavigation">{"".join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
<a class="btn btn-p" href="#warteliste">Warteliste</a>
</div></header>"""


def problem():
    return """<p class="lead">Zu viele Apps, zu viele Regeln, zu wenig Zeit. Am Montag geht es los, am Donnerstag ist es wieder vorbei. Und danach das schlechte Gewissen.</p>
<p class="gross">Das liegt nicht an dir. Du musst nicht alles ändern. Nur den nächsten Schritt.</p>"""


def bereich_text(b, link=True):
    pts = "".join(f"<li>{E(p)}</li>" for p in b["punkte"])
    return (f'<span class="rubrik" style="color:{b["text"]}">{E(b["name"])}</span>'
            f'<h3>{E(b["sub"])}</h3><p>{E(b["body"])}</p><ul class="punkte">{pts}</ul>'
            + (f'<a class="mehr" href="#" style="color:{b["text"]}">Mehr über {E(b["name"])}</a>' if link else ""))


def schritte():
    return '<ol class="schritte">' + "".join(f"<li><h3>{E(t)}</h3><p>{E(x)}</p></li>" for t, x in SCHRITTE) + "</ol>"


def vertrauen():
    return '<div class="vertrauen">' + "".join(f"<div><h3>{E(t)}</h3><p>{E(x)}</p></div>" for t, x in VERTRAUEN) + "</div>"


def preise():
    out = []
    for p in PREISE:
        pts = "".join(f"<li>{E(x)}</li>" for x in p["punkte"])
        out.append(f'<div class="preis{" hl" if p.get("hl") else ""}"><h3>{p["name"]}</h3><div class="p">{p["preis"]}</div>'
                   f'<div class="klein">{E(p["note"])}</div><ul>{pts}</ul></div>')
    return '<div class="preise">' + "".join(out) + '</div><p class="klein" style="margin-top:16px">Kauf und Kündigung über den App Store oder Google Play. Läuft Plus aus, bleiben alle deine Daten erhalten.</p>'


def faq():
    return '<div class="faq">' + "".join(f"<details><summary><h3>{E(q)}</h3></summary><p>{E(a)}</p></details>" for q, a in FAQ) + "</div>"


def warteliste(dark=False):
    return f"""<form class="wl" onsubmit="event.preventDefault();this.nextElementSibling.hidden=false">
<label class="skip" for="wl-mail">E-Mail-Adresse</label>
<input id="wl-mail" type="email" name="email" placeholder="Deine E-Mail-Adresse" autocomplete="email" required>
<button class="btn btn-p" type="submit">Auf die Warteliste</button>
</form>
<p class="wl-ok" hidden>Danke. Wir melden uns, sobald Leviva erscheint. (Entwurf: Formular noch nicht verbunden)</p>
<p class="klein">Wir nutzen deine E-Mail-Adresse nur für die Nachricht zum Start. Mehr dazu in der <a href="#">Datenschutzerklärung</a>.</p>"""


def footer(logo="leviva-logo-horizontal"):
    return f"""<footer><div class="wrap">
<img src="../assets/img/{logo}.svg" alt="Leviva" width="130" height="30" loading="lazy">
<p style="margin-top:14px">For a better balance. Kleine Schritte, die bleiben.</p>
<div class="fl"><a href="#">Impressum</a><a href="#">Datenschutz</a><a href="#">Kontakt</a><a href="#fragen">Fragen</a></div>
<p class="klein">Leviva ist ein Angebot der Breitenmoser Appenzeller Fleischspezialitäten AG, Appenzell. Leviva ist kein Medizinprodukt und ersetzt keine ärztliche Beratung. Bilder teilweise mit KI erstellt.</p>
<p class="klein">© 2026 Leviva</p>
</div></footer>"""


# ---------------- Entwurf A: Leinen ----------------
CSS_A = """
header.top{background:rgba(242,239,234,.85);border-bottom:1px solid var(--linie)}
.hero{padding:40px 0 64px;overflow:hidden}
.hero .g{display:grid;gap:32px;align-items:center}
@media(min-width:900px){.hero .g{grid-template-columns:1.05fr .95fr}}
.bogen{border-radius:999px 999px 28px 28px;overflow:hidden;background:#EDE6DE;max-width:480px;margin-inline:auto;aspect-ratio:4/5}
.bogen img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.problem{background:#fff;border-block:1px solid var(--linie)}
.problem .wrap{max-width:760px}.gross{font-size:clamp(1.3rem,4vw,1.8rem);font-weight:600;color:var(--wald);line-height:1.3}
.reihe{display:grid;gap:28px;align-items:center;padding:44px 0;border-top:1px solid var(--linie)}
.reihe{grid-template-columns:1fr 130px}.reihe .bt{grid-column:1/-1}.reihe .phone{max-width:130px;padding:5px;border-radius:20px}.reihe .phone img{border-radius:16px}
@media(min-width:860px){.reihe{grid-template-columns:1fr 1fr 240px}.reihe .bt{grid-column:auto}.reihe .phone{max-width:240px;padding:8px;border-radius:34px}.reihe .phone img{border-radius:27px}.reihe:nth-of-type(even) .bt{order:2}}
.reihe .foto{border-radius:24px;overflow:hidden;aspect-ratio:3/4;align-self:stretch}@media(min-width:860px){.reihe .foto{aspect-ratio:4/3;align-self:center}}.reihe .foto img{width:100%;height:100%;object-fit:cover}
.reihe .phone{margin-inline:auto}
.punkte{padding-left:18px;margin:0 0 14px}.punkte li{margin:4px 0}
.mehr{font-weight:600;text-decoration:none}.mehr::after{content:" \\2192"}
.so{background:var(--salbei)}
.schluss{background:var(--dunkel);color:#fff;text-align:center}
.schluss .rubrik{color:var(--mint)}.schluss form{margin-inline:auto;justify-content:center}.schluss .klein{color:#cfd6cf}.schluss a{color:var(--mint)}
footer{background:var(--leinen);border-top:1px solid var(--linie)}
"""


def entwurf_a():
    rows = []
    for b in BEREICHE:
        rows.append(f'<div class="reihe" id="{b["id"]}"><div class="bt">{bereich_text(b)}</div>'
                    f'<div class="foto">{bild(b["bild"], b["alt"], 800, 600)}</div>{shot(b["shot"], "Leviva App: Bereich " + b["name"])}</div>')
    return head(CSS_A) + f"""
<body>
{header()}
<main id="inhalt">
<section class="hero"><div class="wrap g">
<div>
<span class="rubrik">For a better balance</span>
<h1>Gesünder leben, ein kleiner Schritt nach dem anderen</h1>
<p class="lead">Mehr Energie, besser schlafen, sich wohler fühlen. Leviva ist deine App für Ernährung, Bewegung, Schlaf und Kopf. Ohne Druck, mit einem klaren nächsten Schritt.</p>
<div class="btns"><a class="btn btn-p" href="#warteliste">Auf die Warteliste</a><a class="btn btn-s" href="#so-geht-es">So funktioniert Leviva</a></div>
<p class="klein">Gratis starten. Aus der Schweiz. Bald für iPhone und Android.</p>
<p style="margin:28px 0 0;font-weight:600">Wo möchtest du anfangen?</p>
{chips()}
</div>
<div class="bogen">{bild("coach-hanteln-laecheln", "Lächelnde Frau beim Training mit zwei Kurzhanteln", 1200, 1200, lazy=False)}</div>
</div></section>

<section class="problem"><div class="wrap">
<span class="rubrik">Kennst du das?</span>
<h2>Du fängst immer wieder an?</h2>
{problem()}
<a class="frage" href="#bereiche">Wie sieht so ein kleiner Schritt aus?</a>
</div></section>

<section id="bereiche"><div class="wrap">
<span class="rubrik">Dein Begleiter</span>
<h2>Leviva begleitet dich in vier Bereichen</h2>
<p class="lead">Alles an einem Ort, in einer ruhigen App. Du entscheidest, wo du anfängst.</p>
{"".join(rows)}
<a class="frage" href="#so-geht-es">Und wie viel Aufwand ist das?</a>
</div></section>

<section class="so" id="so-geht-es"><div class="wrap">
<span class="rubrik">In drei Schritten</span>
<h2>So einfach geht es</h2>
{schritte()}
<a class="frage" href="#daten">Und was passiert mit meinen Daten?</a>
</div></section>

<section id="daten"><div class="wrap">
<span class="rubrik">Vertrauen</span>
<h2>Deine Daten bleiben deine</h2>
<p class="lead">Leviva ist eine App für Gesundheit und Fitness, kein Medizinprodukt. Sie stellt keine Diagnosen und ersetzt keine ärztliche Beratung.</p>
{vertrauen()}
<a class="frage" href="#preise">Und was kostet Leviva?</a>
</div></section>

<section id="preise" style="background:#fff;border-top:1px solid var(--linie)"><div class="wrap">
<span class="rubrik">Preise</span>
<h2>Was ist gratis, was kostet Plus?</h2>
<p class="lead">Die meisten Funktionen sind gratis. Mit Plus bekommst du mehr Ideen und Auswertungen.</p>
{preise()}
</div></section>

<section id="fragen"><div class="wrap">
<span class="rubrik">Fragen</span>
<h2>Häufige Fragen zu Leviva</h2>
{faq()}
</div></section>

<section class="schluss" id="warteliste"><div class="wrap">
<span class="rubrik">Warteliste</span>
<h2>Nur den nächsten Schritt</h2>
<p class="lead" style="margin-inline:auto">Trag dich ein. Wir melden uns, sobald Leviva im App Store und bei Google Play ist.</p>
{warteliste(True)}
</div></section>
</main>
{footer()}
</body></html>"""


# ---------------- Entwurf B: Abend ----------------
CSS_B = """
header.top{background:rgba(30,42,31,.88);color:#fff}header.top .btn-p{background:var(--mint);border-color:var(--mint);color:var(--dunkel)}
.hero{background:var(--dunkel);color:#fff;padding:24px 0 0;overflow:hidden;position:relative}
.hero .rubrik{color:var(--mint)}.hero .lead{color:#E6ECE6}.hero .klein{color:#B9C4BA}
.hero .btn-p{background:var(--mint);border-color:var(--mint);color:var(--dunkel)}.hero .btn-s{color:#fff;border-color:rgba(255,255,255,.5)}
.hero .g{display:grid;gap:8px;align-items:end}
@media(min-width:900px){.hero .g{grid-template-columns:1fr 1fr;gap:40px;align-items:center}.hero{padding:40px 0 0}}
.hero .txt{padding:24px 0}
.hero .foto{position:relative;margin-inline:-20px}
.hero .foto img{width:100%;max-height:560px;object-fit:cover;object-position:50% 25%;-webkit-mask-image:linear-gradient(to bottom,#000 75%,transparent);mask-image:linear-gradient(to bottom,#000 75%,transparent)}
@media(min-width:900px){.hero .foto{margin:0;border-radius:999px 999px 0 0;overflow:hidden}.hero .foto img{-webkit-mask-image:none;mask-image:none}}
.ring{position:absolute;right:-140px;top:-140px;width:420px;opacity:.12;pointer-events:none}
.chip{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.18);color:#fff}
.problem{text-align:center}.problem .lead{margin-inline:auto}
.gross{font-size:clamp(1.4rem,4.5vw,2rem);font-weight:600;color:var(--wald);line-height:1.3;max-width:20em;margin:0 auto}
.karten{display:grid;gap:18px;margin-top:32px}@media(min-width:760px){.karten{grid-template-columns:1fr 1fr}}
.karte{border-radius:24px;padding:26px;display:grid;grid-template-columns:1fr 120px;gap:18px;align-items:start}
.karte .phone{max-width:120px;padding:5px;border-radius:20px}.karte .phone img{border-radius:16px}
.karte h3{font-size:1.25rem}.punkte{padding:0;list-style:none;margin:0 0 12px;font-size:.95rem}.punkte li{padding:4px 0}
.mehr{font-weight:600;text-decoration:none}.mehr::after{content:" \\2192"}
@media(max-width:400px){.karte{grid-template-columns:1fr}.karte .phone{max-width:150px}}
.band{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:40px}
.band img{border-radius:18px;aspect-ratio:1;object-fit:cover;width:100%}
.so{background:#fff}
.dunkel{background:var(--dunkel);color:#fff}.dunkel .rubrik{color:var(--mint)}.dunkel .lead,.dunkel p{color:#DDE4DD}
.dunkel .vertrauen div{border-color:rgba(255,255,255,.18)}.dunkel .frage{background:transparent;border-color:rgba(255,255,255,.3);color:var(--mint)}
.schluss{background:var(--salbei);text-align:center}.schluss form{margin-inline:auto;justify-content:center}
footer{background:var(--dunkel);color:#DDE4DD}footer .klein{color:#A9B4AA}
"""


def entwurf_b():
    cards = []
    for b in BEREICHE:
        cards.append(f'<article class="karte" id="{b["id"]}" style="background:{b["flaeche"]}"><div>{bereich_text(b)}</div>'
                     f'{shot(b["shot"], "Leviva App: Bereich " + b["name"])}</article>')
    return head(CSS_B) + f"""
<body>
{header("leviva-logo-horizontal-hell-transparent")}
<main id="inhalt">
<section class="hero"><img class="ring" src="../assets/img/leviva-v2-symbol-weiss.svg" alt="" width="420" height="420">
<div class="wrap g">
<div class="txt">
<span class="rubrik">For a better balance</span>
<h1>Gesünder leben, ein kleiner Schritt nach dem anderen</h1>
<p class="lead">Mehr Energie, besser schlafen, sich wohler fühlen. Leviva begleitet dich bei Ernährung, Bewegung, Schlaf und Kopf. Ohne Druck.</p>
<div class="btns"><a class="btn btn-p" href="#warteliste">Auf die Warteliste</a><a class="btn btn-s" href="#so-geht-es">So funktioniert Leviva</a></div>
<p class="klein">Gratis starten. Aus der Schweiz. Bald für iPhone und Android.</p>
<p style="margin:24px 0 0;font-weight:600">Wo möchtest du anfangen?</p>
{chips()}
</div>
<div class="foto">{bild("coach-hanteln-laecheln", "Lächelnde Frau beim Training mit zwei Kurzhanteln", 1200, 1200, lazy=False)}</div>
</div></section>

<section class="problem"><div class="wrap">
<span class="rubrik">Kennst du das?</span>
<h2>Du fängst immer wieder an?</h2>
{problem()}
<div class="band">{bild("essen-suppe-tomate","Schale mit Tomatensuppe",800,600)}{bild("coach-kniebeuge","Coach macht eine Kniebeuge auf der Matte",1440,1440)}{bild("essen-fisch-tomaten-oliven","Fisch mit Tomaten und Oliven",800,600)}</div>
<a class="frage" href="#bereiche">Wie sieht so ein kleiner Schritt aus?</a>
</div></section>

<section id="bereiche" style="padding-top:0"><div class="wrap">
<span class="rubrik">Dein Begleiter</span>
<h2>Leviva begleitet dich in vier Bereichen</h2>
<p class="lead">Alles an einem Ort, in einer ruhigen App. Du entscheidest, wo du anfängst.</p>
<div class="karten">{"".join(cards)}</div>
<a class="frage" href="#so-geht-es">Und wie viel Aufwand ist das?</a>
</div></section>

<section class="so" id="so-geht-es"><div class="wrap">
<span class="rubrik">In drei Schritten</span>
<h2>So einfach geht es</h2>
{schritte()}
<a class="frage" href="#daten">Und was passiert mit meinen Daten?</a>
</div></section>

<section class="dunkel" id="daten"><div class="wrap">
<span class="rubrik">Vertrauen</span>
<h2>Deine Daten bleiben deine</h2>
<p class="lead">Leviva ist eine App für Gesundheit und Fitness, kein Medizinprodukt. Sie stellt keine Diagnosen und ersetzt keine ärztliche Beratung.</p>
{vertrauen()}
<a class="frage" href="#preise">Und was kostet Leviva?</a>
</div></section>

<section id="preise"><div class="wrap">
<span class="rubrik">Preise</span>
<h2>Was ist gratis, was kostet Plus?</h2>
<p class="lead">Die meisten Funktionen sind gratis. Mit Plus bekommst du mehr Ideen und Auswertungen.</p>
{preise()}
</div></section>

<section id="fragen" style="background:#fff"><div class="wrap">
<span class="rubrik">Fragen</span>
<h2>Häufige Fragen zu Leviva</h2>
{faq()}
</div></section>

<section class="schluss" id="warteliste"><div class="wrap">
<span class="rubrik">Warteliste</span>
<h2>Nur den nächsten Schritt</h2>
<p class="lead" style="margin-inline:auto">Trag dich ein. Wir melden uns, sobald Leviva im App Store und bei Google Play ist.</p>
{warteliste()}
</div></section>
</main>
{footer("leviva-logo-horizontal-hell-transparent")}
</body></html>"""


# ---------------- Entwurf C: Bereiche ----------------
CSS_C = """
body{background:#fff}
header.top{background:rgba(255,255,255,.9);border-bottom:1px solid var(--linie)}
.hero{padding:36px 0 56px;background:linear-gradient(180deg,var(--leinen),#fff)}
.hero .g{display:grid;gap:36px;align-items:center}
@media(min-width:900px){.hero .g{grid-template-columns:1.1fr .9fr}}
.duo{position:relative;display:flex;justify-content:center;gap:0;min-height:420px}
.duo .phone{max-width:220px}.duo .phone:first-child{transform:rotate(-5deg) translateX(18px);z-index:1}.duo .phone:last-child{transform:rotate(5deg) translate(-18px,36px)}
@media(max-width:420px){.duo .phone{max-width:170px}.duo{min-height:360px}}
.problem{background:var(--leinen)}
.problem .g{display:grid;gap:28px;align-items:center}@media(min-width:860px){.problem .g{grid-template-columns:1fr 1fr}}
.problem .foto{border-radius:24px;overflow:hidden;aspect-ratio:1}.problem .foto img{width:100%;height:100%;object-fit:cover}
.gross{font-size:clamp(1.3rem,4vw,1.8rem);font-weight:600;color:var(--wald);line-height:1.3}
.tabs{display:flex;gap:8px;overflow-x:auto;padding:4px 0 12px;margin-top:20px;scrollbar-width:none}
.tabs a{flex:0 0 auto;padding:10px 16px;border-radius:999px;text-decoration:none;font-weight:600;font-size:.95rem;min-height:44px;display:inline-flex;align-items:center}
.bereich{border-radius:28px;padding:32px 24px;margin-top:20px;display:grid;gap:28px;align-items:center;scroll-margin-top:80px}
@media(min-width:860px){.bereich{grid-template-columns:1.1fr .9fr;padding:48px}}
.bereich .phone{margin-inline:auto;max-width:240px}
.bereich h3{font-size:clamp(1.4rem,4vw,2rem)}
.punkte{padding:0;list-style:none;margin:0 0 14px}.punkte li{padding:10px 0;border-top:1px solid rgba(0,0,0,.08)}
.mehr{font-weight:600;text-decoration:none}.mehr::after{content:" \\2192"}
.so{background:var(--leinen)}
.zahlen{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:28px;text-align:center}
.zahlen b{display:block;font-size:clamp(1.6rem,6vw,2.4rem);font-weight:600;color:var(--wald)}
.zahlen span{font-size:.85rem;color:var(--grau)}
.schluss{background:var(--dunkel);color:#fff;text-align:center}.schluss .rubrik{color:var(--mint)}
.schluss form{margin-inline:auto;justify-content:center}.schluss .btn-p{background:var(--mint);border-color:var(--mint);color:var(--dunkel)}.schluss .klein{color:#C9D2CA}.schluss a{color:var(--mint)}
footer{background:var(--leinen)}
"""


def entwurf_c():
    tabs = "".join(f'<a href="#{b["id"]}" style="background:{b["flaeche"]};color:{b["text"]}">{E(b["name"])}</a>' for b in BEREICHE)
    secs = "".join(f'<article class="bereich" id="{b["id"]}" style="background:{b["flaeche"]}"><div>{bereich_text(b)}</div>'
                   f'{shot(b["shot"], "Leviva App: Bereich " + b["name"])}</article>' for b in BEREICHE)
    return head(CSS_C) + f"""
<body>
{header()}
<main id="inhalt">
<section class="hero"><div class="wrap g">
<div>
<span class="rubrik">For a better balance</span>
<h1>Gesünder leben, ein kleiner Schritt nach dem anderen</h1>
<p class="lead">Ernährung, Bewegung, Schlaf und Kopf in einer ruhigen App. Leviva zeigt dir jeden Tag einen kleinen nächsten Schritt.</p>
<div class="btns"><a class="btn btn-p" href="#warteliste">Auf die Warteliste</a><a class="btn btn-s" href="#bereiche">Die App ansehen</a></div>
<p class="klein">Gratis starten. Aus der Schweiz. Bald für iPhone und Android.</p>
<p style="margin:24px 0 0;font-weight:600">Wo möchtest du anfangen?</p>
{chips()}
</div>
<div class="duo">{shot("app-today","Leviva App: Dashboard mit Tageswertung")}{shot("app-food","Leviva App: Ernährung mit Kalorien und Nährwerten")}</div>
</div></section>

<section class="problem"><div class="wrap g">
<div class="foto">{bild("coach-hanteln-laecheln","Lächelnde Frau beim Training mit zwei Kurzhanteln",1200,1200)}</div>
<div>
<span class="rubrik">Kennst du das?</span>
<h2>Du fängst immer wieder an?</h2>
{problem()}
</div>
</div><a class="frage" href="#bereiche">Wie sieht so ein kleiner Schritt aus?</a></section>

<section id="bereiche"><div class="wrap">
<span class="rubrik">Dein Begleiter</span>
<h2>Leviva begleitet dich in vier Bereichen</h2>
<p class="lead">Alles an einem Ort. Du entscheidest, wo du anfängst.</p>
<nav class="tabs" aria-label="Bereiche">{tabs}</nav>
{secs}
<a class="frage" href="#so-geht-es">Und wie viel Aufwand ist das?</a>
</div></section>

<section class="so" id="so-geht-es"><div class="wrap">
<span class="rubrik">In drei Schritten</span>
<h2>So einfach geht es</h2>
{schritte()}
<div class="zahlen"><div><b>8000</b><span>Lebensmittel</span></div><div><b>10 s</b><span>für den Check-in</span></div><div><b>CHF 0</b><span>zum Starten</span></div></div>
<a class="frage" href="#daten">Und was passiert mit meinen Daten?</a>
</div></section>

<section id="daten"><div class="wrap">
<span class="rubrik">Vertrauen</span>
<h2>Deine Daten bleiben deine</h2>
<p class="lead">Leviva ist eine App für Gesundheit und Fitness, kein Medizinprodukt. Sie stellt keine Diagnosen und ersetzt keine ärztliche Beratung.</p>
{vertrauen()}
<a class="frage" href="#preise">Und was kostet Leviva?</a>
</div></section>

<section id="preise" style="background:var(--leinen)"><div class="wrap">
<span class="rubrik">Preise</span>
<h2>Was ist gratis, was kostet Plus?</h2>
<p class="lead">Die meisten Funktionen sind gratis. Mit Plus bekommst du mehr Ideen und Auswertungen.</p>
{preise()}
</div></section>

<section id="fragen"><div class="wrap">
<span class="rubrik">Fragen</span>
<h2>Häufige Fragen zu Leviva</h2>
{faq()}
</div></section>

<section class="schluss" id="warteliste"><div class="wrap">
<span class="rubrik">Warteliste</span>
<h2>Nur den nächsten Schritt</h2>
<p class="lead" style="margin-inline:auto">Trag dich ein. Wir melden uns, sobald Leviva im App Store und bei Google Play ist.</p>
{warteliste()}
</div></section>
</main>
{footer()}
</body></html>"""



# ---------------- Entwurf D: Mischung A + C ----------------
CSS_D = """
header.top{background:rgba(242,239,234,.88);border-bottom:1px solid var(--linie)}
.hero{padding:36px 0 64px;overflow:hidden}
.hero .g{display:grid;gap:36px;align-items:center}
@media(min-width:900px){.hero .g{grid-template-columns:1.05fr .95fr}}
.buehne{position:relative;max-width:460px;width:100%;margin-inline:auto;padding:0 0 40px 0}
.bogen{border-radius:999px 999px 28px 28px;overflow:hidden;background:#EDE6DE;aspect-ratio:4/5;width:78%;margin-left:auto}
.bogen img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.buehne .phone{position:absolute;left:0;bottom:0;width:44%;max-width:200px;padding:6px;border-radius:28px}
.buehne .phone img{border-radius:22px}
.problem{background:#fff;border-block:1px solid var(--linie)}
.problem .wrap{max-width:760px}.gross{font-size:clamp(1.3rem,4vw,1.8rem);font-weight:600;color:var(--wald);line-height:1.3}
.tabs{display:flex;gap:8px;overflow-x:auto;padding:4px 0 12px;margin-top:20px;scrollbar-width:none}
.tabs a{flex:0 0 auto;padding:0 16px;border-radius:999px;text-decoration:none;font-weight:600;font-size:.95rem;min-height:44px;display:inline-flex;align-items:center}
.bereich{border-radius:28px;padding:28px 22px;margin-top:18px;display:grid;gap:24px;align-items:center;scroll-margin-top:80px}
@media(min-width:860px){.bereich{grid-template-columns:1.1fr .9fr;padding:48px}.bereich:nth-of-type(even) .bt{order:2}}
.bereich h3{font-size:clamp(1.35rem,4vw,1.9rem)}
.punkte{padding:0;list-style:none;margin:0 0 10px}.punkte li{padding:10px 0;border-top:1px solid rgba(0,0,0,.08)}
.mehr{font-weight:600;text-decoration:none}.mehr::after{content:" \\2192"}
.stapel{position:relative;max-width:380px;width:100%;margin-inline:auto;display:flex;justify-content:flex-end}
.stapel .foto{position:absolute;left:0;top:12%;width:70%;aspect-ratio:1;border-radius:24px;overflow:hidden}
.stapel .foto img{width:100%;height:100%;object-fit:cover}
.stapel .phone{position:relative;width:46%;padding:6px;border-radius:26px}
.stapel .phone img{border-radius:20px}
.so{background:var(--salbei)}
.zahlen{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:32px;text-align:center}
.zahlen b{display:block;font-size:clamp(1.6rem,6vw,2.4rem);font-weight:600;color:var(--wald)}
.zahlen span{font-size:.85rem;color:var(--grau)}
.schluss{background:var(--dunkel);color:#fff;text-align:center}
.schluss .rubrik{color:var(--mint)}.schluss form{margin-inline:auto;justify-content:center}.schluss .klein{color:#cfd6cf}.schluss a{color:var(--mint)}
footer{border-top:1px solid var(--linie)}
"""


def entwurf_d():
    tabs = "".join(f'<a href="#{b["id"]}" style="background:{b["flaeche"]};color:{b["text"]}">{E(b["name"])}</a>' for b in BEREICHE)
    secs = "".join(f'<article class="bereich" id="{b["id"]}" style="background:{b["flaeche"]}"><div class="bt">{bereich_text(b)}</div>'
                   f'<div class="stapel"><div class="foto">{bild(b["bild"], b["alt"], 800, 600)}</div>{shot(b["shot"], "Leviva App: Bereich " + b["name"])}</div></article>' for b in BEREICHE)
    return head(CSS_D) + f"""
<body>
{header()}
<main id="inhalt">
<section class="hero"><div class="wrap g">
<div>
<span class="rubrik">For a better balance</span>
<h1>Gesünder leben, ein kleiner Schritt nach dem anderen</h1>
<p class="lead">Mehr Energie, besser schlafen, sich wohler fühlen. Leviva ist deine App für Ernährung, Bewegung, Schlaf und Kopf. Ohne Druck, mit einem klaren nächsten Schritt.</p>
<div class="btns"><a class="btn btn-p" href="#warteliste">Auf die Warteliste</a><a class="btn btn-s" href="#bereiche">Die App ansehen</a></div>
<p class="klein">Gratis starten. Aus der Schweiz. Bald für iPhone und Android.</p>
<p style="margin:28px 0 0;font-weight:600">Wo möchtest du anfangen?</p>
{chips()}
</div>
<div class="buehne"><div class="bogen">{bild("coach-hanteln-laecheln", "Lächelnde Frau beim Training mit zwei Kurzhanteln", 1200, 1200, lazy=False)}</div>{shot("app-today", "Leviva App: Dashboard mit Tageswertung")}</div>
</div></section>

<section class="problem"><div class="wrap">
<span class="rubrik">Kennst du das?</span>
<h2>Du fängst immer wieder an?</h2>
{problem()}
<a class="frage" href="#bereiche">Wie sieht so ein kleiner Schritt aus?</a>
</div></section>

<section id="bereiche"><div class="wrap">
<span class="rubrik">Dein Begleiter</span>
<h2>Leviva begleitet dich in vier Bereichen</h2>
<p class="lead">Alles an einem Ort, in einer ruhigen App. Du entscheidest, wo du anfängst.</p>
<nav class="tabs" aria-label="Bereiche">{tabs}</nav>
{secs}
<a class="frage" href="#so-geht-es">Und wie viel Aufwand ist das?</a>
</div></section>

<section class="so" id="so-geht-es"><div class="wrap">
<span class="rubrik">In drei Schritten</span>
<h2>So einfach geht es</h2>
{schritte()}
<div class="zahlen"><div><b>8000</b><span>Lebensmittel</span></div><div><b>10 s</b><span>für den Check-in</span></div><div><b>CHF 0</b><span>zum Starten</span></div></div>
<a class="frage" href="#daten">Und was passiert mit meinen Daten?</a>
</div></section>

<section id="daten"><div class="wrap">
<span class="rubrik">Vertrauen</span>
<h2>Deine Daten bleiben deine</h2>
<p class="lead">Leviva ist eine App für Gesundheit und Fitness, kein Medizinprodukt. Sie stellt keine Diagnosen und ersetzt keine ärztliche Beratung.</p>
{vertrauen()}
<a class="frage" href="#preise">Und was kostet Leviva?</a>
</div></section>

<section id="preise" style="background:#fff;border-top:1px solid var(--linie)"><div class="wrap">
<span class="rubrik">Preise</span>
<h2>Was ist gratis, was kostet Plus?</h2>
<p class="lead">Die meisten Funktionen sind gratis. Mit Plus bekommst du mehr Ideen und Auswertungen.</p>
{preise()}
</div></section>

<section id="fragen"><div class="wrap">
<span class="rubrik">Fragen</span>
<h2>Häufige Fragen zu Leviva</h2>
{faq()}
</div></section>

<section class="schluss" id="warteliste"><div class="wrap">
<span class="rubrik">Warteliste</span>
<h2>Nur den nächsten Schritt</h2>
<p class="lead" style="margin-inline:auto">Trag dich ein. Wir melden uns, sobald Leviva im App Store und bei Google Play ist.</p>
{warteliste(True)}
</div></section>
</main>
{footer()}
</body></html>"""

INDEX = """<!DOCTYPE html><html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Leviva Webseite: drei Entwürfe</title><meta name="claude:search" content="Übersicht mit drei Entwürfen für die Startseite der Gesundheits-App Leviva. Jeder Entwurf zeigt denselben Inhalt in anderer Gestaltung: hell mit Leinen, dunkelgrün am Abend, oder farbige Bereiche. Landingpage, Website-Entwurf, Mockup."><meta name="robots" content="noindex">
<style>@font-face{font-family:Inter;src:url(assets/fonts/inter.woff2) format("woff2");font-weight:100 900}
body{margin:0;font-family:Inter,system-ui,sans-serif;background:#F2EFEA;color:#1E2A1F;padding:32px 20px}
h1{font-weight:600;font-size:1.8rem;margin:0 0 6px}p{color:#5E675F;margin:0 0 24px;max-width:46em}
.g{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));max-width:1100px}
a.k{display:block;background:#fff;border:1px solid #DCD5C8;border-radius:22px;padding:22px;text-decoration:none;color:inherit}
a.k:hover{border-color:#2F6420}a.k b{display:block;font-size:1.2rem;margin-bottom:6px}a.k span{color:#5E675F;font-size:.95rem}
.f{height:10px;border-radius:99px;margin-bottom:16px}</style></head><body>
<h1>Leviva Webseite: drei Entwürfe</h1>
<p>Gleicher Inhalt, gleiche Überschriften (H1, H2, H3), drei Gestaltungen. Bitte auf dem Handy und am Computer anschauen und sagen, welcher Entwurf weitergeht und was dir auffällt.</p>
<div class="g">
<a class="k" href="entwuerfe/d-mischung.html" style="border:1.5px solid #2F6420"><div class="f" style="background:linear-gradient(90deg,#F2EFEA 40%,#F4ECE1,#F4E5E1,#EEEAF6,#D5E8F7)"></div><b>D · Mischung (neu)</b><span>Ruhig wie A, mit der Coachin und der App im Einstieg. Die vier Bereiche in ihren Farben wie bei C.</span></a>
<a class="k" href="entwuerfe/a-leinen.html"><div class="f" style="background:#F2EFEA;border:1px solid #DCD5C8"></div><b>A · Leinen</b><span>Hell und ruhig. Coach im Bogen, Bereiche als Reihen mit Foto und App.</span></a>
<a class="k" href="entwuerfe/b-abend.html"><div class="f" style="background:#1E2A1F"></div><b>B · Abend</b><span>Dunkelgrüner Einstieg mit Coach, Bereiche als farbige Karten, warmer Wechsel von hell und dunkel.</span></a>
<a class="k" href="entwuerfe/c-bereiche.html"><div class="f" style="background:linear-gradient(90deg,#F4ECE1,#F4E5E1,#EEEAF6,#D5E8F7)"></div><b>C · Bereiche</b><span>Weiss und klar. Die App steht vorne, jeder Bereich in seiner Farbe.</span></a>
</div></body></html>"""

if __name__ == "__main__":
    for name, fn in (("a-leinen", entwurf_a), ("b-abend", entwurf_b), ("c-bereiche", entwurf_c), ("d-mischung", entwurf_d)):
        open(os.path.join(OUT, name + ".html"), "w").write(fn())
    open(os.path.join(os.path.dirname(__file__), "index.html"), "w").write(INDEX)
    print("ok")
