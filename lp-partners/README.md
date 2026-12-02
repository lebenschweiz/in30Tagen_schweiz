# lp-partners.ch – statische Website

Nachbau der bisherigen 10web/WordPress-Seite von lp-partners.ch (Stand 02.12.2026) als reine HTML/CSS/JS-Seite.
Kein WordPress, keine Datenbank, keine Plugins, keine externen Schriften. Läuft auf jedem statischen Hosting (GitHub Pages, Hostpoint-Webspace, Netlify, Cloudflare Pages).

## Seiten (gleiche URLs wie bisher)

| URL | Inhalt |
|---|---|
| `/` | Startseite |
| `/uber-uns/` | Über uns |
| `/partnerschaft/` | Partner werden + Anfrageformular (`#anfrage`) |
| `/kontakt/` | Kontakt |
| `/datenschutzrichtlinie/` | Datenschutz |
| 4 Blogartikel | gleiche Slugs wie in WordPress |

## Einstellungen

Alles Veränderliche steht in `assets/js/config.js`:

- `email`, `phone`: Kontaktdaten (werden auf Kontakt- und Datenschutzseite eingesetzt)
- `partnerFormEndpoint`: Brevo-Formular-URL für Partner-Anfragen. Leer = das Formular öffnet das E-Mail-Programm mit der fertigen Anfrage an `email`.
- `newsletterEndpoint`: Brevo-Formular-URL für die Newsletter-Box unter den Blogartikeln. Leer = Box ausgeblendet.

### Brevo-Formular anlegen

1. Brevo > Kontakte > Einstellungen > Kontaktattribute: Textattribut `NACHRICHT` anlegen.
2. Brevo > Kontakte > Formulare > Neues Formular, Liste z. B. „lp-partners Anfragen“, Felder E-Mail, Vorname, NACHRICHT.
3. Unter „Teilen“ den HTML-Code anzeigen und die URL aus `action="https://….sibforms.com/serve/…"` in `partnerFormEndpoint` eintragen.

## Datenschutz

- YouTube-Videos und Google Maps laden erst nach Klick (Vorschaubild lokal gespeichert, YouTube über youtube-nocookie.com).
- Montserrat ist lokal eingebunden (keine Google-Fonts-Anfrage).
- Kein Tracking eingebaut (die alte Seite hatte auch keins).

## Seiten neu erzeugen

Header, Footer und Texte werden aus `_tools/build.py` erzeugt:

```bash
python3 _tools/build.py . _tools/icons
```

Kleine Textänderungen können auch direkt in der jeweiligen `index.html` gemacht werden; dann aber auch in `build.py` nachziehen, sonst überschreibt der nächste Build sie.

## Domain

`CNAME` enthält `lp-partners.ch` für GitHub Pages. DNS (bei Hostpoint) für GitHub Pages:

- `A @` → 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
- `CNAME www` → `lebenschweiz.github.io.`
