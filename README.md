# Webseite leviva-app.ch

Statische Webseite für https://leviva-app.ch, gehostet auf Netlify.

- Quellen: `build_site.py`, `build_drafts.py`, `seiten.py`, `inhalte.py`, Bilder in `assets/`
- Bauen: `python3 build_site.py` erzeugt den Ordner `site/`
- Veröffentlicht wird `site/` (siehe `netlify.toml`). Den Ordner nach jeder Änderung neu bauen und mitcommitten.
- Formulare (Warteliste, Kontakt) laufen über Netlify Forms. Die Formularerkennung muss in Netlify eingeschaltet sein (Forms, Form detection).
- `.github/workflows/online.yml` prüft alle 30 Minuten, ob die Seite erreichbar ist, und eröffnet bei einer Störung ein Issue.
