"""Page bodies. Tokens: {{i:icon}} = inline SVG icon, {{phone1}} etc. = business data (see build.py BIZ)."""
import json
import re
from content_data import (SERVICES, WHY, PRODUCTS, ALSO, CLIENTS, ALSO_TRUSTED, SECTORS, REGIONS, FAQ, region_map_svg)


# ------------------------------------------------------------------ partials
def stats_strip():
    return """<div class="dealer-strip"><div class="wrap"><div class="dealer-strip__inner" data-reveal>
  <div class="stat"><div class="stat__num"><span data-count="16">16</span><span class="plus">+</span></div><div class="stat__label">Years of experience, since 2010</div></div>
  <div class="stat"><div class="stat__num"><span data-count="3000" data-comma>3,000</span><span class="plus">+</span></div><div class="stat__label">Tons of refrigeration installed</div></div>
  <div class="stat"><div class="stat__num"><span data-count="25">25</span><span class="plus">+</span></div><div class="stat__label">Marriage halls cooled in and around Kumbakonam</div></div>
  <div class="stat"><div class="stat__num"><span data-count="20">20</span><span class="plus">+</span></div><div class="stat__label">Cities served across Tamil Nadu</div></div>
</div></div></div>"""


def service_cards(link=True):
    out = []
    for n, (sid, ic, title, short, _) in enumerate(SERVICES, 1):
        more = f'<a class="link-arrow" href="services.html#{sid}">Learn more {{{{i:arrow}}}}</a>' if link else ""
        out.append(f"""<article class="card" data-reveal data-reveal-delay="{(n - 1) % 3}">
  <span class="card__num">0{n}</span><div class="icon-box">{{{{i:{ic}}}}}</div>
  <h3>{title}</h3><p>{short}</p>{('<div style="margin-top:16px">' + more + '</div>') if link else ''}
</article>""")
    return '<div class="grid grid-3">' + "".join(out) + "</div>"


def why_block():
    items = "".join(
        f'<div class="why__item" data-reveal data-reveal-delay="{i % 3}"><span class="why__num">0{i + 1}</span><div><h3>{t}</h3><p>{d}</p></div></div>'
        for i, (t, d) in enumerate(WHY))
    return f"""<section class="section section--navy" style="overflow:hidden">
  <div class="wrap" style="position:relative;z-index:2">
    <div class="section-head">
      <div><span class="eyebrow">Why choose us</span><h2>Six reasons clients stay with us for years.</h2></div>
      <p class="lead">An air conditioner is only as good as the service behind it. That belief has shaped every job we have done since 2010.</p>
    </div>
    <div class="why">{items}</div>
    <div class="spares-banner" data-reveal>
      {{{{i:sun}}}}
      <div><h3>Genuine Spare Parts Available</h3><p>Genuine Daikin spares kept in stock for faster repairs and lasting performance.</p></div>
      <a class="btn btn--white" href="contact.html#book">Request a part {{{{i:arrow}}}}</a>
    </div>
  </div>
</section>"""


def product_card(p, i=0):
    pid, cat, img, title, short, ideal, _ = p
    pills = "".join(f'<span class="pill">{x}</span>' for x in ideal)
    label = {"residential": "Residential", "commercial": "Commercial", "central": "Central & VRV"}[cat]
    return f"""<a class="product" href="products.html#{pid}" data-cat="{cat}" data-reveal data-reveal-delay="{i % 3}">
  <div class="product__media"><span class="tag">{label}</span><img src="assets/img/{img}" alt="Daikin {title}" loading="lazy"></div>
  <div class="product__body"><h3>{title}</h3><p>{short}</p><div class="pills">{pills}</div></div>
</a>"""


def product_tabs(target):
    return f"""<div class="tabs" role="tablist" data-tabs="{target}">
  <button class="tab" role="tab" aria-selected="true" data-filter="all">All systems</button>
  <button class="tab" role="tab" aria-selected="false" data-filter="residential">Residential</button>
  <button class="tab" role="tab" aria-selected="false" data-filter="commercial">Commercial</button>
  <button class="tab" role="tab" aria-selected="false" data-filter="central">Central &amp; VRV</button>
</div>"""


def also_strip():
    return '<div class="also-strip"><strong>Also available</strong>' + "".join(f"<span>{a}</span>" for a in ALSO) + "</div>"


def milestones():
    return """<div class="milestones" data-reveal>
  <div class="milestone"><strong>140 <em>TR</em></strong><p>The Delta's first 140 TR project, Pavalam Mahal (KRG), Kumbakonam.</p></div>
  <div class="milestone"><strong>25<em>+</em> Mahals</strong><p>Marriage halls air-conditioned in and around Kumbakonam.</p></div>
  <div class="milestone"><strong>All <em>Branches</em></strong><p>Every Kalyan Jewellers branch in the Delta region.</p></div>
  <div class="milestone"><strong>6 <em>Showrooms</em></strong><p>Jockey showrooms across the Delta region.</p></div>
</div>"""


def sectors_grid():
    out = []
    for i, (t, c, img, ic, cls) in enumerate(SECTORS):
        media = f'<img src="assets/img/{img}" alt="" loading="lazy">' if img else ""
        icon_html = f'<div class="icon-box" style="background:rgba(255,255,255,.15);color:#fff;margin-bottom:14px">{{{{i:{ic}}}}}</div>' if not img else ""
        out.append(f'<article class="sector {cls}" tabindex="0" data-reveal data-reveal-delay="{i % 3}">{media}<div class="sector__body">{icon_html}<h3>{t}</h3><p>{c}</p></div></article>')
    return '<div class="sectors" style="grid-auto-flow:dense">' + "".join(out) + "</div>"


def process(dark=False):
    steps = [("chat", "Call or WhatsApp", "Raise a service request in one message."),
             ("clock", "Quick Response", "We schedule a technician visit at the earliest."),
             ("wrench", "Diagnose & Fix", "Repaired on site with genuine spares."),
             ("thumb", "Follow-Up", "We check back that it runs perfectly.")]
    s = "".join(f'<div class="step" data-reveal data-reveal-delay="{i}"><div class="step__dot">{{{{i:{ic}}}}}</div><small>STEP 0{i + 1}</small><h3>{t}</h3><p>{d}</p></div>'
                for i, (ic, t, d) in enumerate(steps))
    return f'<div class="process">{s}</div>'


def helpline():
    return """<div class="helpline" data-reveal>
  <div><small>Service helpline · Call / WhatsApp</small><a class="big" href="tel:{{tel1}}">{{phone1}}</a><div style="color:rgba(255,255,255,.7);font-size:.92rem">Emergency support for critical sites</div></div>
  <div class="btn-row"><a class="btn" href="tel:{{tel1}}">{{i:phone}} Call now</a><a class="btn btn--wa" href="https://wa.me/{{wa}}?text=Hello%2C%20I%20need%20an%20AC%20service%20visit." target="_blank" rel="noopener">{{i:wa}} WhatsApp</a></div>
</div>"""


def marquee():
    names = [c[1] for c in CLIENTS]
    a = "".join(f'<span class="marquee__item"><i></i>{n}</span>' for n in names)
    b = "".join(f'<span class="marquee__item"><i></i>{n}</span>' for n in ALSO_TRUSTED + ["Kalyan Jewellers · All Delta branches", "Jockey · 6 showrooms"])
    return f"""<div class="marquee" aria-label="Clients"><div class="marquee__track">{a}{a}</div></div>
<div class="marquee marquee--rev" style="margin-top:14px" aria-hidden="true"><div class="marquee__track">{b}{b}</div></div>"""


def faq_items(groups, limit=None):
    out = []
    for g, items in groups:
        for q, a in items:
            out.append(f'<details class="faq"><summary>{q}</summary><div class="faq__a"><p>{a}</p></div></details>')
    return "".join(out[:limit] if limit else out)


def faq_ld():
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}}
        for _, items in FAQ for q, a in items]}


# ------------------------------------------------------------------ HOME
def home(h):
    posts = "".join(h["post_card"](a) for a in h["ARTICLES"][:3])
    prods = "".join(product_card(p, i) for i, p in enumerate(PRODUCTS[:6]))
    return f"""<section class="hero">{h['AIRFLOW']}
  <div class="wrap">
    <div>
      <span class="eyebrow">Heating · Ventilation · Air Conditioning</span>
      <h1>Your comfort.<br><span class="red">Our commitment.</span></h1>
      <p class="lead">Installation, AMC and round-the-clock support for homes, businesses and institutions across Tamil Nadu, from a single split AC to a 140 TR central plant. Kumbakonam's authorised Daikin dealer since 2010.</p>
      <div class="btn-row">
        <a class="btn" href="contact.html#book">Book a service visit {{{{i:arrow}}}}</a>
        <a class="btn btn--ghost" href="products.html">Explore Daikin range</a>
      </div>
      <div class="hero__tags"><span>Domestic</span><span>Commercial</span><span>Industrial</span><span>AMC</span></div>
    </div>
    <div class="hero__visual" data-reveal>
      <div class="hero__card"><img src="assets/img/technician.jpg" alt="Air Control Engineers technician servicing an electrical panel" width="900" height="1100">
        <div class="hero__caption"><small>Trained engineers &amp; technicians</small><strong>We don't disappear after the installation.</strong></div></div>
      <div class="hero__badge hero__badge--a"><span class="ico">{{{{i:award}}}}</span><div><strong style="color:#0097e0">DAIKIN</strong>Authorised Dealer</div></div>
      <div class="hero__badge hero__badge--b"><span class="ico">{{{{i:snow}}}}</span><div><strong>140 TR</strong>The Delta's first project<br>of its size</div></div>
    </div>
  </div>
</section>
{stats_strip()}

<section class="section"><div class="wrap split">
  <div class="image-stack" data-reveal>
    <img class="main" src="assets/img/sector-marriage-hall.jpg" alt="Air-conditioned banquet and marriage hall" loading="lazy">
    <img class="inset" src="assets/img/brazing.jpg" alt="Technician brazing copper refrigerant piping" loading="lazy">
    <div class="flag"><strong>2010</strong><span>Est. Kumbakonam</span></div>
  </div>
  <div data-reveal>
    <span class="eyebrow">Who we are</span>
    <h2>The Delta's trusted HVAC service partner since 2010.</h2>
    <p class="lead">Air Control Engineers is a Kumbakonam-based HVAC company, founded and led by Mr. R. Saravanan, and an authorised dealer for Daikin air conditioners.</p>
    <p>For over 16 years, homes, hospitals, schools, showrooms and marriage halls in more than 20 cities across Tamil Nadu have relied on us to keep their spaces cool. Every project, from a single split AC to a 140 TR central system, comes with a proper site study, neat and correct installation, and dependable after-sales service for the life of the system.</p>
    <div class="mv">
      <div><h4>Our mission</h4><p>To keep every space we cool running at its best, through honest advice, quality installation and service that responds when it matters.</p></div>
      <div><h4>Our promise</h4><p>100% customer satisfaction and a long-term relationship with every client, from the first site visit to every service call after.</p></div>
    </div>
    <div class="btn-row mt-3"><a class="btn btn--navy" href="about.html">Our story {{{{i:arrow}}}}</a></div>
  </div>
</div></section>

<section class="section section--alt"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">Our service promise</span><h2>One call, and we take care of the rest.</h2></div>
    <p class="lead">From AMC plans to emergency breakdowns, one team handles the full life of your air conditioning.</p>
  </div>
  {service_cards()}
</div></section>

{why_block()}

<section class="section"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">Product range · Authorised Daikin dealer</span><h2>The right system for every space.</h2></div>
    <p class="lead">From bedroom split ACs to VRV and AHU plants for hospitals and halls, we supply, install and service the complete Daikin line-up.</p>
  </div>
  {product_tabs('#home-products')}
  <div class="grid grid-3" id="home-products">{prods}</div>
  {also_strip()}
  <div class="center mt-3"><a class="btn btn--navy" href="products.html">View all 7 systems {{{{i:arrow}}}}</a></div>
</div></section>

<section class="section section--navy" style="overflow:hidden"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">Track record</span><h2>Proven across the Delta.</h2></div>
    <p class="lead">From the region's first 140 TR marriage hall to every Kalyan Jewellers branch in the Delta, our work is running every day.</p>
  </div>
  {milestones()}
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">Industries we serve</span><h2>Wherever comfort matters.</h2></div>
    <p class="lead">Mahals, hospitals, schools, jewellers, hotels, logistics yards and private villas: each with different loads, hours and expectations.</p>
  </div>
  {sectors_grid()}
</div></section>

<section class="section section--alt"><div class="wrap">
  <div class="center" style="margin-bottom:56px"><span class="eyebrow">How our support works</span><h2>Four steps to a perfectly running AC.</h2></div>
  {process()}
  {helpline()}
</div></section>

<section class="section"><div class="wrap founder">
  <div class="founder__photo" data-reveal><img src="assets/img/founder-saravanan.jpg" alt="Mr. R. Saravanan, Founder and Managing Director" loading="lazy">
    <div class="founder__name"><strong>Mr. R. Saravanan</strong><span>Founder &amp; Managing Director</span></div></div>
  <div data-reveal>
    <span class="eyebrow">From the founder's desk</span>
    <p class="quote">We don't disappear after the installation.</p>
    <p class="lead">"When I started Air Control Engineers in 2010, I made one promise to every customer: we will stay with you long after the work is done. An air conditioner keeps a hospital safe, a showroom welcoming and a wedding hall comfortable, so when it needs attention, we are there."</p>
    <div class="signature">R. Saravanan<small>Founder &amp; Managing Director, Air Control Engineers</small></div>
    <div class="btn-row mt-2"><a class="link-arrow" href="about.html#founder">Read the full letter {{{{i:arrow}}}}</a></div>
  </div>
</div></section>

<section class="section--tight section--alt"><div class="wrap">
  <p class="center eyebrow" style="display:flex;justify-content:center">Our major clients</p>
</div>{marquee()}<div class="wrap center mt-3"><a class="link-arrow" href="projects.html">See all projects &amp; capacities {{{{i:arrow}}}}</a></div><div style="height:56px"></div></section>

<section class="section"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">ACE Journal</span><h2>Practical advice from our engineers.</h2></div>
    <p class="lead">Guides on choosing, sizing and caring for your AC in the Delta's heat and humidity.</p>
  </div>
  <div class="posts">{posts}</div>
  <div class="center mt-3"><a class="btn btn--navy" href="journal.html">Visit the journal {{{{i:arrow}}}}</a></div>
</div></section>

<section class="section section--alt"><div class="wrap split split--top">
  <div data-reveal>
    <span class="eyebrow">FAQs</span>
    <h2>Questions we hear every day.</h2>
    <p class="lead">Quick answers on sizing, installation, AMC and service. Can't find yours? Ask us on WhatsApp.</p>
    <div class="btn-row mt-2"><a class="btn btn--navy" href="faq.html">All FAQs {{{{i:arrow}}}}</a><a class="btn btn--wa" href="https://wa.me/{{{{wa}}}}" target="_blank" rel="noopener">{{{{i:wa}}}} Ask on WhatsApp</a></div>
  </div>
  <div data-reveal>{faq_items(FAQ[1:4], 6)}</div>
</div></section>

{h['cta']()}
"""


# ------------------------------------------------------------------ ABOUT
def about(h):
    return h["page_hero"]("About us", "Sixteen years of keeping the Delta cool.",
                          "Founded in Kumbakonam in 2010 by Mr. R. Saravanan, Air Control Engineers has grown from single split ACs to the Delta's first 140 TR project, without ever losing its service-first promise.", "About") + f"""
<section class="section"><div class="wrap split">
  <div data-reveal>
    <span class="eyebrow">Who we are</span>
    <h2>An air conditioner is only as good as the service behind it.</h2>
    <p class="lead">Air Control Engineers is a Kumbakonam-based HVAC company and an authorised dealer for Daikin air conditioners.</p>
    <p>For over 16 years, homes, hospitals, schools, showrooms and marriage halls in more than 20 cities across Tamil Nadu have relied on us to keep their spaces cool.</p>
    <p>Every project, from a single split AC to a 140 TR central system, comes with a proper site study, neat and correct installation, and dependable after-sales service for the life of the system.</p>
    <ul class="check-list">
      <li>{{{{i:checkc}}}}<span>Authorised Daikin dealer: genuine products, spares and warranty support</span></li>
      <li>{{{{i:checkc}}}}<span>Domestic, commercial, industrial and AMC under one roof</span></li>
      <li>{{{{i:checkc}}}}<span>Trained engineers for split, cassette, ductable, VRV and AHU systems</span></li>
    </ul>
  </div>
  <div class="image-stack" data-reveal>
    <img class="main" src="assets/img/sector-office.jpg" alt="Modern air-conditioned office interior" loading="lazy">
    <img class="inset" src="assets/img/technician.jpg" alt="ACE technician at work" loading="lazy">
    <div class="flag"><strong>3,000+</strong><span>TR installed</span></div>
  </div>
</div></section>
{stats_strip().replace('dealer-strip"', 'dealer-strip" style="margin:0 0 40px"')}

<section class="section section--alt" id="founder"><div class="wrap founder">
  <div class="founder__photo" data-reveal><img src="assets/img/founder-saravanan.jpg" alt="Mr. R. Saravanan, Founder and Managing Director of Air Control Engineers" loading="lazy">
    <div class="founder__name"><strong>Mr. R. Saravanan</strong><span>Founder &amp; Managing Director</span></div></div>
  <div data-reveal>
    <span class="eyebrow">From the founder's desk</span>
    <p class="quote">We don't disappear after the installation.</p>
    <p>When I started Air Control Engineers in 2010, I made one promise to every customer: we will stay with you long after the work is done. An air conditioner keeps a hospital safe, a showroom welcoming and a wedding hall comfortable, so when it needs attention, we are there.</p>
    <p>Sixteen years on, that promise has carried us from single split ACs to the Delta's first 140 TR project, around 25 marriage halls in and around Kumbakonam, and every Kalyan Jewellers branch in the region.</p>
    <p>Thank you for considering us. We look forward to keeping your spaces comfortable for years to come.</p>
    <div class="signature">R. Saravanan<small>Founder &amp; Managing Director, Air Control Engineers</small></div>
  </div>
</div></section>

<section class="section section--navy" style="overflow:hidden"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">What drives us</span><h2>Mission, promise and the values behind them.</h2></div>
    <p class="lead"><strong style="color:#fff">Mission:</strong> to keep every space we cool running at its best, through honest advice, quality installation and service that responds when it matters.<br><br><strong style="color:#fff">Promise:</strong> 100% customer satisfaction and a long-term relationship with every client.</p>
  </div>
  <div class="values">
    <div class="value" data-reveal><div class="icon-box">{{{{i:eye}}}}</div><h3>Honest advice</h3><p>The right size and the right system for your space, even when that means a smaller bill.</p></div>
    <div class="value" data-reveal data-reveal-delay="1"><div class="icon-box">{{{{i:target}}}}</div><h3>Correct installation</h3><p>Proper piping, insulation, drainage and electrical work: the details that decide an AC's life.</p></div>
    <div class="value" data-reveal data-reveal-delay="2"><div class="icon-box">{{{{i:zap}}}}</div><h3>Fast response</h3><p>A dedicated service team with emergency support for hospitals, showrooms and halls.</p></div>
    <div class="value" data-reveal data-reveal-delay="3"><div class="icon-box">{{{{i:handshake}}}}</div><h3>For the long run</h3><p>We measure success in the years clients stay with us, not in one-time sales.</p></div>
  </div>
</div></section>

<section class="section"><div class="wrap split split--top">
  <div data-reveal>
    <span class="eyebrow">Our journey</span>
    <h2>From one split AC to the Delta's first 140 TR.</h2>
    <p class="lead">A steady climb built on referrals: each satisfied hall owner, doctor and jeweller introduced us to the next.</p>
  </div>
  <div class="timeline" data-reveal>
    <div class="tl"><small>2010</small><h3>Founded in Kumbakonam</h3><p>Mr. R. Saravanan starts Air Control Engineers with one promise: stay with every customer long after the work is done.</p></div>
    <div class="tl"><small>Growth</small><h3>Authorised Daikin dealership</h3><p>Genuine Daikin products, genuine spares and manufacturer-backed warranty support for every customer.</p></div>
    <div class="tl"><small>Milestone</small><h3>The Delta's first 140 TR project</h3><p>KRG Pavalam Mahal, Kumbakonam: proof that a local team can engineer large central systems.</p></div>
    <div class="tl"><small>Multi-site</small><h3>Trusted by regional brands</h3><p>Every Kalyan Jewellers branch in the Delta and six Jockey showrooms served from a single point of contact.</p></div>
    <div class="tl"><small>Today</small><h3>3,000+ TR across 20+ cities</h3><p>25+ marriage halls, hospitals, colleges and homes from Kumbakonam to Trichy, Salem and the coast.</p></div>
  </div>
</div></section>

<section class="section section--alt"><div class="wrap">
  <div class="center" style="margin-bottom:40px"><span class="eyebrow">Proud member of</span><h2>Rooted in Kumbakonam's business community.</h2></div>
  <div class="members" data-reveal>
    <div class="member"><strong>BNI</strong><span>Business Network International</span></div>
    <div class="member"><strong>YES</strong><span>YES Kumbakonam</span></div>
    <div class="member"><strong>Rotary</strong><span>Rotary Club of Holy Town</span></div>
    <div class="member"><strong>JCI</strong><span>JCI Kumbakonam</span></div>
  </div>
</div></section>
{h['cta']()}
"""


# ------------------------------------------------------------------ SERVICES
def services(h):
    blocks = []
    imgs = {"amc": "sector-office.jpg", "preventive": "technician.jpg", "repairs": "brazing.jpg",
            "installation": "sector-home.jpg", "spares": "sector-commercial.jpg", "multisite": "sector-retail.jpg"}
    for i, (sid, ic, title, short, bullets) in enumerate(SERVICES):
        li = "".join(f"<li>{{{{i:checkc}}}}<span>{b}</span></li>" for b in bullets)
        rev = ' style="direction:rtl"' if i % 2 else ""
        blocks.append(f"""<div class="split" id="{sid}"{rev} data-reveal>
  <div style="direction:ltr"><img src="assets/img/{imgs[sid]}" alt="" loading="lazy" style="border-radius:22px;aspect-ratio:4/3;object-fit:cover;width:100%;box-shadow:var(--shadow)"></div>
  <div style="direction:ltr"><div class="icon-box">{{{{i:{ic}}}}}</div><span class="prow__num">SERVICE 0{i + 1}</span><h2 style="font-size:clamp(2rem,3.6vw,2.8rem)">{title}</h2>
    <p class="lead">{short}</p><ul class="check-list">{li}</ul>
    <a class="btn btn--sm" href="contact.html#book">Request this service {{{{i:arrow}}}}</a></div>
</div>""")
    body = '<div style="display:grid;gap:clamp(64px,9vw,112px)">' + "".join(blocks) + "</div>"
    return h["page_hero"]("Service & support", "One call, and we take care of the rest.",
                          "AMC plans, preventive maintenance, breakdown repairs, installation and multi-site support, all backed by genuine Daikin spares.", "Services") + f"""
<section class="section"><div class="wrap">{service_cards(link=False)}</div></section>
<section class="section section--alt"><div class="wrap">{body}</div></section>

<section class="section" id="plans"><div class="wrap">
  <div class="center" style="margin-bottom:56px"><span class="eyebrow">AMC plans</span><h2>Choose the cover that fits.</h2><p class="lead">Every plan includes scheduled visits and priority breakdown response. Pricing depends on the number, type and age of units: ask for a free quote.</p></div>
  <div class="plans">
    <div class="plan" data-reveal><span class="prow__num">PLAN 01</span><h3>Non-Comprehensive</h3><p class="plan__desc">Scheduled preventive maintenance and labour. Spares charged at actuals.</p>
      <ul><li>{{{{i:check}}}}Scheduled preventive visits</li><li>{{{{i:check}}}}Filter, coil &amp; drain cleaning</li><li>{{{{i:check}}}}Performance &amp; gas-pressure checks</li><li>{{{{i:check}}}}Priority breakdown response</li><li class="no">{{{{i:minus}}}}Spare parts charged separately</li></ul>
      <a class="btn btn--navy" href="contact.html#book">Get a quote</a></div>
    <div class="plan plan--featured" data-reveal data-reveal-delay="1"><span class="tag tag--red plan__flag">Most popular</span><span class="prow__num">PLAN 02</span><h3>Comprehensive</h3><p class="plan__desc">Everything in non-comprehensive, plus the cost of most spare parts as listed in the contract.</p>
      <ul><li>{{{{i:check}}}}All scheduled preventive visits</li><li>{{{{i:check}}}}Most spares covered (as per contract)</li><li>{{{{i:check}}}}Genuine Daikin parts only</li><li>{{{{i:check}}}}Priority breakdown response</li><li>{{{{i:check}}}}Predictable annual budget</li></ul>
      <a class="btn" href="contact.html#book">Get a quote</a></div>
    <div class="plan" data-reveal data-reveal-delay="2"><span class="prow__num">PLAN 03</span><h3>Multi-Site / Enterprise</h3><p class="plan__desc">For brands, hospitals and institutions with several branches or large central plants.</p>
      <ul><li>{{{{i:check}}}}Single point of contact for every site</li><li>{{{{i:check}}}}Visit calendar across branches</li><li>{{{{i:check}}}}Consolidated reports for head office</li><li>{{{{i:check}}}}Emergency support for critical sites</li><li>{{{{i:check}}}}VRV, ductable &amp; AHU expertise</li></ul>
      <a class="btn btn--navy" href="contact.html#book">Talk to us</a></div>
  </div>
</div></section>

<section class="section section--alt"><div class="wrap split split--top">
  <div data-reveal><span class="eyebrow">Know the signs</span><h2>When does your AC need a service call?</h2>
    <p class="lead">Small symptoms become expensive failures. Call us if you notice any of these.</p>
    <a class="btn btn--wa mt-2" href="https://wa.me/{{{{wa}}}}?text=Hello%2C%20my%20AC%20needs%20a%20check." target="_blank" rel="noopener">{{{{i:wa}}}} Report a problem</a></div>
  <div class="grid grid-2" data-reveal>
    <div class="card"><div class="icon-box">{{{{i:thermo}}}}</div><h4>Weak cooling</h4><p>Room takes much longer to cool, or never reaches the set temperature.</p></div>
    <div class="card"><div class="icon-box">{{{{i:zap}}}}</div><h4>Rising power bills</h4><p>Dirty coils and low gas make the compressor work harder for the same cooling.</p></div>
    <div class="card"><div class="icon-box">{{{{i:wind}}}}</div><h4>Water leaking indoors</h4><p>Usually a blocked drain line or incorrect slope; easy to fix early.</p></div>
    <div class="card"><div class="icon-box">{{{{i:gauge}}}}</div><h4>Noise or error codes</h4><p>Rattles, clicking or blinking codes point to fan, PCB or sensor issues.</p></div>
  </div>
</div></section>

<section class="section section--navy" style="overflow:hidden"><div class="wrap">
  <div class="center" style="margin-bottom:56px"><span class="eyebrow">How our support works</span><h2>Four steps. Zero follow-up stress.</h2></div>
  {process(True)}
  <div style="margin-top:56px" class="center"><a class="btn" href="tel:{{{{tel1}}}}">{{{{i:phone}}}} Service helpline {{{{phone1}}}}</a></div>
</div></section>
{h['cta']()}
"""


# ------------------------------------------------------------------ PRODUCTS
def products(h):
    rows = []
    for i, (pid, cat, img, title, short, ideal, feats) in enumerate(PRODUCTS):
        li = "".join(f"<li>{{{{i:check}}}}<span>{f}</span></li>" for f in feats)
        pills = "".join(f'<span class="pill">{x}</span>' for x in ideal)
        rows.append(f"""<div class="prow" id="{pid}" data-cat="{cat}">
  <div class="prow__media" data-reveal><img src="assets/img/{img}" alt="Daikin {title}" loading="lazy"></div>
  <div data-reveal><span class="prow__num">0{i + 1} · {'RESIDENTIAL' if cat == 'residential' else 'COMMERCIAL' if cat == 'commercial' else 'CENTRAL &amp; VRV'}</span>
    <h2 style="font-size:clamp(2rem,3.6vw,2.9rem)">{title}</h2><p class="lead">{short}</p>
    <ul class="spec-list">{li}</ul>
    <p class="muted" style="font-size:.85rem;letter-spacing:.14em;text-transform:uppercase;margin-bottom:10px">Ideal for</p><div class="pills">{pills}</div>
    <div class="btn-row mt-2"><a class="btn btn--sm" href="contact.html#book">Get a quote {{{{i:arrow}}}}</a><a class="btn btn--sm btn--ghost" style="color:var(--navy-700)" href="https://wa.me/{{{{wa}}}}?text={title.replace(' ', '%20').replace('·', '-')}%20enquiry" target="_blank" rel="noopener">{{{{i:wa}}}} Enquire</a></div>
  </div>
</div>""")
    return h["page_hero"]("Product range · Authorised Daikin dealer", "The right system for every space.",
                          "Seven families of Daikin air conditioning, from wall-mounted inverter splits to VRV and custom-built air handling units, supplied, installed and serviced by our own team.", "Products") + f"""
<section class="section"><div class="wrap">
  {product_tabs('#all-products')}
  <div id="all-products">{''.join(rows)}</div>
  {also_strip()}
  <p class="notice mt-2">Model availability, capacities and star ratings change with Daikin's current line-up. Ask us for the latest models and prices. Product images are representative.</p>
</div></section>

<section class="section section--alt" id="calculator"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">AC size calculator</span><h2>How many tons do you need?</h2></div>
    <p class="lead">A quick rule-of-thumb estimate for a single room. For halls, showrooms and multi-room buildings, we do a full heat-load survey for free.</p>
  </div>
  <div class="calc" data-reveal>
    <form class="calc__form" id="tonnage-calc" onsubmit="return false">
      <div class="field"><label for="calc-area">Room area <output id="calc-area-out">150 sq.ft</output></label><input type="range" id="calc-area" min="60" max="1200" step="10" value="150"></div>
      <div class="field"><label for="calc-people">People usually in the room <output id="calc-people-out">2</output></label><input type="range" id="calc-people" min="1" max="30" step="1" value="2"></div>
      <div class="field"><span class="label">Sun exposure</span><div class="chips">
        <label class="chip"><input type="radio" name="sun" value="low"><span>Shaded</span></label>
        <label class="chip"><input type="radio" name="sun" value="normal" checked><span>Normal</span></label>
        <label class="chip"><input type="radio" name="sun" value="high"><span>Direct sun / west wall</span></label></div></div>
      <div class="field"><span class="label">Floor</span><div class="chips">
        <label class="chip"><input type="radio" name="floor" value="mid" checked><span>Ground / middle floor</span></label>
        <label class="chip"><input type="radio" name="floor" value="top"><span>Top floor (roof above)</span></label></div></div>
      <div class="field"><span class="label">Room use</span><div class="chips">
        <label class="chip"><input type="radio" name="use" value="bedroom" checked><span>Bedroom</span></label>
        <label class="chip"><input type="radio" name="use" value="office"><span>Office / cabin</span></label>
        <label class="chip"><input type="radio" name="use" value="hall"><span>Living / hall / shop</span></label>
        <label class="chip"><input type="radio" name="use" value="kitchen"><span>Near kitchen</span></label></div></div>
    </form>
    <div class="calc__result" aria-live="polite">{h['AIRFLOW']}
      <div style="position:relative;z-index:2">
        <span class="eyebrow">Recommended</span>
        <div class="big" id="calc-result">1.5<small>TON</small></div>
        <p style="font-family:var(--font-display);font-size:1.3rem;color:#fff;margin:10px 0 4px" id="calc-system">Hi-Wall Split AC (Inverter)</p>
        <p id="calc-note" style="font-size:.9rem">Indicative only.</p>
        <a class="btn btn--wa mt-2" id="calc-wa" href="https://wa.me/{{{{wa}}}}" target="_blank" rel="noopener">{{{{i:wa}}}} Book a free site visit</a>
      </div>
    </div>
  </div>
</div></section>
{h['cta']()}
"""


# ------------------------------------------------------------------ PROJECTS
def projects(h):
    maxtr = max(c[3] for c in CLIENTS)
    total = sum(c[3] for c in CLIENTS)
    rows = "".join(
        f'<tr><td>{n:02d}</td><td>{s}</td><td>{loc}</td><td><span class="pill">{sec}</span></td><td data-v="{tr}"><span class="cap-bar" style="width:{round(tr / maxtr * 80)}px"></span>{tr} TR</td></tr>'
        for n, s, loc, tr, sec in CLIENTS)
    regions = "".join(
        f'<div class="region" data-reveal data-reveal-delay="{i}"><h3>{r}</h3><ul>' + "".join(f'<li{" class=\"hq\"" if "HQ" in t else ""}>{t}</li>' for t in towns) + "</ul></div>"
        for i, (r, towns) in enumerate(REGIONS))
    sector_cards = "".join(
        f'<article class="card" data-reveal data-reveal-delay="{i % 3}"><div class="icon-box">{{{{i:{ic}}}}}</div><h3>{t}</h3><p>{c}</p></article>'
        for i, (t, c, img, ic, cls) in enumerate(SECTORS))
    trusted = "".join(f'<span class="marquee__item"><i></i>{n}</span>' for n in ALSO_TRUSTED)
    return h["page_hero"]("Track record", "Proven across the Delta.",
                          "From marriage halls and hypermarkets to hospitals, schools and jewellery chains: a look at the sites we have engineered and keep running.", "Projects") + f"""
<section class="section section--navy" style="padding-top:64px;overflow:hidden"><div class="wrap">{milestones()}</div></section>

<section class="section"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">Our major clients · Top 15</span><h2>{total:,} TR across fifteen landmark sites.</h2></div>
    <p class="lead">Search by name or town, or tap a column header to sort by capacity.</p>
  </div>
  <div class="table-tools">
    <label class="search"><span class="sr" hidden>Search clients</span>{{{{i:search}}}}<input id="client-search" type="search" placeholder="Search site, town or sector…" aria-label="Search clients"></label>
    <span class="muted" id="client-count">15 of 15 sites</span>
  </div>
  <div class="table-wrap" data-reveal><table class="clients">
    <thead><tr><th scope="col">No.</th><th scope="col">Site</th><th scope="col">Location</th><th scope="col">Sector</th><th scope="col">Capacity</th></tr></thead>
    <tbody>{rows}</tbody></table></div>
  <div class="mt-3"><p class="eyebrow">Also trusted by</p><div class="pills" style="gap:12px">{trusted}</div></div>
</div></section>

<section class="section section--alt"><div class="wrap">
  <div class="section-head"><div><span class="eyebrow">Industries we serve</span><h2>Wherever comfort matters.</h2></div>
    <p class="lead">Every sector has different running hours, loads and tolerance for downtime. We design and service for each.</p></div>
  {sectors_grid()}
  <div class="grid grid-3 mt-4">{sector_cards}</div>
</div></section>

<section class="section section--navy" style="overflow:hidden"><div class="wrap">
  <div class="split split--map">
    <div data-reveal><span class="eyebrow">Where we work</span><h2>20+ cities, one Kumbakonam team.</h2>
      <p class="lead">Our head office in Ullur, Kumbakonam, puts the whole Delta within quick reach, from Thanjavur to the coast and on to Trichy and Salem.</p></div>
    <div data-reveal>{region_map_svg()}</div>
  </div>
  <div class="regions mt-3">{regions}</div>
</div></section>
{h['cta']()}
"""


# ------------------------------------------------------------------ JOURNAL INDEX
def journal(h):
    arts = h["ARTICLES"]
    first = h["post_card"](arts[0], feature=True)
    rest = "".join(h["post_card"](a) for a in arts[1:])
    return h["page_hero"]("ACE Journal", "Cool thinking from our engineers.",
                          "Guides on sizing, efficiency, maintenance and system selection, written for the Delta's heat and humidity and backed by published standards.", "Journal") + f"""
<section class="section"><div class="wrap"><div class="posts">{first}{rest}</div></div></section>
{h['cta']()}
"""


# ------------------------------------------------------------------ FAQ
def faq(h):
    nav = "".join(f'<a href="#faq-{i}">{g}<span>{len(items)}</span></a>' for i, (g, items) in enumerate(FAQ))
    groups = "".join(f'<div class="faq-group" id="faq-{i}"><h2>{g}</h2>{faq_items([(g, items)])}</div>' for i, (g, items) in enumerate(FAQ))
    return h["page_hero"]("Help centre", "Frequently asked questions.",
                          "Everything about choosing, installing and maintaining your air conditioning, answered by the team that does it every day.", "FAQ") + f"""
<section class="section"><div class="wrap">
  <div class="table-tools" style="margin-bottom:40px"><label class="search" style="max-width:560px">{{{{i:search}}}}<input id="faq-search" type="search" placeholder="Search questions, e.g. AMC, tonnage, shifting…" aria-label="Search FAQs"></label></div>
  <div class="faq-layout">
    <nav class="faq-nav" aria-label="FAQ categories">{nav}</nav>
    <div>{groups}<p id="faq-empty" hidden class="notice">No matching questions. Ask us directly on <a href="https://wa.me/{{{{wa}}}}" style="color:var(--red-600)">WhatsApp</a>.</p></div>
  </div>
</div></section>
{h['cta']()}
"""


# ------------------------------------------------------------------ CONTACT
def contact(h):
    return h["page_hero"]("Get in touch", "Let's keep you cool.",
                          "Book a service visit, ask for an AMC quote or plan a new installation. One message and our team takes it from there.", "Contact") + """
<section class="section"><div class="wrap split split--top">
  <div data-reveal>
    <span class="eyebrow">Contact details</span>
    <h2>Talk to a real engineer.</h2>
    <div class="contact-cards mt-2">
      <div class="c-card"><div class="icon-box">{{i:phone}}</div><div><small>Phone</small><a href="tel:{{tel1}}">{{phone1}}</a><a href="tel:{{tel2}}">{{phone2}}</a><a href="tel:{{tel3}}">{{phone3}}</a></div></div>
      <div class="c-card"><div class="icon-box" style="background:#e7f8ee;color:#1faa53">{{i:wa}}</div><div><small>WhatsApp</small><a href="https://wa.me/{{wa}}" target="_blank" rel="noopener">{{phone1}}</a><span class="muted" style="font-size:.88rem">Fastest way to raise a service request</span></div></div>
      <div class="c-card"><div class="icon-box">{{i:mail}}</div><div><small>Email &amp; web</small><a href="mailto:{{email}}">{{email}}</a><a href="index.html">www.aircontrolengineerskum.com</a></div></div>
      <div class="c-card"><div class="icon-box">{{i:pin}}</div><div><small>Head office</small><address>{{addr1}}<br>{{addr2}}</address><a class="link-arrow" style="font-size:.95rem;margin-top:6px" href="https://www.google.com/maps/search/?api=1&query=Thiruvidaimaruthur+Main+Road+Ullur+Kumbakonam+612001" target="_blank" rel="noopener">Get directions {{i:arrow}}</a></div></div>
    </div>
    <div class="qr-box mt-2"><img src="assets/img/whatsapp-qr.png" alt="QR code that opens a WhatsApp chat with the Air Control Engineers service team" width="108" height="108" loading="lazy"><div><strong>Scan to book a service visit</strong><p>Opens a WhatsApp chat with our service team.</p></div></div>
  </div>
  <div class="form-card" id="book" data-reveal>
    <span class="eyebrow">Book a visit</span>
    <h3 style="font-size:2rem">Service request &amp; quote</h3>
    <p class="muted">Fill this in and tap send: it opens WhatsApp with your details ready, so our team can reply right away.</p>
    <form data-wa-form="I would like to book a visit" class="form-grid">
      <div class="field"><label for="f-name">Your name</label><input id="f-name" name="Name" type="text" required autocomplete="name"></div>
      <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="Phone" type="tel" required autocomplete="tel" pattern="[0-9+ ]{10,15}"></div>
      <div class="field"><label for="f-type">I need</label><select id="f-type" name="Request">
        <option>Breakdown repair</option><option>Preventive service</option><option>AMC quote</option><option>New AC / installation</option><option>Shifting / re-installation</option><option>Commercial / central project</option><option>Genuine spare part</option></select></div>
      <div class="field"><label for="f-site">Site type</label><select id="f-site" name="Site">
        <option>Home / villa</option><option>Office / shop</option><option>Showroom</option><option>Hospital / clinic</option><option>School / college</option><option>Marriage hall</option><option>Hotel / lodge</option><option>Industry</option></select></div>
      <div class="field"><label for="f-town">Town / area</label><input id="f-town" name="Town" type="text" placeholder="e.g. Kumbakonam"></div>
      <div class="field"><label for="f-units">No. of ACs / tonnage</label><input id="f-units" name="Units" type="text" placeholder="e.g. 3 splits, 1.5 TR each"></div>
      <div class="field full"><label for="f-msg">Details</label><textarea id="f-msg" name="Details" placeholder="Brand, model, problem or requirement…"></textarea></div>
      <div class="full" style="display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between">
        <p class="form-note">We use your details only to respond to this request. See our <a href="privacy.html" style="text-decoration:underline">privacy note</a>.</p>
        <button class="btn btn--wa" type="submit">{{i:wa}} Send on WhatsApp</button>
      </div>
      <p class="full form-ok notice" hidden>WhatsApp opened in a new tab. If it didn't, call us on <a href="tel:{{tel1}}">{{phone1}}</a>.</p>
    </form>
  </div>
</div></section>
<section class="section--tight section--alt"><div class="wrap">
  <div class="map" data-reveal><iframe title="Map: Air Control Engineers, Ullur, Kumbakonam" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
    src="https://www.google.com/maps?q=Thiruvidaimaruthur+Main+Road,+Ullur,+Kumbakonam+612001&output=embed"></iframe></div>
</div><div style="height:56px"></div></section>
"""


def privacy(h):
    return h["page_hero"]("Legal", "Privacy note.", "How we handle the details you share with us.", "Privacy") + """
<section class="section"><div class="wrap prose" style="max-width:780px">
  <p class="muted">Last updated: 9 November 2026</p>
  <h2>What we collect</h2>
  <p>This website does not use tracking cookies or analytics by default. When you use the service-request form, your details are placed into a WhatsApp message on your own device; nothing is stored on this website. If you call, WhatsApp or email us, we receive the details you choose to share, such as your name, phone number, address and AC details.</p>
  <h2>How we use it</h2>
  <p>Only to respond to your enquiry, schedule visits, provide quotes, deliver AMC services and keep service records for your equipment. We do not sell or rent your information.</p>
  <h2>Third-party services</h2>
  <p>The contact page embeds Google Maps and the site loads fonts from Google Fonts; these services may process technical data such as your IP address under their own policies. WhatsApp messages are handled under WhatsApp's terms.</p>
  <h2>Your choices</h2>
  <p>To access, correct or delete the information we hold about you, email <a href="mailto:{{email}}">{{email}}</a> or call <a href="tel:{{tel1}}">{{phone1}}</a>.</p>
  <h2>Trademarks</h2>
  <p>Daikin and VRV are trademarks of Daikin Industries, Ltd. Air Control Engineers is an authorised dealer. Other client names are used to describe projects we have carried out.</p>
</div></section>
"""


def notfound(h):
    return """<section class="hero" style="min-height:70vh">""" + h["AIRFLOW"] + """
  <div class="wrap" style="grid-template-columns:1fr;text-align:center;justify-items:center;padding-bottom:100px">
    <div><span class="eyebrow">Error 404</span><h1>Lost the <span class="red">airflow.</span></h1>
    <p class="lead" style="margin-left:auto;margin-right:auto">The page you were looking for has moved or no longer exists.</p>
    <div class="btn-row" style="justify-content:center"><a class="btn" href="index.html">Back to home {{i:arrow}}</a><a class="btn btn--ghost" href="contact.html">Contact us</a></div></div>
  </div>
</section>
"""


PAGES = [
    {"path": "index.html", "priority": "1.0", "body": home,
     "title": "Air Control Engineers | Authorised Daikin AC Dealer &amp; HVAC Service in Kumbakonam",
     "desc": "Kumbakonam's service-first HVAC company since 2010. Authorised Daikin dealer for split, cassette, ductable, VRV and AHU systems, with AMC, repairs and installation across Tamil Nadu."},
    {"path": "about.html", "body": about,
     "title": "About Us | Air Control Engineers, Kumbakonam",
     "desc": "Founded in 2010 by Mr. R. Saravanan, Air Control Engineers is a Kumbakonam HVAC company and authorised Daikin dealer with 3,000+ TR installed across 20+ cities."},
    {"path": "services.html", "body": services,
     "title": "AC Service, AMC &amp; Repairs | Air Control Engineers",
     "desc": "Annual maintenance contracts, preventive maintenance, breakdown repairs, installation, shifting and genuine Daikin spares in Kumbakonam and the Delta."},
    {"path": "products.html", "body": products,
     "title": "Daikin AC Range: Split, Cassette, Ductable, VRV, AHU | Air Control Engineers",
     "desc": "Authorised Daikin dealer in Kumbakonam: hi-wall split, cassette, floor standing, FCU, ductable, VRV and AHU systems, plus a free AC tonnage calculator."},
    {"path": "projects.html", "body": projects,
     "title": "Projects &amp; Clients | Air Control Engineers",
     "desc": "The Delta's first 140 TR project, 25+ marriage halls, every Kalyan Jewellers branch in the region and more. See our top 15 sites and the towns we serve."},
    {"path": "journal.html", "body": journal, "priority": "0.7",
     "title": "Journal: AC Guides &amp; Tips | Air Control Engineers",
     "desc": "Practical guides on AC sizing, star ratings, AMC, maintenance and commercial system selection from Kumbakonam's HVAC engineers."},
    {"path": "faq.html", "body": faq, "ld": faq_ld(),
     "title": "FAQs: AC Installation, AMC &amp; Service | Air Control Engineers",
     "desc": "Answers on AC sizing, inverter vs non-inverter, installation, AMC plans, service frequency and commercial projects in Kumbakonam and the Delta."},
    {"path": "contact.html", "body": contact,
     "title": "Contact &amp; Book a Service | Air Control Engineers, Kumbakonam",
     "desc": "Call +91 97885 05743 or WhatsApp to book an AC service, AMC or installation. Head office: Thiruvidaimaruthur Main Road, Ullur, Kumbakonam 612 001."},
    {"path": "privacy.html", "body": privacy, "priority": "0.2",
     "title": "Privacy | Air Control Engineers", "desc": "How Air Control Engineers handles your information."},
    {"path": "404.html", "body": notfound, "sitemap": False, "nav": "",
     "title": "Page not found | Air Control Engineers", "desc": "The page you were looking for could not be found."},
]
