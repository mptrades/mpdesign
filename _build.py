"""Builds every page of braxdesign.de from one template.  Run: python3 _build.py
(Files starting with "_" are not published by GitHub Pages.)"""
import re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
V = '13'  # bump to bust browser caches after CSS/JS changes

LI = 'https://www.linkedin.com/in/max-p%C3%B6rtner'
IG = 'https://www.instagram.com/_braxart_/'
LI_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5.1c0-1.22-.02-2.78-1.7-2.78-1.7 0-1.96 1.33-1.96 2.7V21h-4z"/></svg>'
IG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="6.5" r="1.3" fill="currentColor"/></svg>'
MNAV = [('projekte.html', 'Projekte', 'nuvalu, UniCockpit, Knowy', 'img/inneryield.jpg'), ('index.html#kunst', 'Kunst', 'Braxart · Pop Art & Graffiti', 'img/a-red.jpg'), ('ueber.html', 'Über mich', 'Wer hinter brax design steckt', 'img/max.jpg'), ('kontakt.html', 'Kontakt', 'Projekt oder Auftragsarbeit', 'img/logo-mark.webp')]

NAV = [('projekte.html', 'Projekte'), ('index.html#kunst', 'Kunst'), ('ueber.html', 'Über mich'), ('kontakt.html', 'Kontakt')]

def page(file, title, desc, body, intro=''):
    mlinks = ''.join(f'<li style="--d:{i}"><a href="{h}"><img src="{im}" alt="" width="44" height="44"><span><b>{t}</b><small>{d}</small></span></a></li>' for i, (h, t, d, im) in enumerate(MNAV, 1))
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
<meta name="theme-color" content="#eeede8">
<link rel="icon" href="favicon.ico?v={V}" sizes="any">
<link rel="icon" type="image/png" href="img/favicon.png?v={V}">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" href="fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css?v={V}">
<script>if(sessionStorage.bx)document.documentElement.classList.add('seen');sessionStorage.bx=1</script>
</head>
<body>
{intro}<header class="nav">
  <a class="logo" href="index.html" aria-label="brax design – Startseite"><img src="img/logo.png" alt="brax design" width="582" height="140"></a>
  <nav aria-label="Hauptmenü"><ul>{links}</ul></nav>
  <button class="burger" aria-label="Menü öffnen" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button>
</header>
<div class="mnav" id="mnav">
  <button class="mnav-bg" aria-label="Menü schließen" tabindex="-1"></button>
  <nav class="mnav-card" aria-label="Menü">
    <ul>{mlinks}</ul>
    <div class="mnav-row" style="--d:5"><a href="https://braxart23.com" target="_blank" rel="noopener">braxart23.com</a><a href="mailto:mpoertner06@gmail.com">E-Mail</a><a class="sq li" href="{LI}" target="_blank" rel="noopener" aria-label="Max Pörtner auf LinkedIn">{LI_SVG}</a><a class="sq ig" href="{IG}" target="_blank" rel="noopener" aria-label="Braxart auf Instagram">{IG_SVG}</a></div>
    <a class="mnav-cta" href="kontakt.html" style="--d:6">Projekt anfragen →</a>
  </nav>
</div>
<main>
{body}
</main>
<div class="foot-wrap" data-p="end"><footer>
  <div class="foot-top wrap mono"><span>(Kontakt)</span><span>Kriftel bei Frankfurt</span></div>
  <div class="foot-main wrap">
    <p class="foot-h">Lass uns etwas<br><span>zusammen bauen.</span></p>
    <a class="foot-btn" href="kontakt.html"><span>Schreib<br>mir →</span></a>
  </div>
  <div class="foot-word" aria-hidden="true">brax design</div>
  <div class="copy"><div><b class="mono">Kontakt</b><a href="mailto:mpoertner06@gmail.com">mpoertner06@gmail.com</a><a href="kontakt.html">Kontaktformular</a></div><div><b class="mono">Seiten</b><a href="projekte.html">Projekte</a><a href="ueber.html">Über mich</a><a href="index.html#kunst">Kunst</a></div><div><b class="mono">Social</b><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a><a href="{IG}" target="_blank" rel="noopener">Instagram</a></div><div><b class="mono">Rechtliches</b><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a><a href="agb.html">AGB</a></div><p class="mono">© 2026 Max Pörtner</p></div>
</footer></div>
<script src="main.js?v={V}" defer></script>
</body>
</html>
'''

def head(label, title, lead, side=''):
    return f'''<header class="ph wrap">
  <p class="mono fade">({label})</p>
  <h1 class="giant"><span class="ln"><span>{title}</span></span></h1>
  <div class="ph-row fade"><p class="lead">{lead}</p>{side}</div>
</header>'''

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

CARDS = '\n'.join(f'''<a class="card" href="{url}" target="_blank" rel="noopener">
  <div class="card-img"><img src="{img}" alt="{name}" loading="lazy"></div>
  <div class="card-meta"><h3>{name}</h3><span class="mono mute">0{i} — {cat}</span></div>
  <p>{txt.split(':')[0].split(' – ')[0]}.</p>
</a>''' for i, (name, cat, url, img, txt, tags) in enumerate(PROJECTS, 1))

HOME = f'''<section class="hero" data-p="top">
  <div class="hero-top wrap mono fade"><span>Max Pörtner — brax design</span><span>Kriftel, DE · <span id="clock">--:--</span></span></div>
  <div class="hero-mid wrap">
    <div class="hero-txt fade"><p class="hero-lead">Ich entwickle Software, male Bilder und gestalte Websites. brax design ist das Dach darüber.</p><p class="mono mute">Software · Kunst · Web</p></div>
    <div class="b3d" aria-hidden="true"><div class="b3d-tilt"><div class="b3d-obj"><img src="img/logo-mark.webp" alt="" width="681" height="587"></div></div><div class="b3d-shadow"></div></div>
  </div>
  <h1 class="giant" aria-label="Max Pörtner"><span class="ln"><span>Max Pörtner</span></span></h1>
</section>

<section class="strip" data-p aria-hidden="true"><div class="strip-row"><img src="img/inneryield.jpg" alt="" loading="lazy"><img src="img/a-marilyn.jpg" alt="" loading="lazy"><img src="img/unicockpit-banner.jpg" alt="" loading="lazy"><img src="img/a-money.jpg" alt="" loading="lazy"><img src="img/knowy.jpg" alt="" loading="lazy"><img src="img/a-watch.jpg" alt="" loading="lazy"><img src="img/braxart.jpg" alt="" loading="lazy"><img src="img/a-lv.jpg" alt="" loading="lazy"></div><div class="strip-row"><img src="img/a-anton.jpg" alt="" loading="lazy"><img src="img/unicockpit.jpg" alt="" loading="lazy"><img src="img/a-grin.jpg" alt="" loading="lazy"><img src="img/a-blue.jpg" alt="" loading="lazy"><img src="img/art-graffiti.jpg" alt="" loading="lazy"><img src="img/art-portrait.jpg" alt="" loading="lazy"><img src="img/a-fabulous.jpg" alt="" loading="lazy"><img src="img/art-dagobert.jpg" alt="" loading="lazy"></div></section>

<section class="statement wrap" data-p>
  <p class="mono mute">(Über mich)</p>
  <p class="words">Ich baue eigene Produkte – am liebsten Dinge, die man benutzen, anfassen oder an die Wand hängen kann.</p>
</section>

<section class="hscroll" id="arbeiten" data-p="pin" style="--n:4">
  <div class="pin">
    <div class="hs-head wrap"><h2>Ausgewählte<br><span class="mute">Arbeiten</span></h2><span class="mono">(04)</span></div>
    <div class="track">
      {CARDS}
      <a class="card card-end" href="projekte.html"><span>Alle<br>Projekte →</span></a>
    </div>
    <div class="hs-bar"><i></i></div>
  </div>
</section>

<section class="art" id="kunst" data-p>
  <div class="art-word" aria-hidden="true">Braxart · Braxart</div>
  <div class="wrap art-grid">
    <div class="art-txt">
      <p class="mono" style="color:var(--mint)">(Kunst)</p>
      <h2>Pop Art und Graffiti <span style="color:#7d807a">auf Leinwand.</span></h2>
      <p>Großformatige Bilder unter dem Namen Braxart – verkauft, ausgestellt und auf Anfrage als Auftragsarbeit.</p>
      <a class="pill" href="https://braxart23.com" target="_blank" rel="noopener">braxart23.com ↗</a>
    </div>
    <figure data-tilt class="a1" style="--s:-80px"><img src="img/a-room.jpg" alt="Braxart-Gemälde im Wohnraum" loading="lazy"></figure>
    <figure data-tilt class="a2" style="--s:60px"><img src="img/a-vogue.jpg" alt="Pop-Art-Gemälde mit Freiheitsstatue" loading="lazy"></figure>
    <figure data-tilt class="a3" style="--s:-140px"><img src="img/a-red.jpg" alt="Pop-Art-Gemälde in Rot" loading="lazy"></figure>
  </div>
</section>

<section class="sec wrap">
  <div class="sec-top"><h2 class="rv">Was ich<br><span class="mute">mache.</span></h2><p class="mono mute rv d1">(03 Disziplinen)</p></div>
  <div class="rows">
    <div class="row rv"><span class="mono">01</span><h3>Software & Apps</h3><p>Produkte von der Idee bis zum Release – mit Next.js, React und TypeScript, KI-gestützten Workflows und einem Auge für Details.</p></div>
    <div class="row rv"><span class="mono">02</span><h3>Kunst</h3><p>Großformatige Pop Art und Graffiti unter dem Namen Braxart – verkauft, ausgestellt und auf Anfrage als Auftragsarbeit.</p></div>
    <div class="row rv"><span class="mono">03</span><h3>Web & Design</h3><p>Websites, Markenauftritte und UX/UI – ruhig, schnell und so gestaltet, dass sie zur Sache passen.</p></div>
  </div>
</section>

<section class="grow" data-p>
  <div class="grow-img"><img src="img/skyline.jpg" alt="Frankfurter Skyline im Abendlicht" loading="lazy"></div>
  <div class="grow-txt wrap"><h2 class="rv">Zwischen Code, Leinwand <span class="mute">und Finanzmarkt.</span></h2>
    <div class="rv d1"><p class="lead" style="margin-bottom:28px">Studium, Beratung und ein Faible für Märkte – aus dem Raum Frankfurt.</p><a class="pill" href="ueber.html">Mehr über mich →</a></div></div>
</section>'''

CONCEPTS = [('KÓKKOS', 'Café & Meze, Hofheim', 'https://mptrades.github.io/kokkos/'),
            ('Kizushi', 'Asian Fusion, Hofheim', 'https://mptrades.github.io/shushi/'),
            ('Vibez', 'Lounge, Kriftel', 'https://mptrades.github.io/vibez/')]

PJ = '\n'.join(f'''<article class="pj">
  <a class="clip" data-tilt href="{url}" target="_blank" rel="noopener"><img src="{img}" alt="{name}" loading="lazy"></a>
  <div class="pj-txt rv"><p class="mono mute">0{i} — {cat}</p><h2>{name}</h2><p>{txt}</p>
    <div class="tags">{''.join(f'<span>{t}</span>' for t in tags)}</div>
    <a class="pill" href="{url}" target="_blank" rel="noopener">{url.split('//')[1]} ↗</a></div>
</article>''' for i, (name, cat, url, img, txt, tags) in enumerate(PROJECTS, 1))

PROJ_PAGE = head('Projekte', 'Arbeiten', 'Eigene Produkte, eigene Kunst und Website-Entwürfe für Betriebe aus der Region.', '<span class="mono">(04 + 03)</span>') + f'''
<section class="wrap">{PJ}</section>
<section class="sec wrap">
  <div class="sec-top"><h2 class="rv">Web-Entwürfe für<br><span class="mute">lokale Betriebe.</span></h2><p class="lead rv d1">Konzepte, mit denen ich Gestaltung und Umsetzung für echte Branchen durchgespielt habe.</p></div>
  <div class="rows">{''.join(f'<a class="row rv" href="{u}" target="_blank" rel="noopener"><span class="mono">0{i}</span><h3>{n}</h3><p class="mono">{d} ↗</p></a>' for i, (n, d, u) in enumerate(CONCEPTS, 1))}</div>
</section>'''

ABOUT = head('Über mich', 'Hi, ich bin Max', 'Entwickler, Maler und Webdesigner aus dem Raum Frankfurt.') + f'''
<section class="statement wrap me-row" data-p style="padding-top:40px">
  <div class="me rv"><img src="img/max.jpg" alt="Max Pörtner" width="640" height="640"></div>
  <p class="words">Ich baue Produkte, die ich selbst gern benutzen würde. Wenn ich nicht code, male ich. Und dazwischen schaue ich auf die Märkte.</p>
</section>
<section class="grow" data-p><div class="grow-img"><img src="img/skyline.jpg" alt="Frankfurter Skyline" loading="lazy"></div></section>
<section class="wrap" style="padding-bottom:clamp(90px,12vw,170px)">
  <div class="sec-top"><h2 class="rv">Womit ich<br><span class="mute">arbeite.</span></h2></div>
  <div class="cols">
    <div class="rv"><span class="mono mute">01</span><h3>Software</h3><p>Next.js, React, TypeScript, UX/UI-Design und App-Store-Releases.</p></div>
    <div class="rv d1"><span class="mono mute">02</span><h3>KI-Workflows</h3><p>Claude und weitere KI-Werkzeuge gezielt für Konzeption, Entwicklung und Umsetzung.</p></div>
    <div class="rv d2"><span class="mono mute">03</span><h3>Design</h3><p>Websites, Markenauftritte und UX/UI – ruhig, schnell und passend zur Sache.</p></div>
    <div class="rv d3"><span class="mono mute">04</span><h3>Kunst</h3><p>Pop Art und Graffiti auf Leinwand unter dem Namen Braxart.</p></div>
  </div>
</section>'''

CONTACT = head('Kontakt', 'Schreib mir', 'Eine Idee, ein Projekt, ein Bild als Auftragsarbeit oder einfach Hallo – ich antworte meist innerhalb eines Tages.') + '''
<section class="wrap contact">
  <div class="rv">
    <p class="mono mute">(E-Mail)</p>
    <a class="big-mail" href="mailto:mpoertner06@gmail.com">mpoertner06@gmail.com</a>
    <div class="info mono"><div><span class="mute">Ort</span><span>Kriftel bei Frankfurt</span></div><div><span class="mute">Kunst</span><a class="link" href="https://braxart23.com" target="_blank" rel="noopener">braxart23.com</a></div><div><span class="mute">LinkedIn</span><a class="link" href="'+LI+'" target="_blank" rel="noopener">Max Pörtner</a></div><div><span class="mute">Instagram</span><a class="link" href="'+IG+'" target="_blank" rel="noopener">@_braxart_</a></div></div>
  </div>
  <form id="contact-form" class="form-card rv d1" action="https://formspree.io/f/mrerobrq" method="POST">
    <h2>Erzähl mir von <span style="color:var(--mint)">deiner Idee.</span></h2>
    <div class="two"><label>Name<input name="name" autocomplete="name" placeholder="Dein Name" required></label>
    <label>E-Mail<input name="email" type="email" autocomplete="email" placeholder="du@beispiel.de" required></label></div>
    <label>Nachricht<textarea name="message" placeholder="Worum geht es?" required></textarea></label>
    <input type="hidden" name="_subject" value="Neue Nachricht über braxdesign.de">
    <label class="check"><input type="checkbox" required><span>Ich habe die <a class="link" href="datenschutz.html">Datenschutzerklärung</a> gelesen und bin einverstanden, dass meine Angaben zur Beantwortung verarbeitet werden.</span></label>
    <button type="submit">Nachricht senden →</button>
    <p class="form-msg" aria-live="polite"></p>
  </form>
</section>'''

def legal_body(f, title):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<div class="lp2">(.*?)<div style="margin-top:3\.5rem">', s, re.S)
    inner = m.group(1) if m else re.search(r'<div class="legal">(.*?)</div>\s*</main>', s, re.S).group(1)
    inner = inner.replace('MPDesign', 'brax design').replace('style="color:#1d1d1f;font-weight:500"', '')
    return f'<header class="ph wrap"><p class="mono">(Rechtliches)</p><h1 class="giant" style="font-size:clamp(64px,11vw,180px)"><span class="ln"><span>{title}</span></span></h1></header>\n<div class="legal">{inner}</div>'

def redirect(to):
    return f'<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={to}"><link rel="canonical" href="https://braxdesign.de/{to}"><a href="{to}">Weiter</a>\n'

legal = {f: legal_body(f, t) for f, t in [('impressum.html', 'Impressum'), ('datenschutz.html', 'Datenschutz'), ('agb.html', 'AGB')]}
D = 'Max Pörtner – Softwareentwickler, Künstler und Webdesigner aus Kriftel bei Frankfurt. Projekte: nuvalu, UniCockpit, Knowy und Braxart.'
out = {
  'index.html': page('index.html', 'brax design – Max Pörtner', D, HOME, '<div class="intro" aria-hidden="true"><div class="intro-in"><img class="i-mark" src="img/logo-mark.webp" alt=""><img class="i-word" src="img/wordmark.png" alt=""></div></div>\n'),
  'projekte.html': page('projekte.html', 'Projekte – brax design', 'nuvalu, UniCockpit, Knowy, Braxart und Website-Entwürfe von Max Pörtner.', PROJ_PAGE),
  'ueber.html': page('ueber.html', 'Über mich – brax design', 'Wer hinter brax design steckt: Max Pörtner, Entwickler, Maler und Webdesigner.', ABOUT),
  'kontakt.html': page('kontakt.html', 'Kontakt – brax design', 'Schreib Max Pörtner – für Projekte, Auftragsarbeiten oder einfach Hallo.', CONTACT),
  'impressum.html': page('impressum.html', 'Impressum – brax design', 'Impressum von braxdesign.de', legal['impressum.html']),
  'datenschutz.html': page('datenschutz.html', 'Datenschutz – brax design', 'Datenschutzerklärung von braxdesign.de', legal['datenschutz.html']),
  'agb.html': page('agb.html', 'AGB – brax design', 'Allgemeine Geschäftsbedingungen von brax design', legal['agb.html']),
  'portfolio.html': redirect('projekte.html'), 'leistungen.html': redirect('projekte.html'), 'preise.html': redirect('kontakt.html'),
}
for f, html in out.items():
    open(f, 'w', encoding='utf-8').write(html)
print('built', len(out), 'pages')
