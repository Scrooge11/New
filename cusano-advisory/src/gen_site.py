"""Generates the Cusano Building Advisory site into ../site.
Plain HTML output, no build step needed to read or host the result.
Facts, prices and placeholders: src/content.py.  Run: python3 src/gen_site.py
"""
import os, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C
from nwdc_a11y import A11Y_CSS, A11Y_HTML, A11Y_BOOT, A11Y_JS

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
U = C.SITE_URL


def esc(s):
    return html.escape(s, quote=True)


def ph(label):
    """Visible placeholder the owner must fill. Listed by tools/launch_check.py."""
    return f'<span class="ph" data-ph="{esc(label)}">[{esc(label)}]</span>'


def fee(p):
    """'750+' renders as 'From $750'."""
    return f'From ${p[:-1]}' if p.endswith('+') else f'${p}'


def money(n):
    return f'${n:,}'


PHONE_HTML = f'<a href="tel:{C.PHONE_E164}">{C.PHONE}</a>' if C.PHONE else ph('Phone number')
PHONE_TXT = C.PHONE or None
BASE_HTML = esc(C.BASE_TOWN) + ', MA' if C.BASE_TOWN else ph('Base town') + ', MA'
HOURS_HTML = esc(C.HOURS) if C.HOURS_CONFIRMED else f'<span class="ph" data-ph="Confirm hours">[{esc(C.HOURS)}, to confirm]</span>'
MAPS_Q = (C.BASE_TOWN + ', Massachusetts') if C.BASE_TOWN else 'Massachusetts'
MAPS_URL = 'https://www.google.com/maps/search/?api=1&query=' + MAPS_Q.replace(' ', '+').replace(',', '%2C')

# ---------------------------------------------------------------- Icons (inline line icons, 24px grid)
IC = {
    'phone': '<path d="M5 3.5h3.2l1.6 4.3-2.2 1.4a11 11 0 0 0 5.2 5.2l1.4-2.2 4.3 1.6V17a2.5 2.5 0 0 1-2.7 2.5A15.5 15.5 0 0 1 2.5 6.2 2.5 2.5 0 0 1 5 3.5z"/>',
    'calendar': '<rect x="3.5" y="5" width="17" height="15" rx="1"/><path d="M3.5 9.5h17M8 3v4M16 3v4M7.5 13h3M13.5 13h3M7.5 16.5h3"/>',
    'book': '<path d="M4 4.5h6a2 2 0 0 1 2 2V20a2 2 0 0 0-2-2H4zM20 4.5h-6a2 2 0 0 0-2 2V20a2 2 0 0 1 2-2h6z"/><path d="M6.5 8.5h3M6.5 11.5h3M14.5 8.5h3"/>',
    'clipboard': '<rect x="5" y="4.5" width="14" height="16" rx="1"/><path d="M9 4.5V3h6v1.5M8.5 10h7M8.5 13.5h7M8.5 17h4"/>',
    'network': '<circle cx="12" cy="5.5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M10.8 7.7 6.3 15.8M13.2 7.7l4.5 8.1M7.5 18h9"/>',
    'bank': '<path d="M3 9.5 12 4l9 5.5M4.5 20h15M6 10.5v7M10 10.5v7M14 10.5v7M18 10.5v7M3.5 20h17"/>',
    'arrow': '<path d="M4 12h15M13 6l6 6-6 6"/>',
    'check': '<path d="m5 12.5 4.2 4.2L19 7"/>',
    'mail': '<rect x="3" y="5.5" width="18" height="13" rx="1"/><path d="m3.5 6.5 8.5 7 8.5-7"/>',
    'pin': '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'info': '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5M12 7.6v.1"/>',
    'level': '<rect x="2.5" y="8.5" width="19" height="7" rx="1"/><rect x="9.5" y="10.3" width="5" height="3.4" rx="1.7"/><path d="M12 10.3v3.4M5.5 8.5v2M18.5 8.5v2"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'close': '<path d="M6 6l12 12M18 6 6 18"/>',
    'ext': '<path d="M14 4h6v6M20 4l-9 9M18 13.5V19a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5.5"/>',
}


def icon(name, cls='', w=24):
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} viewBox="0 0 24 24" width="{w}" height="{w}" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[name]}</svg>'


ARROW = icon('arrow')
HERO_PRELOAD = '<link rel="preload" as="image" type="image/webp" href="assets/img/hero.webp" imagesrcset="assets/img/hero-960.webp 960w, assets/img/hero.webp 1536w" imagesizes="(max-width: 760px) 62vw, 100vw" fetchpriority="high">\n'


def img_preload(n):
    return f'<link rel="preload" as="image" type="image/webp" href="assets/img/{n}.webp" imagesrcset="assets/img/{n}-640.webp 640w, assets/img/{n}.webp 1200w" imagesizes="(max-width: 900px) 100vw, 50vw">\n'
CHECK = icon('check')


def eyebrow(text):
    return f'<p class="eyebrow"><span class="dim" aria-hidden="true"></span>{text}</p>'


# ---------------------------------------------------------------- Structured data
ORG = {
    "@context": "https://schema.org", "@type": "ProfessionalService", "@id": U + "/#business",
    "name": C.NAME, "url": U + "/", "email": C.EMAIL,
    "description": "Paid building advice from Don Cusano, a general contractor with more than 40 years of experience west of Boston: basement and remodel advice for homeowners; project, growth and business advice for builders and contractors.",
    "logo": U + "/assets/brand/cusano-mark.png", "image": U + "/assets/og-image.png",
    "areaServed": [{"@type": "City", "name": t[0] + ", MA"} for t in C.TOWNS],
    "founder": {"@type": "Person", "name": C.PERSON, "jobTitle": "Founder"},
    "priceRange": "$$$",
    "knowsAbout": ["General contracting", "Plastering", "Carpentry", "Electrical", "Plumbing", "Landscaping", "Snow plowing", "Basement finishing", "Remodeling", "Multi-family construction", "Construction business development"],
}
if C.PHONE_E164:
    ORG["telephone"] = C.PHONE_E164


def breadcrumb(name, path):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": U + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{U}/{path}"}]}


# ---------------------------------------------------------------- Shell
NAV = [('homeowners.html', 'Homeowners'), ('builders.html', 'Builders'), ('financing.html', 'Financing'), ('pricing.html', 'Pricing'), ('about.html', 'About'), ('faq.html', 'FAQ')]


def head(title, desc, path, lds=(), preload_hero=False, preload_img=None):
    full = title if 'Cusano' in title else f'{title} | {C.NAME}'
    assert len(full) <= 60, (full, len(full))
    assert len(desc) <= 155, (desc, len(desc))
    ld = '\n'.join(f'<script type="application/ld+json">{json.dumps(d, separators=(",", ":"))}</script>' for d in lds)
    canon = f'{U}/{path}'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(C.NAME)}">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{U}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(C.NAME)} logo">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1B2226">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/brand/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/brand/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/newsreader-display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/plex-sans-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/plex-sans-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/newsreader-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/styles.css">
{HERO_PRELOAD if preload_hero else ""}{img_preload(preload_img) if preload_img else ""}
<script>document.documentElement.classList.add('js')</script>
{A11Y_BOOT}
{ld}
<!-- Analytics: add the GA4 or Plausible snippet here once the property exists (see business/LAUNCH-CHECKLIST.md). -->
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
'''


def header(active):
    cur = ' aria-current="page"'
    links = ''.join(f'<li><a href="{h}"{cur if h == active else ""}>{t}</a></li>' for h, t in NAV)
    phone_item = f'<li class="nav-phone-item"><a class="nav-phone" href="tel:{C.PHONE_E164}">Call {C.PHONE}</a></li>' if C.PHONE else ''
    phone_item += '<li class="nav-cta-item"><a class="btn btn-p" href="contact.html">Book a free fit call</a></li>'
    return f'''<header class="site-header" id="top">
  <div class="utility"><div class="wrap">
    <p>Advice for homeowners, builders and contractors <span class="sep">|</span> {esc(C.AREA_LINE)} &amp; surrounding towns</p>
    <p>{HOURS_HTML} <span class="sep">|</span> {PHONE_HTML}</p>
  </div></div>
  <div class="wrap nav-bar">
    <a class="brand" href="index.html" aria-label="{esc(C.NAME)}, home">
      <img class="logo-full" src="assets/brand/cusano-logo-horizontal.svg" alt="{esc(C.NAME)}" width="257" height="44">
      <img class="logo-compact" src="assets/brand/cusano-wordmark.svg" alt="{esc(C.NAME)}" width="126" height="30">
    </a>
    <nav class="primary-nav" id="primary-nav" aria-label="Main">
      <ul>{links}{phone_item}</ul>
    </nav>
    <a class="btn btn-p header-cta" href="contact.html"><span class="cta-long">Book a fit call</span><span class="cta-short">Book a call</span></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Menu">{icon('menu', 'i-open')}{icon('close', 'i-close')}</button>
  </div>
</header>
<main id="main">
'''


def footer():
    svc_links = '<li><a href="homeowners.html">Basements &amp; remodels</a></li><li><a href="builders.html">Builders &amp; contractors</a></li><li><a href="builders.html#growth">Business growth</a></li><li><a href="financing.html">Construction loans</a></li><li><a href="pricing.html">Pricing</a></li>'
    return f'''</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <img class="flogo" src="assets/brand/cusano-logo-horizontal-white.svg" alt="{esc(C.NAME)}" width="246" height="42" loading="lazy">
        <p>Paid advice from a general contractor with more than forty years building in Waltham, Belmont, Westford and the towns around them.</p>
        <p class="small">{C.DISCLAIMER}</p>
      </div>
      <div>
        <p class="foot-h">How Don helps</p>
        <ul>{svc_links}</ul>
      </div>
      <div>
        <p class="foot-h">Company</p>
        <ul>
          <li><a href="about.html">About Don</a></li>
          <li><a href="faq.html">FAQ</a></li>
          <li><a href="contact.html">Book a fit call</a></li>
        </ul>
      </div>
      <div>
        <p class="foot-h">Contact</p>
        <ul>
          <li><a class="inline" href="mailto:{C.EMAIL}">{C.EMAIL.replace("@", "@<wbr>").replace(".com", "<wbr>.com")}</a></li>
          <li>{PHONE_HTML}</li>
          <li><a class="inline" href="{MAPS_URL}" target="_blank" rel="noopener">Based in {BASE_HTML}</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-bottom">
      <p>&copy; <span data-year>2026</span> {esc(C.NAME)}. All rights reserved.</p>
      <div class="foot-legal"><a href="privacy.html">Privacy</a><a href="terms.html">Terms of service</a></div>
      <div class="nwdc-credit">
        <a href="https://www.nextwavedigitalconsulting.com" target="_blank" rel="noopener">
          <picture><source srcset="assets/nwdc/nwdc-wave-mark.webp" type="image/webp"><img src="assets/nwdc/nwdc-wave-mark.png" alt="" width="38" height="26" loading="lazy" decoding="async"></picture>
          <span>Site Designed By: Next Wave Digital Consulting</span>
        </a>
      </div>
    </div>
  </div>
</footer>
{A11Y_HTML}
<script src="js/main.js" defer></script>
{A11Y_JS}
</body>
</html>
'''


def page_hero(crumb, h1, lede, eyebrow_txt=None):
    eb = eyebrow(eyebrow_txt) if eyebrow_txt else ''
    return f'''<section class="page-hero rv"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li aria-current="page">{crumb}</li></ol></nav>
  {eb}<h1>{h1}</h1>
  <p class="lede">{lede}</p>
</div></section>
'''


def cta_band(title='Start with a 15&#8209;minute fit&nbsp;call.', text='Tell us what you&rsquo;re building. If Don is the right person, you&rsquo;ll book a paid session or a monthly plan. If he isn&rsquo;t, he&rsquo;ll say so.'):
    return f'''<section class="cta-band rv" aria-labelledby="cta-h"><div class="grid-lines" aria-hidden="true"></div><div class="wrap">
  <div><h2 id="cta-h">{title}</h2><p>{text}</p></div>
  <div class="cta-row"><a class="btn btn-p" href="contact.html">Book a fit call {ARROW}</a><a class="btn btn-s" href="pricing.html">See pricing</a></div>
</div></section>
'''


# ---------------------------------------------------------------- Signature: the cross-section drawing
def cross_section():
    """A house in section, every trade a layer. Draws itself once (stroke-dashoffset), then holds."""
    def L(d, cls='ln', delay=0.0, extra=''):
        return f'<path class="{cls}" pathLength="1" style="--d:{delay:.2f}s" d="{d}"{extra}/>'
    g = []
    # 1. ground and landscape
    g.append(L('M14 420H586', 'ln ground', 0.0))
    g.append(L('M70 420V368', 'ln', 0.15))
    g.append(L('M70 368c-26 0-38-18-34-36 3-14 14-22 22-22 2-14 14-24 28-22 14 2 22 14 22 26 12 4 18 16 14 28-4 16-20 26-52 26z', 'ln thin', 0.2))
    g.append(L('M500 420c0-18 14-30 32-30s32 12 32 30', 'ln thin', 0.25))
    g.append(L('M24 420l4-8m6 8 3-10m6 10 3-7M108 420l3-8m5 8 3-9M478 420l3-7m6 7 3-9M572 420l3-8', 'ln thin', 0.3))
    # 2. foundation (hatched) and footings
    g.append('<rect class="fill-hatch" style="--d:.45s" x="150" y="380" width="20" height="90"/><rect class="fill-hatch" style="--d:.45s" x="430" y="380" width="20" height="90"/>')
    g.append(L('M150 380V470H170V380ZM430 380V470H450V380Z', 'ln', 0.35))
    g.append(L('M134 470H186V490H134ZM414 470H466V490H414Z', 'ln', 0.45))
    g.append(L('M170 466H430', 'ln thin', 0.5))
    # 3. framing: sill, floor deck, studs, plates, ceiling, rafters
    g.append(L('M150 372H450V380H150Z', 'ln', 0.6))
    g.append(L('M150 360H450V372H150Z', 'ln', 0.65))
    g.append(L('M174 360v12M198 360v12M222 360v12M246 360v12M270 360v12M294 360v12M318 360v12M342 360v12M366 360v12M390 360v12M414 360v12', 'ln thin', 0.7))
    g.append(L('M150 360V208H164V360M436 360V208H450V360', 'ln', 0.75))
    g.append(L('M150 200H450V208H150Z', 'ln', 0.85))
    g.append(L('M128 216 300 92 472 216', 'ln', 0.9))
    g.append(L('M142 216 300 102 458 216', 'ln', 0.95))
    g.append(L('M300 92V102M232 141l0 59M368 141l0 59', 'ln thin', 1.0))
    # 4. plaster and finish: lath and plaster on the inside faces and ceiling
    g.append(L('M164 214V360M170 214V360M430 214V360M436 214V360M164 208H436M164 214H436', 'ln thin', 1.05))
    g.append(L('M167 222v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4M433 222v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4m0 10v4', 'ln thin', 1.1))
    # 5. electrical: panel, home run to ceiling light, branch to a receptacle
    g.append(L('M404 290H426V332H404Z', 'ln elec', 1.2))
    g.append(L('M408 298h14M408 306h14M408 314h14M408 322h14', 'ln elec', 1.25))
    g.append(L('M415 290V226H186V318', 'ln elec', 1.3))
    g.append(L('M300 226V244M290 252h20l-4-8h-12z', 'ln elec', 1.45))
    g.append(L('M176 318H192V336H176ZM181 324v6M187 324v6', 'ln elec', 1.5))
    g.append('<circle class="node" style="--d:1.5s" cx="300" cy="226" r="2.6"/><circle class="node" style="--d:1.5s" cx="186" cy="226" r="2.6"/><circle class="node" style="--d:1.5s" cx="415" cy="226" r="2.6"/>')
    # 6. plumbing: supply from the street through the foundation to a sink, drain out to the left
    g.append(L('M586 444H450M430 444H362V312', 'ln plumb', 1.35))
    g.append(L('M332 312H392M338 312l6 14h32l6-14', 'ln plumb', 1.55))
    g.append(L('M352 326V458H170M150 458H40', 'ln plumb', 1.6))
    # call-outs
    def callout(n, label, x, y, tx, ty, anchor, delay, path):
        return (f'<g class="callout" style="--d:{delay:.2f}s"><path class="lead" pathLength="1" style="--d:{delay:.2f}s" d="{path}"/>'
                f'<circle class="dot" cx="{x}" cy="{y}" r="3.5"/>'
                f'<text class="lbl" x="{tx}" y="{ty}" text-anchor="{anchor}"><tspan class="lbl-n">{n}</tspan><tspan class="lbl-t" dx="8">{label}</tspan></text></g>')
    g.append(callout('01', 'Site &amp; landscape', 70, 336, -80, 284, 'start', 1.7, 'M70 336L46 292H-80'))
    g.append(callout('02', 'Foundation', 440, 478, 680, 508, 'end', 1.78, 'M440 478L466 500H680'))
    g.append(callout('03', 'Framing', 216, 152, -80, 132, 'start', 1.86, 'M216 152L196 140H-80'))
    g.append(callout('04', 'Plaster &amp; finish', 167, 280, -80, 236, 'start', 1.94, 'M167 280L118 244H-80'))
    g.append(callout('05', 'Electrical', 426, 262, 680, 178, 'end', 2.02, 'M426 262L486 186H680'))
    g.append(callout('06', 'Plumbing', 520, 444, 680, 398, 'end', 2.1, 'M520 444L546 406H680'))
    defs = ('<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<path d="M0 0V7" stroke="#B9AE9C" stroke-width="1.2"/></pattern></defs>')
    return (f'<svg class="xs" viewBox="-84 70 768 446" role="img" aria-labelledby="xs-t xs-d"><title id="xs-t">A house drawn in section</title>'
            f'<desc id="xs-d">Line drawing of a house cut in section, labelled with the six trades Don Cusano knows: site and landscape, foundation, framing, plaster and finish, electrical, and plumbing.</desc>'
            f'{defs}{"".join(g)}</svg>')


# ---------------------------------------------------------------- Pages

# ---------------------------------------------------------------- Imagery
# All photographs are AI-generated ambiance (see site/assets/img/IMAGE-LICENCE.md). They are never
# captioned or described as Don's or a client's work.
IMG = {
    'hero': (1536, 864, 'A new house framed and sheathed beside a classic colonial on a leafy street at sunset'),
    'basement': (1200, 900, 'A finished basement family room with built-in oak shelving, recessed lights and an egress window'),
    'remodel': (1200, 900, 'A kitchen remodel in an older home with new framing, wiring and plumbing roughed in'),
    'multifamily': (1200, 900, 'A three-story multi-family building under construction with staging and stacked lumber'),
    'plans': (1200, 900, 'Hands pointing at floor plans on a job-site table beside a tape measure and a square'),
}


def picture(name, sizes='(max-width: 900px) 100vw, 50vw', eager=False, cls='', alt=None):
    w, h, a = IMG[name]
    small = 960 if name == 'hero' else 640
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" fetchpriority="low" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return (f'<picture{c}><source type="image/webp" srcset="assets/img/{name}-{small}.webp {small}w, assets/img/{name}.webp {w}w" sizes="{sizes}">'
            f'<img src="assets/img/{name}.jpg" width="{w}" height="{h}" alt="{esc(alt if alt is not None else a)}" {load}></picture>')


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{CHECK}<span>{esc(i)}</span></li>' for i in items) + '</ul>'


def fixed_rows(rows):
    return ''.join(f'<tr id="{slug}"><td><span class="pkg">{esc(n)}</span><span class="desc">{esc(d)}</span></td><td><span class="price num">{fee(p)}</span></td></tr>' for n, p, d, slug in rows)


def ledger(rows):
    return f'<table class="ledger"><thead><tr><th scope="col">Package</th><th scope="col">Price</th></tr></thead><tbody>{fixed_rows(rows)}</tbody></table>'


def tier_cards():
    out = []
    for t in C.RETAINERS:
        flag = '<span class="flag">Recommended for most remodels</span>' if t.get('rec') else ''
        cls = 'tier rec' if t.get('rec') else 'tier'
        btn = 'btn btn-p' if t.get('rec') else 'btn btn-s'
        items = ''.join(f'<li>{CHECK}<span>{esc(i)}</span></li>' for i in t['items'])
        out.append(f'''<article class="{cls} rv-i" id="{t["slug"]}">{flag}<h3>{esc(t["name"])}</h3><p class="for">{esc(t["for"])}</p>
<p class="amt num">{money(t["price"])}<small>/ month</small></p><p class="eff">{esc(t["terms"])}</p><ul>{items}</ul>
<a class="{btn}" href="contact.html?plan={t["slug"]}">Start with a fit call</a></article>''')
    return ''.join(out)


def builder_cards():
    out = []
    for t in C.BUILDER_PLANS:
        flag = '<span class="flag">Recommended starting point</span>' if t.get('rec') else ''
        cls = 'tier dark-tier rec' if t.get('rec') else 'tier dark-tier'
        btn = 'btn btn-p' if t.get('rec') else 'btn btn-s'
        items = ''.join(f'<li>{CHECK}<span>{esc(i)}</span></li>' for i in t['items'])
        out.append(f'''<article class="{cls} rv-i" id="{t["slug"]}">{flag}<h3>{esc(t["name"])}</h3><p class="for">{esc(t["for"])}</p>
<p class="amt num">${t["price"]}<small>{esc(t["unit"])}</small></p><ul>{items}</ul>
<a class="{btn}" href="contact.html?plan={t["slug"]}">Start with a fit call</a></article>''')
    return ''.join(out)


def help_grid(items, cls=''):
    return f'<div class="help-grid {cls}">' + ''.join(
        f'<div class="help rv-i" style="--i:{i}"><span class="k num">0{i + 1}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, (t, d) in enumerate(items)) + '</div>'


def mosca_block(dark=True):
    quote = esc(C.MOSCA_QUOTE) if C.MOSCA_QUOTE else ph('A sentence from Joe Mosca, in his words')
    return f'''<figure class="story rv-i">
  <p class="story-k">Case in point</p>
  <blockquote><p>Don helped Joe Mosca grow <strong>J.&nbsp;Mosca Landscape &amp; Design</strong> in Waltham into a <i class="it">multi-million-dollar</i> business.</p></blockquote>
  <p class="story-q">&ldquo;{quote}&rdquo;</p>
  <figcaption>Joe Mosca, J. Mosca Landscape &amp; Design, Waltham</figcaption>
</figure>'''


# ---------------------------------------------------------------- Service-area map (signature 2)
ROADS = {
    '2': [(42.400, -71.150), (42.425, -71.215), (42.432, -71.300), (42.460, -71.352), (42.484, -71.430), (42.520, -71.480), (42.540, -71.530)],
    '128': [(42.330, -71.255), (42.378, -71.252), (42.447, -71.238), (42.500, -71.200), (42.522, -71.140)],
    '495': [(42.440, -71.530), (42.530, -71.492), (42.572, -71.420), (42.600, -71.352), (42.632, -71.300), (42.660, -71.230)],
    '3': [(42.500, -71.190), (42.552, -71.268), (42.602, -71.362), (42.672, -71.430)],
}
SHIELD_AT = {'2': (42.472, -71.392), '128': (42.412, -71.245), '495': (42.551, -71.457), '3': (42.527, -71.230)}
LABEL_POS = {  # (dx, dy, anchor) overrides for legibility
    'Waltham': (0, 26, 'middle'), 'Belmont': (12, 5, 'start'), 'Westford': (-12, 5, 'end'), 'Weston': (-8, 4, 'end'),
    'Watertown': (8, 14, 'start'), 'Arlington': (8, -6, 'start'), 'Winchester': (8, -4, 'start'), 'Woburn': (8, 4, 'start'),
    'Newton': (8, 4, 'start'), 'Lincoln': (-8, 4, 'end'), 'Wayland': (-8, 4, 'end'), 'Sudbury': (-8, 4, 'end'),
    'Boxborough': (0, -10, 'middle'), 'Littleton': (8, 4, 'start'), 'Lexington': (8, 4, 'start'), 'Concord': (-8, 4, 'end'),
    'Carlisle': (8, 4, 'start'), 'Chelmsford': (8, 4, 'start'), 'Tyngsborough': (8, 4, 'start'), 'Lowell': (8, 4, 'start'),
    'Billerica': (8, 4, 'start'), 'Bedford': (8, 4, 'start'), 'Burlington': (8, 4, 'start'), 'Acton': (-8, 4, 'end'),
}


def proj(lat, lon):
    return 40 + (lon + 71.53) * 1106, 30 + (42.69 - lat) * 1500


def area_map():
    roads = []
    for ref, pts in ROADS.items():
        xy = [proj(a, b) for a, b in pts]
        d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in xy)
        roads.append(f'<path class="road ln" pathLength="1" d="{d}"/>')
        mx, my = proj(*SHIELD_AT[ref])
        roads.append(f'<g class="shield"><rect x="{mx - 13:.1f}" y="{my - 9:.1f}" width="26" height="18" rx="3"/><text x="{mx:.1f}" y="{my + 4:.1f}" text-anchor="middle">{ref}</text></g>')
    towns = []
    for name, lat, lon, anchor in C.TOWNS:
        x, y = proj(lat, lon)
        dx, dy, a = LABEL_POS.get(name, (8, 4, 'start'))
        if anchor:
            towns.append(f'<g class="town anchor"><circle cx="{x:.1f}" cy="{y:.1f}" r="13" class="halo"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5.5"/><text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{a}">{name}</text></g>')
        else:
            towns.append(f'<g class="town"><circle cx="{x:.1f}" cy="{y:.1f}" r="2.8"/><text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{a}">{name}</text></g>')
    boston = '<g class="boston"><path d="M478 598H540M534 593l6 5-6 5" class="ln"/><text x="540" y="586" text-anchor="end">To Boston</text></g>'
    return (f'<svg class="area-map" viewBox="0 0 560 620" role="img" aria-labelledby="map-t map-d"><title id="map-t">Service area map</title>'
            f'<desc id="map-d">Map of the towns west and northwest of Boston that Cusano Building Advisory serves, centred on Waltham, Belmont and Westford.</desc>'
            f'<rect class="map-bg" width="560" height="620" rx="6"/>{"".join(roads)}{boston}{"".join(towns)}</svg>')


# ---------------------------------------------------------------- Pages
def index():
    paths = f'''<div class="paths">
  <a class="path rv-i" href="homeowners.html">{picture("basement", "(max-width: 900px) 100vw, 50vw")}<span class="path-body"><span class="path-k">For homeowners</span><span class="path-h">Basements &amp; remodels</span><span class="path-p">Plan it right, hire the right contractor and keep the budget honest.</span><span class="path-more">How Don helps homeowners {ARROW}</span></span></a>
  <a class="path rv-i" style="--i:1" href="builders.html">{picture("multifamily", "(max-width: 900px) 100vw, 50vw")}<span class="path-body"><span class="path-k">For builders &amp; contractors</span><span class="path-h">Advice, growth &amp; financing</span><span class="path-p">Single and multi-family, condos, your first house to sell, and the construction loan.</span><span class="path-more">How Don helps builders {ARROW}</span></span></a>
</div>'''
    steps = ''.join(f'<li class="rv-i" style="--i:{i}"><span class="n">{i + 1}</span><h3>{t}</h3><p>{d}</p>{"<span class=free>Free · 15 minutes</span>" if free else ""}</li>' for i, (t, d, free) in enumerate(C.STEPS))
    towns = ' · '.join(t[0] for t in C.TOWNS)
    body = f'''<section class="hero-photo">
  {picture("hero", "(max-width: 760px) 62vw, 100vw", eager=True, cls="hero-img", alt="")}
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="wrap hero-inner">
    {eyebrow(esc(C.AREA_LINE) + '<span class="eb-long"> &amp; surrounding towns</span>')}
    <h1>The builder you call <i class="it">before</i> you build.</h1>
    <p class="lede">{C.PERSON} has spent more than forty years building basements, remodels, single-family homes and multi-family projects west of Boston. Homeowners call him to get it right. Builders call him to grow, and now we can finance the build.</p>
    <div class="cta-row"><a class="btn btn-p" href="contact.html">Book a free fit call {ARROW}</a><a class="btn btn-ghost" href="pricing.html">See pricing</a></div>
    <ul class="hero-chips"><li><strong class="num">{C.YEARS}</strong> years as a general contractor</li><li><strong>Plaster</strong> to plumbing to plowing</li><li><strong>Construction loans</strong> for builders</li></ul>
  </div>
</section>

<section class="section paths-sec" aria-labelledby="paths-h"><div class="wrap">
  <div class="head"><div>{eyebrow('Two ways Don helps')}<h2 id="paths-h">Whether it&rsquo;s your basement or your next <i class="it">ten units</i>.</h2></div>
  <p class="lede">Homeowners get an experienced builder on their side of the table. Contractors get the advice, the network and the capital to take on bigger work.</p></div>
  {paths}
</div></section>

<section class="section stone rv" aria-labelledby="layers-h"><div class="wrap split">
  <div class="layers-art rv-i"><figure>{cross_section()}<ol class="xs-legend" aria-hidden="true"><li><b>01</b>Site &amp; landscape</li><li><b>02</b>Foundation</li><li><b>03</b>Framing</li><li><b>04</b>Plaster &amp; finish</li><li><b>05</b>Electrical</li><li><b>06</b>Plumbing</li></ol><figcaption><span>Every layer of the house</span><span>Sheet 01</span></figcaption></figure></div>
  <div>
    {eyebrow('Forty years on the job')}
    <h2 id="layers-h">Started with a trowel. Learned <i class="it">every layer</i> since.</h2>
    <p class="lede" style="margin-top:24px">Don began as a plasterer, then spent more than four decades as a general contractor. He knows the electrical, the plumbing, the carpentry and the landscape, how they fit together, and what each trade needs from the others.</p>
    <ul class="trades">{''.join(f'<li>{t}</li>' for t in C.TRADES)}</ul>
    <a class="text-link" href="about.html">Read Don&rsquo;s story {ARROW}</a>
  </div>
</div></section>

<section class="section dark rv" aria-labelledby="proof-h"><div class="wrap">
  <div class="head"><div>{eyebrow('Track record')}<h2 id="proof-h">Builders grow when Don is in the room.</h2></div>
  <p class="lede">Don has helped many builders take on bigger projects, and helped contractors with their first house so they could break into real estate.</p></div>
  <div class="proof-grid">
    {mosca_block()}
    <div class="proof-side">
      <div class="proof rv-i" style="--i:1"><span class="k num">01</span><h3>Builders taking on bigger work</h3><p>From single-family homes to multi-family, multi-unit and condo projects: budgets, sequencing, subs and town boards.</p></div>
      <div class="proof rv-i" style="--i:2"><span class="k num">02</span><h3>Contractors into real estate</h3><p>Tradespeople who wanted to build for themselves. Don has helped contractors with their first house so they could break into real estate.</p></div>
      <div class="proof rv-i" style="--i:3"><span class="k num">03</span><h3>Trade businesses scaling up</h3><p>Pricing, crews, equipment and new lines of work like snow plowing, the moves that turn a busy crew into a real company.</p></div>
    </div>
  </div>
</div></section>

<section class="section rv" aria-labelledby="fin-h"><div class="wrap split rev fin-split">
  <div>
    {eyebrow('Construction financing')}
    <h2 id="fin-h">The advice <i class="it">and</i> the loan, from one family.</h2>
    <p class="lede" style="margin-top:24px">Our family&rsquo;s lending company provides construction loans directly to builders and investors. No middleman, and a lender that understands the build because Don has reviewed it.</p>
    {checks(["Construction loans for builders and investors", "First-time builders welcome", "Draws scheduled around real progress", "Budget reviewed by a 40-year builder", "Separate company; never required to work with Don", "Subject to the lender's approval"])}
    <div class="cta-row"><a class="btn btn-p" href="financing.html">Financing details {ARROW}</a><a class="btn btn-s" href="builders.html">For builders</a></div>
  </div>
  <div class="photo-frame rv-i">{picture("plans")}</div>
</div></section>

<section class="section stone rv" aria-labelledby="area-h"><div class="wrap split">
  <div class="map-frame rv-i">{area_map()}</div>
  <div>
    {eyebrow('Service area')}
    <h2 id="area-h">Local to {esc(C.AREA_SENTENCE)}.</h2>
    <p class="lede" style="margin-top:24px">Don knows these towns, their building departments and the trades who work in them. Site visits within 30 miles are included; advice by phone and video works anywhere.</p>
    <p class="town-list">{towns}</p>
  </div>
</div></section>

<section class="section dark rv" aria-labelledby="how-h"><div class="wrap">
  <div class="head"><div>{eyebrow('How it works')}<h2 id="how-h">Short call first. Then paid, focused advice.</h2></div>
  <p class="lede">We don&rsquo;t do free consultations. The first call is for fit; the advice that saves you money starts with your first session.</p></div>
  <ol class="steps">{steps}</ol>
</div></section>

<section class="section rv" aria-labelledby="price-h"><div class="wrap">
  <div class="head"><div>{eyebrow('Pricing')}<h2 id="price-h">Clear prices, paid up front.</h2></div>
  <p class="lede">One good hour can head off a change order that costs far more. Prices are published so you know where you stand before the first call.</p></div>
  <div class="price-pair">
    <div class="pp-card rv-i"><p class="path-k">Homeowners</p><p class="pp-big num">{money(C.RATE)}<small>/ hour</small></p>
      <ul><li><span>Basement &amp; Remodel Plan</span><span class="num">$950</span></li><li><span>Plan &amp; Bid Review</span><span class="num">$750</span></li><li><span>Monthly plans</span><span class="num">from $1,000</span></li></ul>
      <a class="btn btn-s" href="pricing.html#homeowners">Homeowner pricing</a></div>
    <div class="pp-card dark rv-i" style="--i:1"><p class="path-k">Builders &amp; contractors</p><p class="pp-big num">$1,500<small>/ month</small></p>
      <ul><li><span>Contractor Advisory</span><span class="num">$1,500/mo</span></li><li><span>Growth Advisory</span><span class="num">$3,000/mo</span></li><li><span>First Build Program</span><span class="num">$4,500</span></li></ul>
      <a class="btn btn-p" href="pricing.html#builders">Builder pricing</a></div>
  </div>
</div></section>

{cta_band()}
'''
    return head(f'{C.NAME} | Waltham, Belmont & Westford',
                'Paid advice from a general contractor with 40+ years building west of Boston: basements and remodels for homeowners, growth and financing for builders.',
                '', [ORG], preload_hero=True) + header('index.html') + body + footer()


def homeowners():
    body = f'''<section class="page-hero photo-hero rv"><div class="wrap split">
  <div>
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li aria-current="page">Homeowners</li></ol></nav>
    {eyebrow('For homeowners')}
    <h1>Basements and remodels, done <i class="it">right</i> the first time.</h1>
    <p class="lede">Before you hire a contractor, while the work is underway, or when something doesn&rsquo;t look right, Don is the experienced builder on your side of the table.</p>
    <div class="cta-row"><a class="btn btn-p" href="contact.html?plan=basement-plan">Book a fit call {ARROW}</a><a class="btn btn-s" href="#prices">Homeowner prices</a></div>
  </div>
  <div class="photo-frame">{picture("basement", "(max-width: 900px) 100vw, 50vw", eager=True)}</div>
</div></section>

<section class="section rv" aria-labelledby="hh-h"><div class="wrap">
  <div class="head"><div>{eyebrow('Where Don helps')}<h2 id="hh-h">The decisions that decide how it turns out.</h2></div>
  <p class="lede">Most remodeling regrets come from decisions made before the first wall opens. Don helps you make them with forty years of jobs behind you.</p></div>
  {help_grid(C.HOME_HELP)}
</div></section>

<section class="section stone rv" aria-labelledby="bp-h"><div class="wrap split rev">
  <div>
    {eyebrow('Start here')}
    <h2 id="bp-h">The Basement &amp; Remodel Plan.</h2>
    <p class="lede" style="margin-top:24px">Don walks the space with you for up to two hours, then gives you a written plan you can take to any contractor.</p>
    {checks(["Scope and sequence of the work", "A realistic budget range", "What needs permits and licensed trades", "Moisture, egress and mechanical questions answered", "The questions to ask every contractor", "Written plan and a follow-up call"])}
    <div class="cta-row"><a class="btn btn-p" href="contact.html?plan=basement-plan">Book a fit call {ARROW}</a><a class="btn btn-s" href="pricing.html#homeowners">All prices</a></div>
  </div>
  <div class="rate-card rv-i"><p class="eyebrow"><span class="dim" aria-hidden="true"></span>Fixed fee</p><p class="rate num">$950</p><p>One visit of up to two hours within 30 miles, a written plan and a 30-minute follow-up call.</p></div>
</div></section>

<section class="section rv" aria-labelledby="prices" id="prices"><div class="wrap">
  <div class="head"><div>{eyebrow('Homeowner prices')}<h2>Pay for what you need.</h2></div>
  <p class="lede">An hour at {money(C.RATE)}, a fixed-fee package, or a monthly plan that keeps Don involved from permit to punch list.</p></div>
  {ledger(C.HOME_FIXED)}
  <div class="tiers" style="margin-top:64px">{tier_cards()}</div>
</div></section>

<section class="section stone rv" aria-labelledby="rm-h"><div class="wrap split">
  <div class="photo-frame rv-i">{picture("remodel")}</div>
  <div>{eyebrow('Older homes')}<h2 id="rm-h">Every wall hides <i class="it">something</i>.</h2>
  <p class="lede" style="margin-top:24px">Plaster and lath, knob-and-tube wiring, old galvanized pipe, framing that was never square. Don has opened up a lot of walls in these towns. He helps you plan for what&rsquo;s likely behind them, and react calmly when it&rsquo;s something else.</p>
  <a class="text-link" href="faq.html">Homeowner questions {ARROW}</a></div>
</div></section>
''' + cta_band()
    return head('Basement & Remodel Advice for Homeowners | Cusano', 'Basement and remodel advice for homeowners in Waltham, Belmont, Westford and nearby: planning, bid reviews, site visits and monthly plans.',
                'homeowners.html', [ORG, breadcrumb('Homeowners', 'homeowners.html')], preload_img='basement') + header('homeowners.html') + body + footer()


def builders():
    fin = esc(C.LENDER_NAME) if C.LENDER_NAME else 'our family&rsquo;s lending company'
    body = f'''<section class="page-hero photo-hero rv"><div class="wrap split">
  <div>
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li aria-current="page">Builders</li></ol></nav>
    {eyebrow('For builders &amp; contractors')}
    <h1>Bigger projects. Better margins. <i class="it">Financing</i> available.</h1>
    <p class="lede">For general contractors starting single-family, multi-family, multi-unit and condo projects, contractors building their first house to sell, and trade businesses ready to grow.</p>
    <div class="cta-row"><a class="btn btn-p" href="contact.html?plan=contractor">Book a fit call {ARROW}</a><a class="btn btn-s" href="#plans">Builder plans</a></div>
  </div>
  <div class="photo-frame">{picture("multifamily", "(max-width: 900px) 100vw, 50vw", eager=True)}</div>
</div></section>

<section class="section rv" aria-labelledby="bh-h"><div class="wrap">
  <div class="head"><div>{eyebrow('Where Don helps')}<h2 id="bh-h">Forty years of hard lessons, <i class="it">yours</i> for the asking.</h2></div>
  <p class="lede">Don has run the jobs, made the payroll, met the town boards and fixed the mistakes. Builders hire him to skip the expensive ones.</p></div>
  {help_grid(C.BUILDER_HELP)}
</div></section>

<section class="section dark rv" aria-labelledby="bs-h"><div class="wrap proof-grid">
  {mosca_block()}
  <div class="proof-side">
    {eyebrow('Business development')}
    <h2 id="bs-h">From busy crew to <i class="it">real company</i>.</h2>
    <p class="lede" style="margin-top:24px">Don has built more than buildings. He knows what it takes to price work so it pays, hire ahead of growth, buy the right equipment and add lines of work like snow plowing that keep crews busy all year.</p>
    <a class="text-link" href="#growth">Growth Advisory {ARROW}</a>
  </div>
</div></section>

<section class="section stone rv" aria-labelledby="plans" id="plans"><div class="wrap">
  <div class="head"><div>{eyebrow('Builder plans')}<h2>Plans for builders and contractors.</h2></div>
  <p class="lede">Hourly sessions at {money(C.RATE)} work too, for a one-off estimate check, a detail you haven&rsquo;t built before or a code question in an unfamiliar town.</p></div>
  <div class="tiers">{builder_cards()}</div>
  <div style="margin-top:48px">{ledger(C.BUILDER_FIXED)}</div>
</div></section>

<section class="section rv" aria-labelledby="bf-h"><div class="wrap split rev fin-split">
  <div>{eyebrow('Construction financing')}<h2 id="bf-h">Need the loan? We can provide it.</h2>
  <p class="lede" style="margin-top:24px">{fin.capitalize() if not C.LENDER_NAME else fin} provides construction loans directly to builders and investors, including contractors financing their first house. Don&rsquo;s budget review means the lender already understands your project.</p>
  <div class="cta-row"><a class="btn btn-p" href="financing.html">Financing details {ARROW}</a><a class="btn btn-s" href="contact.html?plan=financing">Ask about a loan</a></div></div>
  <div class="photo-frame rv-i">{picture("plans")}</div>
</div></section>
''' + cta_band('Planning your next project?', 'Start with a 15-minute fit call. Tell us what you&rsquo;re building and where you want the business to go.')
    return head('Advice & Financing for Builders | Cusano Building Advisory', 'Advice for contractors starting single-family, multi-family and condo projects, business growth coaching, and construction loans for builders.',
                'builders.html', [ORG, breadcrumb('Builders', 'builders.html')], preload_img='multifamily') + header('builders.html') + body + footer()


def pricing():
    packs = ''.join(f'<li><span>{esc(n)}</span><span class="num">{money(p)}</span></li>' for n, p, _ in C.PACKS)
    terms = ''.join(f'<li><strong>{esc(a)}</strong><span>{esc(b)}</span></li>' for a, b in C.TERMS)
    offers = ([{"@type": "Offer", "name": "Hourly advice", "price": str(C.RATE), "priceCurrency": "USD", "unitText": "hour"}]
              + [{"@type": "Offer", "name": t["name"], "price": str(t["price"]), "priceCurrency": "USD", "unitText": "month"} for t in C.RETAINERS]
              + [{"@type": "Offer", "name": t["name"], "price": t["price"].replace(',', ''), "priceCurrency": "USD"} for t in C.BUILDER_PLANS])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": "Building advisory", "provider": {"@id": U + "/#business"}, "areaServed": "Massachusetts", "offers": offers}
    body = page_hero('Pricing', 'Published prices, paid up front.',
                     f'One rate for Don&rsquo;s time, fixed-fee packages for homeowners, and plans for builders. The first 15-minute call is free; advice starts at {money(C.RATE)} an hour.', 'Pricing') + f'''
<section class="section rv" aria-labelledby="hourly-h"><div class="wrap price-lead">
  <div class="rate-card rv-i" id="hourly">
    {eyebrow('Hourly')}
    <p class="rate num">{money(C.RATE)}<small>/ hour</small></p>
    <p>{C.FIRST_SESSION} {C.INCREMENTS}</p>
    <ul>{packs}</ul>
    <a class="btn btn-p" href="contact.html">Book a fit call {ARROW}</a>
  </div>
  <div>
    {eyebrow('By the hour')}
    <h2 id="hourly-h">For a question, a decision or a second opinion.</h2>
    <p class="lede" style="margin-top:24px">Phone, video, document review or time on site, for homeowners and builders alike. Send drawings, bids and photos ahead and the first 15 minutes of review is included in your first session.</p>
    {checks(["Prepay online when you book", "Short written notes after each session", "Packs bring the rate down to $215", "Pack hours valid for 12 months"])}
  </div>
</div></section>

<section class="section stone rv" aria-labelledby="homeowners"><div class="wrap">
  <div class="head"><div>{eyebrow('Homeowners')}<h2 id="homeowners">Basements, remodels and everything in between.</h2></div>
  <p class="lede">Fixed-fee packages for a defined piece of work, each with a written result you keep.</p></div>
  {ledger(C.HOME_FIXED)}
  <h3 class="serif-h3" style="margin:64px 0 32px" id="plans-h">Monthly plans: keep Don involved through the build</h3>
  <div class="tiers">{tier_cards()}</div>
  <p class="small muted" style="margin-top:24px">On a 10-month, $800k build, Build Partner comes to about $22,500, under 3% of construction cost.</p>
</div></section>

<section class="section dark rv" aria-labelledby="builders"><div class="wrap">
  <div class="head"><div>{eyebrow('Builders &amp; contractors')}<h2 id="builders">Plans for builders, developers and trade businesses.</h2></div>
  <p class="lede">From your first house to your next multi-family project, plus the business behind them.</p></div>
  <div class="tiers">{builder_cards()}</div>
  <div style="margin-top:48px" class="ledger-dark">{ledger(C.BUILDER_FIXED)}</div>
</div></section>

<section class="section rv" aria-labelledby="terms-h"><div class="wrap">
  <div class="head single"><div>{eyebrow('Terms')}<h2 id="terms-h">The fine print, in plain English.</h2></div></div>
  <ul class="terms-list">{terms}</ul>
</div></section>
''' + cta_band()
    return head('Pricing: $250/hr Advice | Cusano Building Advisory', 'Building advice at $250 an hour, homeowner packages from $450, monthly plans from $1,000 and builder plans from $1,500 a month. Free 15-minute fit call.',
                'pricing.html', [ORG, ld, breadcrumb('Pricing', 'pricing.html')]) + header('pricing.html') + body + footer()


def financing():
    lender = esc(C.LENDER_NAME) if C.LENDER_NAME else ph('Lender legal name')
    lic = esc(C.LENDER_LICENSE) if C.LENDER_LICENSE else ph('Business-purpose lending statement or license/NMLS, as confirmed by counsel')
    body = f'''<section class="page-hero photo-hero rv"><div class="wrap split">
  <div>
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li aria-current="page">Financing</li></ol></nav>
    {eyebrow('Construction financing')}
    <h1>Construction loans, <i class="it">direct</i> from our family.</h1>
    <p class="lede">{lender}, our family&rsquo;s lending company, provides construction loans directly to builders and investors. Pair the loan with Don&rsquo;s advice and the people funding the build understand it.</p>
    <div class="cta-row"><a class="btn btn-p" href="contact.html?plan=financing">Ask about a loan {ARROW}</a><a class="btn btn-s" href="builders.html">For builders</a></div>
  </div>
  <div class="photo-frame">{picture("plans", "(max-width: 900px) 100vw, 50vw", eager=True)}</div>
</div></section>

<section class="section rv" aria-labelledby="who-h"><div class="wrap">
  <div class="head"><div>{eyebrow('Who we lend to')}<h2 id="who-h">Built for builders.</h2></div>
  <p class="lede">Business-purpose construction loans for the projects Don advises on every day.</p></div>
  {help_grid([("First houses", "Contractors building or renovating their first house to sell or rent, the step that turns a trade into a real-estate business."), ("Single-family builds", "Ground-up homes and major renovations for builders and investors."), ("Multi-family and condos", "Two-families, multi-unit buildings and condo projects, with draws matched to the schedule."), ("Advice built in", "Don reviews the budget, schedule and scope, so problems surface before the money goes out.")])}
</div></section>

<section class="section stone rv" aria-labelledby="how2-h"><div class="wrap split rev">
  <div>
    {eyebrow('How it works')}
    <h2 id="how2-h">One conversation about the build and the money.</h2>
    {checks(["Tell us about the project on a fit call", "Don reviews the budget and schedule (advisory work, billed as usual)", "The lender reviews the deal and sets terms", "Draws follow real progress on site", "Rates and terms come from the lender, in writing", "Loans subject to underwriting and approval"])}
  </div>
  <div class="policy rv-i" style="align-self:start">{icon('bank')}<div><h3 class="serif-h3" style="margin-bottom:8px">Your choice, always</h3><p class="muted">Using our family&rsquo;s lender is never a condition of working with Don, and you&rsquo;re free to finance with anyone. Cusano Building Advisory receives no referral fee; because the lender is family-owned, the family benefits if you choose it.</p></div></div>
</div></section>

<section class="section rv" aria-labelledby="disc-h"><div class="wrap">
  <div class="head single"><div>{eyebrow('Disclosure')}<h2 id="disc-h">Affiliated business disclosure</h2></div></div>
  <div class="disclosure"><p>{esc(C.NAME)} and {lender} are under common family ownership. {lender} is a separate company that makes its own lending decisions. {lic}. Loans are made for business purposes to builders and investors. This page is not an offer or commitment to lend; terms, rates and availability are set by the lender and depend on underwriting and approval. You are not required to use {lender} or any company we introduce as a condition of our advisory services.</p></div>
</div></section>
''' + cta_band('Have a project that needs funding?', 'Start with a 15-minute fit call about the build. We&rsquo;ll tell you how advice and financing can work for it.')
    return head('Construction Loans for Builders | Cusano Building Advisory', 'Construction loans direct from our family lending company for builders and investors, paired with advice from a 40-year general contractor.',
                'financing.html', [ORG, breadcrumb('Financing', 'financing.html')], preload_img='plans') + header('financing.html') + body + footer()


def about():
    csl = f'MA CSL #{esc(C.CSL)}' if C.CSL else ph('MA CSL number, if current')
    hic = f'MA HIC #{esc(C.HIC)}' if C.HIC else ph('MA HIC number, if current')
    trades = ''.join(f'<li>{t}</li>' for t in C.TRADES)
    body = page_hero('About Don', 'Started with a trowel. Forty years running jobs since.',
                     f'{C.PERSON} has worked in construction for more than forty years in {esc(C.AREA_SENTENCE)}: first as a plasterer, then as a general contractor.', 'About') + f'''
<section class="section rv" aria-labelledby="story-h"><div class="wrap split">
  <figure class="portrait rv-i"><div class="pp"><img src="assets/brand/cusano-mark.svg" alt="" width="104" height="104"><span>Founder</span><strong>{C.PERSON}</strong></div><figcaption>{ph('Photo of Don')}</figcaption></figure>
  <div>
    {eyebrow('The story')}
    <h2 id="story-h">A plasterer&rsquo;s eye for <i class="it">what&rsquo;s underneath</i>.</h2>
    <p class="lede" style="margin-top:24px">Plaster goes on last, so a plasterer sees the work of every trade that came before. That is where Don started.</p>
    <p>From there he became a general contractor and spent more than four decades running projects: basements, remodels, single-family homes and multi-family buildings, hiring and managing subs, working with town building departments and solving the problems that show up halfway through a build. Along the way he ran landscaping and snow plowing work too.</p>
    <p>He has also spent years helping other people build: builders taking on bigger projects, contractors buying their first house to break into real estate, and trade businesses growing. He helped Joe Mosca grow J. Mosca Landscape &amp; Design in Waltham into a multi-million-dollar business.</p>
    <p>{esc(C.NAME)} puts all of that on your side of the table. Don doesn&rsquo;t bid on the projects he advises on, so his answers are about what&rsquo;s right for you.</p>
    <ul class="creds"><li><strong class="num">{C.YEARS} years</strong>as a general contractor</li><li><strong>Where it began</strong>Plastering</li><li><strong>Licenses</strong>{csl} · {hic}</li><li><strong>Area</strong>{esc(C.AREA_SENTENCE)}</li></ul>
  </div>
</div></section>
<section class="section dark rv" aria-labelledby="trades-h"><div class="wrap split rev">
  <div>{eyebrow('What he knows')}<h2 id="trades-h">The trades, the towns and the business.</h2>
  <p class="lede" style="margin-top:24px">Most experts know one system. Don knows the order everything goes in, where the trades collide, how the towns work, and how to run the company that does the work.</p>
  <ul class="trades">{trades}</ul></div>
  <div><blockquote class="quote">&ldquo;{ph('A line from Don in his own words')}&rdquo;</blockquote><p class="quote-by">{C.PERSON}</p></div>
</div></section>
<section class="section rv" aria-labelledby="how-don-h"><div class="wrap">
  <div class="head"><div>{eyebrow('How Don works')}<h2 id="how-don-h">Straight answers, in writing.</h2></div>
  <p class="lede">Every session ends with short written notes: what was decided, what to watch for and what to do next.</p></div>
  {help_grid([("Plain talk", "No jargon and no selling. If something is a bad idea, he'll tell you and explain why."), ("Your side only", "He doesn't bid on the jobs he advises on, and any payment from a trade partner is disclosed before you hire them."), ("Knows the limits", "When a project needs a stamped drawing, an engineer, an attorney or a licensed trade, he'll say so and help you find one."), ("Local", "Waltham, Belmont, Westford and the towns between: the building departments, the soils, the old houses and the trades.")])}
</div></section>
''' + cta_band()
    person = {"@context": "https://schema.org", "@type": "Person", "name": C.PERSON, "jobTitle": "Founder", "worksFor": {"@id": U + "/#business"}, "knowsAbout": C.TRADES}
    return head('About Don Cusano | Cusano Building Advisory', 'Don Cusano started as a plasterer and spent 40+ years as a general contractor west of Boston. Now his experience is on your side of the table.',
                'about.html', [ORG, person, breadcrumb('About Don', 'about.html')]) + header('about.html') + body + footer()


def faq():
    groups, qa = [], []
    for g, items in C.FAQ:
        dets = ''.join(f'<details><summary>{esc(q)}<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{esc(a)}</p></div></details>' for q, a in items)
        groups.append(f'<div class="faq-group rv"><h2>{esc(g)}</h2><div class="faq">{dets}</div></div>')
        qa += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": qa}
    body = page_hero('FAQ', 'Questions, answered plainly.', 'How the fit call works, what Don does for homeowners and builders, billing and financing. Anything else, ask on your fit call.', 'FAQ') + \
        f'<section class="section"><div class="wrap"><div class="narrow">{"".join(groups)}</div></div></section>' + cta_band()
    return head('FAQ | Cusano Building Advisory', 'How the free fit call works, why consultations are paid, help for homeowners and builders, billing, travel and construction financing.',
                'faq.html', [ORG, ld, breadcrumb('FAQ', 'faq.html')]) + header('faq.html') + body + footer()


def contact():
    opts = [('hourly', f'Hourly session ({money(C.RATE)}/hr)'), ('basement-plan', 'Basement & Remodel Plan ($950)')] + \
        [(t['slug'], f'{t["name"]} ({money(t["price"])}/mo)') for t in C.RETAINERS] + \
        [(t['slug'], f'{t["name"]} (${t["price"]} {t["unit"]})') for t in C.BUILDER_PLANS] + \
        [('review', 'A fixed-fee review'), ('financing', 'A construction loan')]
    plan_opts = ''.join(f'<option value="{v}">{esc(l)}</option>' for v, l in opts)
    roles = ['Homeowner', 'General contractor', 'Trade business', 'Developer / investor', 'Buyer']
    chips = ''.join(f'<label><input type="radio" name="role" value="{r}"{" required" if i == 0 else ""}><span>{r}</span></label>' for i, r in enumerate(roles))
    phone_line = f'<a class="contact-line" href="tel:{C.PHONE_E164}">{icon("phone")}{C.PHONE}</a>' if C.PHONE else f'<p class="contact-line">{icon("phone")}{ph("Phone number")}</p>'
    body = page_hero('Book a fit call', 'Book a free 15&#8209;minute fit&nbsp;call.',
                     'Tell us what you&rsquo;re building. Don will call to hear about the project and confirm he&rsquo;s the right person. It isn&rsquo;t a consultation: advice starts with your first paid session.', 'Contact') + f'''
<section class="section"><div class="wrap contact-grid">
  <div class="form-card rv">
    <h2>Request your fit call</h2>
    <p class="muted">We reply within one business day to set a time.</p>
    <form name="fit-call" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="company_url" id="fit-form">
      <input type="hidden" name="form-name" value="fit-call">
      <p class="hp"><label>Leave this empty <input name="company_url" tabindex="-1" autocomplete="off"></label></p>
      <div class="form-grid">
        <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
        <div class="field full"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        <div class="field full"><fieldset><legend>You are a&hellip;</legend><div class="chips">{chips}</div></fieldset></div>
        <div class="field"><label for="f-town">Project town</label><input id="f-town" name="town" autocomplete="address-level2" placeholder="e.g. Belmont"></div>
        <div class="field"><label for="f-type">Project type</label><select id="f-type" name="project_type"><option value="">Choose one</option><option>Basement</option><option>Remodel or addition</option><option>Single-family build</option><option>Multi-family or multi-unit</option><option>Condo project</option><option>First house to sell or rent</option><option>Growing my business</option><option>Other</option></select></div>
        <div class="field"><label for="f-stage">Stage</label><select id="f-stage" name="stage"><option value="">Choose one</option><option>Planning or design</option><option>Getting bids</option><option>Permitting</option><option>Under construction</option><option>Problem on a job</option><option>Buying a property</option></select></div>
        <div class="field"><label for="f-interest">Interested in <span class="opt">(optional)</span></label><select id="f-interest" name="interest"><option value="">Not sure yet</option>{plan_opts}</select></div>
        <div class="field full"><label for="f-msg">What are you building, and where are you stuck?</label><textarea id="f-msg" name="message" required></textarea></div>
      </div>
      <button class="btn btn-p" type="submit">Request my fit call {ARROW}</button>
      <p class="form-status" role="status" aria-live="polite"></p>
      <p class="form-note">By sending this you agree we can contact you about your inquiry. See our <a href="privacy.html">privacy policy</a>.</p>
    </form>
  </div>
  <aside>
    <div class="aside-block rv"><h2>What happens next</h2><ol><li>We reply within one business day to set a time.</li><li>Don calls for 15 minutes to hear about your project.</li><li>If it&rsquo;s a fit, you get a link to book and prepay your first session or plan.</li></ol></div>
    <div class="aside-block rv"><h2>Reach us directly</h2>
      <a class="contact-line" href="mailto:{C.EMAIL}">{icon('mail')}{C.EMAIL}</a>
      {phone_line}
      <p class="contact-line">{icon('clock')}{HOURS_HTML}</p>
      <div class="map-card">{area_map()}<a href="{MAPS_URL}" target="_blank" rel="noopener"><span>Based in {BASE_HTML}. Open in Google Maps</span>{icon('ext')}</a></div>
    </div>
  </aside>
</div></section>
'''
    return head('Book a Free Fit Call | Cusano Building Advisory', 'Request a free 15-minute fit call with Don Cusano. Tell us what you are building; advice starts with your first paid session.',
                'contact.html', [ORG, breadcrumb('Book a fit call', 'contact.html')]) + header('contact.html') + body + footer()

def legal(kind):
    today = 'December 2026'
    if kind == 'privacy':
        h1, path, title, desc = 'Privacy policy', 'privacy.html', 'Privacy Policy | Cusano Building Advisory', 'How Cusano Building Advisory collects, uses and protects the information you share through this website.'
        prose = f'''<p>Last updated {today}.</p>
<p>{esc(C.NAME)} (&ldquo;we&rdquo;) respects your privacy. This policy explains what we collect through this website and how we use it.</p>
<h2>What we collect</h2><ul><li>Details you send through the fit-call form: name, phone, email, project town, project details and anything else you choose to include.</li><li>Basic, aggregated usage data if we enable privacy-friendly analytics. We do not use advertising cookies.</li></ul>
<h2>How we use it</h2><ul><li>To respond to your inquiry, schedule calls and provide the services you book.</li><li>To send invoices and engagement letters.</li><li>We do not sell your information. If you ask for a financing introduction, we share your contact details with our affiliated lender only with your permission.</li></ul>
<h2>Where it is stored</h2><p>Form submissions are processed by our website host (Netlify) and delivered to our business email. Payment details are handled by our payment processor ({ph('Stripe or Square')}) and are never stored by us.</p>
<h2>Texts and calls</h2><p>If you text or call us, we use your number only to communicate about your project. Reply STOP to any text to opt out.</p>
<h2>How long we keep it</h2><p>We keep inquiry and client records for as long as needed to provide services and meet legal and tax obligations, then delete them.</p>
<h2>Your choices</h2><p>You can ask us to see, correct or delete the information we hold about you by emailing <a href="mailto:{C.EMAIL}">{C.EMAIL}</a>.</p>
<h2>Children</h2><p>This site is for adults planning construction projects and is not directed at children.</p>
<h2>Changes</h2><p>We will post any changes to this policy on this page.</p>'''
    else:
        h1, path, title, desc = 'Terms of service', 'terms.html', 'Terms of Service | Cusano Building Advisory', 'Terms for using this website and booking advisory services with Cusano Building Advisory, including the limits of construction advice.'
        prose = f'''<p>Last updated {today}. These terms cover use of this website and summarize how our advisory services work. Each engagement is also governed by a written engagement letter, which takes priority if the two differ.</p>
<h2>What we provide</h2><p>{esc(C.NAME)} provides construction advice, reviews and cost estimates based on {C.PERSON}&rsquo;s experience. Advice reflects the information you provide and the conditions observed at the time.</p>
<h2>What we don&rsquo;t provide</h2><ul><li>We are not a building official, and our advice is not an inspection, permit approval or certification of code compliance. Your local building official has final authority.</li><li>We are not licensed architects, professional engineers, home inspectors, electricians, plumbers or real estate appraisers. Where a project needs a stamped design, structural calculation, licensed inspection or appraisal, we will tell you and help you find the right professional.</li><li>Nothing we provide is legal, tax or financial advice.</li><li>We do not warrant work performed by contractors, subcontractors or suppliers, including those we introduce. You hire and pay them directly.</li></ul>
<h2>Fit calls and fees</h2><p>The 15-minute fit call is free and does not include technical advice. All other services are paid in advance at the prices on our <a href="pricing.html">pricing page</a> unless your engagement letter says otherwise. Cancellation, rollover and travel terms are set out on the pricing page.</p>
<h2>Refunds</h2><p>If we cancel a session or cannot deliver a service you have paid for, the unused fee is refunded in full. Pack and monthly-plan terms are on the pricing page and in your engagement letter.</p>
<h2>Referrals and affiliated companies</h2><p>If we would receive any referral fee or commission from a trade partner, we disclose it before you hire them. Our family-owned lender is a separate company; using it is never required.</p>
<h2>Limitation of liability</h2><p>To the extent permitted by law, our total liability for any engagement is limited to the fees you paid for that engagement.</p>
<h2>Website content</h2><p>Content on this site is general information, not advice for your specific project. Prices may change; the price confirmed when you book applies.</p>
<h2>Governing law</h2><p>These terms are governed by the laws of the Commonwealth of Massachusetts.</p>
<h2>Contact</h2><p><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p>'''
    body = page_hero(h1, h1 + '.', 'In plain English. Questions? Email us.', 'Legal') + f'<section class="section tight"><div class="wrap prose">{prose}</div></section>'
    return head(title, desc, path, [breadcrumb(h1, path)]) + header('') + body + footer()


def thanks():
    body = f'''<section class="center-page"><div class="wrap"><div class="narrow">
  {eyebrow('Request received')}
  <h1>Thanks. We&rsquo;ll be in touch within one business day.</h1>
  <p class="lede" style="margin-top:24px">We&rsquo;ll reply to set a time for your 15-minute fit call with Don. If anything is urgent, email <a href="mailto:{C.EMAIL}">{C.EMAIL}</a>.</p>
  <div class="cta-row"><a class="btn btn-p" href="pricing.html">Review pricing {ARROW}</a><a class="btn btn-s" href="index.html">Back to home</a></div>
</div></div></section>'''
    h = head('Thank You | Cusano Building Advisory', 'Your fit-call request has been received. We will reply within one business day.', 'thanks.html')
    return h.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"') + header('') + body + footer()


def notfound():
    body = f'''<section class="center-page"><div class="wrap"><div class="narrow">
  <p class="big num">404</p>
  <h1>That page isn&rsquo;t on the&nbsp;plans.</h1>
  <p class="lede" style="margin-top:24px">The page you were looking for has moved or never existed.</p>
  <div class="cta-row"><a class="btn btn-p" href="index.html">Go to home {ARROW}</a><a class="btn btn-s" href="contact.html">Book a fit call</a></div>
</div></div></section>'''
    h = head('Page Not Found | Cusano Building Advisory', 'The page you were looking for could not be found.', '404.html')
    return h.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"') + header('') + body + footer()



PAGES = {'index.html': index, 'homeowners.html': homeowners, 'builders.html': builders, 'pricing.html': pricing, 'financing.html': financing,
         'about.html': about, 'faq.html': faq, 'contact.html': contact, 'privacy.html': lambda: legal('privacy'), 'terms.html': lambda: legal('terms'),
         'thanks.html': thanks, '404.html': notfound}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    old = os.path.join(OUT, 'services.html')
    if os.path.exists(old):
        os.remove(old)
    for name, fn in PAGES.items():
        doc = fn()
        assert doc.count('<h1') == 1, name
        with open(os.path.join(OUT, name), 'w') as f:
            f.write(doc)
        print('wrote', name, len(doc))
    prio = {'index.html': '1.0', 'homeowners.html': '0.9', 'builders.html': '0.9', 'pricing.html': '0.9', 'financing.html': '0.8', 'contact.html': '0.8',
            'about.html': '0.7', 'faq.html': '0.7', 'privacy.html': '0.2', 'terms.html': '0.2'}
    urls = ''.join(f'  <url><loc>{U}/{"" if n == "index.html" else n}</loc><priority>{p}</priority></url>\n' for n, p in prio.items())
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nAllow: /\n\nUser-agent: ClaudeBot\nAllow: /\n\nUser-agent: PerplexityBot\nAllow: /\n\nUser-agent: Google-Extended\nAllow: /\n\nSitemap: {U}/sitemap.xml\n')
    home = '\n'.join(f'- {n}: {fee(p)}. {d}' for n, p, d, _ in C.HOME_FIXED)
    tiers = '\n'.join(f'- {t["name"]}: ${t["price"]:,}/month. {t["for"]}' for t in C.RETAINERS)
    bplans = '\n'.join(f'- {t["name"]}: ${t["price"]} {t["unit"]}. {t["for"]}' for t in C.BUILDER_PLANS)
    bfixed = '\n'.join(f'- {n}: {fee(p)}. {d}' for n, p, d, _ in C.BUILDER_FIXED)
    open(os.path.join(OUT, 'llms.txt'), 'w').write(f'''# {C.NAME}

> Paid building advice from {C.PERSON}, a general contractor for more than 40 years who started as a plasterer, serving {C.AREA_SENTENCE} in Massachusetts. Homeowners: basements and remodels. Builders and contractors: single-family, multi-family, multi-unit and condo projects, first houses to break into real estate, and business development. Construction loans for builders and investors come from a separate family-owned lending company.

The first 15-minute fit call is free and is not a consultation. All advice is paid. Don does not bid on projects he advises on. He is not a building official, home inspector, licensed electrician or plumber, architect, engineer or appraiser.

## Hourly
- ${C.RATE}/hour. First session one-hour minimum; then 30-minute minimum, 15-minute increments. Packs: 5 hours $1,150; 10 hours $2,150.

## Homeowners
{home}
{tiers}

## Builders and contractors
{bplans}
{bfixed}

## Pages
- [Homeowners]({U}/homeowners.html)
- [Builders]({U}/builders.html)
- [Financing]({U}/financing.html)
- [Pricing]({U}/pricing.html)
- [About Don]({U}/about.html)
- [FAQ]({U}/faq.html)
- [Book a fit call]({U}/contact.html)
''')
    print('wrote sitemap.xml, robots.txt, llms.txt')
