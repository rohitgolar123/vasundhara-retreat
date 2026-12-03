"""Generate the inner pages of the Vasundhara Retreat site from one shared template.

Output is plain static HTML written into the site folder; the site has no build step.
"""
import json
import re
import sys
from html import escape
from urllib.parse import quote

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://vasundhararetreat.in"
PHONE = "+91 90215 61612"
TEL = "+919021561612"
EMAIL = "contact@vasundhararetreat.com"
WA = "https://wa.me/919021561612?text="
GALLERY = json.load(open("/tmp/gallery.json"))


def wa(msg):
    return WA + quote(msg)


ICON_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1Z" fill="currentColor"/></svg>'
ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3 .78.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.25-.12-1.46-.72-1.7-.8-.22-.08-.38-.12-.55.12-.16.25-.63.8-.77.96-.14.17-.28.19-.53.06a6.7 6.7 0 0 1-3.3-2.9c-.25-.43.25-.4.71-1.33a.45.45 0 0 0-.02-.43c-.06-.12-.55-1.33-.76-1.82-.2-.48-.4-.41-.55-.42h-.47a.9.9 0 0 0-.65.3 2.7 2.7 0 0 0-.85 2.02 4.7 4.7 0 0 0 1 2.5 10.8 10.8 0 0 0 4.1 3.65c1.53.66 2.13.72 2.9.6a2.47 2.47 0 0 0 1.63-1.15 2 2 0 0 0 .14-1.15c-.06-.1-.22-.16-.47-.28Z" fill="currentColor"/></svg>'

HOUSE_SYMBOL = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="house" viewBox="0 0 24 24"><path d="M3 11 12 3l9 8M5 9.5V21h5v-6h4v6h5V9.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></symbol></svg>'''

ORG = {
    "@type": "Organization", "@id": f"{SITE}/#organization", "name": "Vasundhara Group of Hospitality",
    "alternateName": "Vasundhara Retreat", "url": f"{SITE}/", "email": EMAIL, "telephone": PHONE,
    "logo": f"{SITE}/assets/images/logo-vgh.webp",
    "address": {"@type": "PostalAddress", "streetAddress": "1st Floor, Plot No 202, Chatrapati Nagar, Ring Road",
                "addressLocality": "Nagpur", "addressRegion": "Maharashtra", "postalCode": "440015", "addressCountry": "IN"},
}


def head(title, desc, path, image, ld, preload_font=True):
    url = f"{SITE}/{path}" if path else f"{SITE}/"
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Vasundhara Retreat">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/{image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#063d35">
  <link rel="icon" href="assets/svg/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/playfair-display-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="css/style.css">
  <script defer src="js/main.js"></script>
  <script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": ld}, indent=1, ensure_ascii=False)}
  </script>
</head>
<body id="top" class="inner">
  <a class="skip-link" href="#main">Skip to content</a>
'''


def header(current):
    def cur(name):
        return ' aria-current="page"' if name == current else ""
    return f'''
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="index.html" aria-label="Vasundhara Group of Hospitality, Nagpur: home">
        <img class="brand-logo" src="assets/images/logo-vgh.webp" width="606" height="213" alt="Vasundhara Group of Hospitality, Nagpur">
      </a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
        <span class="sr-only">Menu</span>
        <span class="menu-bars" aria-hidden="true"></span>
      </button>
      <nav class="site-nav" id="site-nav" aria-label="Main">
        <a href="index.html">Home</a>
        <a href="index.html#retreats"{cur("retreats")}>Our Retreats</a>
        <a href="jungle-safari-booking.html"{cur("safaris")}>Safaris</a>
        <a href="itineraries.html"{cur("itineraries")}>Itineraries</a>
        <a href="about.html"{cur("about")}>About</a>
        <a href="#contact">Contact</a>
        <a class="pill" href="enquiry.html"{cur("enquiry")}>Book Now</a>
      </nav>
    </div>
  </header>
'''


def page_hero(crumbs, h1, lead, image=None, ctas=True, stay=""):
    crumb_html = " <span aria-hidden=\"true\">/</span> ".join(
        f'<a href="{href}">{escape(name)}</a>' if href else f'<span aria-current="page">{escape(name)}</span>'
        for name, href in crumbs)
    if image:
        ss = ("assets/images/hero-forest-mobile.webp 799w, assets/images/hero-forest.webp 1672w" if image.endswith("hero-forest.webp")
              else f"{image.replace('-1200.webp', '-600.webp')} 600w, {image} 1200w")
        art = f'\n      <div class="page-hero-art"><img src="{image}" srcset="{ss}" sizes="100vw" alt="" width="1200" height="675" fetchpriority="high" decoding="async"></div>'
    else:
        art = ""
    style = ""
    cls = "page-hero" + ("" if image else " page-hero-plain")
    q = f"?stay={stay}" if stay else ""
    cta = f'''
        <div class="hero-actions">
          <a class="pill pill-lg" href="enquiry.html{q}">Send an Enquiry <span aria-hidden="true">›</span></a>
          <a class="ghost-btn" href="tel:{TEL}">{ICON_PHONE}<span>Call {PHONE}</span></a>
        </div>''' if ctas else ""
    return f'''
  <main id="main">
    <section class="{cls}"{style} aria-labelledby="page-heading">{art}
      <div class="page-hero-copy">
        <nav class="crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
        <span class="rule" aria-hidden="true"></span>
        <h1 id="page-heading">{h1}</h1>
        <p>{lead}</p>{cta}
      </div>
      <div class="hero-edge" aria-hidden="true"></div>
    </section>
'''


FOOTER_COLS = [
    ("Our Stays", [("Vasundhara Retreat Tadoba", "vasundhara-retreat-tadoba.html"),
                   ("Vasundhara Retreat Pench", "vasundhara-retreat-pench.html"),
                   ("Pangdi Homestay, Tadoba", "pangdi-homestay-tadoba.html"),
                   ("About Vasundhara", "about.html")]),
    ("Safari Booking", [("All Jungle Safaris", "jungle-safari-booking.html"),
                        ("Tadoba Safari Booking", "tadoba-safari-booking.html"),
                        ("Pench Safari (Maharashtra)", "pench-safari-booking-maharashtra.html"),
                        ("Pench Safari (Madhya Pradesh)", "pench-safari-booking-madhya-pradesh.html"),
                        ("Umred Karhandla Safari", "umred-karhandla-safari-booking.html"),
                        ("Nagzira Safari", "nagzira-safari-booking.html"),
                        ("Bor Tiger Reserve Safari", "bor-tiger-reserve-safari-booking.html"),
                        ("Tipeshwar Safari", "tipeshwar-safari-booking.html"),
                        ("Melghat Safari", "melghat-safari-booking.html")]),
    ("Plan Your Trip", [("Tadoba, Maharashtra", "tadoba-maharashtra.html"),
                        ("Pench Maharashtra", "pench-maharashtra.html"),
                        ("Tiger Safari near Nagpur", "tiger-safari-near-nagpur.html"),
                        ("Tadoba Safari Guide", "tadoba-safari-guide.html"),
                        ("Tadoba Safari Gates", "tadoba-safari-gates.html"),
                        ("Tadoba Core vs Buffer", "tadoba-core-vs-buffer-safari.html"),
                        ("Pench Safari Gates", "pench-safari-gates.html"),
                        ("Tadoba vs Pench", "tadoba-vs-pench.html"),
                        ("Nagpur to Tadoba", "nagpur-to-tadoba.html"),
                        ("Nagpur to Pench", "nagpur-to-pench.html")]),
    ("Itineraries & Help", [("All Itineraries", "itineraries.html"),
                            ("Tadoba & Pench 5-Day Tour", "tadoba-pench-5-day-itinerary.html"),
                            ("NRI Wildlife Tour", "nri-wildlife-tour-tadoba-pench.html"),
                            ("Check Safari Availability", "safari-availability.html"),
                            ("Talk to a Jungle Expert", "free-safari-planning-call.html"),
                            ("Send an Enquiry", "enquiry.html")]),
]


def footer_links_html():
    cols = []
    for title, links in FOOTER_COLS:
        items = "\n".join(f'            <li><a href="{h}">{escape(n)}</a></li>' for n, h in links)
        cols.append(f"""        <div>
          <h3>{title}</h3>
          <ul>
{items}
          </ul>
        </div>""")
    return ('      <nav class="footer-links" aria-label="Stays, safaris and guides">\n'
            + "\n".join(cols) + "\n      </nav>")


def answer(text):
    return f'''
    <section class="wrap quick-answer" aria-label="Quick answer">
      <p>{text}</p>
    </section>
'''


def footer():
    return f'''  </main>

  <footer class="site-footer">
    <div class="wildlife">
      <img src="assets/svg/wildlife-lineart.svg" width="1440" height="306" alt="Green line art of forest trees, a spotted deer, a peacock, a tigress relaxing with her two playful cubs and a tiger walking through the grass" loading="lazy">
    </div>
    <div class="contact" id="contact">
      <div class="contact-inner">
        <img class="vgh" src="assets/images/logo-vgh.webp" width="606" height="213" alt="Vasundhara Group of Hospitality, Nagpur" loading="lazy">
        <div class="contact-text">
          <h2>Bookings &amp; enquiries</h2>
          <p>Pramod Bhoyar · Vasundhara Group of Hospitality</p>
          <ul class="contact-list">
            <li><a href="tel:{TEL}">{PHONE}</a></li>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          </ul>
          <address class="office">1st Floor, Plot No 202, Chatrapati Nagar, Ring Road, Nagpur, Maharashtra 440015</address>
        </div>
        <a class="pill" href="enquiry.html">Send an Enquiry</a>
      </div>
{footer_links_html()}
    </div>
  </footer>

  <a class="call-fab" href="tel:{TEL}" aria-label="Call Vasundhara Retreat on {PHONE}">{ICON_PHONE}<span>Call us</span></a>
</body>
</html>
'''


def gallery(prop, alts):
    items = []
    for (name, (w, h)), alt in zip(GALLERY[prop], alts):
        base = f"assets/images/{prop}/{prop}-{name}"
        items.append(
            f'        <figure><img src="{base}-1200.webp" srcset="{base}-600.webp 600w, {base}-1200.webp 1200w" '
            f'sizes="(max-width: 600px) 100vw, (max-width: 960px) 50vw, 33vw" width="{w}" height="{h}" '
            f'alt="{escape(alt)}" loading="lazy" decoding="async"></figure>')
    return "\n".join(items)


def faq_html(faqs):
    return "\n".join(
        f'''        <details>
          <summary>{escape(q)}</summary>
          <p>{a}</p>
        </details>''' for q, a in faqs)


def faq_ld(faqs, url):
    import re
    return {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
        for q, a in faqs]}


def crumbs_ld(items, url):
    return {"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE}/{h}" if h else url}
        for i, (n, h) in enumerate(items)]}


def table(head_row, rows, foot=None, caption=""):
    th = "".join(f"<th scope=\"col\">{c}</th>" for c in head_row)
    labels = [re.sub(r"<[^>]+>", "", h) for h in head_row]
    body = "\n".join("            <tr>" + "".join(
        (f"<th scope=\"row\">{c}</th>" if i == 0 else f"<td data-l=\"{labels[i]}\">{c}</td>") for i, c in enumerate(r)) + "</tr>" for r in rows)
    tf = ""
    if foot:
        tf = "\n          <tfoot><tr>" + "".join(
            (f"<th scope=\"row\">{c}</th>" if i == 0 else f"<td data-l=\"{labels[i]}\">{c}</td>") for i, c in enumerate(foot)) + "</tr></tfoot>"
    cap = f"\n          <caption>{caption}</caption>" if caption else ""
    return f'''        <div class="table-wrap">
        <table>{cap}
          <thead><tr>{th}</tr></thead>
          <tbody>
{body}
          </tbody>{tf}
        </table>
        </div>'''


def facts(rows):
    return "\n".join(f"          <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)


def cta_band(stay, name):
    return f'''
    <section class="cta-band" aria-labelledby="cta-heading">
      <div class="wrap cta-inner">
        <div>
          <h2 id="cta-heading">Plan your stay at {name}</h2>
          <p>Share your dates on WhatsApp or call us. Pramod Bhoyar and the team usually reply the same day.</p>
        </div>
        <div class="cta-actions">
          <a class="pill pill-lg" href="enquiry.html?stay={stay}">Send an Enquiry <span aria-hidden="true">›</span></a>
          <a class="ghost-btn ghost-dark" href="tel:{TEL}">{ICON_PHONE}<span>{PHONE}</span></a>
        </div>
      </div>
    </section>
'''


def other_stays(current):
    stays = [
        ("tadoba", "Vasundhara<br>Retreat Tadoba", "Resort with swimming pool, just 50 metres from Moharli Core Gate", "vasundhara-retreat-tadoba.html"),
        ("pangdi", "Pangdi<br>Homestay", "Village homestay just 100 metres from Pangdi Core Gate &amp; Pangdi Aswal Chuha Buffer Gate", "pangdi-homestay-tadoba.html"),
        ("pench", "Vasundhara<br>Retreat Pench", "Jungle resort with swimming pool, on the way to Khursapar Safari Gate", "vasundhara-retreat-pench.html"),
    ]
    cols = "\n".join(f'''        <article class="retreat">
          <div class="retreat-head">
            <svg class="house" viewBox="0 0 24 24" aria-hidden="true"><use href="#house" width="24" height="24"/></svg>
            <h3>{n}</h3>
          </div>
          <p>{d}</p>
          <a class="round-link" href="{h}" aria-label="Explore {n.replace('<br>', ' ')}"><span aria-hidden="true">→</span></a>
        </article>''' for k, n, d, h in stays if k != current)
    return f'''
    <section class="retreats more-stays" aria-labelledby="more-heading">
      <span class="rule rule-center" aria-hidden="true"></span>
      <h2 id="more-heading">More Vasundhara Stays</h2>
      <div class="retreat-list retreat-list-2">
{cols}
      </div>
    </section>
'''


def lodging_ld(id_, type_, name, url, desc, locality, image_paths, rooms=None, amenities=(), extra=None):
    d = {"@type": type_, "@id": f"{url}#lodging", "name": name, "url": url, "description": desc,
         "telephone": PHONE, "email": EMAIL, "parentOrganization": {"@id": f"{SITE}/#organization"},
         "image": [f"{SITE}/{p}" for p in image_paths],
         "address": {"@type": "PostalAddress", "addressLocality": locality, "addressRegion": "Maharashtra", "addressCountry": "IN"},
         "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True} for a in amenities]}
    if rooms:
        d["numberOfRooms"] = rooms
    if extra:
        d.update(extra)
    return d


def write(name, html):
    open(f"{ROOT}/{name}", "w").write(html)


# ---------------------------------------------------------------- Tadoba
def tadoba():
    path = "vasundhara-retreat-tadoba.html"
    url = f"{SITE}/{path}"
    crumbs = [("Home", "index.html"), ("Our Retreats", "index.html#retreats"), ("Vasundhara Retreat Tadoba", None)]
    faqs = [
        ("How far is Vasundhara Retreat Tadoba from Moharli Gate?",
         "The resort is just 50 metres before Moharli Core Safari Gate of Tadoba Andhari Tiger Reserve, so the gate is within walking distance."),
        ("Does the resort have a swimming pool?", "Yes. Vasundhara Retreat Tadoba has a swimming pool set among the garden cottages."),
        ("What types of rooms are available?",
         "AC Premium Cottages, AC Super Deluxe Cottages, AC Family Cottages for up to 5 adults, AC Standard Rooms on the first floor for double or triple sharing, and an AC Dormitory on the first floor for 6 adults."),
        ("How do I book a Tadoba jungle safari?",
         'Tadoba permits are issued through the official portal, <a href="https://mytadoba.mahaforest.gov.in/" rel="noopener">mytadoba.mahaforest.gov.in</a>. Or let us <a href="tadoba-safari-booking.html">book your Tadoba safari</a> for you.'),
        ("What is the best time to visit Tadoba?",
         'October to June. See our <a href="tadoba-safari-guide.html">Tadoba safari guide</a> for safari timings, seasons and wildlife.'),
        ("Is Mohurli the same as Moharli?", "Yes. Mohurli is a spelling used in some reserve material for Moharli. Match the gate named on your permit with the official map."),
        ("Where should I stay for an early Moharli safari?", "Stay as close as possible to the gate named on your permit. From Vasundhara Retreat Tadoba, Moharli Core Gate is about 50 metres away, so there is no long drive before a morning safari."),
        ("How do I reach Vasundhara Retreat Tadoba from Nagpur Airport?", 'Plan a road transfer from Nagpur Airport (NAG) to Moharli, about 140 km. See <a href="nagpur-to-tadoba.html">Nagpur to Tadoba</a> and ask us for the arrival pin.'),
    ]
    imgs = [f"assets/images/tadoba/tadoba-{n}-1200.webp" for n, _ in GALLERY["tadoba"]]
    ld = [ORG,
          lodging_ld("tadoba", "Resort", "Vasundhara Retreat Tadoba", url,
                     "Resort 50 metres from Moharli Core Safari Gate, Tadoba Andhari Tiger Reserve, with AC cottages, a restaurant and a swimming pool. Welcoming guests since 2015.",
                     "Moharli, Chandrapur district", imgs[:4], amenities=("Swimming pool", "Restaurant", "Air conditioning", "Garden")),
          crumbs_ld([(n, h) for n, h in crumbs], url), faq_ld(faqs, url)]
    alts = ["Red cottage with white Warli art and a shaded veranda at Vasundhara Retreat Tadoba",
            "Swimming pool in the palm garden at Vasundhara Retreat Tadoba, Moharli",
            "Cottages around a green lawn shaded by palm trees",
            "AC premium cottage room with twin beds and wooden furniture",
            "AC super deluxe cottage with red bedspread and mural",
            "Wood and brick cottages under shady trees"]
    html = head("Resort Near Moharli Gate, Tadoba | Vasundhara Retreat Tadoba",
                "Resort just 50 m from Moharli Core Safari Gate, Tadoba Andhari Tiger Reserve. AC cottages, family cottages, restaurant and swimming pool. Since 2015, 10,000+ guests.",
                path, imgs[0], ld)
    html += HOUSE_SYMBOL + header("retreats")
    html += page_hero(crumbs, "Vasundhara Retreat Tadoba",
                      "A garden resort with a swimming pool, just 50 metres before Moharli Core Safari Gate of Tadoba Andhari Tiger Reserve.",
                      imgs[0], stay="tadoba")
    html += answer("<strong>Vasundhara Retreat Tadoba</strong> is a resort with a swimming pool in Moharli, Chandrapur district, Maharashtra, about 50 metres from <strong>Moharli Core Gate</strong> (also spelled Mohurli) of Tadoba-Andhari Tiger Reserve. It is run by Vasundhara Group of Hospitality, Nagpur, and is about 140 km from Nagpur.")
    html += f'''
    <section class="wrap split" aria-labelledby="overview-heading">
      <div class="prose">
        <h2 id="overview-heading">Stay at the Gate to Tadoba</h2>
        <p>Vasundhara Retreat Tadoba sits just 50 metres before <strong>Moharli Core Safari Gate</strong>, the main entrance of Tadoba Andhari Tiger Reserve and the gate best known for tiger sightings. You can enjoy the natural beauty of the park while staying within walking distance of the entrance, so early-morning safaris start without a long drive.</p>
        <p>Since 2015 we have welcomed more than 10,000 guests. Cottages open onto palm-shaded lawns, the restaurant serves home-style meals, and the swimming pool is the place to cool off between morning and afternoon safaris.</p>
      </div>
      <aside class="facts" aria-label="Key facts">
        <dl>
{facts([("Type", "Resort"), ("Gate", "50 m from Moharli Core Safari Gate"), ("Reserve", "Tadoba Andhari Tiger Reserve"), ("Since", "2015 · 10,000+ guests"), ("Facilities", "Swimming pool, restaurant, AC rooms, gardens")])}
        </dl>
      </aside>
    </section>

    <section class="wrap" aria-labelledby="rooms-heading">
      <h2 id="rooms-heading">Cottages &amp; Rooms</h2>
{table(["Room type", "Accommodation"], [
        ("AC Premium Cottage", "Double / triple sharing"),
        ("AC Super Deluxe Cottage", "Double / triple sharing"),
        ("AC Family Cottage", "Up to 5 adults"),
        ("AC Standard Room (first floor)", "Double / triple sharing"),
        ("AC Dormitory (first floor)", "6 adults"),
    ])}
      <p class="note">Ask us for availability and the right room for your group.</p>
    </section>

    <section class="wrap" aria-labelledby="gallery-heading">
      <h2 id="gallery-heading">Photo Gallery</h2>
      <div class="gallery">
{gallery("tadoba", alts)}
      </div>
    </section>

    <section class="wrap split" aria-labelledby="getting-heading">
      <div class="prose">
        <h2 id="getting-heading">Getting Here</h2>
        <p>Moharli is the main gateway to Tadoba Andhari Tiger Reserve in Chandrapur district, Maharashtra. The nearest airport and major railway station are in <strong>Nagpur</strong>.</p>
        <ul>
          <li>Nagpur to Chandrapur: about 150 km</li>
          <li>Chandrapur to Moharli: about 25 km</li>
        </ul>
        <p>Need a cab from Nagpur? Tell us when you enquire and we'll help you arrange it.</p>
        <div class="map-embed">
          <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3744.6197981113714!2d79.3317919752341!3d20.19154988125665!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3bd32d9e1880edb5%3A0x2480130e86b185b6!2sVasundhara%20Retreat%20Moharli!5e0!3m2!1sen!2sin!4v1796295921052!5m2!1sen!2sin" title="Google Map: Vasundhara Retreat, Moharli, Tadoba" width="600" height="450" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
        </div>
        <p><a class="text-link" href="https://maps.google.com/?cid=2630123135494620598" rel="noopener" target="_blank">Open in Google Maps for directions →</a></p>
      </div>
      <div class="prose">
        <h2>Safaris from Moharli</h2>
        <p>Moharli is the main entry gate of Tadoba. Safaris run in morning and afternoon slots from October to June, and permits are issued through the official Tadoba portal, <a href="https://mytadoba.mahaforest.gov.in/" rel="noopener">mytadoba.mahaforest.gov.in</a>. We can <a href="tadoba-safari-booking.html">book your safari</a> for you.</p>
        <p><a class="text-link" href="tadoba-safari-guide.html">Read the Tadoba safari guide →</a></p>
      </div>
    </section>

    <section class="wrap faq" id="faq" aria-labelledby="faq-heading">
      <h2 id="faq-heading">Frequently Asked Questions</h2>
{faq_html(faqs)}
    </section>
'''
    html += cta_band("tadoba", "Vasundhara Retreat Tadoba") + other_stays("tadoba") + footer()
    write(path, html)


# ---------------------------------------------------------------- Pench
def pench():
    path = "vasundhara-retreat-pench.html"
    url = f"{SITE}/{path}"
    crumbs = [("Home", "index.html"), ("Our Retreats", "index.html#retreats"), ("Vasundhara Retreat Pench", None)]
    faqs = [
        ("Where is Vasundhara Retreat Pench?",
         "At Khursapar Gate, one of the core gates of Pench Tiger Reserve, Maharashtra, about 90 km by road from Nagpur."),
        ("Can I take safaris in both Maharashtra and Madhya Pradesh Pench?",
         "Yes. Khursapar lies on the Maharashtra–Madhya Pradesh border, so the resort is well placed for safari gates in both states."),
        ("What rooms are available?", "8 AC cottages for double or triple sharing, for up to 24 guests in total."),
        ("Does the resort have a swimming pool?", "Yes. Vasundhara Retreat Pench has a swimming pool, a dining hall and outdoor seating."),
        ("Is Vasundhara Retreat Pench in Madhya Pradesh?", 'No. It is on the Maharashtra side of Pench, at Khursapar Gate. Turia on the Madhya Pradesh side is also close by. See <a href="pench-safari-gates.html">Pench safari gates</a>.'),
        ("Can a group book cottages at Vasundhara Retreat Pench?", "Yes. The 8 AC cottages take double or triple sharing, up to 24 guests in total. Share your dates and group size to check availability."),
        ("Where do I book Pench Maharashtra safari permits?", 'Through the Maharashtra Forest Department. See the official <a href="https://penchtigerreserve.maharashtra.gov.in/ecotourism/" rel="noopener">Pench Tiger Reserve Maharashtra</a> website, or let us <a href="pench-safari-booking-maharashtra.html">book your Pench safari</a>.'),
    ]
    imgs = [f"assets/images/pench/pench-{n}-1200.webp" for n, _ in GALLERY["pench"]]
    ld = [ORG,
          lodging_ld("pench", "Resort", "Vasundhara Retreat Pench", url,
                     "Jungle resort at Khursapar Gate of Pench Tiger Reserve, Maharashtra, about 90 km from Nagpur. 8 AC cottages for up to 24 guests, swimming pool and dining hall.",
                     "Khursapar, Pench Tiger Reserve", imgs[:4], rooms=8, amenities=("Swimming pool", "Dining hall", "Air conditioning", "Garden")),
          crumbs_ld(crumbs, url), faq_ld(faqs, url)]
    alts = ["Cottage block with white picket fence and mango tree at Vasundhara Retreat Pench, Khursapar",
            "Cottage veranda with bunting and flower beds at Vasundhara Retreat Pench",
            "Resort grounds and cottages under a clear sky at Khursapar, Pench",
            "AC cottage room with tribal wall art and double bed",
            "AC cottage twin room with green sofa and patterned rug",
            "Dining hall with wooden tables and warli-style wall art",
            "Outdoor dining area lit with string lights in the evening",
            "Garden driveway leading to the resort"]
    html = head("Resort Near Khursapar Gate, Pench Maharashtra | Vasundhara Retreat",
                "Jungle resort at Khursapar Gate, Pench Tiger Reserve, 90 km from Nagpur. 8 AC cottages for up to 24 guests, swimming pool, access to Maharashtra and MP safari gates.",
                path, imgs[0], ld)
    html += HOUSE_SYMBOL + header("retreats")
    html += page_hero(crumbs, "Vasundhara Retreat Pench",
                      "A jungle resort with a swimming pool at Khursapar Gate of Pench Tiger Reserve, about 90 km from Nagpur.",
                      imgs[0], stay="pench")
    html += answer("<strong>Vasundhara Retreat Pench</strong> is a jungle resort with a swimming pool at <strong>Khursapar Gate</strong> (also spelled Khursapur) on the Maharashtra side of Pench Tiger Reserve, about 90 km from Nagpur. It has 8 AC cottages for up to 24 guests and is run by Vasundhara Group of Hospitality, Nagpur.")
    html += f'''
    <section class="wrap split" aria-labelledby="overview-heading">
      <div class="prose">
        <h2 id="overview-heading">Jungle Resort at Khursapar Gate</h2>
        <p>Vasundhara Retreat Pench is just a 90 km drive from Nagpur, at <strong>Khursapar Gate</strong>, one of the core gates of Pench Tiger Reserve, Maharashtra. The area is home to many natural water bodies that attract a wide variety of birds and wildlife.</p>
        <p>Khursapar lies right on the Maharashtra–Madhya Pradesh border, which makes our jungle lodge a convenient base for safari gates in both states. Eight AC cottages, a dining hall, outdoor seating and a swimming pool make it easy to relax between safaris.</p>
      </div>
      <aside class="facts" aria-label="Key facts">
        <dl>
{facts([("Type", "Jungle resort"), ("Gate", "Khursapar Gate, Pench Tiger Reserve (MH)"), ("From Nagpur", "About 90 km"), ("Rooms", "8 AC cottages · up to 24 guests"), ("Facilities", "Swimming pool, dining hall, outdoor seating")])}
        </dl>
      </aside>
    </section>

    <section class="wrap" aria-labelledby="rooms-heading">
      <h2 id="rooms-heading">Cottages</h2>
{table(["Room type", "Accommodation", "Rooms"], [("AC Cottages", "Double / triple sharing", "8")], foot=("Total", "24 guests", "8"))}
    </section>

    <section class="wrap" aria-labelledby="gallery-heading">
      <h2 id="gallery-heading">Photo Gallery</h2>
      <div class="gallery">
{gallery("pench", alts)}
      </div>
    </section>

    <section class="wrap split" aria-labelledby="getting-heading">
      <div class="prose">
        <h2 id="getting-heading">Getting Here</h2>
        <p>Khursapar is about 90 km by road from <strong>Nagpur</strong>, roughly a two-hour drive. Nagpur has the nearest airport (NAG) and major railway station.</p>
        <p>Need a cab from Nagpur? Tell us when you enquire and we'll help you arrange it.</p>
      </div>
      <div class="prose">
        <h2>Safaris in Pench</h2>
        <p>Khursapar is a core gate of Pench Tiger Reserve, Maharashtra, and gates on the Madhya Pradesh side are close by. Tell us your dates when you enquire and we will help you plan your safaris.</p>
      </div>
    </section>

    <section class="wrap faq" id="faq" aria-labelledby="faq-heading">
      <h2 id="faq-heading">Frequently Asked Questions</h2>
{faq_html(faqs)}
    </section>
'''
    html += cta_band("pench", "Vasundhara Retreat Pench") + other_stays("pench") + footer()
    write(path, html)


# ---------------------------------------------------------------- Pangdi
def pangdi():
    path = "pangdi-homestay-tadoba.html"
    url = f"{SITE}/{path}"
    crumbs = [("Home", "index.html"), ("Our Retreats", "index.html#retreats"), ("Pangdi Homestay", None)]
    faqs = [
        ("How far is Pangdi Homestay from the safari gates?",
         "Just 100 metres from Pangdi Core Gate and Pangdi Aswal Chuha Buffer Gate of Tadoba Andhari Tiger Reserve."),
        ("How many rooms does the homestay have?",
         "4 AC rooms for up to 18 guests: 2 first-floor rooms for double or triple sharing and 2 ground-floor rooms for up to 6 adults each."),
        ("How do I reach Pangdi from Nagpur?", "Pangdi is about 150 km from Nagpur by road via Sindewahi."),
        ("Is Pangdi Core Gate the same as Aswal Chuha Buffer Gate?", "No. Tadoba lists Pangdi Core and Pangdi Aswal Chuha Buffer as separate entries. Check your permit for the correct reporting point; both are close to the homestay."),
        ("Can six adults stay at Pangdi Homestay?", "Yes. The two ground-floor AC rooms each take up to 6 adults. Share your dates to check availability."),
        ("Is there a swimming pool?",
         'Not at the homestay. If a pool matters to you, consider <a href="vasundhara-retreat-tadoba.html">Vasundhara Retreat Tadoba</a> at Moharli.'),
    ]
    imgs = [f"assets/images/pangdi/pangdi-{n}-1200.webp" for n, _ in GALLERY["pangdi"]]
    ld = [ORG,
          lodging_ld("pangdi", "LodgingBusiness", "Pangdi Homestay", url,
                     "Village homestay in Pangdi, 100 m from Pangdi Core Gate and Pangdi Aswal Chuha Buffer Gate, Tadoba Andhari Tiger Reserve. 4 AC rooms for up to 18 guests.",
                     "Village Pangdi, Tadoba", imgs[:4], rooms=4, amenities=("Air conditioning", "Terrace", "Dining room")),
          crumbs_ld(crumbs, url), faq_ld(faqs, url)]
    alts = ["Entrance of Pangdi Homestay with Warli-painted balcony and Vasundhara Retreat sign",
            "Lantern-lit veranda and staircase to the terrace at Pangdi Homestay",
            "Covered terrace dining area overlooking green fields at Pangdi",
            "AC room with double bed at Pangdi Homestay",
            "Dining room with blue tablecloths and checked floor",
            "Courtyard corridor with yellow walls and framed pictures"]
    html = head("Homestay Near Pangdi Gate, Tadoba | Pangdi Homestay",
                "Village homestay 100 m from Pangdi Core Gate & Pangdi Aswal Chuha Buffer Gate, Tadoba Andhari Tiger Reserve. 4 AC rooms for up to 18 guests. 150 km from Nagpur.",
                path, imgs[0], ld)
    html += HOUSE_SYMBOL + header("retreats")
    html += page_hero(crumbs, "Pangdi Homestay",
                      "A village homestay just 100 metres from Pangdi Core Gate and Pangdi Aswal Chuha Buffer Gate of Tadoba.",
                      imgs[0], stay="pangdi")
    html += answer("<strong>Pangdi Homestay</strong> is a village homestay in Pangdi (also spelled Pangadi), Tadoba, about 100 metres from <strong>Pangdi Core Gate</strong> and <strong>Pangdi Aswal Chuha Buffer Gate</strong> of Tadoba-Andhari Tiger Reserve, Maharashtra. It has 4 AC rooms for up to 18 guests and is run by Vasundhara Group of Hospitality, Nagpur.")
    html += f'''
    <section class="wrap split" aria-labelledby="overview-heading">
      <div class="prose">
        <h2 id="overview-heading">Village Life at the Edge of Tadoba</h2>
        <p>In the village of Pangdi, our homestay sits just 100 metres from <strong>Pangdi Core Gate</strong> and <strong>Pangdi Aswal Chuha Buffer Gate</strong> of Tadoba Andhari Tiger Reserve.</p>
        <p>Enjoy the beauty of village life while being surrounded by nature's surprises: a quiet terrace overlooking the fields, home-cooked meals and the forest on your doorstep.</p>
      </div>
      <aside class="facts" aria-label="Key facts">
        <dl>
{facts([("Type", "Village homestay"), ("Gates", "100 m from Pangdi Core Gate &amp; Pangdi Aswal Chuha Buffer Gate"), ("Location", "Village Pangdi, Tadoba"), ("Rooms", "4 AC rooms · up to 18 guests"), ("From Nagpur", "About 150 km via Sindewahi")])}
        </dl>
      </aside>
    </section>

    <section class="wrap" aria-labelledby="rooms-heading">
      <h2 id="rooms-heading">Rooms</h2>
{table(["Room type", "Accommodation", "Rooms"], [("AC Room (first floor)", "Double / triple sharing", "2"), ("AC Room (ground floor)", "6 adults", "2")], foot=("Total", "18 guests", "4"))}
    </section>

    <section class="wrap" aria-labelledby="gallery-heading">
      <h2 id="gallery-heading">Photo Gallery</h2>
      <div class="gallery">
{gallery("pangdi", alts)}
      </div>
    </section>

    <section class="wrap split" aria-labelledby="getting-heading">
      <div class="prose">
        <h2 id="getting-heading">Getting Here</h2>
        <p>Pangdi is about <strong>150 km from Nagpur</strong> by road via Sindewahi. Nagpur has the nearest airport (NAG) and major railway station.</p>
        <p>Need a cab from Nagpur? Tell us when you enquire and we'll help you arrange it.</p>
      </div>
      <div class="prose">
        <h2>Safaris from Pangdi</h2>
        <p>Pangdi is one of the entry points to Tadoba Andhari Tiger Reserve, with both a core gate and the Pangdi Aswal Chuha buffer gate close to the homestay. Permits are issued through the official Tadoba portal, <a href="https://mytadoba.mahaforest.gov.in/" rel="noopener">mytadoba.mahaforest.gov.in</a>, and we can <a href="tadoba-safari-booking.html">book your safari</a> for you.</p>
        <p><a class="text-link" href="tadoba-safari-guide.html">Read the Tadoba safari guide →</a></p>
      </div>
    </section>

    <section class="wrap faq" id="faq" aria-labelledby="faq-heading">
      <h2 id="faq-heading">Frequently Asked Questions</h2>
{faq_html(faqs)}
    </section>
'''
    html += cta_band("pangdi", "Pangdi Homestay") + other_stays("pangdi") + footer()
    write(path, html)


# ---------------------------------------------------------------- Safari guide
def guide():
    path = "tadoba-safari-guide.html"
    url = f"{SITE}/{path}"
    crumbs = [("Home", "index.html"), ("Tadoba Safari Guide", None)]
    faqs = [
        ("What is the best time to visit Tadoba?",
         "October to June. Winters are cool (down to about 5 °C) and the forest turns emerald green; summers are hot (up to about 44 °C), when animals gather at water holes."),
        ("How do I book a Tadoba safari?",
         'Tadoba permits are issued through the official portal, <a href="https://mytadoba.mahaforest.gov.in/" rel="noopener">mytadoba.mahaforest.gov.in</a>, up to 120 days in advance. We can also <a href="tadoba-safari-booking.html">book your Tadoba safari</a> for you.'),
        ("Which are the entry gates of Tadoba?", "The main gate is Moharli. Entry is also given from Kolara, Navegaon, Khutwanda, Zari and Pangdi."),
        ("How far is Tadoba from Nagpur?",
         "Nagpur to Chandrapur is about 150 km and Chandrapur to Moharli about 25 km. Nagpur to Chimur is about 110 km and Chimur to Kolara about 14 km. Nagpur to Pangdi via Sindewahi is about 150 km."),
        ("Where can I stay near Tadoba?",
         'Vasundhara Retreat Tadoba is 50 m from Moharli Core Gate, and Pangdi Homestay is 100 m from Pangdi Core Gate. See <a href="vasundhara-retreat-tadoba.html">Vasundhara Retreat Tadoba</a> and <a href="pangdi-homestay-tadoba.html">Pangdi Homestay</a>.'),
    ]
    ld = [ORG,
          {"@type": "Article", "@id": f"{url}#article", "headline": "Tadoba Safari Guide: Gates, Timings, Best Time and Wildlife",
           "description": "Everything you need for a Tadoba Andhari Tiger Reserve safari: best season, safari timings, entry gates, distances from Nagpur, flora, fauna, birds and history.",
           "inLanguage": "en", "author": {"@id": f"{SITE}/#organization"}, "publisher": {"@id": f"{SITE}/#organization"},
           "image": f"{SITE}/assets/images/og-image.jpg", "mainEntityOfPage": url,
           "about": {"@type": "TouristAttraction", "name": "Tadoba Andhari Tiger Reserve",
                     "address": {"@type": "PostalAddress", "addressRegion": "Maharashtra", "addressCountry": "IN"}}},
          crumbs_ld(crumbs, url), faq_ld(faqs, url)]
    toc = [("best-time", "Best time"), ("timings", "Safari timings"), ("gates", "Gates & booking"), ("distances", "Distances"),
           ("kingdom", "Kingdom of tigers"), ("history", "History"), ("flora", "Flora"), ("fauna", "Fauna"), ("birds", "Birds"),
           ("species", "Other species"), ("stay", "Where to stay"), ("faq", "FAQ")]
    toc_html = "\n".join(f'          <li><a href="#{a}">{n}</a></li>' for a, n in toc)
    html = head("Tadoba Safari Guide | Timings, Gates, Best Time & Wildlife",
                "Plan your Tadoba Andhari Tiger Reserve safari: best time to visit, safari timings, entry gates, booking, distances from Nagpur, flora, fauna, birds and history.",
                path, "assets/images/og-image.jpg", ld)
    html += HOUSE_SYMBOL + header("")
    html += page_hero(crumbs, "Tadoba Safari Guide",
                      "Best time to visit, safari timings, gates, distances and the wildlife of Tadoba Andhari Tiger Reserve, Maharashtra's oldest and largest tiger reserve region.",
                      "assets/images/hero-forest.webp", stay="")
    html += f'''
    <div class="wrap guide">
      <nav class="toc" aria-label="On this page">
        <h2>On this page</h2>
        <ol>
{toc_html}
        </ol>
      </nav>

      <article class="prose guide-body">
        <section id="best-time" aria-labelledby="best-time-h">
          <h2 id="best-time-h">Best Time to Visit</h2>
          <p>The park is best visited from <strong>October to June</strong>.</p>
          <ul>
            <li><strong>Winter:</strong> cool, with minimum temperatures down to about 5 °C. The jungle turns emerald green.</li>
            <li><strong>Spring:</strong> palas, pangara and kumbha blossom, and the fragrance of moh (mahua) flowers fills the forest.</li>
            <li><strong>Summer:</strong> hot, with maximum temperatures up to about 44 °C. Bahawa, arjun and salai bloom, and wildlife gathers at the water holes.</li>
          </ul>
        </section>

        <section id="timings" aria-labelledby="timings-h">
          <h2 id="timings-h">Safari Timings</h2>
{table(["Months", "Morning safari", "Afternoon safari"], [
            ("October – November", "6:00 – 11:00", "2:00 – 6:00"),
            ("December – February", "6:30 – 11:00", "2:00 – 6:00"),
            ("March – June", "6:00 – 11:00", "3:00 – 6:30"),
        ])}
          <p class="note">Timings are from the Tadoba Andhari Tiger Reserve visitor leaflet. Please confirm the current season's timings when booking.</p>
        </section>

        <section id="gates" aria-labelledby="gates-h">
          <h2 id="gates-h">Entry Gates &amp; Safari Booking</h2>
          <p>The main entry gate is <strong>Moharli</strong>. Visitors are also admitted from <strong>Kolara, Navegaon, Khutwanda, Zari and Pangdi</strong>. Private tourist accommodation is available around Moharli, Kolara, Khutwanda and Pangdi.</p>
          <p>Safari permits are issued only through the official Tadoba portal, <a href="https://mytadoba.mahaforest.gov.in/" rel="noopener">mytadoba.mahaforest.gov.in</a>, up to 120 days in advance. Tadoba has 6 core and 16 buffer gates. Prefer not to do it yourself? <a href="tadoba-safari-booking.html">We can book your Tadoba safari</a>.</p>
        </section>

        <section id="distances" aria-labelledby="distances-h">
          <h2 id="distances-h">Distances from Nagpur</h2>
{table(["Route", "Distance"], [
            ("Nagpur → Chandrapur", "150 km"),
            ("Chandrapur → Moharli", "25 km"),
            ("Chandrapur → Zari (via Chichpalli)", "35 km"),
            ("Nagpur → Chimur", "110 km"),
            ("Chimur → Kolara", "14 km"),
            ("Nagpur → Pangdi (via Sindewahi)", "150 km"),
        ])}
        </section>

        <section id="kingdom" aria-labelledby="kingdom-h">
          <h2 id="kingdom-h">The Kingdom of Tigers</h2>
          <p>At the heart of the jungle lie the deep blue lakes of Tadoba and Telia, surrounded by a rich variety of flora and fauna that has prospered for years. Tracking pugmarks along roads of soft red soil and waiting quietly for a glimpse of a tiger is an experience like no other.</p>
          <p>Tadoba Andhari Tiger Reserve is truly the land of tigers. Plenty of small and large prey animals and numerous water holes and lakes make it an ideal tiger habitat. Over the last two decades Tadoba has been an excellent breeding ground, and thanks to constant protection efforts, tiger sightings have become one of the reserve's most famous features.</p>
        </section>

        <section id="history" aria-labelledby="history-h">
          <h2 id="history-h">History</h2>
          <p>Tadoba is the first tiger reserve area of Vidarbha, declared on 31 March 1955. The Andhari Wildlife Sanctuary was declared on 25 February 1986. The name comes from <em>Taru</em>, a village chief who, as the story goes, was killed in a fierce encounter with a tiger; over time "Taru" became "Taruba" and then Tadoba. A small temple stands on the bank of Tadoba lake, and the Andhari river flows through the jungle.</p>
          <p>At the start of the twentieth century India had around 40,000 tigers. Unrestricted hunting brought the number down to about 1,800 by 1970. Tiger hunting was banned across India, followed by a ban on the sale of tiger body parts, and on 1 April 1973 <strong>Project Tiger</strong> was launched, beginning with nine reserves including Melghat in Maharashtra.</p>
          <p>Tadoba Andhari Tiger Reserve was formed on 23 February 1995 because of its excellent habitat, food, water and tiger population. About 625 sq km was declared as the core area and the remaining 1,101 sq km as the buffer area. It became the second Project Tiger reserve of Maharashtra.</p>
        </section>

        <section id="flora" aria-labelledby="flora-h">
          <h2 id="flora-h">Flora</h2>
          <p>Tadoba is a predominantly southern tropical dry deciduous forest with dense woodlands. <strong>Teak and bamboo</strong> dominate, alongside ain, arjun, dhawada, karai, salai, tendu, moh (mahua), pals, jamun, mango and many other trees and plants.</p>
          <p>In winter the jungle turns emerald green. With spring, trees like palas, pangara and kumbha burst into bloom and the scent of moh flowers spreads everywhere. As summer arrives, bahawa, arjun and salai blossom and tender green leaves begin to appear, painting the forest in beautiful colours.</p>
        </section>

        <section id="fauna" aria-labelledby="fauna-h">
          <h2 id="fauna-h">Fauna</h2>
          <p>Tadoba is famous for wildlife sightings. Large groups of <strong>monkeys, wild boar, chital, sambar and gaur</strong> are easy to find. Sloth bears and wild dogs (dhole) are often seen on the hunt, and a leopard sighting is always a thrill. Nocturnal animals such as the honey badger, palm civet, jungle cat, porcupine, rabbits and flying squirrel also live here but are rarely seen.</p>
          <p>The jungle is a shelter for numerous animals, birds, reptiles, mammals, ants, butterflies and plants, with the tiger at the top of the food chain. Among its record-holders are:</p>
          <ul>
            <li><strong>Gaur</strong>: the world's largest wild cattle.</li>
            <li><strong>Chausingha</strong> (four-horned antelope): the only animal with two pairs of horns.</li>
            <li><strong>Sarus crane</strong>: the world's tallest flying bird.</li>
            <li><strong>Atlas moth</strong>: one of the world's largest moths.</li>
          </ul>
        </section>

        <section id="birds" aria-labelledby="birds-h">
          <h2 id="birds-h">Birds</h2>
          <p>Tadoba is a paradise for birdwatchers, with around <strong>290 bird species</strong>. Look out for peafowl, wild junglefowl, black drongo, rufous treepie, Asian paradise flycatcher, Indian roller (neelkanth), Indian pitta (navrang), snake eagle and fish eagle. Rare vultures are sometimes sighted, and many tree birds and water birds migrate here every year.</p>
        </section>

        <section id="species" aria-labelledby="species-h">
          <h2 id="species-h">Reptiles, Amphibians &amp; Butterflies</h2>
          <p>Around 54 species of reptiles, 11 amphibians, 35 mammals and 76 butterflies are found in Tadoba Andhari Tiger Reserve. Unusual residents include the sun spider and large tree spiders, alongside fast fliers like falcons.</p>
        </section>

        <section id="stay" aria-labelledby="stay-h">
          <h2 id="stay-h">Where to Stay Near Tadoba</h2>
          <ul>
            <li><a href="vasundhara-retreat-tadoba.html"><strong>Vasundhara Retreat Tadoba</strong></a>: resort with swimming pool, 50 m from Moharli Core Gate.</li>
            <li><a href="pangdi-homestay-tadoba.html"><strong>Pangdi Homestay</strong></a>: village homestay, 100 m from Pangdi Core Gate &amp; Pangdi Aswal Chuha Buffer Gate.</li>
            <li>Visiting Pench too? <a href="vasundhara-retreat-pench.html"><strong>Vasundhara Retreat Pench</strong></a> is a jungle resort at Khursapar Gate, 90 km from Nagpur.</li>
          </ul>
        </section>

        <section class="faq" id="faq" aria-labelledby="faq-heading">
          <h2 id="faq-heading">Frequently Asked Questions</h2>
{faq_html(faqs)}
        </section>
        <p class="note">Source: Tadoba Andhari Tiger Reserve visitor information (Tadoba Andhari Tiger Conservation Foundation). Check the official portal for current rules, fees and timings.</p>
      </article>
    </div>
'''
    html += cta_band("", "Tadoba") .replace("?stay=", "") + footer()
    write(path, html)


# ---------------------------------------------------------------- Enquiry
def enquiry():
    path = "enquiry.html"
    url = f"{SITE}/{path}"
    crumbs = [("Home", "index.html"), ("Send an Enquiry", None)]
    ld = [ORG, {"@type": "ContactPage", "@id": f"{url}#page", "url": url, "name": "Enquire at Vasundhara Retreat",
                "about": {"@id": f"{SITE}/#organization"}}, crumbs_ld(crumbs, url)]
    html = head("Book Your Stay | Enquire on WhatsApp · Vasundhara Retreat",
                "Enquire about Vasundhara Retreat Tadoba, Vasundhara Retreat Pench or Pangdi Homestay. Send your dates on WhatsApp or call +91 90215 61612.",
                path, "assets/images/og-image.jpg", ld)
    html += HOUSE_SYMBOL + header("enquiry")
    html += page_hero(crumbs, "Plan Your Jungle Stay",
                      "Tell us your dates and we'll reply on WhatsApp. Prefer to talk? Call us directly.",
                      "assets/images/hero-forest.webp", ctas=False)
    fallback = wa("Hello Vasundhara Retreat, I would like to enquire about a stay.")
    html += f'''
    <section class="wrap enquiry" aria-labelledby="form-heading">
      <form class="enquiry-form" id="enquiry-form" action="{WA.split('?')[0]}" method="get" novalidate>
        <h2 id="form-heading">Your Enquiry</h2>
        <div class="field-row">
          <label class="field">
            <span>Your name <abbr title="required">*</abbr></span>
            <input name="name" autocomplete="name" required>
          </label>
          <label class="field">
            <span>Phone / WhatsApp <abbr title="required">*</abbr></span>
            <input name="phone" type="tel" autocomplete="tel" inputmode="tel" required pattern="[+0-9 ()-]{{8,}}">
          </label>
        </div>
        <label class="field">
          <span>Where would you like to stay?</span>
          <select name="stay">
            <option value="Vasundhara Retreat Tadoba (Moharli Gate)" data-key="tadoba">Vasundhara Retreat Tadoba · Moharli Gate</option>
            <option value="Vasundhara Retreat Pench (Khursapar Gate)" data-key="pench">Vasundhara Retreat Pench · Khursapar Gate</option>
            <option value="Pangdi Homestay (Pangdi Gate, Tadoba)" data-key="pangdi">Pangdi Homestay · Pangdi Gate</option>
            <option value="Not sure yet, please suggest" data-key="">Not sure yet, please suggest</option>
          </select>
        </label>
        <div class="field-row">
          <label class="field">
            <span>Check-in</span>
            <input name="checkin" type="date">
          </label>
          <label class="field">
            <span>Check-out</span>
            <input name="checkout" type="date">
          </label>
        </div>
        <div class="field-row">
          <label class="field">
            <span>Adults</span>
            <input name="adults" type="number" min="1" max="60" value="2" inputmode="numeric">
          </label>
          <label class="field">
            <span>Children</span>
            <input name="children" type="number" min="0" max="40" value="0" inputmode="numeric">
          </label>
        </div>
        <label class="field">
          <span>Message <small>(optional)</small></span>
          <textarea name="message" rows="3" placeholder="Safari plans, pickup from Nagpur, special requests…"></textarea>
        </label>
        <p class="form-error" id="form-error" role="alert" hidden></p>
        <button class="pill pill-lg submit" type="submit">{ICON_WA}<span>Send on WhatsApp</span></button>
        <p class="form-note">This opens WhatsApp with your details filled in, ready to send to {PHONE}.</p>
        <noscript><p class="form-note"><a href="{fallback}">Open WhatsApp</a> to send your enquiry.</p></noscript>
      </form>

      <aside class="enquiry-side" aria-label="Other ways to reach us">
        <a class="big-call" href="tel:{TEL}">{ICON_PHONE}<span><small>Call us</small>{PHONE}</span></a>
        <a class="big-call big-wa" href="{fallback}" target="_blank" rel="noopener">{ICON_WA}<span><small>Chat on WhatsApp</small>{PHONE}</span></a>
        <dl class="facts">
          <div><dt>Contact</dt><dd>Pramod Bhoyar, Vasundhara Group of Hospitality</dd></div>
          <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
          <div><dt>Office</dt><dd>1st Floor, Plot No 202, Chatrapati Nagar, Ring Road, Nagpur, Maharashtra 440015</dd></div>
        </dl>
      </aside>
    </section>
'''
    html += footer()
    write(path, html)


if __name__ == "__main__":
    tadoba()
    pench()
    pangdi()
    guide()
    enquiry()
    print("pages written")
