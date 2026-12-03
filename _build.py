"""Builds every page of braxdesign.de from one template.  Run: python3 _build.py
(Files starting with "_" are not published by GitHub Pages.)"""
import re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
V = '6'  # bump to bust browser caches after CSS/JS changes

NAV = [('projekte.html', 'Projekte'), ('index.html#kunst', 'Kunst'), ('ueber.html', 'Über mich'), ('kontakt.html', 'Kontakt')]

def page(file, title, desc, body):
    links = ''.join(f'<li><a href="{h}"{" aria-current=page" if h == file else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://braxdesign.de/img/og.jpg">
<meta name="theme-color" content="#fbfaf7">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/favicon.png">
<link rel="stylesheet" href="style.css?v={V}">
</head>
<body>
<header class="nav"><div class="wrap">
  <a class="logo" href="index.html" aria-label="brax design – Startseite"><img src="img/logo.png" alt="brax design" width="692" height="174"></a>
  <nav aria-label="Hauptmenü"><ul>{links}</ul></nav>
  <button class="burger" aria-label="Menü" aria-expanded="false"><span></span><span></span></button>
</div></header>
<main>
{body}
</main>
<footer>
  <div class="wrap">
    <p class="big rv">Lass uns etwas<br><em>bauen.</em></p>
    <a class="mail rv d1" href="mailto:mpoertner06@gmail.com">mpoertner06@gmail.com ↗</a>
    <div class="foot-grid">
      <div><img class="foot-logo" src="img/logo.png" alt="brax design" width="692" height="174"><p>Software, Kunst und Web von Max Pörtner – aus Kriftel bei Frankfurt.</p></div>
      <div><b>Seiten</b><a href="projekte.html">Projekte</a><a href="ueber.html">Über mich</a><a href="kontakt.html">Kontakt</a></div>
      <div><b>Projekte</b><a href="https://inneryield.de" target="_blank" rel="noopener">nuvalu</a><a href="https://unicockpit.de" target="_blank" rel="noopener">UniCockpit</a><a href="https://knowy.cc" target="_blank" rel="noopener">Knowy</a><a href="https://braxart23.com" target="_blank" rel="noopener">Braxart</a></div>
      <div><b>Rechtliches</b><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a><a href="agb.html">AGB</a></div>
    </div>
    <div class="copy"><span>© 2026 brax design · Max Pörtner</span><span>Gestaltet und entwickelt in Kriftel.</span></div>
  </div>
</footer>
<script src="main.js?v={V}" defer></script>
</body>
</html>
'''

PROJECTS = [
  ('nuvalu', 'Fintech · B2B-Software', 'https://inneryield.de', 'img/inneryield.jpg',
   'Werte-Matching für Banken und Broker: Anleger sehen, welche Unternehmen zu ihren Überzeugungen passen. Konzept, Design und Deployment – von der Idee bis zur laufenden Software.',
   ['Next.js', 'React', 'TypeScript', 'Produktdesign']),
  ('UniCockpit', 'App · iPhone, iPad & Mac', 'https://unicockpit.de', 'img/unicockpit-banner.jpg',
   'Ein Dashboard für den Studienalltag: Stundenplan, Fristen, Noten und ECTS an einem Ort. Live im App Store – mit eigenem UX/UI, Feature-Konzept und Marketing.',
   ['App Store', 'UX/UI', 'Marketing']),
  ('Knowy', 'App · Lernplattform', 'https://knowy.cc', 'img/knowy.jpg',
   'Scroll dich schlauer: ein Wissensfeed mit kurzen, geprüften Karten zu Geschichte, Finanzen, Psychologie und mehr – mit KI-Funktionen und eigenem Maskottchen.',
   ['KI', 'Konzept', 'Brand']),
  ('Braxart', 'Kunst · Pop Art & Graffiti', 'https://braxart23.com', 'img/art-madelyn.jpg',
   'Meine Bilder zwischen Pop Art und Graffiti – verkauft und in Ausstellungen gezeigt. Die Website dazu: Galerie, Auftragsarbeiten und Anfragen.',
   ['Malerei', 'Ausstellungen', 'Website']),
]

def proj_rows(items):
    return '\n'.join(f'''<a class="proj" href="{url}" target="_blank" rel="noopener">
  <div class="proj-img"><img src="{img}" alt="{name}" loading="lazy"></div>
  <div><span class="proj-num">0{i}</span><h3>{name}</h3><p class="muted" style="margin-bottom:14px">{cat}</p><p>{txt}</p>
  <div class="tags">{''.join(f'<span>{t}</span>' for t in tags)}</div><span class="more">{url.split('//')[1]} <span class="arr">↗</span></span></div>
</a>''' for i, (name, cat, url, img, txt, tags) in enumerate(items, 1))

HOME = f'''<section class="hero">
  <div class="hero-mark"><img src="img/logo-mark.png" alt="" width="295" height="255"></div>
  <div class="wrap">
    <div>
      <p class="eyebrow" style="margin-bottom:30px;opacity:0;animation:fade 1s .3s forwards">Max Pörtner · brax design</p>
      <h1><span class="line"><span>Ich baue <em>Software,</em></span></span><span class="line"><span>male <em>Bilder</em> und</span></span><span class="line"><span>gestalte das <em>Web.</em></span></span></h1>
    </div>
    <div class="hero-side">
      <p class="lead">brax design ist das Dach über allem, was ich entwickle und erschaffe – von Fintech-Software über Apps bis zu Kunst an der Wand.</p>
      <div><a class="btn" href="projekte.html">Projekte ansehen <span class="arr">→</span></a></div>
    </div>
  </div>
  <div class="wrap"><div class="hero-meta"><span><b>Studium</b> · Digital Business Management, HS RheinMain</span><span><b>Beruf</b> · Junior Consultant, wi3-consulting</span><span><b>Basis</b> · Kriftel bei Frankfurt</span></div></div>
</section>

<section id="projekte" style="padding-top:40px">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow rv">Ausgewählte Projekte</p><h2 class="rv d1">Vier Projekte, <em>ein Anspruch.</em></h2></div><p class="lead rv d2">Jedes Projekt habe ich selbst konzipiert, gestaltet und an den Start gebracht.</p></div>
    {proj_rows(PROJECTS)}
  </div>
</section>

<section class="dark" id="kunst">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow rv">Braxart</p><h2 class="rv d1">Kunst, die man <em>nicht scrollt.</em></h2></div>
      <div class="rv d2"><p class="lead" style="margin-bottom:28px">Pop Art und Graffiti auf Leinwand. Leistungskurs Kunst, Praktikum in einer Grafikagentur – und seitdem eigene Bilder, die verkauft und ausgestellt werden.</p><a class="btn" href="https://braxart23.com" target="_blank" rel="noopener">Zur Galerie <span class="arr">↗</span></a></div></div>
    <div class="gallery">
      <figure class="rv"><img src="img/art-madelyn.jpg" alt="Gemälde Madelyn im Wohnraum" loading="lazy"><figcaption>Madelyn</figcaption></figure>
      <figure class="rv d1 tall"><img src="img/art-dagobert.jpg" alt="Pop-Art-Gemälde Dagobert" loading="lazy"><figcaption>Braxart · Original</figcaption></figure>
      <figure class="rv d2 tall"><img src="img/art-portrait.jpg" alt="Pop-Art-Gemälde Portrait" loading="lazy"><figcaption>Braxart · Original</figcaption></figure>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow rv">Was ich mache</p><h2 class="rv d1">Drei Disziplinen, <em>ein Kopf.</em></h2></div></div>
    <div class="disc">
      <div class="rv"><span class="n">i.</span><h3>Software & Apps</h3><p>Produkte von der Idee bis zum Release – mit Next.js, React und TypeScript, KI-gestützten Workflows und einem Auge für Details.</p></div>
      <div class="rv d1"><span class="n">ii.</span><h3>Kunst</h3><p>Großformatige Pop Art und Graffiti unter dem Namen Braxart – verkauft, ausgestellt und auf Anfrage als Auftragsarbeit.</p></div>
      <div class="rv d2"><span class="n">iii.</span><h3>Web & Design</h3><p>Websites, Markenauftritte und UX/UI – ruhig, schnell und so gestaltet, dass sie zur Sache passen.</p></div>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap about">
    <div class="pic rv"><img src="img/skyline.jpg" alt="Frankfurter Skyline im Abendlicht" loading="lazy"></div>
    <div>
      <p class="eyebrow rv">Über mich</p>
      <h2 class="rv d1" style="margin-top:18px">Zwischen Code, <em>Leinwand</em> und Finanzmarkt.</h2>
      <ul class="facts rv d2"><li>Studium<span>B.A. Digital Business Management</span></li><li>Job<span>Junior Consultant, wi3-consulting</span></li><li>Seit 2022<span>Finanzmärkte & Trading</span></li></ul>
      <a class="btn rv d3" href="ueber.html">Mehr über mich <span class="arr">→</span></a>
    </div>
  </div>
</section>'''

CONCEPTS = [('KÓKKOS', 'Café & Meze, Hofheim', 'https://mptrades.github.io/kokkos/'),
            ('Fahrpraxis', 'Fahrschule, Kriftel', 'https://mptrades.github.io/fahrpraxiskriftel/'),
            ('Alpin Basis', 'Ski & Bergsport, Frankfurt', 'https://mptrades.github.io/Alpin-Basis/'),
            ('Kizushi', 'Asian Fusion, Hofheim', 'https://mptrades.github.io/shushi/'),
            ('Vibez', 'Lounge, Kriftel', 'https://mptrades.github.io/vibez/')]

PROJ_PAGE = f'''<div class="page-head"><div class="wrap"><p class="eyebrow">Projekte</p><h1>Ideen, die <em>live</em> gegangen sind.</h1><p class="lead">Eigene Produkte, eigene Kunst und Website-Entwürfe für Betriebe aus der Region.</p></div></div>
<section style="padding-top:0"><div class="wrap">{proj_rows(PROJECTS)}</div></section>
<section style="padding-top:0"><div class="wrap">
  <div class="sec-head"><div><p class="eyebrow rv">Web-Entwürfe</p><h2 class="rv d1">Websites für <em>lokale Betriebe.</em></h2></div><p class="lead rv d2">Konzepte und Entwürfe, mit denen ich Gestaltung und Umsetzung für echte Branchen durchgespielt habe.</p></div>
  <div class="small-list">{''.join(f'<a class="rv" href="{u}" target="_blank" rel="noopener"><span><b>{n}</b><small>{d}</small></span><span>↗</span></a>' for n, d, u in CONCEPTS)}</div>
</div></section>'''

ABOUT = '''<div class="page-head"><div class="wrap"><p class="eyebrow">Über mich</p><h1>Hi, ich bin <em>Max.</em></h1><p class="lead">Ich studiere Digital Business Management, arbeite als Junior Consultant und baue nebenbei Produkte, die ich selbst gern benutzen würde. Wenn ich nicht code, male ich.</p></div></div>
<section style="padding-top:0"><div class="wrap"><div class="pic rv" style="border-radius:22px;overflow:hidden;aspect-ratio:21/9"><img src="img/skyline.jpg" alt="Frankfurter Skyline" style="width:100%;height:100%;object-fit:cover"></div></div></section>
<section style="padding-top:0"><div class="wrap">
  <div class="sec-head"><div><p class="eyebrow rv">Werdegang</p><h2 class="rv d1">Bisher.</h2></div></div>
  <div class="tl">
    <div class="rv"><time>seit Okt. 2026</time><div><h3>Junior Consultant · wi3-consulting</h3><p>IT & Controlling / Marketing – Mitarbeit an Beratungsprojekten, digitalen Lösungen sowie Marketing- und IT-Konzepten.</p></div></div>
    <div class="rv"><time>2026 – 2029</time><div><h3>B.A. Digital Business Management</h3><p>Hochschule RheinMain, Wiesbaden.</p></div></div>
    <div class="rv"><time>2024 – 2026</time><div><h3>nuvalu, UniCockpit, Knowy</h3><p>Eigene Software-Produkte: Konzeption, Design, Entwicklung, Release und Marketing – von der Investmentsoftware bis zur App im App Store.</p></div></div>
    <div class="rv"><time>Abitur 2026</time><div><h3>Main-Taunus-Schule, Hofheim</h3><p>Leistungskurse Kunst und Englisch, Neigungskurs Mathematik.</p></div></div>
    <div class="rv"><time>Praktika</time><div><h3>Bieker AG · Gravhics</h3><p>Architekturbüro und Grafikdesign-Agentur – zwei Blicke darauf, wie Gestaltung im echten Auftrag funktioniert.</p></div></div>
    <div class="rv"><time>seit 2022</time><div><h3>Finanzmärkte & Trading</h3><p>Marktanalyse und eigene Handelsansätze, inklusive Prop-Trading mit bestandenen Evaluierungen und realisierten Auszahlungen.</p></div></div>
    <div class="rv"><time>laufend</time><div><h3>Braxart</h3><p>Verkauf eigener Kunstwerke und Teilnahme an Ausstellungen.</p></div></div>
  </div>
</div></section>
<section style="padding-top:0"><div class="wrap">
  <div class="sec-head"><div><p class="eyebrow rv">Werkzeuge</p><h2 class="rv d1">Womit ich <em>arbeite.</em></h2></div></div>
  <div class="cols">
    <div class="card rv"><h3>Software</h3><p>Next.js, React, TypeScript, UX/UI-Design und App-Store-Releases.</p></div>
    <div class="card rv d1"><h3>KI-Workflows</h3><p>Claude und weitere KI-Werkzeuge gezielt für Konzeption, Entwicklung und Umsetzung.</p></div>
    <div class="card rv d2"><h3>Business</h3><p>Controlling, Marketing, Marktanalyse – und der Blick fürs Unternehmerische.</p></div>
    <div class="card rv d3"><h3>Sprachen</h3><p>Deutsch (Muttersprache), Englisch (B2), Französisch (A2).</p></div>
  </div>
</div></section>'''

CONTACT = '''<div class="page-head"><div class="wrap"><p class="eyebrow">Kontakt</p><h1>Schreib <em>mir.</em></h1><p class="lead">Eine Idee, ein Projekt, ein Bild als Auftragsarbeit oder einfach Hallo – ich antworte in der Regel innerhalb eines Tages.</p></div></div>
<section style="padding-top:0"><div class="wrap contact">
  <div class="rv">
    <ul class="facts" style="margin-top:0"><li>E-Mail<span><a class="link" href="mailto:mpoertner06@gmail.com">mpoertner06@gmail.com</a></span></li><li>Ort<span>Kriftel bei Frankfurt</span></li><li>Kunst<span><a class="link" href="https://braxart23.com" target="_blank" rel="noopener">braxart23.com</a></span></li></ul>
    <div class="pic" style="border-radius:22px;overflow:hidden;aspect-ratio:4/3;margin-top:10px"><img src="img/art-graffiti.jpg" alt="Graffiti-Gemälde" loading="lazy" style="width:100%;height:100%;object-fit:cover"></div>
  </div>
  <form id="contact-form" class="rv d1" action="https://formspree.io/f/mrerobrq" method="POST">
    <label>Name<input name="name" autocomplete="name" required></label>
    <label>E-Mail<input name="email" type="email" autocomplete="email" required></label>
    <label>Nachricht<textarea name="message" required></textarea></label>
    <input type="hidden" name="_subject" value="Neue Nachricht über braxdesign.de">
    <label class="check"><input type="checkbox" required><span>Ich habe die <a class="link" href="datenschutz.html">Datenschutzerklärung</a> gelesen und bin einverstanden, dass meine Angaben zur Beantwortung verarbeitet werden.</span></label>
    <button class="btn" type="submit">Nachricht senden <span class="arr">→</span></button>
    <p class="form-msg" aria-live="polite"></p>
  </form>
</div></section>'''

def legal_body(f, eyebrow, h1):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<div class="lp2">(.*?)<div style="margin-top:3\.5rem">', s, re.S)
    inner = m.group(1) if m else re.search(r'<div class="legal">(.*?)</div>\s*</main>', s, re.S).group(1)
    inner = inner.replace('MPDesign', 'brax design').replace('style="color:#1d1d1f;font-weight:500"', '')
    return f'<div class="page-head"><div class="wrap"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1></div></div>\n<div class="legal">{inner}</div>'

def redirect(to):
    return f'<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={to}"><link rel="canonical" href="https://braxdesign.de/{to}"><a href="{to}">Weiter</a>\n'

legal = {f: legal_body(f, e, h) for f, e, h in [('impressum.html', 'Rechtliches', 'Impressum'), ('datenschutz.html', 'Rechtliches', 'Datenschutz'), ('agb.html', 'Rechtliches', 'AGB')]}
D = 'Max Pörtner – Softwareentwickler, Künstler und Webdesigner aus Kriftel bei Frankfurt. Projekte: nuvalu, UniCockpit, Knowy und Braxart.'
out = {
  'index.html': page('index.html', 'brax design – Max Pörtner', D, HOME),
  'projekte.html': page('projekte.html', 'Projekte – brax design', 'nuvalu, UniCockpit, Knowy, Braxart und Website-Entwürfe von Max Pörtner.', PROJ_PAGE),
  'ueber.html': page('ueber.html', 'Über mich – brax design', 'Werdegang, Studium und Werkzeuge von Max Pörtner.', ABOUT),
  'kontakt.html': page('kontakt.html', 'Kontakt – brax design', 'Schreib Max Pörtner – für Projekte, Auftragsarbeiten oder einfach Hallo.', CONTACT),
  'impressum.html': page('impressum.html', 'Impressum – brax design', 'Impressum von braxdesign.de', legal['impressum.html']),
  'datenschutz.html': page('datenschutz.html', 'Datenschutz – brax design', 'Datenschutzerklärung von braxdesign.de', legal['datenschutz.html']),
  'agb.html': page('agb.html', 'AGB – brax design', 'Allgemeine Geschäftsbedingungen von brax design', legal['agb.html']),
  'portfolio.html': redirect('projekte.html'), 'leistungen.html': redirect('projekte.html'), 'preise.html': redirect('kontakt.html'),
}
for f, html in out.items():
    open(f, 'w', encoding='utf-8').write(html)
print('built', len(out), 'pages')
