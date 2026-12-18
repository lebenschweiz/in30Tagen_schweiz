#!/usr/bin/env python3
"""Erzeugt die statischen Seiten von lp-partners.ch (Ausgabe in den Ordner argv[1])."""
import os, re, sys, html

OUT = sys.argv[1]
ICONS = sys.argv[2]
SITE = "https://lp-partners.ch"


def icon(name, cls=""):
    s = open(os.path.join(ICONS, name + ".svg")).read()
    s = re.sub(r"<title>.*?</title>", "", s)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = s.replace('role="img" ', "")
    s = s.replace("<svg ", '<svg aria-hidden="true" focusable="false" ' + (f'class="{cls}" ' if cls else ""), 1)
    return s


SOCIAL = [
    ("Telegram", "https://t.me/+cY61Ux9mP_4zZTdk", "telegram", "#2aa1da"),
    ("YouTube", "https://www.youtube.com/@lebenplus", "youtube", "#cd201f"),
    ("Instagram", "https://www.instagram.com/lebenplusofficial/", "instagram", "#262626"),
    ("TikTok", "https://www.tiktok.com/@lebenplus", "tiktok", "#69727d"),
    ("Spotify", "https://open.spotify.com/show/5OpmHT0dIDXWo7IAvpSvsC", "spotify", "#2ebd59"),
    ("Apple Podcasts", "https://podcasts.apple.com/de/podcast/auswandern-und-leben-in-der-schweiz-podcast-leben-plus/id1767384550", "applepodcasts", "#999999"),
]

NAV = [("Über uns", "uber-uns/"), ("Partnerschaft", "partnerschaft/"), ("Kontakt", "kontakt/")]

POSTS = [
    dict(slug="die-schweizer-kultur-verstehen-wesentliche-tipps-fur-expats", cat="Kultur", img="blog-kultur.webp",
         title="Die Schweizer Kultur verstehen: Wesentliche Tipps für Expats",
         excerpt="Die Anpassung an die Schweizer Kultur ist für eine erfüllende Expat-Erfahrung unerlässlich.",
         body=["Die Schweiz verfügt über eine einzigartige Kultur, die von ihrer Geschichte, Geografie und vielfältigen Bevölkerung geprägt ist. Dieser Artikel gibt Ihnen wichtige Tipps zum Verständnis der Schweizer Bräuche, der Etikette und der sozialen Normen. Lernen Sie, wie Sie sich in sozialen Situationen zurechtfinden, effektiv kommunizieren und sinnvolle Beziehungen zu Einheimischen aufbauen können. Nehmen Sie die Schweizer Lebensweise an und bereichern Sie Ihre Expat-Erfahrung.",
               "In der Schweiz wird Pünktlichkeit sehr geschätzt, daher sollten Sie immer pünktlich zu Terminen und Besprechungen erscheinen. Respektieren Sie den persönlichen Freiraum und vermeiden Sie es, mit Menschen, die Sie nicht gut kennen, zu vertraut zu sein. Lernen Sie ein paar grundlegende Sätze in der Landessprache, um Respekt zu zeigen und die Kommunikation zu erleichtern. Denken Sie daran, dass das Verständnis und die Achtung der Schweizer Kultur Ihnen helfen wird, sich leichter in Ihre neue Gemeinschaft zu integrieren.",
               "LebenPlus bietet kulturelle Orientierungsworkshops und -veranstaltungen an, die Ihnen helfen, mehr über die Schweizer Kultur zu erfahren. Unsere Community bietet auch ein unterstützendes Umfeld, in dem Sie Fragen stellen und Ihre Erfahrungen austauschen können. Vernetzen Sie sich mit anderen Expats und Einheimischen, um ein starkes soziales Netzwerk aufzubauen und Ihr Verständnis der Schweizer Kultur zu vertiefen."]),
    dict(slug="der-ultimative-leitfaden-fur-den-umzug-in-die-schweiz-eine-checkliste-fur-expats", cat="Umzug", img="blog-umzug.webp",
         title="Der ultimative Leitfaden für den Umzug in die Schweiz: Eine Checkliste für Expats",
         excerpt="Der Umzug in ein neues Land kann überwältigend sein, aber diese Checkliste hilft Ihnen, organisiert zu bleiben und sich auf Ihren Umzug in die Schweiz vorzubereiten.",
         body=["Der Umzug in die Schweiz umfasst zahlreiche Aufgaben, von der Sicherung einer Unterkunft bis zur Anmeldung bei den lokalen Behörden. Diese umfassende Checkliste deckt alle wesentlichen Schritte ab, um einen reibungslosen Übergang zu gewährleisten. Wir führen Sie durch den Visumantragsprozess, die Suche nach einer geeigneten Wohnung und die Einrichtung wichtiger Dienstleistungen wie Bank- und Versorgungsleistungen. Lassen Sie sich nicht vom Stress des Umzugs überwältigen; folgen Sie unserer Checkliste und bleiben Sie auf dem Laufenden.",
               "Recherchieren Sie vor Ihrer Ankunft verschiedene Stadtteile und berücksichtigen Sie Faktoren wie die Nähe zum Arbeitsplatz, zu Schulen und zu öffentlichen Verkehrsmitteln. Sammeln Sie alle notwendigen Dokumente für Ihren Visumantrag und den Registrierungsprozess. Packen Sie strategisch und berücksichtigen Sie dabei das Schweizer Klima und den Schweizer Lebensstil. Denken Sie daran, Ihre Bank und andere relevante Institutionen über Ihre Adressänderung zu informieren.",
               "LebenPlus bietet eine Fülle von Ressourcen, die Ihnen helfen, die Komplexität des Umzugs in die Schweiz zu bewältigen. Wir verbinden Sie mit seriösen Umzugsunternehmen, Relocation-Spezialisten und Rechtsberatern. Unsere Community bietet auch wertvolle Einblicke und Unterstützung, die Ihnen helfen, sich schnell und einfach einzuleben. Lassen Sie uns Ihr Wegweiser für einen erfolgreichen Umzug sein."]),
    dict(slug="ihren-traumjob-in-der-schweiz-finden-tipps-und-ressourcen-fur-expats", cat="Jobs", img="blog-jobs.webp",
         title="Ihren Traumjob in der Schweiz finden: Tipps und Ressourcen für Expats",
         excerpt="Die Sicherung einer Anstellung ist ein wichtiger Schritt, um sich als Expat in der Schweiz ein erfolgreiches Leben aufzubauen.",
         body=["Der Schweizer Arbeitsmarkt kann wettbewerbsfähig sein, aber mit dem richtigen Ansatz können Sie Ihren Traumjob finden. Dieser Artikel gibt Ihnen praktische Tipps zur Erstellung eines überzeugenden Lebenslaufs, zur effektiven Vernetzung und zum Verständnis der Schweizer Arbeitskultur. Erfahren Sie, wie Sie Online-Jobbörsen und Personalvermittlungsagenturen nutzen können, um Ihre Erfolgschancen zu maximieren. Wir werden auch die Bedeutung von Sprachkenntnissen und kultureller Sensibilität am Schweizer Arbeitsplatz erörtern.",
               "Networking ist in der Schweiz entscheidend. Besuchen Sie daher Branchenveranstaltungen, treten Sie Berufsverbänden bei und vernetzen Sie sich mit Menschen auf LinkedIn. Passen Sie Ihren Lebenslauf und Ihr Anschreiben an jede einzelne Bewerbung an und heben Sie Ihre relevanten Fähigkeiten und Erfahrungen hervor. Seien Sie darauf vorbereitet, während der Vorstellungsgespräche Verhaltensfragen zu beantworten und Ihr Verständnis der Schweizer Business-Etikette zu demonstrieren. Denken Sie daran, dass Ausdauer und eine positive Einstellung der Schlüssel zur Erlangung Ihres Traumjobs sind.",
               "LebenPlus kann Sie mit Personalvermittlungsagenturen in Kontakt bringen, die sich auf die Vermittlung von Expats in der Schweiz spezialisiert haben. Unsere Community bietet auch wertvolle Networking-Möglichkeiten und Karriereberatung. Teilen Sie Ihre Erfahrungen und lernen Sie von anderen, die sich erfolgreich auf dem Schweizer Arbeitsmarkt zurechtgefunden haben. Lassen Sie uns Ihnen helfen, den nächsten Schritt in Ihrer Karriere zu machen."]),
    dict(slug="schweizerische-krankenversicherung-ein-umfassender-leitfaden-fur-expats", cat="Versicherung", img="blog-versicherung.webp",
         title="Schweizerische Krankenversicherung: Ein umfassender Leitfaden für Expats",
         excerpt="Das Verständnis des Schweizer Krankenversicherungssystems ist entscheidend für einen reibungslosen Übergang als Expat.",
         body=["Das Schweizer Gesundheitssystem ist bekannt für seine Qualität, kann aber für Neuankömmlinge komplex sein. Dieser Leitfaden schlüsselt die wichtigsten Punkte der obligatorischen Krankenversicherung, der Zusatzoptionen und der Wahl des richtigen Plans für Ihre Bedürfnisse auf. Lassen Sie sich nicht von unerwarteten Arztrechnungen überraschen; seien Sie proaktiv und informiert. Wir werden die verschiedenen Arten von Versicherungsanbietern und die Faktoren untersuchen, die Sie bei Ihrer Entscheidung berücksichtigen sollten.",
               "Die Wahl des richtigen Krankenversicherungsplans erfordert ein Verständnis Ihrer individuellen Gesundheitsbedürfnisse und Ihres Budgets. Berücksichtigen Sie Faktoren wie Ihr Alter, Ihre Krankengeschichte und Ihre Risikobereitschaft, wenn Sie verschiedene Pläne vergleichen. Es ist auch wichtig, den Ruf und den Kundenservice der verschiedenen Versicherungsanbieter zu recherchieren. Denken Sie daran, dass die Investition von Zeit in die Auswahl des richtigen Plans Ihnen auf lange Sicht Geld und Stress sparen kann.",
               "LebenPlus ist hier, um Ihnen bei der Bewältigung dieser Komplexität zu helfen. Wir verbinden Sie mit vertrauenswürdigen Versicherungsberatern, die Ihnen eine persönliche Beratung und Unterstützung bieten können. Unsere Community teilt auch wertvolle Einblicke und Erfahrungen, die Ihnen helfen, fundierte Entscheidungen zu treffen. Treten Sie unserer <a href=\"https://t.me/+cY61Ux9mP_4zZTdk\" target=\"_blank\" rel=\"noopener\">Telegram-Gruppe</a> bei, um Fragen zu stellen und von anderen Expats zu lernen, die sich erfolgreich im Schweizer Gesundheitssystem zurechtgefunden haben."]),
]

SITE_NAME = "LebenPlus: Dein Guide für die Schweiz"
DEFAULT_DESC = "LebenPlus ist der größte deutschsprachige Podcast & Community-Hub für Auswanderer in der Schweiz. Erreichen Sie als Partner eine kaufbereite, vertrauensvolle Zielgruppe."


def page(path, title, body, desc=DEFAULT_DESC, active=None, og_img="assets/img/lebenplus-cover.webp", extra_head=""):
    depth = path.count("/")  # "" -> 0, "kontakt/" -> 1
    r = "../" * depth
    full_title = SITE_NAME if not title else f"{title} – {SITE_NAME}"
    nav = "\n".join(
        f'        <a href="{r}{href}"{" aria-current=\"page\"" if active == href else ""}>{label}</a>' for label, href in NAV)
    social = "\n".join(
        f'        <a href="{url}" target="_blank" rel="noopener" aria-label="{lab}">{icon(ic)}</a>' for lab, url, ic, _ in SOCIAL[:4])
    doc = f"""<!doctype html>
<html lang="de-CH">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(full_title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{SITE}/{path}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="de_CH">
  <meta property="og:site_name" content="LebenPlus">
  <meta property="og:title" content="{html.escape(title or 'LebenPlus – Partner werden')}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:url" content="{SITE}/{path}">
  <meta property="og:image" content="{SITE}/{og_img}">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" href="{r}favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
  <link rel="apple-touch-icon" href="{r}assets/img/favicon-180.png">
  <link rel="preload" href="{r}assets/fonts/montserrat-700.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{r}assets/css/style.css">
{extra_head}</head>
<body>
  <header class="site-header">
    <div class="container">
      <a class="brand" href="{r or './'}" aria-label="LebenPlus Startseite"><img src="{r}assets/img/logo.png" alt="LebenPlus" width="607" height="158"></a>
      <nav class="nav" aria-label="Hauptnavigation">
{nav}
      </nav>
      <a class="btn header-cta" href="{r}partnerschaft/#anfrage">Partner werden</a>
      <button class="menu-toggle" type="button" aria-label="Menü" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </header>

  <main>
{body.replace('{R}', r)}
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-top">
        <div></div>
        <nav class="nav" aria-label="Fußnavigation">
{nav}
        </nav>
        <div class="social">
{social}
        </div>
      </div>
      <div class="footer-bottom">
        <span>Copyright © 2025 LebenPlus. Alle Rechte vorbehalten.</span>
        <a href="{r}datenschutzrichtlinie/">Datenschutzbestimmungen</a>
      </div>
    </div>
  </footer>

  <script src="{r}assets/js/config.js"></script>
  <script src="{r}assets/js/main.js" defer></script>
</body>
</html>
"""
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(doc)


def stats(items):
    return "\n".join(
        f'<div class="stat"><strong><span data-count="{n}">{n}</span> {unit}</strong><span>{lab}</span></div>' for n, unit, lab in items)


STATS = [(5300, "Hörer", "Podcast-Hörer"), (652, "Mitglieder", "Community-Mitglieder"),
         (89, "Anfragen", "Erhaltene Anfragen"), (7, "Partner", "Aktive Partner")]

PLAY = '<svg class="play" viewBox="0 0 68 48" aria-hidden="true"><path d="M66.5 7.7a8.6 8.6 0 0 0-6-6C55.2.3 34 .3 34 .3s-21.2 0-26.5 1.4a8.6 8.6 0 0 0-6 6C.1 13 .1 24 .1 24s0 11 1.4 16.3a8.6 8.6 0 0 0 6 6C12.8 47.7 34 47.7 34 47.7s21.2 0 26.5-1.4a8.6 8.6 0 0 0 6-6C67.9 35 67.9 24 67.9 24s0-11-1.4-16.3z" fill="#f00"/><path d="M45 24 27 14v20" fill="#fff"/></svg>'

VIDEOS = [
    ("tIDaMALpyWk", "Fazit nach 2 & 9 Jahren Auswandern und Leben in der Schweiz – Was ihr wissen müsst!"),
    ("GXMzCzMg86M", "Ein Arzt packt aus: Corona, Diskriminierung & Verurteilung"),
    ("T4fhK63KdXQ", "Leben in der Schweiz: 5 Gründe, warum wir nicht nach Deutschland zurückkehren! Leben Plus – Folge 7"),
    ("Mqpwy5BhvuU", "Leben in der Schweiz: 5 Dinge die uns niemand über die Schweiz gesagt hat – Leben Plus – Folge 9"),
]


def video(vid, title):
    t = html.escape(title)
    return f"""<div class="yt" data-id="{vid}" data-title="{t}">
          <button type="button" aria-label="Video abspielen: {t}">
            <img src="{{R}}assets/img/yt-{vid}.webp" alt="" loading="lazy" width="480" height="360">
            <span class="yt-title">{t}</span>{PLAY}
            <span class="yt-note">Beim Abspielen wird YouTube geladen.</span>
          </button>
        </div>"""


# ---------- Startseite ----------
home = f"""    <section class="hero-split">
      <div class="hero-text reveal">
        <h1>Erreichen Sie tausende <span class="blue">Auswanderer</span> in der Schweiz</h1>
        <p class="lead">LebenPlus ist der größte deutschsprachige Podcast &amp; Community-Hub für Auswanderer in der Schweiz.</p>
        <p class="lead"><strong>Wir helfen Unternehmen</strong>, <strong>ihre Produkte und Dienstleistungen</strong> direkt an eine <strong>kaufbereite</strong>, vertrauensvolle <strong>Zielgruppe zu bringen</strong>.</p>
        <div class="btn-row">
          <a class="btn" href="{{R}}partnerschaft/">Partner werden</a>
          <a class="btn btn-outline" href="{{R}}uber-uns/">Über uns</a>
        </div>
      </div>
      <div class="hero-img"><img src="{{R}}assets/img/hero-gruender.webp" alt="Die LebenPlus-Gründer im Büroflur" width="900" height="1200" fetchpriority="high"></div>
    </section>

    <section class="section problem">
      <div class="container two-col">
        <div class="reveal">
          <h2>Wer Vertrauen will, muss dort sichtbar sein, wo Menschen zuhören.</h2>
          <img src="{{R}}assets/img/vertrauen.webp" alt="Kamera bei einer Podcast-Aufnahme" width="635" height="330" loading="lazy">
          <p><strong>Deutsche Expats suchen <u>keine Werbung</u>, sondern Orientierung.</strong><br>Sie wollen wissen: <em>Wie funktioniert das Leben hier? Wem kann ich vertrauen?</em> Und genau das bieten wir: ehrliche Gespräche, starke Reichweite und Vertrauen aus erster Hand.</p>
        </div>
        <div class="right reveal">
          <h2>Viele Schweizer Unternehmen erreichen ihre Zielgruppe nicht.</h2>
          <img src="{{R}}assets/img/unternehmen.webp" alt="Gespräch in einem Besprechungsraum" width="635" height="330" loading="lazy">
          <p>Klassische Marketingkampagnen verpuffen, weil sie Expats nicht dort erreichen, wo sie wirklich sind – in ihren Communities, Podcasts und Social Media-Feeds. <strong><u>Ihre Zielgruppe</u> vertraut nicht auf Werbung, sondern auf Empfehlungen und echte Erfahrungen</strong>.</p>
        </div>
      </div>
    </section>

    <section class="brand-claim">
      <div class="container reveal">
        <h2><span class="blue">Ihre Marke.</span> unsere Community.</h2>
        <p>Wir verbinden Unternehmen mit tausenden Zuhörern und Community-Mitgliedern – Menschen, die aktiv auf der Suche nach <strong>Versicherungen, Jobs, Umzugs- oder Finanzlösungen</strong> sind. Durch authentische Inhalte, persönliche Empfehlungen und gezielte Platzierungen schaffen wir <strong>Vertrauen statt Werbung</strong> und machen Ihre Marke in der Expat-Community sichtbar.</p>
        <a class="btn" href="{{R}}partnerschaft/">Partner werden</a>
      </div>
    </section>

    <section class="section section-grey" style="margin-top:40px">
      <div class="container about-grid">
        <div class="reveal">
          <h2>Über LebenPlus</h2>
          <p>LebenPlus ist die führende deutschsprachige Plattform für Expats in der Schweiz und bietet einen beliebten Podcast sowie eine aktive Community. Wir ermöglichen Kontakte zwischen Dienstleistern und Tausenden von engagierten Expats, die Unterstützung bei Umzug, Jobsuche, Versicherungen und Rechtsdienstleistungen suchen.</p>
          <div class="stats">
{stats(STATS)}
          </div>
        </div>
        <div class="cover reveal"><img src="{{R}}assets/img/lebenplus-cover.webp" alt="LebenPlus Podcast-Cover mit den beiden Gründern" width="800" height="800" loading="lazy"></div>
      </div>
    </section>

    <section class="section section-black">
      <div class="container highlights-head">
        <div>
          <h2>Podcast-Highlights</h2>
          <p>Entdecken Sie inspirierende Episoden, Gastgeschichten und Experteneinblicke aus unserem beliebten Lebenplus-Podcast.</p>
        </div>
        <a class="btn btn-ghost-light" href="https://www.youtube.com/@lebenplus" target="_blank" rel="noopener">Jetzt ansehen</a>
      </div>
    </section>
    <section class="video-section">
      <div class="container video-grid">
        {''.join(video(v, t) for v, t in VIDEOS)}
      </div>
    </section>

    <section class="section section-black testimonials">
      <div class="container">
        <h2>Was unsere Partner sagen</h2>
        <p class="intro">Hören Sie von unseren Partnern, die über LebenPlus erfolgreich mit der Expat-Community in Kontakt getreten sind.</p>
        <div class="quote-grid">
          <figure class="reveal" style="margin:0">
            <div class="stars" aria-label="5 von 5 Sternen">★★★★★</div>
            <blockquote class="quote">„Durch die Zusammenarbeit mit LebenPlus konnten wir gezielt deutsche Ärztinnen und Ärzte ansprechen, die bereits Interesse an einem Wechsel in die Schweiz hatten. Die Kombination aus Podcast, Community und Social Media hat uns nicht nur Bewerbungen gebracht, sondern echte, qualifizierte Leads. LebenPlus versteht, wie diese Zielgruppe denkt – und das macht den Unterschied.“</blockquote>
            <figcaption class="person"><img src="{{R}}assets/img/jan-saner.webp" alt="" width="56" height="56" loading="lazy"><div><strong>Jan Saner</strong><span>Geschäftsführer, SANERXPERTS GmbH</span></div></figcaption>
          </figure>
          <figure class="reveal" style="margin:0">
            <div class="stars" aria-label="5 von 5 Sternen">★★★★★</div>
            <blockquote class="quote">„LebenPlus hat uns direkten Zugang zu einer kaufbereiten Zielgruppe verschafft. Viele Expats, die gerade in die Schweiz ziehen, brauchen eine gute Beratung – durch die Empfehlung im Podcast und die Community haben wir enorm an Vertrauen gewonnen. Heute kommen über 60 % unserer neuen Kunden durch LebenPlus.“</blockquote>
            <figcaption class="person"><img src="{{R}}assets/img/marcel-kandlen.webp" alt="" width="56" height="56" loading="lazy"><div><strong>Marcel Kandlen</strong><span>Teamleiter, AXA</span></div></figcaption>
          </figure>
        </div>
      </div>
    </section>

    <section class="cta" id="cta">
      <div class="container reveal">
        <h2>Miete Deinen Podcastraum</h2>
        <p>Miete jetzt Deinen eigenen Podcastraum inklusive Beratung und Bearbeitung. Wir vermieten unsere Podcasträumlichkeiten und bieten unsere Erfahrung und Beratungsdienste.</p>
        <a class="btn" href="kontakt/">Mehr erfahren</a>
      </div>
    </section>"""
page("", "", home)

# ---------- Über uns ----------
EMO = {"Podcast-Hörer": "🎧", "Community-Mitglieder": "💬", "Erhaltene Anfragen": "📩", "Aktive Partner": "📈"}
about_stats = "\n".join(
    f'<div class="stat"><strong><span data-count="{n}">{n}</span> <span aria-hidden="true">{EMO[lab]}</span></strong><span>{lab}</span></div>' for n, _, lab in STATS)
reels = [("reel-1.webp", "293.000", "FAIL: Deutscher bewirbt sich in der Schweiz"),
         ("reel-2.webp", "147.000", "Schweiz-Auswanderung bald nicht mehr möglich?"),
         ("reel-3.webp", "123.000", "DUNKLER Lifehack zur Schweiz-Auswanderung"),
         ("reel-4.webp", "108.000", "MÜSSEN Deutsche Schweizerdeutsch reden?")]
eye = icon("fa-eye").replace("<svg ", '<svg width="16" height="16" fill="#fff" ', 1)
about = f"""    <section class="container page-head">
      <h1>Über LebenPlus</h1>
      <p>Wir sind der größte deutschsprachige Podcast und Community, der Expats in der Schweiz mit renommierten Dienstleistern verbindet. Unsere Mission ist es, eine nahtlose Integration und Unterstützung zu ermöglichen.</p>
    </section>

    <section class="container mission">
      <div class="reveal"><img src="{{R}}assets/img/lebenplus-cover.webp" alt="LebenPlus Podcast-Cover mit den beiden Gründern" width="800" height="800" loading="lazy"></div>
      <div class="reveal">
        <h2>Unsere Reise und Mission</h2>
        <p>LebenPlus ist der größte deutschsprachige Podcast und Community für Expats in der Schweiz. Wir verbinden Dienstleister mit Tausenden von engagierten Zuhörern und einer wachsenden Community. Unsere Mission ist es, Expats durch vertrauenswürdige Empfehlungen zu unterstützen, ihnen zu helfen, sich reibungslos einzuleben und die Dienstleistungen zu finden, die sie benötigen.</p>
        <div class="stats">
{about_stats}
        </div>
      </div>
    </section>

    <section class="container views-head reveal">
      <h2>Unsere Aufrufzahlen<br>sprechen für sich</h2>
      <p>Reels mit über <strong>100.000 Views</strong> sind keine Ausnahme – sondern Standard.<br>Wir zeigen, was deutsche Auswanderer wirklich bewegt – und unsere<br>Partner profitieren direkt von dieser Aufmerksamkeit.</p>
    </section>
    <section class="container reels">
      {''.join(f'<figure class="reveal"><img src="{{R}}assets/img/{img}" alt="Reel: {html.escape(alt)}" width="420" height="655" loading="lazy"></figure>' for img, v, alt in reels)}
    </section>

    <section class="container convince reveal">
      <h2>Überzeugen Sie sich selbst</h2>
      <p>Begleiten Sie uns auf unseren Social-Media-Kanälen und erleben Sie, wie wir täglich tausende Auswanderer erreichen.<br>Sehen Sie selbst, wie authentischer Content Vertrauen schafft und warum starke Marken mit uns zusammenarbeiten.</p>
      <div class="social-big">
        {''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{l}" style="background:{c}">{icon(i)}</a>' for l, u, i, c in [SOCIAL[1], SOCIAL[3], SOCIAL[2], SOCIAL[0], SOCIAL[4], SOCIAL[5]])}
      </div>
    </section>"""
page("uber-uns/", "Über uns", about, active="uber-uns/",
     desc="LebenPlus ist der größte deutschsprachige Podcast und Community für Expats in der Schweiz und verbindet sie mit renommierten Dienstleistern.")

# ---------- Partnerschaft ----------
S1 = '<svg viewBox="0 0 500 150" preserveAspectRatio="none" aria-hidden="true"><path d="M9.3,127.3c49.3-3,150.7-7.6,199.7-7.4c121.9,0.4,189.9,0.4,282.3,7.2C380.1,129.6,181.2,130.6,70,139 c82.6-2.9,254.2-1,335.9,1.3c-56,1.4-137.2-0.3-197.1,9"/></svg>'
S2 = '<svg viewBox="0 0 500 150" preserveAspectRatio="none" aria-hidden="true"><path d="M5,125.4c30.5-3.8,137.9-7.6,177.3-7.6c117.2,0,252.2,4.7,312.7,7.6"/><path d="M26.9,143.8c55.1-6.1,126-6.3,162.2-6.1c46.5,0.2,203.9,3.2,268.9,6.4"/></svg>'
partner = f"""    <section class="hero-image" style="background-image:url('{{R}}assets/img/podcastraum.webp')">
      <div class="container">
        <h1><span class="scribble">Werde{S1}</span> ein LebenPlus<br><em>Partner</em></h1>
        <p>Erreichen Sie Tausende von Zuhörern und eine wachsende Community. Erhalten Sie direkten Zugang zu neuen Kunden, die in der Schweiz nach seriösen Dienstleistern suchen. Steigern Sie Ihr Geschäft mit uns!</p>
        <div class="btn-row">
          <a class="btn btn-white" href="#anfrage">Jetzt Partner werden</a>
          <a class="btn btn-ghost-light" href="#vorteile">Mehr erfahren</a>
        </div>
      </div>
    </section>

    <section class="container intro-split" id="vorteile">
      <h2 class="reveal">Entfalten Sie Ihr Geschäftspotenzial als <span class="scribble blue-line blue">LebenPlus Partner{S2}</span></h2>
      <p class="reveal">Die Partnerschaft mit LebenPlus bietet einen unvergleichlichen Zugang zu einer lebendigen Gemeinschaft deutschsprachiger Expats in der Schweiz. Gewinnen Sie exklusive Sichtbarkeit, bauen Sie Vertrauen durch unsere Empfehlungen auf und treten Sie direkt mit potenziellen Kunden in Kontakt, die aktiv nach Ihren Dienstleistungen suchen. Lassen Sie uns Ihnen helfen, Ihr Geschäft in einer definierten Nische auszubauen und nachhaltigen Erfolg zu erzielen.</p>
    </section>

    <section class="container benefits">
      <div class="reveal">
        <img src="{{R}}assets/img/partner-empfehlungen.webp" alt="Handschlag zweier Geschäftspartner" width="500" height="500" loading="lazy">
        <h3>Vertrauenswürdige Empfehlungen</h3>
        <p>Profitieren Sie von unserem etablierten Ruf und gewinnen Sie einen Vertrauensvorsprung bei potenziellen Kunden. Wir empfehlen Ihre Dienstleistungen und verschaffen Ihnen so einen Wettbewerbsvorteil auf dem Markt.</p>
      </div>
      <div class="reveal">
        <img src="{{R}}assets/img/partner-sichtbarkeit.webp" alt="Lounge mit Sofa" width="500" height="500" loading="lazy">
        <h3>Exklusive<br>Sichtbarkeit</h3>
        <p>Heben Sie sich in einer klar definierten Nische hervor und erreichen Sie Tausende von engagierten Zuhörern und Community-Mitgliedern. Steigern Sie Ihre Markenbekanntheit und gewinnen Sie mühelos neue Kunden.</p>
      </div>
      <div class="reveal">
        <img src="{{R}}assets/img/partner-kunden.webp" alt="Person mit Smartphone und Laptop" width="500" height="500" loading="lazy">
        <h3>Zugang zu kaufbereiten Kunden</h3>
        <p>Vernetzen Sie sich direkt mit Personen, die aktiv Unterstützung bei Umzug, Jobsuche, Versicherungen, Rechtsdienstleistungen und mehr suchen. Wandeln Sie Anfragen in wertvolle Geschäftsmöglichkeiten um.</p>
      </div>
    </section>

    <section class="container form-section" id="anfrage">
      <h2>Jetzt unverbindlich anfragen</h2>
      <form class="lp-form" id="partner-form" novalidate>
        <div><label for="f-name">Name</label><input id="f-name" name="name" type="text" placeholder="Name" autocomplete="name"></div>
        <div><label for="f-email">E-Mail<span class="req" aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" placeholder="E-Mail" autocomplete="email" required></div>
        <div><label for="f-msg">Nachricht</label><textarea id="f-msg" name="message" placeholder="Nachricht"></textarea></div>
        <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn" type="submit">Kontaktanfrage</button>
        <p class="form-status" role="status" aria-live="polite"></p>
        <p class="form-note">Mit dem Absenden des Formulars stimmen Sie unseren <a href="{{R}}datenschutzrichtlinie/">Datenschutzbestimmungen</a> zu.</p>
      </form>
    </section>
    <script>
      document.getElementById("partner-form").addEventListener("submit", function (e) {{
        var em = this.elements.email;
        if (!em.checkValidity()) {{ e.preventDefault(); e.stopImmediatePropagation(); em.reportValidity(); }}
      }}, true);
    </script>"""
page("partnerschaft/", "Partnerschaft", partner, active="partnerschaft/", og_img="assets/img/podcastraum.webp",
     desc="Werden Sie LebenPlus Partner: vertrauenswürdige Empfehlungen, exklusive Sichtbarkeit und direkter Zugang zu kaufbereiten Expats in der Schweiz.")

# ---------- Kontakt ----------
MAPSRC = "https://maps.google.com/maps?q=Hauptstrasse%2016%2C%208246%20Langwiesen&t=m&z=12&output=embed&iwloc=near"
kontakt = f"""    <div class="contact-banner" style="background-image:url('{{R}}assets/img/banner.webp')" role="img" aria-label="LebenPlus Banner: Podcaster, Expats, Consultants"></div>
    <section class="container contact-head">
      <p class="eyebrow">KONTAKT AUFNEHMEN</p>
      <h1>Kontakt zu LebenPlus</h1>
      <p>Kontaktieren Sie uns per E-Mail, Telefon oder über unser <a href="{{R}}partnerschaft/#anfrage">Anfrageformular</a>. Wir freuen uns darauf, mit Ihnen in Kontakt zu treten!</p>
    </section>
    <section class="container contact-grid">
      <div class="reveal">{icon('fa-envelope-reg')}<h2>E-Mail</h2><p>Senden Sie uns eine E-Mail an <a data-lp-email data-lp-text href="mailto:contact@lebenplus.ch">contact@lebenplus.ch</a> für Anfragen zu Partnerschaften, Support oder Community-Engagement.</p></div>
      <div class="reveal">{icon('fa-phone')}<h2>Telefon</h2><p>Rufen Sie uns unter <a data-lp-phone href="tel:+41783210165">+41 78 321 01 65</a> an, um sofortige Hilfe oder Fragen zu erhalten.</p></div>
      <div class="reveal">{icon('fa-location-dot')}<h2>Adresse</h2><p>Besuchen Sie uns an folgender Adresse: Hauptstrasse 16, 8246 Langwiesen, Schweiz, für persönliche Treffen oder Anfragen.</p></div>
    </section>
    <section class="container">
      <div class="map" data-src="{html.escape(MAPSRC)}" data-title="Hauptstrasse 16, 8246 Langwiesen">
        <div><p>Hauptstrasse 16, 8246 Langwiesen, Schweiz</p><p>Beim Laden der Karte werden Daten an Google übertragen.</p><button class="btn" type="button">Karte anzeigen</button></div>
      </div>
    </section>"""
page("kontakt/", "Kontakt", kontakt, active="kontakt/",
     desc="Kontakt zu LebenPlus: E-Mail, Telefon +41 78 321 01 65, Hauptstrasse 16, 8246 Langwiesen, Schweiz.")

# ---------- Datenschutz ----------
def li(items):
    return "<ul>" + "".join(f"<li><strong>{a}:</strong> {b}</li>" for a, b in items) + "</ul>"

MAIL = '<a data-lp-email data-lp-text href="mailto:contact@lebenplus.ch">contact@lebenplus.ch</a>'
ds = f"""    <article class="prose">
      <h1>Datenschutzrichtlinie</h1>
      <p>Ihre Privatsphäre ist LebenPlus wichtig. Diese Datenschutzrichtlinie erläutert, wie wir Ihre persönlichen Daten sammeln, verwenden und schützen.</p>
      <p>Durch die Nutzung unserer Website und Dienste stimmen Sie der Erfassung und Verwendung von Informationen gemäß dieser Richtlinie zu.</p>
      <h2>1. Informationen, die wir sammeln</h2>
      <p>Wir können die folgenden Arten von persönlichen Daten sammeln:</p>
      {li([("Kontaktinformationen", "Name, E-Mail-Adresse, Telefonnummer und Postanschrift."), ("Demografische Informationen", "Alter, Geschlecht, Standort und Spracheinstellungen."), ("Nutzungsdaten", "Informationen darüber, wie Sie unsere Website nutzen, einschließlich besuchter Seiten, auf Seiten verbrachter Zeit und angeklickter Links."), ("Geräteinformationen", "Informationen über das Gerät, mit dem Sie auf unsere Website zugreifen, einschließlich IP-Adresse, Browsertyp und Betriebssystem."), ("Partnerinformationen", "Wenn Sie Partner werden, erfassen wir geschäftsbezogene Informationen wie Firmenname, Website und angebotene Dienstleistungen.")])}
      <h2>2. Wie wir Informationen sammeln</h2>
      <p>Wir sammeln Informationen auf folgende Weise:</p>
      {li([("Direkt von Ihnen", "Wenn Sie Formulare auf unserer Website ausfüllen, unseren Newsletter abonnieren oder uns direkt kontaktieren."), ("Automatisch", "Durch Cookies und ähnliche Tracking-Technologien, wenn Sie unsere Website besuchen."), ("Von Dritten", "Von Partnern oder Dienstleistern, die uns bei der Bereitstellung unserer Dienste unterstützen.")])}
      <h2>3. Wie wir Ihre Informationen verwenden</h2>
      <p>Wir verwenden Ihre persönlichen Daten für die folgenden Zwecke:</p>
      {li([("Zur Bereitstellung von Diensten", "Um die von Ihnen angeforderten Dienste bereitzustellen, z. B. den Zugriff auf unseren Podcast und unsere Community."), ("Um mit Ihnen zu kommunizieren", "Um auf Ihre Anfragen zu antworten, Ihnen Updates zu senden und Kundensupport zu leisten."), ("Um unsere Website zu verbessern", "Um die Nutzung der Website zu analysieren und die Benutzererfahrung zu verbessern."), ("Um Ihre Erfahrung zu personalisieren", "Um Inhalte und Empfehlungen auf Ihre Interessen zuzuschneiden."), ("Für Marketingzwecke", "Um Ihnen mit Ihrer Zustimmung Werbematerialien und Informationen über unsere Dienstleistungen zuzusenden."), ("Zur Verwaltung von Partnerschaften", "Um unsere Partnerschaften mit Dienstleistern zu verwalten.")])}
      <h2>4. Weitergabe Ihrer Informationen</h2>
      <p>Wir können Ihre persönlichen Daten an die folgenden Parteien weitergeben:</p>
      {li([("Dienstleister", "Drittunternehmen, die in unserem Namen Dienstleistungen erbringen, wie z. B. Hosting, E-Mail-Marketing und Analysen."), ("Partner", "Wenn Sie Mitglied unserer Community sind, können wir Ihre Informationen an unsere Partner weitergeben, um Sie mit relevanten Diensten zu verbinden."), ("Behörden", "Wenn dies gesetzlich vorgeschrieben ist, können wir Ihre Informationen offenlegen, um gesetzlichen Verpflichtungen nachzukommen.")])}
      <h2>5. Cookies</h2>
      <p>Unsere Website verwendet Cookies, um Ihr Surferlebnis zu verbessern. Cookies sind kleine Textdateien, die auf Ihrem Gerät gespeichert werden. Sie können die Verwendung von Cookies über Ihre Browsereinstellungen steuern. Das Deaktivieren von Cookies kann jedoch die Funktionalität unserer Website beeinträchtigen.</p>
      <h2>6. Datensicherheit</h2>
      <p>Wir ergreifen angemessene Maßnahmen, um Ihre persönlichen Daten vor unbefugtem Zugriff, Verwendung oder Offenlegung zu schützen. Diese Maßnahmen umfassen:</p>
      <ul><li>Verwendung von Verschlüsselung zum Schutz sensibler Daten.</li><li>Implementierung von Zugriffskontrollen, um einzuschränken, wer auf Ihre Informationen zugreifen kann.</li><li>Regelmäßige Überwachung unserer Systeme auf Sicherheitslücken.</li></ul>
      <h2>7. Datenspeicherung</h2>
      <p>Wir speichern Ihre persönlichen Daten so lange, wie es zur Erfüllung der in dieser Datenschutzrichtlinie beschriebenen Zwecke erforderlich ist, es sei denn, eine längere Aufbewahrungsfrist ist gesetzlich vorgeschrieben oder zulässig.</p>
      <h2>8. Ihre Rechte</h2>
      <p>Sie haben die folgenden Rechte in Bezug auf Ihre persönlichen Daten:</p>
      {li([("Zugriff", "Sie haben das Recht, auf die persönlichen Daten zuzugreifen, die wir über Sie gespeichert haben."), ("Berichtigung", "Sie haben das Recht, unrichtige oder unvollständige Informationen zu korrigieren."), ("Löschung", "Sie haben das Recht, die Löschung Ihrer persönlichen Daten zu verlangen."), ("Widerspruch", "Sie haben das Recht, der Verarbeitung Ihrer persönlichen Daten zu widersprechen."), ("Einschränkung", "Sie haben das Recht, die Verarbeitung Ihrer persönlichen Daten einzuschränken."), ("Übertragbarkeit", "Sie haben das Recht, Ihre persönlichen Daten in einem übertragbaren Format zu erhalten.")])}
      <p>Um diese Rechte auszuüben, kontaktieren Sie uns bitte unter {MAIL}.</p>
      <h2>9. Änderungen an dieser Datenschutzrichtlinie</h2>
      <p>Wir können diese Datenschutzrichtlinie von Zeit zu Zeit aktualisieren. Wir werden Sie über alle Änderungen informieren, indem wir die neue Richtlinie auf unserer Website veröffentlichen. Es wird empfohlen, diese Datenschutzrichtlinie regelmäßig auf Änderungen zu überprüfen.</p>
      <h2>10. Kontaktinformationen</h2>
      <p>Wenn Sie Fragen zu dieser Datenschutzrichtlinie haben, kontaktieren Sie uns bitte unter {MAIL}.</p>
    </article>"""
page("datenschutzrichtlinie/", "Datenschutzrichtlinie", ds, desc="Datenschutzrichtlinie von LebenPlus.")

# ---------- Blog ----------
CAL = icon("fa-calendar")
for p in POSTS:
    others = [q for q in POSTS if q is not p][:3] if False else POSTS[:3]
    cards = "\n".join(f"""        <article class="card">
          <a href="{{R}}{q['slug']}/"><img src="{{R}}assets/img/{q['img']}" alt="" width="1280" height="720" loading="lazy"></a>
          <span class="cat">{q['cat']}</span>
          <h3><a href="{{R}}{q['slug']}/">{html.escape(q['title'])}</a></h3>
          <p>{html.escape(q['excerpt'])}</p>
          <a class="more" href="{{R}}{q['slug']}/">Weiterlesen ›</a>
        </article>""" for q in [q for q in POSTS if q is not p])
    body = f"""    <header class="post-head">
      <nav class="breadcrumb" aria-label="Brotkrumen"><a href="{{R}}">Home</a><span aria-hidden="true">›</span><span>{p['cat']}</span><span aria-hidden="true">›</span><span>{html.escape(p['title'])}</span></nav>
      <h1>{html.escape(p['title'])}</h1>
      <p class="post-date">{CAL}<time datetime="2025-10-02">2. Oktober 2025</time></p>
    </header>
    <div class="post-img"><img src="{{R}}assets/img/{p['img']}" alt="" width="1280" height="720"></div>
    <article class="post-body">
      {''.join(f'<p>{x}</p>' for x in p['body'])}
    </article>
    <section class="container">
      <div class="newsletter">
        <h2>Newsletter abonnieren</h2>
        <p>Bleiben Sie mit unseren neuesten Beiträgen auf dem Laufenden. Kein Spam, versprochen.</p>
        <form novalidate>
          <label class="sr-only" for="nl-email">E-Mail</label>
          <input id="nl-email" type="email" name="email" placeholder="Ihre E-Mail-Adresse" required autocomplete="email">
          <button class="btn" type="submit">Anmelden</button>
          <p class="form-status" role="status" aria-live="polite"></p>
        </form>
        <small>Mit der Anmeldung stimmen Sie unseren <a href="{{R}}datenschutzrichtlinie/">Datenschutzbestimmungen</a> zu.</small>
      </div>
    </section>
    <section class="container related">
      <h2>Weitere Beiträge</h2>
      <div class="cards">
{cards}
      </div>
    </section>"""
    page(p["slug"] + "/", p["title"], body, desc=p["excerpt"], og_img="assets/img/" + p["img"])

# ---------- 404 ----------
nf = """    <section class="container page-head center" style="padding:120px 24px">
      <h1>Seite nicht gefunden</h1>
      <p style="margin:0 auto 30px">Diese Seite gibt es nicht (mehr).</p>
      <a class="btn" href="/">Zur Startseite</a>
    </section>"""
page("404tmp/", "Seite nicht gefunden", nf)
src = open(os.path.join(OUT, "404tmp/index.html")).read().replace('href="../', 'href="/').replace('src="../', 'src="/')
src = "\n".join(l for l in src.split("\n") if "/404tmp/" not in l)  # keine Canonical/og:url auf eine nicht existierende Seite
open(os.path.join(OUT, "404.html"), "w").write(src.replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n  <meta name="theme-color"'))
os.remove(os.path.join(OUT, "404tmp/index.html")); os.rmdir(os.path.join(OUT, "404tmp"))

# ---------- robots + sitemap ----------
urls = ["", "uber-uns/", "partnerschaft/", "kontakt/", "datenschutzrichtlinie/"] + [p["slug"] + "/" for p in POSTS]
open(os.path.join(OUT, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("ok", len(urls), "Seiten")
