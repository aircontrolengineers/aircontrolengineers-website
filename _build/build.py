"""
Air Control Engineers — static site builder.

Run from anywhere:  python website/_build/build.py
It writes every .html page plus sitemap.xml into the website/ folder.
Edit text here (or the content modules) and re-run; no other tooling needed.
"""
import json
import os
import re
import datetime
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from content_pages import PAGES          # home, about, services, products, projects, faq, contact, privacy, 404, journal index
from content_journal import ARTICLES     # journal articles

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.aircontrolengineerskum.com"
BUILD_DATE = datetime.date(2026, 11, 9).isoformat()

BIZ = {
    "name": "Air Control Engineers",
    "phone1": "+91 97885 05743", "tel1": "+919788505743",
    "phone2": "+91 99445 34393", "tel2": "+919944534393",
    "phone3": "+91 90808 27175", "tel3": "+919080827175",
    "wa": "919788505743",
    "email": "saranaircontrolengineers@gmail.com",
    "addr1": "No. 1/7, Thiruvidaimaruthur Main Road,",
    "addr2": "Ullur, Kumbakonam – 612 001",
}

# ---------------------------------------------------------------- icons
ICONS = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrowup": '<path d="m18 15-6-6-6 6"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "checkc": '<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "minus": '<circle cx="12" cy="12" r="10"/><path d="M8 12h8"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9l-3.8 3.8z"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/><path d="m9 16 2 2 4-4"/>',
    "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/>',
    "snow": '<path d="M12 2v20M2 12h20M4.9 4.9l14.2 14.2M19.1 4.9 4.9 19.1"/><path d="m9 4 3 2 3-2M9 20l3-2 3 2M4 9l2 3-2 3M20 9l-2 3 2 3"/>',
    "truck": '<path d="M10 17h4V5H2v12h3"/><path d="M20 17h2v-3.3a1 1 0 0 0-.2-.6L18.3 9H14v8h1"/><circle cx="7.5" cy="17.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>',
    "box": '<path d="M21 8 12 3 3 8v8l9 5 9-5V8z"/><path d="m3 8 9 5 9-5M12 13v8"/>',
    "network": '<rect x="9" y="2" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="16" y="16" width="6" height="6" rx="1"/><path d="M12 8v4M5 16v-2h14v2"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
    "award": '<circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/>',
    "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21.2l8.8-8.8a5.5 5.5 0 0 0 0-7.8z"/>',
    "chat": '<path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.6A8.5 8.5 0 1 1 21 11.5z"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "thumb": '<path d="M7 10v12M15 5.9 14 10h5.8a2 2 0 0 1 1.9 2.6l-2.3 8a2 2 0 0 1-1.9 1.4H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.8a2 2 0 0 0 1.8-1.1L12 2a3.1 3.1 0 0 1 3 3.9z"/>',
    "gauge": '<path d="m12 14 4-4"/><path d="M3.3 19a10 10 0 1 1 17.4 0"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.2-6"/>',
    "building": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
    "hospital": '<path d="M12 6v4M14 8h-4"/><path d="M18 22V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v18"/><path d="M4 22h16M10 22v-4h4v4"/>',
    "grad": '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
    "gem": '<path d="M6 3h12l4 6-10 13L2 9z"/><path d="M11 3 8 9l4 13 4-13-3-6M2 9h20"/>',
    "home": '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
    "rings": '<circle cx="9" cy="14" r="6"/><circle cx="15" cy="14" r="6"/><path d="m10 4 2-2 2 2"/>',
    "bed": '<path d="M2 4v16M2 8h18a2 2 0 0 1 2 2v10M2 17h20M6 8v9"/>',
    "fan": '<path d="M12 12c-3-5-1-9 2-9s3 4-2 9zM12 12c5-3 9-1 9 2s-4 3-9-2zM12 12c3 5 1 9-2 9s-3-4 2-9zM12 12c-5 3-9 1-9-2s4-3 9 2z"/>',
    "thermo": '<path d="M14 14.8V4a2 2 0 0 0-4 0v10.8a4 4 0 1 0 4 0z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "handshake": '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.9-3.9a3 3 0 0 0-4.2 0l-.9.9a1 1 0 1 1-3-3l2.8-2.8a5.8 5.8 0 0 1 7.1-.9l.5.3a2 2 0 0 0 1.4.2L21 3"/><path d="m21 2 1 11h-2M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3M3 4h8"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5v15z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
    "wind": '<path d="M17.7 7.7A2.5 2.5 0 1 1 19.5 12H2M9.6 4.6A2 2 0 1 1 11 8H2M12.6 19.4A2 2 0 1 0 14 16H2"/>',
    "wa": None,  # filled glyph, handled below
}
WA_GLYPH = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.3A11.8 11.8 0 0 0 1.7 17.6L0 24l6.5-1.7A11.8 11.8 0 0 0 24 12c0-3.2-1.2-6.1-3.5-8.5z"/></svg>')


def icon(name):
    if name == "wa":
        return WA_GLYPH
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICONS[name] + '</svg>')


def render_tokens(html):
    """Replace {{i:name}} with inline SVG icons and {{KEY}} with business data."""
    html = re.sub(r"\{\{i:([a-z]+)\}\}", lambda m: icon(m.group(1)), html)
    html = re.sub(r"\{\{([a-z0-9]+)\}\}", lambda m: BIZ.get(m.group(1), m.group(0)), html)
    return html


# ---------------------------------------------------------------- shared chrome
NAV = [
    ("index.html", "Home"), ("about.html", "About"), ("services.html", "Services"),
    ("products.html", "Products"), ("projects.html", "Projects"), ("journal.html", "Journal"),
    ("faq.html", "FAQ"), ("contact.html", "Contact"),
]

AIRFLOW = """<div class="airflow" aria-hidden="true"><svg viewBox="0 0 1440 600" preserveAspectRatio="none">
<g class="drift"><path d="M0 330 C 240 270, 480 400, 720 340 S 1200 260, 1440 320"/><path d="M0 370 C 260 310, 500 440, 740 380 S 1210 300, 1440 360"/><path d="M0 410 C 280 350, 520 480, 760 420 S 1220 340, 1440 400"/><path d="M0 450 C 300 390, 540 520, 780 460 S 1230 380, 1440 440"/></g>
<g class="drift-2"><path d="M0 250 C 260 200, 520 320, 760 260 S 1220 190, 1440 240"/><path d="M0 210 C 260 160, 520 280, 760 220 S 1220 150, 1440 200"/><path d="M0 490 C 300 430, 560 560, 800 500 S 1240 420, 1440 480"/></g>
<path class="dash" d="M0 300 C 240 240, 480 370, 720 310 S 1200 230, 1440 290"/>
<path class="red drift" d="M0 395 C 260 330, 520 470, 760 405 S 1220 320, 1440 380"/>
</svg></div>"""


def head(title, desc, path, image="assets/img/og-image.jpg", extra_ld=None, ptype="website"):
    url = SITE + "/" + ("" if path == "index.html" else path)
    ld = [{
        "@context": "https://schema.org",
        "@type": "HVACBusiness",
        "@id": SITE + "/#business",
        "name": "Air Control Engineers",
        "alternateName": "ACE Kumbakonam",
        "description": "Authorised Daikin dealer and HVAC contractor in Kumbakonam since 2010: installation, AMC, breakdown repair, VRV, ductable and central air conditioning across Tamil Nadu.",
        "url": SITE + "/",
        "logo": SITE + "/assets/img/logo.png",
        "image": SITE + "/assets/img/og-image.jpg",
        "telephone": BIZ["tel1"],
        "email": BIZ["email"],
        "foundingDate": "2010",
        "founder": {"@type": "Person", "name": "R. Saravanan", "jobTitle": "Founder & Managing Director"},
        "address": {"@type": "PostalAddress", "streetAddress": "No. 1/7, Thiruvidaimaruthur Main Road, Ullur",
                    "addressLocality": "Kumbakonam", "postalCode": "612001", "addressRegion": "Tamil Nadu", "addressCountry": "IN"},
        "areaServed": ["Kumbakonam", "Thanjavur", "Swamimalai", "Papanasam", "Thiruvaduthurai", "Mayiladuthurai", "Sirkazhi",
                       "Thirukkadaiyur", "Nagapattinam", "Karaikal", "Thiruthuraipoondi", "Jayankondam", "Ariyalur", "Perambalur", "Trichy", "Salem"],
        "contactPoint": [{"@type": "ContactPoint", "telephone": BIZ["tel1"], "contactType": "customer service", "availableLanguage": ["English", "Tamil"]}],
        "memberOf": ["BNI", "YES Kumbakonam", "Rotary Club of Holy Town", "JCI Kumbakonam"],
    }]
    if extra_ld:
        ld.extend(extra_ld if isinstance(extra_ld, list) else [extra_ld])
    ld_html = "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" for x in ld)
    return f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#241964">
<meta property="og:type" content="{ptype}">
<meta property="og:site_name" content="Air Control Engineers">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{image}">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="assets/img/icon-192.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Saira+Condensed:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css">
{ld_html}
</head>"""


def header(active):
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a>' for href, label in NAV)
    return f"""<body>
<a class="skip-link" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
  <div class="topbar__left">
    <span class="topbar__item"><span class="pulse-dot"></span> Service helpline open: emergency support for critical sites</span>
  </div>
  <div class="topbar__right">
    <a class="topbar__item" href="mailto:{{{{email}}}}">{{{{i:mail}}}} {{{{email}}}}</a>
    <span class="topbar__item">{{{{i:pin}}}} Ullur, Kumbakonam</span>
  </div>
</div></div>
<header class="site-header"><div class="wrap">
  <a class="brand" href="index.html" aria-label="Air Control Engineers, home"><img src="assets/img/logo.png" alt="Air Control Engineers" width="200" height="40"></a>
  <nav class="nav" id="site-nav" aria-label="Main">{links}</nav>
  <div class="header-cta">
    <a class="header-phone" href="tel:{{{{tel1}}}}"><small>Call / WhatsApp</small><strong>{{{{phone1}}}}</strong></a>
    <a class="btn btn--sm" href="contact.html#book">Book Service {{{{i:arrow}}}}</a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button>
  </div>
</div></header>
<main id="main">"""


def footer():
    return """</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <img class="flogo" src="assets/img/logo-white.png" alt="Air Control Engineers" width="220" height="44" loading="lazy">
        <p>Heating · Ventilation · Air Conditioning. Kumbakonam's service-first HVAC partner and authorised Daikin dealer since 2010.</p>
        <div class="footer-badges"><span>DAIKIN Authorised Dealer</span><span>BNI</span><span>YES</span><span>Rotary</span><span>JCI</span></div>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="about.html">About us</a></li>
          <li><a href="services.html">Services &amp; AMC</a></li>
          <li><a href="products.html">Daikin products</a></li>
          <li><a href="projects.html">Projects &amp; clients</a></li>
          <li><a href="journal.html">Journal</a></li>
          <li><a href="faq.html">FAQs</a></li>
        </ul>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
          <li><a href="services.html#amc">Annual Maintenance (AMC)</a></li>
          <li><a href="services.html#preventive">Preventive maintenance</a></li>
          <li><a href="services.html#repairs">Breakdown repairs</a></li>
          <li><a href="services.html#installation">Installation &amp; shifting</a></li>
          <li><a href="products.html#vrv">VRV &amp; central systems</a></li>
          <li><a href="products.html#calculator">AC size calculator</a></li>
        </ul>
      </div>
      <div>
        <h4>Head Office</h4>
        <ul class="footer-contact">
          <li>{{i:pin}}<span>{{addr1}}<br>{{addr2}}</span></li>
          <li>{{i:phone}}<span><a href="tel:{{tel1}}">{{phone1}}</a><br><a href="tel:{{tel2}}">{{phone2}}</a><br><a href="tel:{{tel3}}">{{phone3}}</a></span></li>
          <li>{{i:mail}}<a href="mailto:{{email}}">{{email}}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Air Control Engineers, Kumbakonam. All rights reserved.</span>
      <span><a href="privacy.html">Privacy</a> · <a href="sitemap.xml">Sitemap</a> · Daikin is a trademark of Daikin Industries, Ltd.</span>
    </div>
  </div>
  <div class="footer-word" aria-hidden="true">KEEP YOU COOL</div>
</footer>
<div class="fab">
  <button class="top" aria-label="Back to top">{{i:arrowup}}</button>
  <a class="call" href="tel:{{tel1}}" aria-label="Call Air Control Engineers">{{i:phone}}</a>
  <a class="wa" href="https://wa.me/{{wa}}?text=Hello%20Air%20Control%20Engineers%2C%20I%20need%20help%20with%20my%20AC." target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{{i:wa}}</a>
</div>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""


def page_hero(eyebrow, title, lead, crumb):
    return f"""<section class="page-hero">{AIRFLOW}
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>{crumb}</span></nav>
    <span class="eyebrow">{eyebrow}</span>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>"""


def cta_block():
    return """<section class="section--tight"><div class="wrap">
  <div class="cta" data-reveal>""" + AIRFLOW + """
    <div>
      <span class="eyebrow">Get in touch</span>
      <h2>Let's keep you cool.</h2>
      <p class="mb-0">One call or WhatsApp message, and our team takes care of the rest: survey, installation, AMC or an urgent breakdown.</p>
    </div>
    <div class="btn-row">
      <a class="btn" href="tel:{{tel1}}">{{i:phone}} {{phone1}}</a>
      <a class="btn btn--ghost" href="https://wa.me/{{wa}}" target="_blank" rel="noopener">{{i:wa}} WhatsApp us</a>
    </div>
  </div>
</div></section>"""


def write(path, html):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


def build():
    helpers = {"AIRFLOW": AIRFLOW, "page_hero": page_hero, "cta": cta_block, "icon": icon,
               "ARTICLES": ARTICLES, "post_card": post_card}
    urls = []
    for p in PAGES:
        body = p["body"](helpers) if callable(p["body"]) else p["body"]
        html = head(p["title"], p["desc"], p["path"], extra_ld=p.get("ld")) + header(p.get("nav", p["path"])) + body + footer()
        write(p["path"], render_tokens(html))
        if p.get("sitemap", True):
            urls.append((p["path"], p.get("priority", "0.8")))

    for a in ARTICLES:
        ld = {
            "@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["desc"],
            "datePublished": a["date"], "dateModified": a["date"], "image": SITE + "/assets/img/" + a["img"],
            "author": {"@type": "Organization", "name": "Air Control Engineers"},
            "publisher": {"@id": SITE + "/#business"}, "mainEntityOfPage": SITE + "/" + a["slug"],
        }
        sources = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in a["sources"])
        nice_date = datetime.date.fromisoformat(a["date"]).strftime("%d %b %Y")
        others = [o for o in ARTICLES if o["slug"] != a["slug"]][:3]
        more = "".join(post_card(o) for o in others)
        body = f"""<section class="page-hero">{AIRFLOW}
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="journal.html">Journal</a><span aria-hidden="true">/</span><span>{a['cat']}</span></nav>
    <span class="eyebrow">{a['cat']}</span>
    <h1 style="max-width:22ch;text-transform:none">{a['title']}</h1>
    <div class="article-meta"><span>{{{{i:calendar}}}} {nice_date}</span><span>{a['read']} min read</span><span>By the ACE engineering team</span></div>
  </div>
</section>
<div class="wrap"><figure class="article__cover"><img src="assets/img/{a['img']}" alt="{a['alt']}" width="1400" height="600"></figure></div>
<article class="article wrap section" style="padding-top:0">
{a['body']}
  <div class="sources"><h4>Sources &amp; further reading</h4><ol>{sources}</ol></div>
  <div class="author-box"><img src="assets/img/founder-saravanan.jpg" alt="R. Saravanan" width="64" height="64" loading="lazy">
    <div><strong>Reviewed by R. Saravanan</strong><span>Founder &amp; Managing Director, Air Control Engineers · 16+ years in HVAC</span></div></div>
</article>
<section class="section section--alt"><div class="wrap">
  <div class="section-head"><div><span class="eyebrow">Keep reading</span><h2>More from the journal</h2></div></div>
  <div class="posts">{more}</div>
</div></section>
""" + cta_block()
        html = head(a["title"] + " | Air Control Engineers", a["desc"], a["slug"], image="assets/img/" + a["img"], extra_ld=ld, ptype="article") + header("journal.html") + body + footer()
        write(a["slug"], render_tokens(html))
        urls.append((a["slug"], "0.6"))

    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, pr in urls:
        loc = SITE + "/" + ("" if path == "index.html" else path)
        sm.append(f"  <url><loc>{loc}</loc><lastmod>{BUILD_DATE}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>\n")
    write("sitemap.xml", "\n".join(sm))
    print("Built", len(urls), "pages into", ROOT)


def post_card(a, feature=False):
    nice_date = datetime.date.fromisoformat(a["date"]).strftime("%d %b %Y")
    cls = "post post--feature" if feature else "post"
    return f"""<a class="{cls}" href="{a['slug']}" data-reveal>
  <div class="post__media"><img src="assets/img/{a['img']}" alt="{a['alt']}" loading="lazy" width="800" height="500"><span class="tag tag--red">{a['cat']}</span></div>
  <div class="post__body"><div class="post__meta"><span>{nice_date}</span><span>{a['read']} min read</span></div>
    <h3>{a['title']}</h3><p>{a['desc']}</p><span class="link-arrow">Read article {{{{i:arrow}}}}</span></div>
</a>"""


if __name__ == "__main__":
    build()
