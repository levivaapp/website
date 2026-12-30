"""Bereichsseiten, Coaches und Ratgeber für leviva-app.ch."""
import json, html
import build_drafts as bd
import build_site as bs
from inhalte import BEREICHE, COACHES, ARTIKEL, SRC

E = html.escape
SITE = bd.SITE
ORG = {"@type": "Organization", "name": "Leviva", "url": SITE, "sameAs": ["https://www.instagram.com/leviva_app/"]}

CSS = """
.krumen{font-size:.88rem;color:var(--grau);margin:0 0 18px;display:flex;flex-wrap:wrap;gap:6px}
.krumen a{color:inherit;display:inline-flex;align-items:center;min-height:32px}
.bhero{padding:28px 0 56px}
.bhero .g{display:grid;gap:32px;align-items:center}
@media(min-width:900px){.bhero .g{grid-template-columns:1.05fr .95fr}}
.stapel{position:relative;max-width:400px;width:100%;margin-inline:auto;display:flex;justify-content:flex-end}
.stapel .foto{position:absolute;left:0;top:12%;width:70%;aspect-ratio:1;border-radius:24px;overflow:hidden}
.stapel .foto img{width:100%;height:100%;object-fit:cover}
.stapel .phone{position:relative;width:46%;padding:6px;border-radius:26px}.stapel .phone img{border-radius:20px}
.feat{display:grid;gap:14px;margin-top:24px}@media(min-width:760px){.feat{grid-template-columns:1fr 1fr}}
.feat div{background:#fff;border-radius:20px;padding:22px;border:1px solid var(--linie)}
.feat h3{font-size:1.08rem}.feat p{margin:0;color:var(--grau)}
.wissen{border-radius:24px;padding:28px 24px}
.wissen h2{font-size:1.4rem}
.quellen{font-size:.88rem;color:var(--grau);padding-left:18px}.quellen li{margin:4px 0}
.karten3{display:grid;gap:16px;margin-top:24px}@media(min-width:760px){.karten3{grid-template-columns:repeat(2,1fr)}}
@media(min-width:1000px){.karten3.vier{grid-template-columns:repeat(4,1fr)}}
.kart{display:block;background:#fff;border:1px solid var(--linie);border-radius:20px;padding:22px;text-decoration:none;color:inherit}
.kart:hover{border-color:var(--wald)}.kart b{display:block;font-size:1.08rem;margin:6px 0}.kart span{color:var(--grau);font-size:.95rem}
.coach{display:grid;gap:20px;align-items:center;margin-top:28px}
@media(min-width:760px){.coach{grid-template-columns:260px 1fr}}
.coach .bilder{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.coach img{border-radius:20px;aspect-ratio:4/5;object-fit:cover;width:100%;background:#EDE6DE}
.coach h2{margin-top:0}
.coaches2{display:grid;gap:16px;margin-top:24px;grid-template-columns:1fr 1fr}
.coaches2 a{text-decoration:none;color:inherit}.coaches2 img{border-radius:20px;aspect-ratio:4/5;object-fit:cover;width:100%;background:#EDE6DE}
.coaches2 b{display:block;margin-top:10px;font-size:1.1rem}.coaches2 span{color:var(--grau);font-size:.92rem}
.artikel .kurz{font-size:1.12rem;font-weight:300;border-left:3px solid var(--wald);padding-left:16px;margin:20px 0 28px}
.artikel ul{padding-left:20px}.artikel li{margin:6px 0}
.meta{font-size:.88rem;color:var(--grau)}
.cta{background:var(--dunkel);color:#fff;border-radius:24px;padding:28px 24px;margin-top:40px}
.cta .rubrik{color:var(--mint)}.cta .btn-p{background:var(--mint);border-color:var(--mint);color:var(--dunkel)}.cta .klein{color:#C9D2CA}.cta a{color:var(--mint)}
.fbereiche{margin-bottom:0}
"""


def crumbs(items, p):
    html_ = '<nav class="krumen" aria-label="Brotkrumen">' + ' <span aria-hidden="true">/</span> '.join(
        f'<a href="{p}{h}">{E(t)}</a>' if h is not None else f'<span aria-current="page">{E(t)}</span>' for t, h in items) + "</nav>"
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, **({"item": SITE + (h or "")} if h is not None else {})}
        for i, (t, h) in enumerate(items)]}
    return html_, ld


def ld_tags(*objs):
    return "\n".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>' for o in objs)


def quellen(keys, title="Quellen"):
    li = []
    for k in keys:
        t, u = SRC[k]
        li.append(f'<li><a href="{u}" rel="noopener">{E(t)}</a></li>' if u else f"<li>{E(t)}</li>")
    return f'<p class="klein" style="margin:14px 0 4px"><b>{title}</b></p><ul class="quellen">' + "".join(li) + "</ul>"


def cta(p, text="Leviva erscheint bald für iPhone und Android. Trag dich ein, dann melden wir uns zum Start."):
    return f"""<section class="cta" id="warteliste"><span class="rubrik">Warteliste</span>
<h2>Nur den nächsten Schritt</h2><p>{E(text)}</p>{bs.warteliste(p=p)}</section>"""


def faq_html(items):
    return '<div class="faq">' + "".join(f"<details><summary><h3>{E(q)}</h3></summary><p>{E(a)}</p></details>" for q, a in items) + "</div>"


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def bereich_seite(key):
    b = BEREICHE[key]
    p = ""
    kr, krld = crumbs([("Startseite", "index.html"), (b["name"], None)], p)
    feats = "".join(f"<div><h3>{E(t)}</h3><p>{E(x)}</p></div>" for t, x in b["features"])
    steps = '<ol class="schritte">' + "".join(f"<li><h3>{E(t)}</h3><p>{E(x)}</p></li>" for t, x in b["schritte"]) + "</ol>"
    wt, wx, wq = b["wissen"]
    andere = "".join(f'<a class="kart" href="{k}.html"><span class="rubrik" style="color:{o["text"]};margin:0">{E(o["name"])}</span><b>{E(o["h1"])}</b></a>'
                     for k, o in BEREICHE.items() if k != key)
    arts = "".join(f'<a class="kart" href="ratgeber/{s_}.html"><span class="rubrik" style="margin:0">Ratgeber · {x["min"]} Min.</span><b>{E(x["h1"])}</b><span>{E(x["kurz"])}</span></a>' for s_, x in ARTIKEL.items() if x["bereich"] == key)
    extra = ""
    if b.get("extra"):
        et, items = b["extra"]
        extra = f'<section style="padding-top:0"><h2>{E(et)}</h2><div class="trio">' + "".join(
            f'<div class="trioi">{bd.shot(sh, "Leviva App: " + t).replace("../assets", "assets")}<h3>{E(t)}</h3><p>{E(x)}</p></div>' for t, x, sh in items) + "</div></section>"
    coach = ""
    if key in ("bewegung", "mental"):
        coach = f"""<section><h2>Roxie und Kilian zeigen dir jede Übung</h2>
<p>In Leviva begleiten dich zwei Coaches durch die Übungen, ruhig und in sauberer Technik. <a href="coaches.html">Mehr über Roxie und Kilian</a>.</p>
<div class="coaches2">{"".join(f'<a href="coaches.html"><img src="assets/img/{c["aktion"]}.webp" alt="{E(c["alt"])}" width="480" height="480" loading="lazy"><b>{c["name"]}</b></a>' for c in COACHES)}</div></section>"""
    body = f"""{kr}
<section class="bhero" style="padding-top:0"><div class="g">
<div><span class="rubrik" style="color:{b["text"]}">{E(b["name"])}</span>
<h1>{E(b["h1"])}</h1><p class="lead">{E(b["lead"])}</p>
<div class="btns"><a class="btn btn-p" href="#warteliste">Auf die Warteliste</a><a class="btn btn-s" href="#fragen">Fragen und Antworten</a></div></div>
<div class="stapel"><div class="foto">{bd.bild(b["bild"], b["alt"], 800, 800, lazy=False).replace("../assets", "assets")}</div>{bd.shot(b["shot"], "Leviva App: Bereich " + b["name"]).replace("../assets", "assets")}</div>
</div></section>
<section style="padding-top:0"><h2>Was Leviva für deine {E(b["name"])} kann</h2><div class="feat">{feats}</div></section>
<section style="padding-top:0"><h2>So gehst du vor</h2>{steps}</section>
<section style="padding-top:0"><div class="wissen" style="background:{b["flaeche"]}"><span class="rubrik" style="color:{b["text"]}">Gut zu wissen</span>
<h2>{E(wt)}</h2><p>{E(wx)}</p>{quellen(wq)}</div></section>
{coach}
{extra}
{"" if not arts else '<section style="padding-top:0"><h2>Aus dem Ratgeber</h2><div class="karten3">' + arts + '</div>'}{'<p style="margin-top:14px"><a class="mehr" href="rechner.html">Kalorienbedarf und Protein berechnen</a></p>' if key == "ernaehrung" else ""}{"" if not arts else "</section>"}
<section id="fragen" style="padding-top:0"><h2>Fragen zu {E(b["name"])}</h2>{faq_html(b["faq"])}</section>
{cta(p)}
<section><h2>Mehr in Leviva</h2><div class="karten3">{andere}</div></section>"""
    extra = ld_tags(krld, faq_ld(b["faq"]))
    return bs.seite(b["title"], b["desc"], f"{key}.html", body, p=p, extra=extra, breit=True)


def coaches_seite():
    p = ""
    kr, krld = crumbs([("Startseite", "index.html"), ("Coaches", None)], p)
    cs = "".join(f"""<article class="coach"><div class="bilder"><img src="assets/img/{c["bild"]}.webp" alt="{E(c["name"])}, Coach in Leviva" width="800" height="1000" loading="lazy">
<img src="assets/img/{c["aktion"]}.webp" alt="{E(c["alt"])}" width="480" height="480" loading="lazy"></div>
<div><h2>{c["name"]}</h2><p>{E(c["text"])}</p></div></article>""" for c in COACHES)
    body = f"""{kr}
<span class="rubrik">Coaches</span>
<h1>Roxie und Kilian: deine Coaches in Leviva</h1>
<p class="lead">In Leviva zeigen dir zwei Coaches jede Übung vor: langsam, sauber und so, dass du sie zu Hause nachmachen kannst.</p>
<p class="hinweis"><b>Offen gesagt:</b> Roxie und Kilian sind keine echten Personen. Sie sind mit künstlicher Intelligenz erstellt, damit jede Übung im gleichen ruhigen Stil gezeigt werden kann. Was sie zeigen, ist auf sichere Technik ausgerichtet.</p>
{cs}
<h2>Wer hinter Leviva steht</h2>
<p>Leviva entsteht in Appenzell. Warum es die App gibt und wer sie baut, erzählt Roman Ehrbar auf der Seite <a href="ueber-uns.html">Über uns</a>.</p>
<h2>Woher die Inhalte kommen</h2>
<p>Empfehlungen in Leviva stützen sich auf anerkannte Fachstellen und Studien, zum Beispiel die WHO, die Schweizerische Gesellschaft für Ernährung (SGE), das Bundesamt für Lebensmittelsicherheit und Veterinärwesen (BLV), die Europäische Behörde für Lebensmittelsicherheit (EFSA) und die American Academy of Sleep Medicine (AASM). Jede Empfehlung in der App nennt ihre Quelle.</p>
<p>Leviva ist kein Medizinprodukt. Die App stellt keine Diagnosen und ersetzt keine ärztliche Beratung.</p>
{cta(p)}"""
    extra = ld_tags(krld)
    return bs.seite("Roxie und Kilian: die Coaches in Leviva", "Roxie und Kilian zeigen dir in Leviva jede Übung, ruhig und in sauberer Technik. Und wer hinter Leviva steht, aus Appenzell.", "coaches.html", body, p=p, extra=extra)


def artikel_seite(slug):
    a = ARTIKEL[slug]
    b = BEREICHE[a["bereich"]]
    p = "../"
    kr, krld = crumbs([("Startseite", "index.html"), ("Ratgeber", "ratgeber/index.html"), (a["h1"], None)], p)
    teile = []
    for h, abs_ in a["teile"]:
        out, liste = [], None
        for x in abs_:
            if x == "__liste__":
                liste = []
                continue
            if liste is not None:
                liste.append(f"<li>{E(x)}</li>")
            else:
                out.append(f"<p>{E(x)}</p>")
        if liste:
            out.append("<ul>" + "".join(liste) + "</ul>")
        teile.append(f"<h2>{E(h)}</h2>" + "".join(out))
    body = f"""{kr}
<article class="artikel">
<span class="rubrik" style="color:{b["text"]}">Ratgeber · {E(b["name"])}</span>
<h1>{E(a["h1"])}</h1>
<p class="meta">{a["min"]} Min. Lesezeit · Redaktion Leviva · 11. Dezember 2026</p>
<p class="kurz"><b>Kurz gesagt:</b> {E(a["kurz"])}</p>
{"".join(teile)}
{quellen(a["quellen"])}
<p class="klein">Dieser Artikel ersetzt keine ärztliche Beratung.</p>
</article>
<section style="padding-bottom:0"><h2>Passend dazu in Leviva</h2>
<a class="kart" href="../{a["bereich"]}.html"><span class="rubrik" style="color:{b["text"]};margin:0">{E(b["name"])}</span><b>{E(b["h1"])}</b><span>{E(b["lead"])}</span></a></section>
{cta(p)}"""
    art_ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"],
              "inLanguage": "de-CH", "datePublished": "2026-12-11", "dateModified": "2026-12-11",
              "author": {"@type": "Organization", "name": "Redaktion Leviva"}, "publisher": ORG,
              "image": SITE + "assets/img/teilen.jpg", "mainEntityOfPage": SITE + f"ratgeber/{slug}.html"}
    extra = ld_tags(krld, art_ld)
    return bs.seite(a["title"], a["desc"], f"ratgeber/{slug}.html", body, p=p, extra=extra)


def ratgeber_index():
    p = "../"
    kr, krld = crumbs([("Startseite", "index.html"), ("Ratgeber", None)], p)
    karten = "".join(f'<a class="kart" href="{s}.html"><span class="rubrik" style="color:{BEREICHE[a["bereich"]]["text"]};margin:0">{E(BEREICHE[a["bereich"]]["name"])} · {a["min"]} Min.</span><b>{E(a["h1"])}</b><span>{E(a["kurz"])}</span></a>'
                     for s, a in ARTIKEL.items())
    body = f"""{kr}
<span class="rubrik">Ratgeber</span>
<h1>Ratgeber für Ernährung, Bewegung, Schlaf und Kopf</h1>
<p class="lead">Kurze Antworten auf Fragen aus dem Alltag. Fundiert, mit Quellen und ohne erhobenen Zeigefinger.</p>
<div class="karten3">{karten}</div>
{cta(p)}"""
    extra = ld_tags(krld)
    return bs.seite("Ratgeber: Ernährung, Bewegung, Schlaf und Kopf | Leviva", "Kurze, fundierte Antworten zu Ernährung, Bewegung, Schlaf und Stress im Alltag. Mit Quellen, von der Redaktion der Gesundheits-App Leviva.", "ratgeber/index.html", body, p=p, extra=extra, breit=True)


def index_zusatz():
    """Abschnitte für die Startseite: Coaches und Ratgeber."""
    cs = "".join(f'<a href="coaches.html"><img src="assets/img/{c["aktion"]}.webp" alt="{E(c["alt"])}" width="480" height="480" loading="lazy"><b>{c["name"]}</b><span>{E(c["text"].split(".")[0])}.</span></a>' for c in COACHES)
    ks = "".join(f'<a class="kart" href="ratgeber/{s}.html"><span class="rubrik" style="color:{BEREICHE[a["bereich"]]["text"]};margin:0">{E(BEREICHE[a["bereich"]]["name"])}</span><b>{E(a["h1"])}</b></a>' for s, a in ((k, ARTIKEL[k]) for k in INDEX_ARTIKEL))
    ks += '<a class="kart" href="rechner.html"><span class="rubrik" style="margin:0">Rechner</span><b>Wie viele Kalorien und wie viel Protein brauchst du?</b></a>'
    return f"""<section id="coaches" style="background:var(--leinen)"><div class="wrap">
<span class="rubrik">Coaches</span>
<h2>Roxie und Kilian zeigen dir jede Übung</h2>
<p class="lead">Ruhig, sauber und so, dass du sie zu Hause nachmachen kannst. Beide sind mit KI erstellt, damit jede Übung im gleichen Stil gezeigt wird.</p>
<div class="coaches2">{cs}</div>
<p style="margin-top:18px"><a class="mehr" href="coaches.html">Mehr über die Coaches</a></p>
</div></section>
<section id="ratgeber"><div class="wrap">
<span class="rubrik">Ratgeber</span>
<h2>Kurz erklärt, mit Quellen</h2>
<div class="karten3">{ks}</div>
<p style="margin-top:18px"><a class="mehr" href="ratgeber/index.html">Alle Artikel im Ratgeber</a></p>
</div></section>
"""


INDEX_ARTIKEL = ["gesund-abnehmen-wie-viel-pro-woche", "wie-viel-protein-am-tag", "krafttraining-zuhause-ohne-geraete", "nicht-einschlafen-was-hilft"]

FUER_DICH = [
    ("Du willst gesünder und ausgeglichener leben", "mit mehr Energie im Alltag, besserem Schlaf und einem ruhigeren Kopf. Leviva verbindet Essen, Bewegung, Schlaf und Mental, damit alles im Gleichgewicht bleibt. For a better balance."),
    ("Du fängst immer wieder an", "und hörst nach einer Woche wieder auf. Leviva verlangt nicht alles auf einmal, nur den nächsten Schritt."),
    ("Du willst abnehmen", "aber ohne strenge Diät und ohne Verbote. Leviva zeigt dir ein gesundes Tempo."),
    ("Du gehst ins Gym", "und willst wissen, was du letztes Mal gestemmt hast. Leviva merkt es sich."),
    ("Du kannst abends nicht abschalten", "und schläfst schlecht ein. Leviva hat Atemübungen und Tipps mit Quelle."),
]


def fuer_dich_section():
    items = "".join(f"<li><b>{E(t)}</b> {E(x)}</li>" for t, x in FUER_DICH)
    return f"""<section id="fuer-dich"><div class="wrap">
<span class="rubrik">Für wen</span>
<h2>Leviva ist für dich, wenn …</h2>
<ul class="fuer">{items}</ul>
<p class="klein">Für Erwachsene ab 16 Jahren. Für Berufstätige, Eltern, Einsteigerinnen und Wiedereinsteiger, ganz ohne Vorwissen.</p>
<a class="frage" href="#bereiche">Wie sieht so ein kleiner Schritt aus?</a>
</div></section>
"""


RECHNER_JS = """<script>
{
  const f = document.getElementById('rf');
  const out = document.getElementById('rout');
  const fmt = (n) => Math.round(n).toLocaleString('de-CH');
  const calc = () => {
    const d = new FormData(f);
    const sex = d.get('sex'), a = +d.get('alter'), h = +d.get('groesse'), w = +d.get('gewicht'), pal = +d.get('alltag');
    if (!a || !h || !w) { out.hidden = true; return; }
    if (a < 18 || a > 100 || h < 120 || h > 230 || w < 35 || w > 300) {
      out.hidden = false;
      out.innerHTML = '<p>Der Rechner ist für Erwachsene ab 18 Jahren gedacht. Bitte prüfe deine Angaben.</p>';
      return;
    }
    const bmr = 10 * w + 6.25 * h - 5 * a + (sex === 'm' ? 5 : -161);
    const tdee = bmr * pal;
    const p1 = 0.8 * w, p2 = 1.2 * w, p3 = 1.6 * w;
    const k1 = (0.005 * w).toFixed(1).replace('.', ','), k2 = (0.01 * w).toFixed(1).replace('.', ',');
    out.hidden = false;
    out.innerHTML =
      '<div class="rz"><div><b>' + fmt(tdee) + ' kcal</b><span>Bedarf pro Tag</span></div>' +
      '<div><b>' + fmt(bmr) + ' kcal</b><span>Grundumsatz</span></div>' +
      '<div><b>' + fmt(p1) + ' g</b><span>Protein mindestens</span></div></div>' +
      '<p>Mit Sport oder beim Abnehmen: etwa <b>' + fmt(p2) + ' bis ' + fmt(p3) + ' g Protein</b> pro Tag.</p>' +
      '<p>Ein gesundes Tempo zum Abnehmen sind etwa <b>' + k1 + ' bis ' + k2 + ' kg pro Woche</b> (0,5 bis 1 % deines Gewichts).</p>' +
      '<p class="klein">Eine Schätzung, kein medizinischer Wert. In der Schwangerschaft, in der Stillzeit, bei Krankheiten oder einer Essstörung gelten andere Werte. Bitte dann mit einer Fachperson besprechen.</p>';
  };
  f.addEventListener('input', calc);
  f.addEventListener('submit', (e) => { e.preventDefault(); calc(); });
}
</script>"""

RECHNER_FAQ = [
    ("Wie berechnet der Rechner meinen Kalorienbedarf?", "Zuerst den Grundumsatz mit der Formel von Mifflin und St Jeor aus Gewicht, Grösse, Alter und Geschlecht. Dann wird er mit einem Faktor für deinen Alltag multipliziert. Die Formel gilt als eine der genauesten Schätzungen."),
    ("Wie viel Protein brauche ich?", "Die EFSA empfiehlt Erwachsenen mindestens 0,8 g pro kg Körpergewicht und Tag. Mit Sport oder beim Abnehmen nennen viele Fachleute 1,2 bis 1,6 g pro kg."),
    ("Wie genau ist das Ergebnis?", "Es ist eine Schätzung. Der echte Bedarf kann einige hundert Kilokalorien davon abweichen. Am besten beobachtest du dein Gewicht über einige Wochen und passt dann an. In Leviva siehst du dafür deinen Verlauf auf einen Blick."),
]


def rechner_seite():
    p = ""
    kr, krld = crumbs([("Startseite", "index.html"), ("Rechner", None)], p)
    body = f"""{kr}
<span class="rubrik">Rechner</span>
<h1>Kalorienbedarf und Protein berechnen</h1>
<p class="lead">Wie viele Kalorien und wie viel Protein brauchst du am Tag? Gib deine Werte ein, das Ergebnis erscheint sofort. Es wird nichts gespeichert und nichts gesendet.</p>
<form id="rf" class="rechner">
<fieldset><legend>Geschlecht</legend>
<label class="opt"><input type="radio" name="sex" value="f" checked> Frau</label>
<label class="opt"><input type="radio" name="sex" value="m"> Mann</label></fieldset>
<div class="r3">
<label>Alter<input type="number" name="alter" inputmode="numeric" min="18" max="100" placeholder="z. B. 35"></label>
<label>Grösse in cm<input type="number" name="groesse" inputmode="numeric" min="120" max="230" placeholder="z. B. 170"></label>
<label>Gewicht in kg<input type="number" name="gewicht" inputmode="decimal" min="35" max="300" step="0.1" placeholder="z. B. 70"></label>
</div>
<label>Dein Alltag<select name="alltag">
<option value="1.2">Viel sitzen, kaum Bewegung</option>
<option value="1.375" selected>Etwas Bewegung, 1 bis 2 Mal Sport pro Woche</option>
<option value="1.55">Aktiv, 3 bis 5 Mal Sport pro Woche</option>
<option value="1.725">Sehr aktiv, fast täglich Sport oder körperliche Arbeit</option>
</select></label>
<button class="btn btn-p" type="submit">Berechnen</button>
</form>
<div id="rout" class="rout" role="status" aria-live="polite" hidden></div>
<h2>So rechnet Leviva in der App weiter</h2>
<p>In Leviva wird dein Bedarf mit derselben Formel berechnet. Du siehst jeden Tag, wie viel du schon gegessen hast und wie viel noch Platz hat, und dein Gewichtsverlauf zeigt dir, ob es in die gewünschte Richtung geht.</p>
<h2>Fragen zum Rechner</h2>
{faq_html(RECHNER_FAQ)}
{quellen(["mifflin", "efsa_protein", "cava"])}
{cta(p)}
{RECHNER_JS}"""
    extra = ld_tags(krld, faq_ld(RECHNER_FAQ))
    return bs.seite("Kalorienbedarf berechnen: Rechner für Kalorien und Protein | Leviva",
                    "Wie viele Kalorien und wie viel Protein brauche ich am Tag? Kostenloser Rechner mit der Mifflin-St-Jeor-Formel. Ohne Anmeldung, es wird nichts gespeichert.",
                    "rechner.html", body, p=p, extra=extra)


CSS += """
.fuer{list-style:none;padding:0;margin:24px 0 0;display:grid;gap:12px}
@media(min-width:760px){.fuer{grid-template-columns:1fr 1fr}}
.fuer li{background:#fff;border:1px solid var(--linie);border-radius:18px;padding:18px 20px}
.fuer b{display:block;margin-bottom:4px}
.fuer li:first-child{background:var(--salbei);border-color:var(--salbei);grid-column:1/-1;padding:22px 24px}
.fuer li:first-child b{font-size:1.15rem;color:var(--wald)}
.heropunkte{list-style:none;padding:0;margin:16px 0 0;display:grid;gap:8px}
.heropunkte li{position:relative;padding-left:26px}
.heropunkte li::before{content:"";position:absolute;left:4px;top:8px;width:10px;height:6px;border-left:1.5px solid var(--wald);border-bottom:1.5px solid var(--wald);transform:rotate(-45deg)}
.bald{display:inline-block;font-size:.85rem;font-weight:600;color:var(--wald);background:var(--salbei);border-radius:999px;padding:6px 12px;margin-top:4px}
form.rechner{display:grid;gap:16px;background:#fff;border:1px solid var(--linie);border-radius:22px;padding:22px;margin-top:20px}
form.rechner fieldset{border:0;padding:0;margin:0;display:flex;gap:10px;flex-wrap:wrap}
form.rechner legend{font-weight:600;font-size:.95rem;margin-bottom:8px;width:100%}
form.rechner .opt{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border:1px solid var(--linie);border-radius:999px;cursor:pointer}
form.rechner .opt:has(input:checked){border-color:var(--wald);background:var(--salbei)}
form.rechner label{font-weight:600;font-size:.95rem;display:grid;gap:6px}
form.rechner .opt{font-weight:500}
form.rechner input[type=number],form.rechner select{font:inherit;font-size:16px;border:1px solid var(--linie);border-radius:14px;padding:10px 12px;min-height:48px;background:#fff;color:var(--dunkel);width:100%;min-width:0}
.r3{display:grid;gap:12px}@media(min-width:600px){.r3{grid-template-columns:repeat(3,minmax(0,1fr))}}
.rout{background:var(--salbei);border-radius:22px;padding:22px;margin-top:16px}
.rz{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-bottom:14px;text-align:center}
.rz b{display:block;font-size:clamp(1.2rem,5vw,1.8rem);color:var(--wald)}.rz span{font-size:.82rem;color:var(--grau)}
"""


def ziele_chips():
    from inhalte import ZIELE
    return '<div class="chips" aria-label="Was ist dein Ziel?">' + "".join(
        f'<a class="chip" href="{h}"><img src="assets/icons/{ic}.svg" alt="" width="28" height="28">{E(t)}</a>' for t, h, ic in ZIELE) + "</div>"


def argumente_section():
    from inhalte import ARGUMENTE
    items = "".join(f"<div><h3>{E(t)}</h3><p>{E(x)}</p></div>" for t, x in ARGUMENTE)
    return f"""<section id="warum" style="background:var(--leinen)"><div class="wrap">
<span class="rubrik">Warum Leviva</span>
<h2>Dein Begleiter für ein gesundes Leben</h2>
<p class="lead">Jeden Tag ein kleiner Schritt, der dir guttut. So beschreiben es auch Familie, Freunde und Bekannte, die Leviva schon testen: eine App, mit der man sich Schritt für Schritt besser fühlt.</p>
<div class="feat">{items}</div>
</div></section>
"""


def dranbleiben_section():
    from inhalte import DRANBLEIBEN
    items = "".join(f'<div class="trioi">{bd.shot(sh, "Leviva App: " + t).replace("../assets", "assets")}<h3>{E(t)}</h3><p>{E(x)}</p></div>' for t, x, sh in DRANBLEIBEN)
    return f"""<section id="dranbleiben"><div class="wrap">
<span class="rubrik">Motivation</span>
<h2>So bleibst du dran</h2>
<p class="lead">Nicht mit Druck, sondern mit kleinen Erfolgen, die du jeden Tag siehst.</p>
<div class="trio">{items}</div>
<a class="frage" href="#gemeinsam">Geht das auch zu zweit?</a>
</div></section>
"""


def gemeinsam_section():
    return f"""<section id="gemeinsam" style="background:var(--leinen)"><div class="wrap">
<div class="g2">
<div>
<span class="rubrik">Gemeinsam</span>
<h2>Zusammen fällt es leichter</h2>
<p class="lead">Motiviert euch gegenseitig, zu zweit oder mit Freunden. Jede Person hat ihre eigenen, getrennten Daten.</p>
<div class="feat" style="grid-template-columns:1fr">
<div><h3>Duo mit Partnerin oder Partner</h3><p>Plus für zwei Personen zum Duo-Preis. Ihr seht euch gegenseitig nur das, was ihr teilen wollt.</p></div>
<div><h3>Gruppen und Challenges mit Freunden</h3><p>Fordert Freunde heraus, tretet als Team an oder startet eine Challenge mit Firma oder Verein. Gemessen wird am eigenen Ziel, fair für alle.</p></div>
</div>
<p class="klein" style="margin-top:14px">Gesundheitswerte wie Gewicht, Schlaf oder Zyklus bleiben privat. Was geteilt wird, entscheidest du.</p>
</div>
<div class="g2bild">{bd.shot("app-community", "Leviva App: Challenges mit Freunden").replace("../assets", "assets")}</div>
</div>
</div></section>
"""


CSS += """
.trio{display:grid;gap:28px;margin-top:28px}
@media(min-width:860px){.trio{grid-template-columns:repeat(3,1fr)}}
.trioi .phone{max-width:220px;margin:0 auto 18px}
.trioi h3{font-size:1.1rem}.trioi p{color:var(--grau);margin:0}
.g2{display:grid;gap:32px;align-items:center}@media(min-width:860px){.g2{grid-template-columns:1.2fr .8fr}}
.g2bild .phone{margin-inline:auto;max-width:240px}
"""


def gesundheit_hinweis():
    return """<a class="gesh" href="gesundheit.html"><img src="assets/icons/leviva-v2-icon-gesundheit.svg" alt="" width="44" height="44">
<span><b>Dazu für deine Gesundheit</b>Allergie-Warnungen, Protokoll für den Arzttermin, Zyklus und Gesundheits-Checks. Die Sicherheitsfunktionen sind immer gratis.</span></a>
"""


CSS += """
.gesh{display:flex;gap:16px;align-items:center;margin-top:20px;padding:20px 22px;border-radius:22px;background:#E2EFF0;color:var(--dunkel);text-decoration:none}
.gesh img{flex:none}.gesh b{display:block;color:#2F6F74;margin-bottom:4px}
.gesh span::after{content:" \\2192";color:#2F6F74;font-weight:600}
.gesh:hover{outline:1.5px solid #4E9A9F}
"""


CSS += """
.ueber-foto{width:100%;height:auto;border-radius:18px;margin:8px 0 28px;display:block}
.ueber-punkte{list-style:none;padding:0;margin:0 0 8px;display:grid;gap:12px}
.ueber-punkte li{background:#fff;border:1px solid rgba(30,42,31,.08);border-radius:14px;padding:14px 16px}
"""


def ueber_uns_seite():
    p = ""
    kr, krld = crumbs([("Startseite", "index.html"), ("Über uns", None)], p)
    body = f"""{kr}
<span class="rubrik">Über uns</span>
<h1>Über Leviva: die Geschichte hinter der Gesundheits-App</h1>
<p class="lead">Leviva ist eine Gesundheits-App aus der Schweiz, die Ernährung, Bewegung, Schlaf und mentale Balance an einem Ort zusammenbringt. Entstanden ist sie aus einer persönlichen Suche nach einer App, die gesundes Leben als Ganzes versteht.</p>
<img class="ueber-foto" src="assets/img/roman-ehrbar.webp" alt="Roman Ehrbar, Gründer der Gesundheits-App Leviva" width="1200" height="800">
<h2>Der Gründer: Roman Ehrbar</h2>
<p>Ich bin Roman Ehrbar, Gründer von Leviva. Sport begleitet mich schon immer: Sieben Jahre habe ich Fussball gespielt, über fünfzehn Jahre Handball. Aus dem Sport weiss ich, wie eng Training, Ernährung, Erholung und Kopf zusammenhängen. Wer in einem Bereich weiterkommen will, braucht alle vier.</p>
<h2>Warum es Leviva braucht</h2>
<p>Über die Jahre habe ich viele Apps zum Kalorienzählen und Ernährungstracking ausprobiert. Überzeugt hat mich keine. Die meisten konzentrieren sich nur auf das Essen, während Bewegung, Schlaf und mentale Gesundheit in separaten Apps landen. Dabei entsteht ein gesundes, ausgewogenes Leben genau dort, wo diese Bereiche ineinandergreifen.</p>
<p>Aus diesem Gedanken ist Leviva entstanden: eine ganzheitliche App, die alle vier Bereiche verbindet und dich jeden Tag ein Stück weiterbringt.</p>
<h2>Was Leviva anders macht</h2>
<ul class="ueber-punkte">
<li><b>Alles in einer App.</b> Ernährung, Bewegung, Schlaf und Erholung sowie Mental, übersichtlich an einem Ort statt verteilt auf viele Apps.</li>
<li><b>Einfach eintragen.</b> Erfassen geht in wenigen Sekunden, damit du Leviva nicht nur ein paar Wochen, sondern über Jahre nutzt.</li>
<li><b>Gesund schon beim Einkauf.</b> Die Einkaufsliste hilft dir, im Laden gute Entscheidungen zu treffen, noch bevor gekocht wird.</li>
<li><b>Kleine Schritte, grosse Wirkung.</b> Mit wenig Aufwand zu mehr Balance, und das zu einem fairen Preis.</li>
</ul>
<h2>Ein Traum, der wahr wird</h2>
<p>Eine eigene App zu entwickeln, war schon als Jugendlicher mein Traum. Mit Leviva verbinde ich ihn mit dem, was mir am Herzen liegt: Menschen dabei zu helfen, gesünder und ausgeglichener zu leben, Schritt für Schritt und ohne Druck.</p>
<h2>Bleib dabei</h2>
<p>Folge Leviva auf <a href="https://www.instagram.com/leviva_app/" rel="noopener">Instagram</a> und erlebe die Entwicklung der App mit, oder schreib mir über das <a href="kontakt.html">Kontaktformular</a>. Ich freue mich über jede Rückmeldung.</p>
{cta(p)}"""
    extra = ld_tags(krld)
    return bs.seite("Über Leviva: die Geschichte hinter der Gesundheits-App aus der Schweiz", "Warum Roman Ehrbar Leviva gegründet hat: eine ganzheitliche Gesundheits-App für Ernährung, Bewegung, Schlaf und Mental, einfach im Alltag und aus der Schweiz.", "ueber-uns.html", body, p=p, extra=extra)
