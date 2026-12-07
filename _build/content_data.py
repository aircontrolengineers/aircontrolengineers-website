"""Business data taken from the Air Control Engineers company profile (PDF)."""

SERVICES = [
    # id, icon, title, short, detail bullets
    ("amc", "calendar", "Annual Maintenance Contracts",
     "Comprehensive and non-comprehensive plans with scheduled visits and priority breakdown service.",
     ["Scheduled visits planned around your season and usage", "Priority response on breakdown calls",
      "Service log for every unit on your premises", "Comprehensive or non-comprehensive, your choice"]),
    ("preventive", "shield", "Preventive Maintenance",
     "Filter and coil cleaning and performance checks that lower power bills and prevent sudden failures.",
     ["Filter, coil and drain-line cleaning", "Gas pressure, current draw and temperature-drop checks",
      "Electrical connections and PCB inspection", "Written report with recommendations"]),
    ("repairs", "wrench", "Breakdown Repairs",
     "Fast diagnosis of compressor, PCB, fan motor and leak issues, with gas charging on site.",
     ["Compressor, PCB and fan-motor faults", "Leak detection, brazing and gas charging on site",
      "Error-code diagnosis for inverter ACs", "Genuine Daikin spares used for every fix"]),
    ("installation", "truck", "Installation & Shifting",
     "Correct copper piping, insulation, drainage and electrical work, plus re-installation when you move.",
     ["Site survey and heat-load based sizing", "Copper piping, insulation and drain slope done right",
      "Dedicated electrical line and stabiliser advice", "Safe uninstall, transport and re-installation"]),
    ("spares", "box", "Genuine Spares",
     "Authorised Daikin spares kept in stock for repairs that last.",
     ["Genuine Daikin parts with manufacturer backing", "Common spares stocked in Kumbakonam",
      "Faster turnaround, fewer repeat visits", "Correct part for your exact model"]),
    ("multisite", "network", "Multi-Site Support",
     "Single-point service for brands with branches across the Delta, like Kalyan Jewellers and Jockey.",
     ["One contact for every branch", "Consistent service standards across sites",
      "Consolidated reporting for head office", "Coverage from Kumbakonam to Trichy and the coast"]),
]

WHY = [
    ("Service-First Approach", "We stay with you long after installation, with regular check-ups and fast, reliable service."),
    ("Quick Breakdown Response", "A dedicated service team that responds fast, with emergency support for critical sites."),
    ("Authorised Daikin Dealer", "Genuine products, genuine spares and manufacturer-backed warranty support."),
    ("AMC & Preventive Maintenance", "Scheduled plans that cut power bills, prevent breakdowns and extend the life of your AC."),
    ("Trained Engineers & Technicians", "Skilled in everything from a single split AC to VRV systems and 140 TR central plants."),
    ("Proven Track Record", "Trusted by hospitals, colleges, jewellers and 25+ marriage halls across Tamil Nadu."),
]

# id, cat, img, title, short, ideal-for, features
PRODUCTS = [
    ("hi-wall", "residential", "hi-wall-split.png", "Hi-Wall Split AC",
     "Stylish wall-mounted inverter split ACs with powerful cooling, quiet operation and low power consumption.",
     ["Bedrooms", "Living rooms", "Cabins", "Small offices"],
     ["Inverter compressor for steady temperature and lower bills", "Quiet indoor operation for bedrooms and cabins",
      "Star-rated models across common capacities", "Neat installation with concealed piping on request"]),
    ("cassette", "commercial", "cassette.png", "Cassette AC",
     "Ceiling-mounted units that blend into false ceilings and spread air evenly in every direction. Available in 4-way and 1-way models.",
     ["Showrooms", "Clinics", "Restaurants", "Offices"],
     ["4-way and 1-way airflow options", "Sits flush with the false ceiling", "Even air distribution with no cold spots",
      "Built-in drain pump on most models"]),
    ("floor", "commercial", "floor-standing.png", "Floor Standing AC",
     "Tower ACs that deliver strong, wide-area cooling with no ceiling or wall work, ready to install and easy to relocate.",
     ["Halls", "Shops", "Function venues", "Showrooms"],
     ["High air throw for large rooms", "No ceiling or wall work needed", "Easy to relocate when layouts change",
      "Ideal for function venues and shops"]),
    ("fcu", "central", "fcu.png", "FCU · Fan Coil Unit",
     "Compact units with zone-wise control and energy saving, suited to hotel rooms, hospitals and offices.",
     ["Hotel rooms", "Hospitals", "Offices"],
     ["Works with chilled-water central plants", "Zone-wise, room-by-room control", "Compact concealed or exposed models",
      "Energy saving through on-demand cooling"]),
    ("ductable", "central", "ductable.png", "Ductable AC",
     "Concealed ducted systems that deliver balanced cooling across large spaces, with only discreet grilles on show.",
     ["Marriage halls", "Showrooms", "Large offices", "Villas"],
     ["Balanced cooling across large floor plates", "Only discreet grilles visible", "Ducting designed and fabricated by our team",
      "Fresh-air and filtration options"]),
    ("vrv", "central", "vrv.png", "Daikin VRV Systems",
     "Many indoor units on one outdoor unit, with individual room control. Highly energy-efficient for hospitals, hotels, offices and villas.",
     ["Hospitals", "Hotels", "Offices", "Villas"],
     ["Many indoor units run from one outdoor unit", "Individual control in every room", "Variable refrigerant flow for high part-load efficiency",
      "Compact outdoor footprint, central monitoring options"]),
    ("ahu", "central", "ahu.png", "AHU · Air Handling Unit",
     "Custom-built units for halls, theatres, hospitals and industry, in DX and chilled-water configurations with efficient filtration.",
     ["Halls", "Theatres", "Hospitals", "Industry"],
     ["DX and chilled-water configurations", "Custom-built to the required airflow", "Efficient multi-stage filtration",
      "Suited to large halls, theatres and process areas"]),
]

ALSO = ["Split AC", "Package AC", "Centralised AC", "Ducting Works", "Exhaust & Ventilation"]

# no, site, location, TR, sector
CLIENTS = [
    (1, "Premier Mall (Hyper Super Market)", "Kumbakonam", 145, "Retail"),
    (2, "Kalyan Jewellers (ATM)", "Pattukkottai, Mayiladuthurai", 72, "Jewellery"),
    (3, "KRG Pavalam Mahal", "Kumbakonam", 140, "Marriage hall"),
    (4, "JS Grand", "Swamimalai", 112, "Marriage hall"),
    (5, "Tamil Arangam (Group of Tamil Milk)", "Kumbakonam", 50, "Institution"),
    (6, "Jockey Showroom", "Kumbakonam", 65, "Retail"),
    (7, "Malabar Gold", "Kumbakonam", 52, "Jewellery"),
    (8, "Anbu Hospital", "Kumbakonam", 68, "Healthcare"),
    (9, "Periyanayagi Mahal (Groups of RAS)", "Kumbakonam", 80, "Marriage hall"),
    (10, "Hotel Akshayam", "Kumbakonam", 80, "Hospitality"),
    (11, "KVR School", "Sirkazhi", 80, "Education"),
    (12, "Murari Sweets", "Kumbakonam", 60, "Retail"),
    (13, "Rajashree Transport", "Ariyalur, Perambalur", 70, "Logistics"),
    (14, "AP Mahal", "Kumbakonam", 51, "Marriage hall"),
    (15, "SFX Mahal", "Malampatti, Trichy", 55, "Marriage hall"),
]
ALSO_TRUSTED = ["KSK College", "RDB College", "Golden Gates School", "Asika Jewellery", "Ravanan Hospital",
                "Arun Scan", "Giri Trading", "Kanthabavan Lodge", "Thiruvaduthurai Adheenam"]

SECTORS = [
    # title, clients, img or None, icon, extra class
    ("Marriage Halls & Mahals", "Pavalam Mahal, JS Grand Marriage Hall, Periyanayagi Mahal and 25+ halls in Kumbakonam.", "sector-marriage-hall.jpg", "rings", "sector--wide sector--tall"),
    ("Hospitals & Diagnostics", "Anbu Hospital, Ravanan Hospital, Arun Scan.", "sector-hospital.jpg", "hospital", ""),
    ("Jewellery & Retail", "Kalyan Jewellers, Malabar Gold, Asika Jewellery, Jockey showrooms.", "sector-retail.jpg", "gem", ""),
    ("Schools & Colleges", "KSK College, RDB College, Golden Gates School, KVR School.", None, "grad", "sector--solid"),
    ("Commercial & Logistics", "Rajashree Transport, Giri Trading.", "sector-commercial.jpg", "building", ""),
    ("Hospitality & Institutions", "Kanthabavan Lodge, Thiruvaduthurai Adheenam, Hotel Akshayam.", "sector-hospitality.jpg", "bed", "sector--wide"),
    ("Homes & Villas", "Split, ductable and VRV systems for private residences.", "villa.jpg", "home", "sector--wide"),
]

REGIONS = [
    ("Thanjavur District", ["Kumbakonam (HQ)", "Swamimalai", "Papanasam", "Thiruvaduthurai", "Thanjavur"]),
    ("Coastal Delta", ["Mayiladuthurai", "Sirkazhi", "Thirukkadaiyur", "Nagapattinam", "Karaikal", "Thiruthuraipoondi"]),
    ("Central Tamil Nadu", ["Jayankondam", "Ariyalur", "Perambalur", "Trichy", "Salem"]),
]

# name, lon, lat, label anchor (dx, dy, text-anchor)
TOWNS = [
    ("Kumbakonam", 79.38, 10.96, (16, 38, "start")),
    ("Swamimalai", 79.33, 10.96, (-12, -16, "end")),
    ("Papanasam", 79.27, 10.93, (-14, 24, "end")),
    ("Thiruvaduthurai", 79.52, 11.04, (10, 22, "start")),
    ("Thanjavur", 79.14, 10.79, (-12, 5, "end")),
    ("Mayiladuthurai", 79.65, 11.10, (-6, -14, "end")),
    ("Sirkazhi", 79.74, 11.24, (12, 5, "start")),
    ("Thirukkadaiyur", 79.83, 11.07, (12, 5, "start")),
    ("Karaikal", 79.84, 10.92, (12, 5, "start")),
    ("Nagapattinam", 79.84, 10.77, (12, 5, "start")),
    ("Thiruthuraipoondi", 79.64, 10.53, (12, 5, "start")),
    ("Pattukkottai", 79.32, 10.43, (-12, 5, "end")),
    ("Jayankondam", 79.36, 11.21, (10, -10, "start")),
    ("Ariyalur", 79.08, 11.14, (-12, 5, "end")),
    ("Perambalur", 78.88, 11.23, (-12, 5, "end")),
    ("Trichy", 78.69, 10.80, (-12, 5, "end")),
]


def region_map_svg():
    k, lon0, lat0 = 520, 78.42, 11.40
    hq = None
    pts = []
    for name, lon, lat, lab in TOWNS:
        x, y = round((lon - lon0) * k), round((lat0 - lat) * k + 20)
        pts.append((name, x, y, lab))
        if name == "Kumbakonam":
            hq = (x, y)
    links, towns = [], []
    for name, x, y, (dx, dy, anc) in pts:
        if name != "Kumbakonam":
            mx, my = (hq[0] + x) / 2, (hq[1] + y) / 2 - 40
            links.append(f'<path class="link" d="M{hq[0]} {hq[1]} Q {mx:.0f} {my:.0f} {x} {y}"/>')
        is_hq = name == "Kumbakonam"
        r = 10 if is_hq else 6
        ring = f'<circle class="ring" cx="{x}" cy="{y}" r="20"/>' if is_hq else ""
        label = "KUMBAKONAM · HQ" if is_hq else name
        style = ' style="font-size:28px;fill:#fff"' if is_hq else ""
        towns.append(f'<g class="town{" hq" if is_hq else ""}">{ring}<circle cx="{x}" cy="{y}" r="{r}"/>'
                     f'<text x="{x + dx}" y="{y + dy}" text-anchor="{anc}"{style}>{label}</text></g>')
    return ('<svg class="map-svg" viewBox="0 0 960 600" role="img" aria-label="Map of towns served (Salem not shown) by Air Control Engineers around Kumbakonam, Tamil Nadu">'
            '<text x="930" y="300" fill="rgba(255,255,255,.25)" font-size="14" letter-spacing="6" transform="rotate(90 930 300)" text-anchor="middle">BAY OF BENGAL</text>'
            + "".join(links) + "".join(towns) + "</svg>")


FAQ = [
    ("General", [
        ("Where is Air Control Engineers located?",
         "Our head office is at No. 1/7, Thiruvidaimaruthur Main Road, Ullur, Kumbakonam – 612 001. We serve homes and businesses across Thanjavur district, the coastal Delta and central Tamil Nadu."),
        ("Which areas do you cover?",
         "Kumbakonam, Swamimalai, Papanasam, Thiruvaduthurai and Thanjavur; Mayiladuthurai, Sirkazhi, Thirukkadaiyur, Nagapattinam, Karaikal and Thiruthuraipoondi; and Jayankondam, Ariyalur, Perambalur, Trichy and Salem. That is 20+ cities in all. For other locations, call us and we will tell you what is possible."),
        ("How long have you been in business?",
         "Since 2010. Air Control Engineers was founded in Kumbakonam by Mr. R. Saravanan and has completed more than 3,000 tons of refrigeration (TR) of installations since then."),
        ("Are you an authorised Daikin dealer?",
         "Yes. We are an authorised Daikin dealer, so you get genuine products, genuine spares and manufacturer-backed warranty support."),
    ]),
    ("Buying the right AC", [
        ("What size (tonnage) of AC do I need?",
         "It depends on room area, sun exposure, floor level, number of people and heat from appliances. As a rough guide, many average rooms of 100–150 sq.ft need about 1 ton and 150–200 sq.ft about 1.5 tons in our climate. Try the <a href=\"products.html#calculator\">AC size calculator</a>, then let our engineer confirm the size with a free site visit."),
        ("Inverter or non-inverter: which should I buy?",
         "For rooms used for several hours a day, an inverter AC usually costs less to run because the compressor slows down instead of switching on and off. It also holds the temperature more steadily and runs more quietly."),
        ("What do star ratings mean?",
         "The Bureau of Energy Efficiency (BEE) star label tells you how efficient an AC is: more stars means lower running cost for the same cooling. Star ratings for room ACs are based on ISEER (Indian Seasonal Energy Efficiency Ratio). Read our <a href=\"journal-star-ratings-iseer-explained.html\">star ratings explainer</a>."),
        ("Cassette, ductable or VRV for my office or hall?",
         "Cassettes suit open areas with a false ceiling. Ductable systems give balanced cooling across large halls with only grilles visible. VRV suits buildings with many rooms that each need their own control. We recommend after a site study. See our <a href=\"journal-vrv-vs-ductable-vs-cassette.html\">comparison guide</a>."),
    ]),
    ("Installation", [
        ("How long does a split AC installation take?",
         "A standard split AC installation is usually completed the same day once the site is ready. Larger ductable, VRV or central systems are planned as projects with a schedule we agree with you."),
        ("Do you do a site visit before installation?",
         "Yes. Every project starts with a proper site study: room size, heat load, wall and ceiling structure, outdoor unit location, drainage and electrical supply."),
        ("Can you shift my AC to a new house or office?",
         "Yes. We safely uninstall, transport and re-install your AC with correct copper piping, insulation, drainage and electrical work, and recharge gas where required."),
        ("Do I need a stabiliser?",
         "Many modern inverter ACs have a wide operating voltage range, but areas with frequent fluctuation may still need protection. Our technician checks your supply and advises honestly."),
    ]),
    ("Service & AMC", [
        ("What is an AMC and why should I take one?",
         "An Annual Maintenance Contract gives you scheduled service visits and priority breakdown support for a fixed annual fee. Regular maintenance keeps power bills down, prevents sudden failures and extends the life of your AC."),
        ("What is the difference between comprehensive and non-comprehensive AMC?",
         "A non-comprehensive AMC covers scheduled preventive maintenance and labour; spares are charged separately. A comprehensive AMC also covers the cost of most spare parts, as listed in the contract. We explain both clearly before you sign."),
        ("How often should my AC be serviced?",
         "In our hot, humid climate we recommend a preventive service at least every 3–4 months for heavily used ACs, and filter cleaning every 2–4 weeks during peak summer. Commercial sites with long running hours need more frequent visits."),
        ("How do I raise a service request?",
         "Call or WhatsApp +91 97885 05743 in one message. We schedule a technician visit at the earliest, repair on site with genuine spares, and follow up to make sure everything runs perfectly."),
        ("Do you service ACs of other brands?",
         "We specialise in Daikin. For other brands, call or WhatsApp us with the brand and model and we will confirm whether we can take up the service."),
        ("Do you offer emergency support?",
         "Yes. Hospitals, jewellery showrooms, marriage halls and other critical sites get emergency breakdown support. AMC customers get priority response."),
    ]),
    ("Commercial & projects", [
        ("What is the largest project you have done?",
         "We executed the Delta's first 140 TR project at KRG Pavalam Mahal, Kumbakonam. Our largest listed site is Premier Mall (Hyper Super Market), Kumbakonam, at 145 TR."),
        ("Can you handle businesses with multiple branches?",
         "Yes. We provide single-point service for brands with branches across the Delta, including every Kalyan Jewellers branch in the region and six Jockey showrooms."),
        ("Do you do ducting and ventilation work?",
         "Yes. We design and execute ducting works, exhaust and ventilation, along with package and centralised AC systems."),
    ]),
]
