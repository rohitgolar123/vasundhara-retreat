"""Safari booking, keyword, itinerary, planning-call and about pages for Vasundhara."""
import sys
sys.argv = [sys.argv[0], sys.argv[1]]
import build_pages as B
from build_pages import (SITE, PHONE, TEL, EMAIL, ICON_PHONE, ICON_WA, HOUSE_SYMBOL, ORG, head, header, page_hero,
                         footer, table, facts, faq_html, faq_ld, crumbs_ld, write, wa, escape)

HERO = "assets/images/hero-forest.webp"
TADOBA_PORTAL = '<a href="https://mytadoba.mahaforest.gov.in/" rel="noopener">mytadoba.mahaforest.gov.in</a>'
MP_PORTAL = '<a href="https://forest.mponline.gov.in/" rel="noopener">forest.mponline.gov.in</a>'
MH_PORTAL = "the Maharashtra Forest Department's official online safari booking system"


def svc_ld(name, url, area, desc):
    return {"@type": "Service", "@id": f"{url}#service", "name": name, "serviceType": "Jungle safari booking assistance",
            "description": desc, "provider": {"@id": f"{SITE}/#organization"}, "areaServed": area, "url": url}


def safari_cta(key="", name="your safari"):
    q = f"?park={key}" if key else ""
    return f'''
    <section class="cta-band" aria-labelledby="cta-heading">
      <div class="wrap cta-inner">
        <div>
          <h2 id="cta-heading">Plan {escape(name)} with a jungle expert</h2>
          <p>Send your dates to check safari availability, or talk to a jungle expert on a free planning call: gates, timings, where to stay and how to plan your days.</p>
        </div>
        <div class="cta-actions">
          <a class="pill pill-lg" href="safari-availability.html{q}">Check Safari Availability <span aria-hidden="true">›</span></a>
          <a class="ghost-btn ghost-dark" href="free-safari-planning-call.html">Talk to a Jungle Expert</a>
        </div>
      </div>
    </section>
'''


def hero_ctas(key=""):
    q = f"?park={key}" if key else ""
    return f'''
        <div class="hero-actions">
          <a class="pill pill-lg" href="safari-availability.html{q}">Check Availability <span aria-hidden="true">›</span></a>
          <a class="ghost-btn" href="free-safari-planning-call.html"><span>Talk to a Jungle Expert</span></a>
          <a class="ghost-btn" href="tel:{TEL}">{ICON_PHONE}<span>{PHONE}</span></a>
        </div>'''


def build(path, title, desc, crumbs, h1, lead, body, ld_extra, current="", image=HERO, key="", faqs=None,
          cta=True, hero_cta=True, cta_name="your safari", answer=None):
    url = f"{SITE}/{path}"
    ld = [ORG, crumbs_ld(crumbs, url)] + ld_extra
    if faqs:
        ld.append(faq_ld(faqs, url))
    html = head(title, desc, path, image if image != HERO else "assets/images/og-image.jpg", ld)
    html += HOUSE_SYMBOL + header(current)
    hero = page_hero(crumbs, h1, lead, image, ctas=False)
    if hero_cta:
        hero = hero.replace(f"<p>{lead}</p>", f"<p>{lead}</p>{hero_ctas(key)}", 1)
    html += hero + (B.answer(answer) if answer else "") + body
    if faqs:
        html += f'''
    <section class="wrap faq" id="faq" aria-labelledby="faq-heading">
      <h2 id="faq-heading">Frequently Asked Questions</h2>
{faq_html(faqs)}
    </section>
'''
    if cta:
        html += safari_cta(key, cta_name)
    html += footer()
    write(path, html)


def cards(items):
    out = []
    for name, href, meta, text in items:
        out.append(f'''        <a class="card" href="{href}">
          <span class="card-meta">{meta}</span>
          <h3>{name}</h3>
          <p>{text}</p>
          <span class="card-go" aria-hidden="true">→</span>
        </a>''')
    return '      <div class="card-grid">\n' + "\n".join(out) + "\n      </div>"


def steps(items):
    li = "\n".join(f"          <li><h3>{t}</h3><p>{d}</p></li>" for t, d in items)
    return f'        <ol class="steps">\n{li}\n        </ol>'


SERVICE_POINTS = [
    ("Tell us your plan", "Share your dates, preferred park or gate, core or buffer, morning or afternoon, and the number of guests."),
    ("We check availability", "We check permits for your dates on the official forest department booking system and suggest the best gates and slots."),
    ("We book &amp; confirm", "Once you confirm, we book the permit in your name with the ID details required by the forest department and share the confirmation."),
    ("Stay, transfers &amp; tips", "We help with a stay near your gate, cabs from Nagpur, and everything you need for safari day."),
]

# ------------------------------------------------------------------ park data
PARKS = [
    dict(key="tadoba", path="tadoba-safari-booking.html", name="Tadoba", full="Tadoba Andhari Tiger Reserve",
         title="Tadoba Safari Booking | Core & Buffer Jeep Safari Permits",
         desc="Book your Tadoba jungle safari: core and buffer gypsy safaris at Moharli, Kolara, Navegaon, Khutwanda, Zari and Pangdi. Availability checks, permits and stays near the gates.",
         h1="Tadoba Safari Booking",
         lead="Core and buffer gypsy safaris in Tadoba Andhari Tiger Reserve, booked for you, with stays right at Moharli and Pangdi gates.",
         dist="About 140 km from Nagpur", region="Chandrapur district, Maharashtra",
         intro=[
             "Tadoba Andhari Tiger Reserve is Maharashtra's oldest and largest tiger reserve and one of the best places in India to see a wild tiger. Its dry deciduous teak and bamboo forest, lakes and grasslands support tigers, leopards, sloth bears, wild dogs, gaur and around 290 bird species.",
             "We book Tadoba safaris for every traveller, whether you stay with us or not. Tell us your dates and preferred gates, and we check availability, book the permit and help you plan the rest of the trip.",
         ],
         facts=[("Location", "Chandrapur district, Maharashtra"), ("From Nagpur", "About 140 km (3 hours)"),
                ("Zones", "Moharli, Navegaon, Kolara and Pangdi–Zari"), ("Safaris", "Core: morning, evening, full day · Buffer: morning, noon, evening, full/half day"),
                ("Booking window", "Up to 120 days in advance, plus Tatkal for core"), ("Season", "October to June for core; select buffer gates open in monsoon")],
         gates=[("Moharli (Mohurli)", "Core", "Moharli zone. Main gate. Vasundhara Retreat Tadoba is about 50 m away."),
                ("Khutwanda", "Core", "Moharli zone"),
                ("Agarzari, Adegaon, Dewada, Junona", "Buffer", "Moharli zone; some stay open in monsoon"),
                ("Navegaon", "Core", "Navegaon zone"),
                ("Navegaon Ramdegi, Nimdela", "Buffer", "Navegaon zone"),
                ("Kolara", "Core", "Kolara zone, via Chimur"),
                ("Kolara Chauradeo, Madnapur, Belara, Alizanza, Shirkada, Palasgaon", "Buffer", "Kolara zone; Palasgaon is listed as a noon buffer option"),
                ("Pangdi", "Core", "Pangdi–Zari zone. Pangdi Homestay is about 100 m away."),
                ("Zari", "Core", "Pangdi–Zari zone"),
                ("Pangdi Aswal Chuha, Keslaghat, Zari Peth, Mamla, Somnath", "Buffer", "Pangdi–Zari zone")],
         booking=f"Tadoba permits are issued only through the official portal, {TADOBA_PORTAL}. Core gates are booked online in advance (with a Tatkal option); buffer gates may also allow spot booking subject to availability. Each gypsy permit is issued in guests' names with ID, so we collect the details we need when you confirm.",
         reach="Fly or take the train to Nagpur. Moharli is about 140 km by road (around 3 hours). Via Chandrapur it is about 175 km; Kolara is about 124 km via Chimur, and Pangdi about 150 km via Sindewahi. See <a href=\"nagpur-to-tadoba.html\">Nagpur to Tadoba</a>.",
         stay='Stay at <a href="vasundhara-retreat-tadoba.html">Vasundhara Retreat Tadoba</a>, a resort with a swimming pool 50 m from Moharli Core Gate, or <a href="pangdi-homestay-tadoba.html">Pangdi Homestay</a>, 100 m from Pangdi Core Gate. For other gates, we suggest the closest suitable stay.',
         faqs=[("Can you book a Tadoba safari even if I don't stay with you?", "Yes. We book Tadoba safaris for all travellers. Share your dates and preferred gates and we will check availability."),
               ("Which Tadoba gate is best for tiger sighting?", "Moharli is the most famous core gate, but sightings change through the season. Tell us your dates and we will suggest the gates that are doing well."),
               ("What is the difference between core and buffer safaris?", 'Core zones are the heart of the reserve and are booked online in advance; buffer zones surround the core, offer more slots and timings and still give good sightings. Read <a href="tadoba-core-vs-buffer-safari.html">Tadoba core vs buffer</a>.'),
               ("How early should I book?", "Permits open up to 120 days in advance and popular core gates sell out early, especially on weekends, holidays and in summer. Book as soon as your dates are fixed."),
               ("Is Tadoba open in the monsoon?", "Core zones close for the monsoon (roughly July to September). Some buffer gates, such as Agarzari, Devada and Junona, stay open.")]),
    dict(key="pench-mh", path="pench-safari-booking-maharashtra.html", name="Pench (Maharashtra)", full="Pench Tiger Reserve, Maharashtra",
         title="Pench Safari Booking Maharashtra | Khursapar, Sillari Gates",
         desc="Book a Pench jungle safari on the Maharashtra side: Khursapar, Sillari and Chorbahuli gates, about 90 km from Nagpur. Availability checks, permits and stays at Khursapar.",
         h1="Pench Safari Booking (Maharashtra)",
         lead="Jeep safaris at Khursapar, Sillari and Chorbahuli gates of Pench Tiger Reserve, Maharashtra, the closest tiger safari gates to Nagpur.",
         dist="About 90 km from Nagpur", region="Nagpur district, Maharashtra",
         intro=[
             "Pench Tiger Reserve straddles the Maharashtra–Madhya Pradesh border along the Pench river. The Maharashtra side, about two hours from Nagpur, has quieter gates, teak forest and a river landscape rich in birds, leopards, wild dogs and tigers.",
             "Khursapar sits right on the state border, so from our jungle resort you can reach safari gates in both Maharashtra and Madhya Pradesh. We book safaris for all travellers, not only our guests.",
         ],
         facts=[("Location", "Nagpur district, Maharashtra"), ("From Nagpur", "About 90 km to Khursapar (2 hours)"),
                ("Safari entries", "8: Khursapar, Sillari, Chorbahuli, Kolitmara, Khubala, Surewani, Banera, Maudi"), ("Official site", "penchtigerreserve.maharashtra.gov.in"),
                ("Safaris", "Morning and afternoon"), ("Season", "October to June for core zones")],
         gates=[("Khursapar (Khursapur)", "Entry", "On the MH–MP border. Vasundhara Retreat Pench is at this gate."),
                ("Sillari (Sillary)", "Entry", "The best-known Maharashtra entry"),
                ("Chorbahuli", "Entry", "Quieter entry"),
                ("Kolitmara", "Entry", "Smaller entry with limited vehicles"),
                ("Khubala", "Entry", "Smaller entry"),
                ("Surewani", "Entry", "Nagalwadi buffer area"),
                ("Banera", "Entry", "Buffer area"),
                ("Maudi", "Entry", "Buffer area")],
         booking=f"Maharashtra-side Pench permits are booked through the Maharashtra Forest Department. Follow the current instructions on the official Pench Tiger Reserve Maharashtra website, <a href='https://penchtigerreserve.maharashtra.gov.in/ecotourism/' rel='noopener'>penchtigerreserve.maharashtra.gov.in</a>. Core or buffer labels and operating status can change, so we confirm them when booking.",
         reach='Khursapar is about 90 km from Nagpur along the Nagpur–Jabalpur highway (NH44), roughly a two-hour drive. See <a href="nagpur-to-pench.html">Nagpur to Pench</a>.',
         stay='Stay at <a href="vasundhara-retreat-pench.html">Vasundhara Retreat Pench</a>, our jungle resort with a swimming pool at Khursapar Gate: 8 AC cottages for up to 24 guests.',
         faqs=[("Can I do both Maharashtra and Madhya Pradesh Pench safaris?", 'Yes. Khursapar is on the border, close to Turia on the MP side. We can book a mix of gates. See <a href="pench-safari-booking-madhya-pradesh.html">Pench MP safari booking</a>.'),
               ("Which Pench gate is closest to Nagpur?", "The Maharashtra gates, Sillari and Khursapar, are the closest, at about 75–90 km."),
               ("Do you book only for your guests?", "No. We book Pench safaris for every traveller."),
               ("When is the best time for Pench?", "October to June. Summer (March to May) is best for sightings as animals gather at water; winter is pleasant and great for birds.")]),
    dict(key="pench-mp", path="pench-safari-booking-madhya-pradesh.html", name="Pench (Madhya Pradesh)", full="Pench Tiger Reserve, Madhya Pradesh",
         title="Pench Safari Booking MP | Turia, Karmajhiri, Jamtara Gates",
         desc="Book a Pench National Park safari in Madhya Pradesh: Turia, Karmajhiri and Jamtara core zones plus Rukhad and Teliya buffer. 85 km from Nagpur. Availability and permits.",
         h1="Pench Safari Booking (Madhya Pradesh)",
         lead="Core safaris at Turia, Karmajhiri and Jamtara and buffer safaris at Rukhad and Teliya: the Jungle Book country of Pench, Madhya Pradesh.",
         dist="About 85 km from Nagpur to Turia", region="Seoni & Chhindwara districts, Madhya Pradesh",
         intro=[
             "The Madhya Pradesh side of Pench Tiger Reserve, in Seoni and Chhindwara districts, is the landscape that inspired Rudyard Kipling's <em>The Jungle Book</em>. Turia is its busiest gate, while Karmajhiri and Jamtara offer quieter core drives.",
             "Turia is only a short drive from our Pench jungle resort at Khursapar, so you can combine Maharashtra and Madhya Pradesh gates on one trip. We book for all travellers.",
         ],
         facts=[("Location", "Seoni & Chhindwara districts, MP"), ("From Nagpur", "About 85 km to Turia via Khawasa"),
                ("Core zones", "Turia, Karmajhiri, Jamtara"), ("Buffer zones", "Rukhad, Teliya and others"),
                ("Booking window", "Opens 120 days ahead, daily at 11:00 AM"), ("Weekly closure", "Half-day off on Wednesdays in MP tiger reserves")],
         gates=[("Turia", "Core", "Most popular MP gate, near the NH44 at Khawasa"),
                ("Karmajhiri", "Core", "Quieter core zone"),
                ("Jamtara", "Core", "Smallest core zone, few vehicles"),
                ("Rukhad", "Buffer", "Buffer safaris"),
                ("Teliya", "Buffer", "Buffer safaris")],
         booking=f"MP-side Pench permits are booked on the official MP Forest portal, {MP_PORTAL}. Booking opens 120 days ahead at 11:00 AM each day. We can book for you and handle the details.",
         reach='Turia is about 85 km from Nagpur via Khawasa on the Nagpur–Jabalpur highway (NH44). See <a href="nagpur-to-pench.html">Nagpur to Pench</a>.',
         stay='Stay at <a href="vasundhara-retreat-pench.html">Vasundhara Retreat Pench</a> at Khursapar, on the MH–MP border, to reach both Turia and the Maharashtra gates.',
         faqs=[("Is Pench MP open on Wednesdays?", "MP tiger reserves take a half-day off on Wednesdays, so plan around that. We confirm the current schedule when booking."),
               ("Turia or Karmajhiri: which is better?", "Turia is the most popular and has more vehicles; Karmajhiri and Jamtara are quieter. Sightings vary, so we suggest gates based on recent reports."),
               ("Can you book Turia if I stay at Khursapar?", "Yes. Khursapar and Turia are close, on either side of the state border."),
               ("Do you book only for your guests?", "No. We book Pench safaris for all travellers.")]),
    dict(key="umred", path="umred-karhandla-safari-booking.html", name="Umred Karhandla", full="Umred Pauni Karhandla Wildlife Sanctuary",
         title="Umred Karhandla Safari Booking | Gothangaon, Karhandla, Pauni",
         desc="Book an Umred Karhandla tiger safari, just 58 km from Nagpur: Karhandla, Gothangaon and Pauni gates. Availability checks, permits and day trips from Nagpur.",
         h1="Umred Karhandla Safari Booking",
         lead="The tiger safari closest to Nagpur, at Karhandla, Gothangaon and Pauni gates. Perfect for a day trip or a short stopover.",
         dist="About 58 km from Nagpur", region="Nagpur & Bhandara districts, Maharashtra",
         intro=[
             "Umred Pauni Karhandla Wildlife Sanctuary was established in 2013 and covers about 189 sq km along the Wainganga river. It is linked to Tadoba through forest corridors and is known for resident breeding tigers, gaur herds, wild dogs and rare animals like pangolins and honey badgers.",
             "At under two hours from Nagpur, Umred is ideal for a day safari or to add to a Tadoba or Pench trip. We book safaris for all travellers.",
         ],
         facts=[("Location", "Nagpur & Bhandara districts, Maharashtra"), ("From Nagpur", "About 58 km (1.5–2 hours)"),
                ("Area", "About 189 sq km"), ("Gates", "Karhandla, Gothangaon, Pauni"),
                ("Weekly closure", "Varies by gate; we confirm when booking"), ("Best time", "October to June")],
         gates=[("Karhandla (Umred)", "Main", "Main entrance, via Umred"),
                ("Gothangaon", "Main", "Popular gate closer to Nagpur"),
                ("Pauni", "Main", "Bhandara side")],
         booking=f"Umred Karhandla permits are booked through {MH_PORTAL}. Vehicle numbers are limited, so weekends fill fast.",
         reach="Umred Karhandla is about 58 km from Nagpur via Umred, around 1.5–2 hours by road.",
         stay='Most visitors do Umred as a day trip from Nagpur, or combine it with <a href="tadoba-safari-booking.html">Tadoba</a>. Ask us to plan the route and stays.',
         faqs=[("Can I do Umred Karhandla as a day trip from Nagpur?", "Yes. It's about 58 km away, so a morning or afternoon safari fits easily into a day trip."),
               ("Is Umred Karhandla closed on any day?", "Each gate has a weekly closure day, and it differs by gate. We confirm the current schedule when booking."),
               ("Can I combine Umred with Tadoba?", 'Yes. Umred is connected to Tadoba through forest corridors. See our <a href="vidarbha-tiger-trail-8-day-itinerary.html">Vidarbha Tiger Trail</a> itinerary.')]),
    dict(key="nagzira", path="nagzira-safari-booking.html", name="Nagzira", full="Navegaon-Nagzira Tiger Reserve",
         title="Nagzira Safari Booking | Pitezari, Chorkhamara Gates",
         desc="Book a Nagzira jungle safari at Navegaon-Nagzira Tiger Reserve: Pitezari, Chorkhamara, Mangezari and Umarzari gates, about 120 km from Nagpur. Availability and permits.",
         h1="Nagzira Safari Booking",
         lead="Quiet, uncrowded safaris in Navegaon-Nagzira Tiger Reserve at Pitezari, Chorkhamara, Mangezari and Umarzari gates.",
         dist="About 120 km from Nagpur", region="Gondia & Bhandara districts, Maharashtra",
         intro=[
             "Nagzira was declared a wildlife sanctuary in 1970 and became part of Navegaon-Nagzira Tiger Reserve in 2013. Its hilly teak and bamboo forest, lakes and quiet roads make it a favourite with photographers and birders who want a less crowded safari.",
             "We book Nagzira safaris for all travellers and can combine it with Tadoba or Umred in a longer trip.",
         ],
         facts=[("Location", "Gondia & Bhandara districts, Maharashtra"), ("From Nagpur", "About 120 km (around 3 hours via Sakoli)"),
                ("Status", "Tiger reserve since 2013"), ("Gates", "Pitezari, Chorkhamara, Mangezari, Umarzari and more"),
                ("Safaris", "Morning and afternoon"), ("Best time", "October to June")],
         gates=[("Pitezari", "Old Nagzira", "Popular gate, around 125 km from Nagpur"),
                ("Chorkhamara (Gates 1 & 2)", "Old & New Nagzira", "Well-known gates with good sightings"),
                ("Mangezari", "Old Nagzira", "Quieter gate"),
                ("Umarzari", "New Nagzira", "New Nagzira entry")],
         booking=f"Nagzira permits are booked through {MH_PORTAL}, and some gates also offer spot booking. We check availability for your dates.",
         reach="Nagzira is about 120 km east of Nagpur via NH6 to Sakoli, around 3 hours by road. Gondia railway station is about 60 km away.",
         stay="Ask us for a stay near your gate. We plan Nagzira as part of a Vidarbha tiger circuit.",
         faqs=[("Is Nagzira good for tiger sighting?", "Yes. Nagzira has resident tigers and is known for quiet, uncrowded safaris; leopards, wild dogs, gaur and many birds are also seen."),
               ("Which gate should I choose in Nagzira?", "Pitezari and Chorkhamara are the most used. We suggest gates based on your stay and recent sightings.")]),
    dict(key="bor", path="bor-tiger-reserve-safari-booking.html", name="Bor Tiger Reserve", full="Bor Tiger Reserve",
         title="Bor Tiger Reserve Safari Booking | Bordharan & Adegaon Gates",
         desc="Book a Bor Tiger Reserve safari near Nagpur and Wardha: Bordharan and Adegaon gates, India's smallest tiger reserve, about 60 km from Nagpur. Availability and permits.",
         h1="Bor Tiger Reserve Safari Booking",
         lead="India's smallest tiger reserve, about an hour from Nagpur, with safaris from Bordharan and Adegaon gates.",
         dist="About 60 km from Nagpur", region="Wardha & Nagpur districts, Maharashtra",
         intro=[
             "Bor became a tiger reserve in July 2014 and, at about 138 sq km around the Bor Dam, is the smallest tiger reserve in India. It forms an important corridor between Pench and Tadoba, and its compact size and few vehicles make for intimate safaris.",
             "Bor is an easy add-on from Nagpur. We book Bor safaris for every traveller.",
         ],
         facts=[("Location", "Wardha & Nagpur districts, Maharashtra"), ("From Nagpur", "About 60 km (Adegaon gate about 46 km)"),
                ("Area", "About 138 sq km"), ("Gates", "Bordharan, Adegaon"),
                ("Vehicles per day", "About 20 at Bordharan and 15 at Adegaon"), ("Weekly closure", "Closed on Mondays")],
         gates=[("Bordharan", "Main", "Near Hingni; about 30 km from Wardha"),
                ("Adegaon", "Main", "Closest gate to Nagpur")],
         booking=f"Bor permits are booked through {MH_PORTAL}. With only around 35 vehicles a day, slots go quickly on weekends.",
         reach="Take the Nagpur–Wardha road and turn off at Seloo towards Hingni. Adegaon gate is about 46 km from Nagpur; Wardha railway station is about 35 km from Bordharan.",
         stay="Bor works well as a day trip from Nagpur or on the way between Pench and Tadoba.",
         faqs=[("Is Bor really India's smallest tiger reserve?", "Yes. At about 138 sq km, Bor is the smallest tiger reserve in India by area."),
               ("Is Bor open every day?", "Bor is closed to tourists on Mondays. We confirm the current schedule when booking.")]),
    dict(key="tipeshwar", path="tipeshwar-safari-booking.html", name="Tipeshwar", full="Tipeshwar Wildlife Sanctuary",
         title="Tipeshwar Safari Booking | Sunna & Mathani Gates, Yavatmal",
         desc="Book a Tipeshwar Wildlife Sanctuary safari in Yavatmal: Sunna, Mathani and Kodori gates, a compact tiger haven about 170 km from Nagpur. Availability and permits.",
         h1="Tipeshwar Safari Booking",
         lead="A compact tiger haven in Yavatmal district, with safaris from Sunna, Mathani and Kodori gates and very few vehicles a day.",
         dist="About 170 km from Nagpur", region="Yavatmal district, Maharashtra",
         intro=[
             "Tipeshwar Wildlife Sanctuary covers about 149 sq km of teak-dominated forest near Pandharkawada, close to the Telangana border. Known as the 'green oasis' of southern Vidarbha, it has become popular for tiger sightings, along with leopards, sloth bears, wild dogs and hyenas.",
             "Only a small number of safaris run each day, so early booking matters. We book Tipeshwar safaris for all travellers.",
         ],
         facts=[("Location", "Yavatmal district, Maharashtra"), ("From Nagpur", "About 170 km (3.5 hours via NH44)"),
                ("Area", "About 149 sq km"), ("Gates", "Sunna, Mathani, Kodori"),
                ("Season", "Closed 1 July to 30 September"), ("Weekly closure", "One weekly off day; we confirm when booking")],
         gates=[("Sunna", "Main", "About 7 km from Pandharkawada, off NH44"),
                ("Mathani", "Main", "About 23 km from Pandharkawada; quieter"),
                ("Kodori", "Main", "Western side")],
         booking=f"Tipeshwar permits are booked through {MH_PORTAL}. Daily safari numbers are small, so book early.",
         reach="Tipeshwar is about 170 km from Nagpur along NH44, around 3.5 hours. Pandharkawada is the nearest town.",
         stay="Ask us for stays near Sunna or Mathani gate, or for a combined Tadoba–Tipeshwar route.",
         faqs=[("When is Tipeshwar closed?", "Tipeshwar closes for the monsoon from 1 July to 30 September and has one weekly off day."),
               ("How many safaris run in Tipeshwar per day?", "Only a small number of vehicles are allowed from each gate per shift, which keeps the sanctuary peaceful but means slots fill fast.")]),
    dict(key="melghat", path="melghat-safari-booking.html", name="Melghat", full="Melghat Tiger Reserve",
         title="Melghat Safari Booking | Semadoh, Kolkas, Chikhaldara",
         desc="Plan a Melghat Tiger Reserve safari in the Satpura hills: Semadoh, Kolkas, Harisal and Chikhaldara. One of India's first nine Project Tiger reserves. Availability and planning.",
         h1="Melghat Safari Booking",
         lead="Rugged Satpura hills, deep ravines and quiet forest in one of India's first nine Project Tiger reserves.",
         dist="About 255 km from Nagpur to Semadoh", region="Amravati district, Maharashtra",
         intro=[
             "Melghat, meaning 'meeting of the ghats', was declared a tiger reserve in 1974 as one of the first nine reserves under Project Tiger. Spread across about 1,677 sq km of the Satpura range, with the Tapti river on its northern edge, it is a wild landscape of hills, ravines and teak forest.",
             "Melghat is for travellers who want solitude rather than crowds. Pair it with the hill station of Chikhaldara. We plan Melghat trips and safaris for all travellers.",
         ],
         facts=[("Location", "Amravati district, Maharashtra"), ("From Nagpur", "About 255 km to Semadoh via Amravati & Paratwada"),
                ("Area", "About 1,677 sq km"), ("Tiger reserve since", "1974 (one of the first nine)"),
                ("Tourism centres", "Semadoh, Kolkas, Harisal, Chikhaldara (Vairat), Shahnur"), ("Best time", "October to June")],
         gates=[("Semadoh", "Main", "Main tourism centre on the Sipna river"),
                ("Kolkas", "Eco-tourism", "13 km beyond Semadoh towards Harisal"),
                ("Harisal", "Entry", "Entry from the Madhya Pradesh side"),
                ("Chikhaldara (Vairat)", "Entry", "Hill-station gateway"),
                ("Shahnur (Narnala)", "Entry", "Base for Narnala, near Akot")],
         booking="Melghat safaris are arranged through the forest department's tourism centres. Tell us your dates and we will check availability and plan the route.",
         reach="Drive Nagpur to Amravati (about 160 km), then Paratwada (50 km) and Semadoh (45 km). Badnera/Amravati is the nearest major railway station.",
         stay="We help you choose between forest department complexes at Semadoh and Kolkas and stays at Chikhaldara.",
         faqs=[("Is Melghat good for tiger sighting?", "Melghat has tigers, but its huge, hilly terrain makes sightings rarer than in Tadoba. Visitors come for wilderness, solitude, gaur, birds and scenery."),
               ("How many days do I need for Melghat?", "Plan at least 2 nights. The drive from Nagpur takes most of a day.")]),
]


def park_page(p):
    url = f"{SITE}/{p['path']}"
    crumbs = [("Home", "index.html"), ("Safaris", "jungle-safari-booking.html"), (p["h1"], None)]
    gate_table = table(["Gate", "Zone", "Notes"], p["gates"])
    body = f'''
    <section class="wrap split" aria-labelledby="overview-heading">
      <div class="prose">
        <h2 id="overview-heading">{escape(p["full"])} Safari</h2>
        {"".join(f"<p>{x}</p>" for x in p["intro"])}
      </div>
      <aside class="facts" aria-label="Key facts">
        <dl>
{facts(p["facts"])}
        </dl>
      </aside>
    </section>

    <section class="wrap" aria-labelledby="gates-heading">
      <h2 id="gates-heading">{escape(p["name"])} Safari Gates</h2>
{gate_table}
    </section>

    <section class="wrap" aria-labelledby="how-heading">
      <h2 id="how-heading">How We Book Your {escape(p["name"])} Safari</h2>
{steps(SERVICE_POINTS)}
      <p class="note">{p["booking"]}</p>
    </section>

    <section class="wrap split" aria-labelledby="reach-heading">
      <div class="prose">
        <h2 id="reach-heading">How to Reach</h2>
        <p>{p["reach"]}</p>
      </div>
      <div class="prose">
        <h2>Where to Stay</h2>
        <p>{p["stay"]}</p>
      </div>
    </section>
'''
    ld = [svc_ld(f"{p['name']} safari booking", url, p["full"], p["desc"]),
          {"@type": "TouristAttraction", "name": p["full"], "address": {"@type": "PostalAddress", "addressRegion": "Madhya Pradesh" if "Madhya Pradesh" in p["region"] else "Maharashtra", "addressCountry": "IN"}}]
    build(p["path"], p["title"], p["desc"], crumbs, p["h1"], p["lead"], body, ld, current="safaris",
          key=p["key"], faqs=p["faqs"], cta_name=f"your {p['name']} safari")


# ------------------------------------------------------------------ hub
def hub():
    crumbs = [("Home", "index.html"), ("Jungle Safari Booking", None)]
    items = [(p["name"], p["path"], p["dist"], p["lead"]) for p in PARKS]
    body = f'''
    <section class="wrap" aria-labelledby="parks-heading">
      <div class="prose">
        <h2 id="parks-heading">Choose Your Jungle</h2>
        <p>From our base in Nagpur, at the heart of India's tiger country, we book jungle safaris across Vidarbha and Pench, for our own guests and for every traveller who asks. Tell us where and when; we handle permits on the official forest department systems, suggest the best gates and slots, and help with stays and transfers.</p>
      </div>
{cards(items)}
    </section>

    <section class="wrap" aria-labelledby="how-heading">
      <h2 id="how-heading">How Safari Booking Works</h2>
{steps(SERVICE_POINTS)}
    </section>

    <section class="wrap split" aria-labelledby="why-heading">
      <div class="prose">
        <h2 id="why-heading">Why Book with Vasundhara</h2>
        <ul>
          <li><strong>Forest hospitality since 2015:</strong> resorts at Tadoba's Moharli Gate and Pench's Khursapar Gate, and a homestay at Pangdi Gate.</li>
          <li><strong>10,000+ guests</strong> welcomed at Vasundhara Retreat Tadoba alone.</li>
          <li><strong>Member of ADTOI</strong>, and registered with the Ministry of Tourism and Maharashtra Tourism.</li>
          <li><strong>One contact for everything:</strong> safari permits, stays, cabs and itineraries.</li>
        </ul>
      </div>
      <aside class="facts" aria-label="Good to know">
        <dl>
{facts([("Parks", "Tadoba, Pench (MH &amp; MP), Umred Karhandla, Nagzira, Bor, Tipeshwar, Melghat"), ("Season", "October to June; most core zones close in monsoon"), ("Booking window", "Usually up to 120 days in advance"), ("Prices", "On request: permit fees vary by park, gate, day and nationality")])}
        </dl>
      </aside>
    </section>
'''
    faqs = [("Do you book safaris only for guests staying with you?", "No. We book jungle safaris for all travellers, whether or not you stay at a Vasundhara property."),
            ("How much does a safari cost?", "Permit and gypsy charges vary by park, gate, zone, weekday or weekend, and nationality. Share your plan and we'll send an exact quote."),
            ("Which documents are needed?", "Forest departments issue permits in guests' names with a valid photo ID (passport for foreign nationals). Bring the same ID on safari day."),
            ("Can I check availability before deciding?", 'Yes. Use <a href="safari-availability.html">Check Safari Availability</a> or <a href="free-safari-planning-call.html">talk to a jungle expert</a> on a free planning call.')]
    ld = [svc_ld("Jungle safari booking in Vidarbha and Pench", f"{SITE}/jungle-safari-booking.html", "Maharashtra and Madhya Pradesh, India",
                 "Safari booking assistance for Tadoba, Pench, Umred Karhandla, Nagzira, Bor, Tipeshwar and Melghat tiger reserves.")]
    build("jungle-safari-booking.html", "Jungle Safari Booking | Tadoba, Pench & Vidarbha Tiger Reserves",
          "Book jungle safaris in Tadoba, Pench (Maharashtra & MP), Umred Karhandla, Nagzira, Bor, Tipeshwar and Melghat. Availability checks, permits, stays and itineraries from Nagpur.",
          crumbs, "Jungle Safari Booking", "Tiger safaris across Tadoba, Pench and Vidarbha, booked by a Nagpur forest hospitality group with stays right at the gates.",
          body, ld, current="safaris", faqs=faqs)


# ------------------------------------------------------------------ keyword pages
def near_nagpur():
    rows = [(f'<a href="{p["path"]}">{p["full"]}</a>', p["dist"].replace("About ", "~").replace(" from Nagpur", ""), p["region"]) for p in PARKS]
    body = f'''
    <section class="wrap" aria-labelledby="list-heading">
      <div class="prose">
        <h2 id="list-heading">Tiger Reserves within Reach of Nagpur</h2>
        <p>Nagpur sits at the centre of India's tiger heartland. Within a few hours' drive are some of the country's best tiger reserves, from day-trip sanctuaries like Umred Karhandla and Bor to the big names of Tadoba and Pench.</p>
      </div>
{table(["Reserve", "Distance from Nagpur", "District"], rows)}
      <p class="note">Distances are approximate road distances to the nearest main gate.</p>
    </section>

    <section class="wrap split" aria-labelledby="pick-heading">
      <div class="prose">
        <h2 id="pick-heading">Which One Should You Choose?</h2>
        <ul>
          <li><strong>Best chance of tigers:</strong> <a href="tadoba-safari-booking.html">Tadoba</a>, especially Moharli and the core gates.</li>
          <li><strong>Closest classic park:</strong> <a href="pench-safari-booking-maharashtra.html">Pench</a>, about 90 km away, with both Maharashtra and MP gates.</li>
          <li><strong>Day trip:</strong> <a href="umred-karhandla-safari-booking.html">Umred Karhandla</a> (58 km) or <a href="bor-tiger-reserve-safari-booking.html">Bor</a> (60 km).</li>
          <li><strong>Quiet &amp; offbeat:</strong> <a href="nagzira-safari-booking.html">Nagzira</a>, <a href="tipeshwar-safari-booking.html">Tipeshwar</a> or <a href="melghat-safari-booking.html">Melghat</a>.</li>
        </ul>
      </div>
      <div class="prose">
        <h2>Make It a Circuit</h2>
        <p>Many travellers combine two or three parks. See our <a href="itineraries.html">safari itineraries</a>, from a 2-night Tadoba weekend to an 8-day Vidarbha tiger trail.</p>
      </div>
    </section>
'''
    faqs = [("Which is the nearest tiger safari to Nagpur?", "Umred Karhandla (about 58 km) and Bor (about 60 km) are the closest, followed by Pench (about 85–90 km)."),
            ("Which reserve near Nagpur is best for tigers?", "Tadoba Andhari Tiger Reserve is the most famous for tiger sightings, about 140 km from Nagpur.")]
    build("tiger-safari-near-nagpur.html", "Tiger Safari near Nagpur | 8 Tiger Reserves & How to Choose",
          "Tiger safari near Nagpur: Tadoba, Pench, Umred Karhandla, Bor, Nagzira, Tipeshwar and Melghat, with distances, highlights and booking help.",
          [("Home", "index.html"), ("Safaris", "jungle-safari-booking.html"), ("Tiger Safari near Nagpur", None)],
          "Tiger Safari near Nagpur", "Eight tiger reserves and sanctuaries within a few hours of Nagpur, and how to choose between them.",
          body, [], current="safaris", faqs=faqs)


def tadoba_gates():
    body = f'''
    <section class="wrap" aria-labelledby="zones-heading">
      <div class="prose">
        <h2 id="zones-heading">Tadoba Zones and Gates</h2>
        <p>Tadoba-Andhari Tiger Reserve has <strong>6 core gates</strong> and a larger set of buffer gates, grouped into four zones: Moharli, Navegaon, Kolara and Pangdi–Zari. Choosing the right gate, and a stay close to it, makes early-morning safaris far easier.</p>
      </div>
{table(["Zone", "Core gates", "Buffer gates", "Stay nearby"], [
        ("Moharli", "Moharli (Mohurli), Khutwanda", "Agarzari, Adegaon, Dewada, Junona", "<a href=\"vasundhara-retreat-tadoba.html\">Vasundhara Retreat Tadoba</a>, about 50 m from Moharli Core Gate"),
        ("Navegaon", "Navegaon", "Navegaon Ramdegi, Nimdela", "Ask us"),
        ("Kolara", "Kolara", "Kolara Chauradeo, Madnapur, Belara, Alizanza, Shirkada, Palasgaon (noon)", "Ask us"),
        ("Pangdi–Zari", "Pangdi, Zari", "Pangdi Aswal Chuha, Keslaghat, Zari Peth, Mamla, Somnath", "<a href=\"pangdi-homestay-tadoba.html\">Pangdi Homestay</a>, about 100 m from Pangdi Core Gate"),
    ])}
      <p class="note">Gate list as published on the official Tadoba safari portal, <a href="https://mytadoba.mahaforest.gov.in/touristhub-wildlifesafaris" rel="noopener">mytadoba.mahaforest.gov.in</a>. Openings change by season; some buffer gates stay open in the monsoon. Always check the gate named on your permit.</p>
    </section>

    <section class="wrap prose" aria-labelledby="choose-heading">
      <h2 id="choose-heading">How to Choose a Gate</h2>
      <ul>
        <li><strong>First visit:</strong> Moharli core, with a stay at Moharli, is the classic choice.</li>
        <li><strong>Core sold out:</strong> buffer gates like Agarzari and Devada often have excellent sightings and more slots.</li>
        <li><strong>Quieter drives:</strong> Pangdi, Zari and Navegaon see fewer vehicles.</li>
        <li><strong>Several safaris:</strong> mix core and buffer across 2–3 days for the best chances.</li>
      </ul>
    </section>
'''
    faqs = [("How many safari gates does Tadoba have?", "Tadoba has 6 core gates (Moharli, Khutwanda, Navegaon, Kolara, Pangdi and Zari) and more than a dozen buffer gates across four zones. Check the official portal for the current list."),
            ("Is Mohurli the same as Moharli?", "Yes. Mohurli is another spelling of Moharli used in some reserve material."),
            ("Which is the best gate in Tadoba?", "Moharli is the most famous, but sightings move around. We suggest gates based on recent reports.")]
    build("tadoba-safari-gates.html", "Tadoba Safari Gates | Moharli, Kolara, Navegaon, Pangdi, Zari",
          "All Tadoba safari gates by zone: Moharli, Navegaon, Kolara and Pangdi–Zari core and buffer gates, including Agarzari, Pangdi Aswal Chuha and Palasgaon, with stays near Moharli and Pangdi.",
          [("Home", "index.html"), ("Safaris", "jungle-safari-booking.html"), ("Tadoba Safari Gates", None)],
          "Tadoba Safari Gates", "Core and buffer gates of Tadoba Andhari Tiger Reserve, and how to pick the right one for your trip.",
          body, [], current="safaris", key="tadoba", faqs=faqs, cta_name="your Tadoba safari")


def core_vs_buffer():
    body = f'''
    <section class="wrap" aria-labelledby="cmp-heading">
      <h2 id="cmp-heading">Core vs Buffer at a Glance</h2>
{table(["", "Core zone", "Buffer zone"], [
        ("What it is", "The protected heart of the reserve", "Forest surrounding the core"),
        ("Gates", "6 core gates", "Many buffer gates across 4 zones"),
        ("Booking", "Online in advance, with a Tatkal option", "Online, with spot booking at some gates if available"),
        ("Safari types", "Morning, evening, full day", "Morning, noon, evening, full and half day"),
        ("Monsoon", "Closed (around July to September)", "Selected gates stay open"),
        ("Sightings", "Classic tiger territory", "Tigers, leopards, sloth bears and wild dogs are regularly seen"),
    ])}
    </section>

    <section class="wrap prose" aria-labelledby="which-heading">
      <h2 id="which-heading">Which Should You Book?</h2>
      <p>If you can, book <strong>both</strong>. Core safaris are the classic Tadoba experience, while buffer zones have more slots, more timing options and often excellent sightings. A mix across two or three days gives you the best overall chance.</p>
      <p>Visiting in the monsoon? Buffer safaris are your only option, and the forest is at its greenest. See <a href="tadoba-safari-gates.html">Tadoba safari gates</a> for zone details.</p>
    </section>
'''
    faqs = [("Is a Tadoba buffer safari worth it?", "Yes. Tigers, leopards, sloth bears and wild dogs are regularly seen in Tadoba's buffer zones, and slots are easier to get."),
            ("Can I book a Tadoba core safari at the gate?", "Core safaris are booked online in advance (with Tatkal). Spot booking applies to some buffer gates, subject to availability.")]
    build("tadoba-core-vs-buffer-safari.html", "Tadoba Core vs Buffer Safari | Which Should You Book?",
          "Tadoba core vs buffer safari compared: gates, booking rules, timings, monsoon openings and sightings. Plan the right mix of safaris with us.",
          [("Home", "index.html"), ("Safaris", "jungle-safari-booking.html"), ("Tadoba Core vs Buffer", None)],
          "Tadoba Core vs Buffer Safari", "What's the difference, which is better for sightings, and how to mix them for the best chance of a tiger.",
          body, [], current="safaris", key="tadoba", faqs=faqs, cta_name="your Tadoba safari")


def pench_gates():
    mh = [p for p in PARKS if p["key"] == "pench-mh"][0]["gates"]
    mp = [p for p in PARKS if p["key"] == "pench-mp"][0]["gates"]
    body = f'''
    <section class="wrap" aria-labelledby="mh-heading">
      <div class="prose">
        <h2 id="mh-heading">Eight Pench Gates in Maharashtra</h2>
        <p>The Maharashtra side, closest to Nagpur, has eight physical safari entries. Permits are booked through the Maharashtra Forest Department; see <a href="https://penchtigerreserve.maharashtra.gov.in/ecotourism/" rel="noopener">penchtigerreserve.maharashtra.gov.in</a>. <a href="pench-safari-booking-maharashtra.html">Pench Maharashtra safari booking →</a></p>
      </div>
{table(["Gate", "Zone", "Notes"], mh)}
    </section>
    <section class="wrap" aria-labelledby="mp-heading">
      <div class="prose">
        <h2 id="mp-heading">Pench Gates in Madhya Pradesh</h2>
        <p>The MP side, around Turia, is booked on the MP Forest portal, opening 120 days ahead. <a href="pench-safari-booking-madhya-pradesh.html">Pench MP safari booking →</a></p>
      </div>
{table(["Gate", "Zone", "Notes"], mp)}
    </section>
    <section class="wrap prose" aria-labelledby="stay-heading">
      <h2 id="stay-heading">Stay Between Both States</h2>
      <p><a href="vasundhara-retreat-pench.html">Vasundhara Retreat Pench</a> is at Khursapar Gate on the MH–MP border, so Maharashtra gates and Turia are both within easy reach.</p>
    </section>
'''
    faqs = [("Which is the best gate in Pench?", "Turia (MP) and Sillari and Khursapar (Maharashtra) are the most popular. Karmajhiri and Jamtara are quieter."),
            ("Are Pench MH and MP booked on the same website?", "No. Maharashtra gates use the Maharashtra Forest Department system and MP gates use forest.mponline.gov.in. We can book both.")]
    build("pench-safari-gates.html", "Pench Safari Gates | Turia, Khursapar, Sillari, Karmajhiri",
          "All Pench safari gates in Maharashtra (Khursapar, Sillari, Chorbahuli) and Madhya Pradesh (Turia, Karmajhiri, Jamtara, Rukhad, Teliya), with booking help and stays at Khursapar.",
          [("Home", "index.html"), ("Safaris", "jungle-safari-booking.html"), ("Pench Safari Gates", None)],
          "Pench Safari Gates", "Every safari gate of Pench Tiger Reserve on the Maharashtra and Madhya Pradesh sides, and where to stay between them.",
          body, [], current="safaris", key="pench-mh", faqs=faqs, cta_name="your Pench safari")


def tadoba_vs_pench():
    body = f'''
    <section class="wrap" aria-labelledby="cmp-heading">
      <h2 id="cmp-heading">Tadoba vs Pench Compared</h2>
{table(["", "Tadoba", "Pench"], [
        ("From Nagpur", "About 140 km to Moharli (3 hours)", "About 85–90 km (2 hours)"),
        ("Landscape", "Dry deciduous teak &amp; bamboo, lakes, grasslands", "Teak forest along the Pench river, open meadows"),
        ("Known for", "Some of India's best tiger sightings", "Jungle Book country, leopards, wild dogs, birds"),
        ("Gates", "6 core, many buffer gates", "Maharashtra and MP gates, booked separately"),
        ("Booking", "mytadoba.mahaforest.gov.in", "Maharashtra Forest Department / forest.mponline.gov.in"),
        ("Our stays", "Resort at Moharli, homestay at Pangdi", "Jungle resort at Khursapar"),
    ])}
    </section>
    <section class="wrap prose" aria-labelledby="verdict-heading">
      <h2 id="verdict-heading">Our Advice</h2>
      <p>If tigers are your top priority and you have only one trip, start with <a href="tadoba-safari-booking.html">Tadoba</a>. If you're short on time, <a href="pench-safari-booking-maharashtra.html">Pench</a> is closer to Nagpur and beautiful. With 5 days, do both: see our <a href="tadoba-pench-5-day-itinerary.html">Tadoba &amp; Pench 5-day itinerary</a>.</p>
    </section>
'''
    faqs = [("Is Tadoba better than Pench?", "Tadoba is usually better for tiger sightings; Pench is closer to Nagpur and loved for its river forest. Doing both is ideal."),
            ("Can I do Tadoba and Pench in one trip?", "Yes. With 4–5 days you can comfortably cover both from Nagpur.")]
    build("tadoba-vs-pench.html", "Tadoba vs Pench | Which Tiger Reserve Should You Visit?",
          "Tadoba vs Pench compared: distance from Nagpur, landscape, tiger sightings, gates and booking, with our advice and a combined Tadoba and Pench itinerary.",
          [("Home", "index.html"), ("Safaris", "jungle-safari-booking.html"), ("Tadoba vs Pench", None)],
          "Tadoba vs Pench", "Two great tiger reserves near Nagpur. Here's how they differ and how to choose, or do both.",
          body, [], current="safaris", faqs=faqs)


def nagpur_to(target):
    if target == "tadoba":
        rows = [("Nagpur → Moharli (main gate)", "About 140 km", "Around 3 hours by the shortest road route"),
                ("Nagpur → Chandrapur → Moharli", "About 150 + 25 km", "Via Chandrapur city"),
                ("Nagpur → Chimur → Kolara", "About 110 + 14 km", "For the Kolara gate"),
                ("Nagpur → Pangdi (via Sindewahi)", "About 150 km", "For Pangdi gate and Pangdi Homestay")]
        body_extra = 'Stay at <a href="vasundhara-retreat-tadoba.html">Vasundhara Retreat Tadoba</a> (Moharli) or <a href="pangdi-homestay-tadoba.html">Pangdi Homestay</a> (Pangdi).'
        title, h1 = "Nagpur to Tadoba | Distance, Route & How to Reach", "Nagpur to Tadoba"
        desc = "How to reach Tadoba from Nagpur: distance to Moharli, Kolara and Pangdi gates, routes via Chandrapur, Chimur and Sindewahi, travel time and where to stay."
        lead = "Distances, routes and travel times from Nagpur to Tadoba's main safari gates."
        faqs = [("How far is Tadoba from Nagpur?", "About 140 km to Moharli, the main gate, around 3 hours by road."),
                ("Which is the nearest airport to Tadoba?", "Nagpur's Dr. Babasaheb Ambedkar International Airport (NAG)."),
                ("Which is the nearest railway station to Tadoba?", "Chandrapur is the nearest railway station to Moharli (about 25 km); Nagpur is the main junction.")]
    else:
        rows = [("Nagpur → Khursapar (MH)", "About 90 km", "Around 2 hours via the Nagpur–Jabalpur highway (NH44)"),
                ("Nagpur → Sillari (MH)", "About 75 km", "Main Maharashtra gate"),
                ("Nagpur → Khawasa → Turia (MP)", "About 85 km", "Main Madhya Pradesh gate")]
        body_extra = 'Stay at <a href="vasundhara-retreat-pench.html">Vasundhara Retreat Pench</a> at Khursapar, between the Maharashtra and MP gates.'
        title, h1 = "Nagpur to Pench | Distance, Route & How to Reach", "Nagpur to Pench"
        desc = "How to reach Pench from Nagpur: distance to Khursapar, Sillari and Turia gates on the Nagpur–Jabalpur highway, travel time and where to stay."
        lead = "Distances and routes from Nagpur to Pench's Maharashtra and Madhya Pradesh gates."
        faqs = [("How far is Pench from Nagpur?", "About 75–90 km depending on the gate, around 2 hours by road."),
                ("Which Pench gate is closest to Nagpur?", "Sillari, about 75 km, followed by Turia (85 km) and Khursapar (90 km).")]
    body = f'''
    <section class="wrap" aria-labelledby="routes-heading">
      <h2 id="routes-heading">Routes from Nagpur</h2>
{table(["Route", "Distance", "Notes"], rows)}
      <p class="note">Distances are approximate. Nagpur has the nearest major airport (NAG) and railway junction.</p>
    </section>
    <section class="wrap split" aria-labelledby="tips-heading">
      <div class="prose">
        <h2 id="tips-heading">Travel Tips</h2>
        <ul>
          <li>Plan to reach a day before your first morning safari: gates open around sunrise.</li>
          <li>Afternoon arrivals can make an evening safari the same day if permits allow.</li>
          <li>Tell us your flight or train times and we'll help you arrange a cab.</li>
        </ul>
      </div>
      <div class="prose">
        <h2>Where to Stay</h2>
        <p>{body_extra}</p>
      </div>
    </section>
'''
    build(f"nagpur-to-{target}.html", title, desc,
          [("Home", "index.html"), ("Safaris", "jungle-safari-booking.html"), (h1, None)],
          h1, lead, body, [], current="safaris", key="tadoba" if target == "tadoba" else "pench-mh", faqs=faqs,
          cta_name=f"your {target.title()} trip")


# ------------------------------------------------------------------ itineraries
ITINS = [
    dict(path="tadoba-2-night-itinerary.html", short="Tadoba Safari Weekend", nights="2 nights · 3 days",
         title="Tadoba 2 Nights 3 Days Itinerary | Tadoba Safari Weekend from Nagpur",
         desc="A 2-night Tadoba itinerary from Nagpur: three safaris across core and buffer gates, a stay 50 m from Moharli Gate and pool time between drives.",
         lead="The classic Tadoba weekend: three safaris, a resort at Moharli Gate and easy travel from Nagpur.",
         days=[("Day 1", "Nagpur to Moharli", "Drive about 3 hours to Vasundhara Retreat Tadoba. Lunch, then an afternoon buffer safari (Agarzari, Devada or Junona). Evening by the pool."),
               ("Day 2", "Core safari day", "Morning core safari from Moharli Gate, a short walk from the resort. Rest through the afternoon, or add a second safari."),
               ("Day 3", "Last safari &amp; return", "Early morning safari, breakfast, then drive back to Nagpur in time for evening flights or trains.")],
         stays=["vasundhara-retreat-tadoba.html"]),
    dict(path="pench-2-night-itinerary.html", short="Pench Safari Weekend", nights="2 nights · 3 days",
         title="Pench 2 Nights 3 Days Itinerary | Pench Safari Weekend from Nagpur",
         desc="A 2-night Pench itinerary from Nagpur with safaris on both the Maharashtra and Madhya Pradesh sides, staying at our jungle resort at Khursapar Gate.",
         lead="Two hours from Nagpur: safaris on both sides of the state border, with our jungle resort at Khursapar.",
         days=[("Day 1", "Nagpur to Khursapar", "Drive about 2 hours to Vasundhara Retreat Pench. Afternoon safari from Khursapar or Sillari."),
               ("Day 2", "Maharashtra + MP", "Morning safari at Turia (MP side) and an afternoon safari on the Maharashtra side. Pool time in between."),
               ("Day 3", "Morning drive &amp; return", "One last morning safari, breakfast, and drive back to Nagpur.")],
         stays=["vasundhara-retreat-pench.html"]),
    dict(path="tadoba-pench-5-day-itinerary.html", short="Tadoba &amp; Pench Tiger Tour", nights="4 nights · 5 days",
         title="Tadoba and Pench 5 Days Itinerary | Tiger Safari Tour from Nagpur",
         desc="A 5-day Tadoba and Pench itinerary from Nagpur: Pench Khursapar and Turia, then Tadoba Moharli core and buffer. Stays at our resorts at both gates.",
         lead="Central India's two great tiger reserves in one smooth loop from Nagpur.",
         days=[("Day 1", "Nagpur to Pench", "Drive about 2 hours to Vasundhara Retreat Pench at Khursapar. Afternoon safari."),
               ("Day 2", "Pench safaris", "Morning and afternoon safaris across the Maharashtra and MP gates."),
               ("Day 3", "Pench to Tadoba", "Morning safari, then drive to Vasundhara Retreat Tadoba at Moharli (via Nagpur). Evening at leisure."),
               ("Day 4", "Tadoba core &amp; buffer", "Morning core safari at Moharli, afternoon buffer safari."),
               ("Day 5", "Final safari &amp; Nagpur", "Morning safari, breakfast, drive back to Nagpur.")],
         stays=["vasundhara-retreat-pench.html", "vasundhara-retreat-tadoba.html"]),
    dict(path="nri-wildlife-tour-tadoba-pench.html", short="NRI Wildlife Tour", nights="6 nights · 7 days",
         title="NRI Wildlife Tour of India | Tadoba & Pench Tiger Safari Package",
         desc="A 7-day wildlife tour for NRIs and overseas visitors: Pench, Tadoba and Pangdi with core and buffer safaris, flexible arrival in Nagpur, and help with permits and ID rules.",
         lead="Coming home to India for a holiday? A relaxed week of tiger safaris, village life and forest stays, planned around your flights.",
         days=[("Day 1", "Arrive Nagpur", "Arrive via Mumbai, Delhi, Bengaluru or Hyderabad. Drive to Vasundhara Retreat Pench (about 2 hours) and rest."),
               ("Day 2", "Pench", "Morning and afternoon safaris on the Maharashtra and MP sides."),
               ("Day 3", "Pench to Tadoba", "Morning safari, then drive to Vasundhara Retreat Tadoba at Moharli."),
               ("Day 4", "Tadoba Moharli", "Core safari in the morning, buffer in the afternoon. Pool and Warli-art cottages in between."),
               ("Day 5", "Moharli to Pangdi", "Morning safari, then move to Pangdi Homestay for village life on the quieter east side."),
               ("Day 6", "Pangdi", "Safaris from Pangdi Core Gate and Pangdi Aswal Chuha Buffer Gate. Home-cooked village dinner."),
               ("Day 7", "Depart", "Morning safari, then drive to Nagpur (about 150 km) for your onward flight.")],
         stays=["vasundhara-retreat-pench.html", "vasundhara-retreat-tadoba.html", "pangdi-homestay-tadoba.html"],
         extra='''
    <section class="wrap split" aria-labelledby="nri-heading">
      <div class="prose">
        <h2 id="nri-heading">Tips for NRIs &amp; Overseas Guests</h2>
        <ul>
          <li><strong>ID for permits:</strong> safari permits are issued in each guest's name. Permit rules and fees differ for Indian and foreign passport holders, so tell us your passport type when you enquire.</li>
          <li><strong>Book early:</strong> permits open about 120 days ahead; plan as soon as your India dates are fixed.</li>
          <li><strong>Time zones:</strong> book a <a href="free-safari-planning-call.html">free safari planning call</a> at a time that suits you. We call back on WhatsApp.</li>
          <li><strong>Best season:</strong> October to June; November to February is cool and comfortable, March to May is hot but excellent for sightings.</li>
        </ul>
      </div>
      <aside class="facts" aria-label="At a glance">
        <dl>
''' + facts([("Arrive", "Nagpur (NAG)"), ("Safaris", "Up to 10 across Pench and Tadoba"), ("Stays", "Pench jungle resort, Tadoba resort, Pangdi homestay"), ("Planning", "Free call with a jungle expert")]) + '''
        </dl>
      </aside>
    </section>
'''),
    dict(path="vidarbha-tiger-trail-8-day-itinerary.html", short="Vidarbha Tiger Trail", nights="7 nights · 8 days",
         title="Vidarbha Tiger Trail 8 Days | Pench, Umred, Nagzira & Tadoba Itinerary",
         desc="An 8-day Vidarbha tiger safari itinerary from Nagpur: Pench, Umred Karhandla, Nagzira and Tadoba (Moharli and Pangdi). Planned and booked end to end.",
         lead="For serious wildlife lovers: four tiger landscapes in eight days, all from Nagpur.",
         days=[("Day 1", "Nagpur to Pench", "Drive to Vasundhara Retreat Pench. Afternoon safari."),
               ("Day 2", "Pench", "Morning and afternoon safaris, Maharashtra and MP sides."),
               ("Day 3", "Pench to Umred Karhandla", "Morning safari in Pench, afternoon safari at Umred Karhandla on the way east."),
               ("Day 4", "Nagzira", "Drive to Nagzira. Afternoon safari at Pitezari or Chorkhamara."),
               ("Day 5", "Nagzira", "Morning safari, then drive to Pangdi Homestay, Tadoba."),
               ("Day 6", "Tadoba Pangdi", "Safaris from Pangdi Core and Pangdi Aswal Chuha Buffer gates."),
               ("Day 7", "Tadoba Moharli", "Move to Vasundhara Retreat Tadoba. Afternoon core or buffer safari."),
               ("Day 8", "Final safari &amp; Nagpur", "Morning safari at Moharli and drive back to Nagpur.")],
         stays=["vasundhara-retreat-pench.html", "pangdi-homestay-tadoba.html", "vasundhara-retreat-tadoba.html"]),
]


def itinerary_page(it):
    days = "\n".join(f'''        <li>
          <span class="day">{d}</span>
          <div><h3>{t}</h3><p>{x}</p></div>
        </li>''' for d, t, x in it["days"])
    names = {"vasundhara-retreat-tadoba.html": "Vasundhara Retreat Tadoba", "vasundhara-retreat-pench.html": "Vasundhara Retreat Pench",
             "pangdi-homestay-tadoba.html": "Pangdi Homestay"}
    stays = ", ".join(f'<a href="{s}">{names[s]}</a>' for s in it["stays"])
    body = f'''
    <section class="wrap" aria-labelledby="plan-heading">
      <h2 id="plan-heading">Day-by-Day Plan</h2>
      <ol class="timeline">
{days}
      </ol>
      <p class="note">Stays: {stays}. Safari gates and timings depend on permit availability; we tailor every plan to your dates.</p>
    </section>
{it.get("extra", "")}
    <section class="wrap prose" aria-labelledby="incl-heading">
      <h2 id="incl-heading">What We Arrange</h2>
      <ul>
        <li>Safari permits on the official forest department systems</li>
        <li>Stays at Vasundhara properties near the gates</li>
        <li>Help with cabs from Nagpur and between parks</li>
        <li>A free safari planning call with a jungle expert</li>
      </ul>
      <p>Prices are on request and depend on dates, safaris, room types and group size.</p>
    </section>
'''
    ld = [{"@type": "TouristTrip", "@id": f"{SITE}/{it['path']}#trip", "name": it["short"].replace("&amp;", "&"),
           "description": it["desc"], "provider": {"@id": f"{SITE}/#organization"},
           "itinerary": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"{d}: {t}".replace("&amp;", "&")} for i, (d, t, _) in enumerate(it["days"])]}}]
    build(it["path"], it["title"], it["desc"],
          [("Home", "index.html"), ("Itineraries", "itineraries.html"), (it["short"].replace("&amp;", "&"), None)],
          it["short"], it["lead"], body, ld, current="itineraries", cta_name="this itinerary")


def itineraries_hub():
    items = [(it["short"], it["path"], it["nights"], it["lead"]) for it in ITINS]
    body = f'''
    <section class="wrap" aria-labelledby="list-heading">
      <div class="prose">
        <h2 id="list-heading">Safari Itineraries from Nagpur</h2>
        <p>Every trip starts in Nagpur. Pick a ready-made plan below, or <a href="free-safari-planning-call.html">talk to a jungle expert</a> and we'll build one around your dates, budget and interests, including special plans for families, photographers, NRIs and overseas guests.</p>
      </div>
{cards(items)}
    </section>
'''
    build("itineraries.html", "Tiger Safari Itineraries | Tadoba, Pench & Vidarbha Tours",
          "Tiger safari itineraries from Nagpur: Tadoba and Pench weekends, a 5-day Tadoba and Pench tour, a 7-day NRI wildlife tour and an 8-day Vidarbha tiger trail.",
          [("Home", "index.html"), ("Itineraries", None)],
          "Safari Itineraries", "Ready-made tiger safari plans from Nagpur, tailored to your dates.", body, [], current="itineraries",
          cta_name="your itinerary")


# ------------------------------------------------------------------ forms
PARK_OPTIONS = [(p["key"], p["full"]) for p in PARKS]


def form_page(kind):
    if kind == "availability":
        path, title = "safari-availability.html", "Check Safari Availability | Tadoba, Pench & Vidarbha"
        desc = "Check jungle safari availability for Tadoba, Pench, Umred Karhandla, Nagzira, Bor, Tipeshwar and Melghat. Send your dates and we reply on WhatsApp."
        h1, lead = "Check Safari Availability", "Tell us the park, dates and slot you want. We check permits and reply on WhatsApp."
        intro = "Hello Vasundhara, please check safari availability."
        opts = "\n".join(f'            <option value="{escape(n)}" data-key="{k}">{escape(n)}</option>' for k, n in PARK_OPTIONS)
        fields = f'''
        <div class="field-row">
          <label class="field"><span>Your name <abbr title="required">*</abbr></span><input name="name" data-label="Name" autocomplete="name" required></label>
          <label class="field"><span>Phone / WhatsApp <abbr title="required">*</abbr></span><input name="phone" data-label="Phone" type="tel" autocomplete="tel" required pattern="[+0-9 ()-]{{8,}}"></label>
        </div>
        <label class="field"><span>Park</span>
          <select name="park" data-label="Park">
{opts}
            <option value="Not sure, please suggest" data-key="">Not sure, please suggest</option>
          </select>
        </label>
        <div class="field-row">
          <label class="field"><span>Safari date <abbr title="required">*</abbr></span><input name="date" data-label="Safari date" type="date" required></label>
          <label class="field"><span>Number of safaris</span><input name="count" data-label="Number of safaris" type="number" min="1" max="20" value="1" inputmode="numeric"></label>
        </div>
        <div class="field-row">
          <label class="field"><span>Slot</span>
            <select name="slot" data-label="Slot"><option>Morning</option><option>Afternoon</option><option>Full day</option><option>Any</option></select>
          </label>
          <label class="field"><span>Zone</span>
            <select name="zone" data-label="Zone"><option>Core</option><option>Buffer</option><option selected>Core or buffer</option></select>
          </label>
        </div>
        <div class="field-row">
          <label class="field"><span>Guests</span><input name="guests" data-label="Guests" type="number" min="1" max="60" value="2" inputmode="numeric"></label>
          <label class="field"><span>Passport / nationality</span>
            <select name="nationality" data-label="Nationality"><option>Indian</option><option>NRI (Indian passport)</option><option>Foreign passport / OCI</option></select>
          </label>
        </div>
        <label class="field"><span>Preferred gate or notes <small>(optional)</small></span><textarea name="message" data-label="Notes" rows="3" placeholder="e.g. Moharli core, need a stay too…"></textarea></label>'''
        btn = "Check on WhatsApp"
    else:
        path, title = "free-safari-planning-call.html", "Free Safari Planning Call | Talk to a Jungle Expert"
        desc = "Talk to a jungle expert on a free safari planning call: which park and gate, core or buffer, where to stay, and how to plan your Tadoba, Pench or Vidarbha trip. Choose your call-back time."
        h1, lead = "Plan Your Safari with a Jungle Expert", "A free call to help you choose the right park, gate and stay. Pick a call-back time that suits you."
        intro = "Hello Vasundhara, I would like a free safari planning call with a jungle expert."
        parks = "\n".join(f'            <label class="check"><input type="checkbox" name="parks" value="{escape(n)}"> {escape(n)}</label>' for _, n in PARK_OPTIONS)
        fields = f'''
        <div class="field-row">
          <label class="field"><span>Your name <abbr title="required">*</abbr></span><input name="name" data-label="Name" autocomplete="name" required></label>
          <label class="field"><span>Phone / WhatsApp <abbr title="required">*</abbr></span><input name="phone" data-label="Phone" type="tel" autocomplete="tel" required pattern="[+0-9 ()-]{{8,}}" placeholder="With country code, e.g. +91"></label>
        </div>
        <div class="field-row">
          <label class="field"><span>Call-back date <abbr title="required">*</abbr></span><input name="date" data-label="Call-back date" type="date" required></label>
          <label class="field"><span>Preferred time (IST)</span>
            <select name="time" data-label="Preferred time (IST)">
              <option>9 am – 12 pm</option><option>12 pm – 3 pm</option><option>3 pm – 6 pm</option><option>6 pm – 9 pm</option><option>Any time</option>
            </select>
          </label>
        </div>
        <div class="field-row">
          <label class="field"><span>You are calling from</span>
            <select name="from" data-label="Calling from"><option>India</option><option>Outside India (NRI)</option><option>Outside India (foreign national)</option></select>
          </label>
          <label class="field"><span>Travel month</span>
            <select name="month" data-label="Travel month">
              <option>Not decided yet</option><option>January</option><option>February</option><option>March</option><option>April</option><option>May</option><option>June</option><option>July</option><option>August</option><option>September</option><option>October</option><option>November</option><option>December</option>
            </select>
          </label>
        </div>
        <fieldset class="checks">
          <legend>Parks you're interested in</legend>
{parks}
        </fieldset>
        <label class="field"><span>What would you like help with? <small>(optional)</small></span><textarea name="message" data-label="Help with" rows="3" placeholder="Where to stay, best gates, family trip, photography…"></textarea></label>'''
        btn = "Request a Free Call Back"
    fallback = wa(intro)
    body = f'''
    <section class="wrap enquiry" aria-labelledby="form-heading">
      <form class="enquiry-form wa-form" data-intro="{escape(intro)}" novalidate>
        <h2 id="form-heading">{"Your Safari Details" if kind == "availability" else "Request a Free Call Back"}</h2>
{fields}
        <p class="form-error" role="alert" hidden></p>
        <button class="pill pill-lg submit" type="submit">{ICON_WA}<span>{btn}</span></button>
        <p class="form-note">This opens WhatsApp with your details filled in, ready to send to {PHONE}.</p>
        <noscript><p class="form-note"><a href="{fallback}">Open WhatsApp</a> to send your request.</p></noscript>
      </form>
      <aside class="enquiry-side" aria-label="Other ways to reach us">
        <a class="big-call" href="tel:{TEL}">{ICON_PHONE}<span><small>Call us now</small>{PHONE}</span></a>
        <a class="big-call big-wa" href="{fallback}" target="_blank" rel="noopener">{ICON_WA}<span><small>Chat on WhatsApp</small>{PHONE}</span></a>
        <dl class="facts">
          <div><dt>What happens next</dt><dd>{"We check permits for your dates and reply with options and a quote." if kind == "availability" else "A jungle expert calls you at your chosen time to plan parks, gates, stays and days. Free, with no obligation."}</dd></div>
          <div><dt>Parks we cover</dt><dd>Tadoba, Pench (MH &amp; MP), Umred Karhandla, Nagzira, Bor, Tipeshwar, Melghat</dd></div>
        </dl>
      </aside>
    </section>
'''
    build(path, title, desc, [("Home", "index.html"), (h1, None)], h1, lead, body,
          [{"@type": "ContactPage", "@id": f"{SITE}/{path}#page", "url": f"{SITE}/{path}", "name": h1, "about": {"@id": f"{SITE}/#organization"}}],
          current="safaris", cta=False, hero_cta=False)


# ------------------------------------------------------------------ about
def about():
    body = f'''
    <section class="wrap split" aria-labelledby="story-heading">
      <div class="prose">
        <h2 id="story-heading">Forest Hospitality from Nagpur</h2>
        <p>Vasundhara Group of Hospitality is a Nagpur-based hospitality group that works only in the forest. Since 2015 we have hosted travellers at the gates of central India's tiger reserves, with stays built for safari life: early mornings, home-style food and the jungle on the doorstep.</p>
        <p>Today we run three properties across two tiger reserves and book jungle safaris across Vidarbha and Pench for every traveller, from first-time families to photographers and NRIs coming home for a wildlife holiday.</p>
      </div>
      <aside class="facts" aria-label="At a glance">
        <dl>
{facts([("Since", "2015"), ("Guests", "10,000+ at Vasundhara Retreat Tadoba"), ("Properties", "3: Tadoba (Moharli), Pench (Khursapar), Pangdi"), ("Safari booking", "8 tiger reserves &amp; sanctuaries"), ("Memberships", "ADTOI member · Registered with the Ministry of Tourism &amp; Maharashtra Tourism"), ("Office", "Chatrapati Nagar, Ring Road, Nagpur")])}
        </dl>
      </aside>
    </section>

    <section class="wrap" aria-labelledby="what-heading">
      <h2 id="what-heading">What We Do</h2>
{cards([("Forest Stays", "index.html#retreats", "3 properties", "Resorts with pools at Moharli and Khursapar gates, and a village homestay at Pangdi."),
        ("Safari Booking", "jungle-safari-booking.html", "8 parks", "Permits for Tadoba, Pench, Umred Karhandla, Nagzira, Bor, Tipeshwar and Melghat."),
        ("Itineraries", "itineraries.html", "2 to 8 days", "Weekend escapes, Tadoba and Pench tours, NRI holidays and the Vidarbha tiger trail."),
        ("Talk to a Jungle Expert", "free-safari-planning-call.html", "Free call", "A free safari planning call at a time that suits you.")])}
    </section>
'''
    build("about.html", "About Vasundhara Group of Hospitality | Forest Stays & Safaris",
          "Vasundhara Group of Hospitality, Nagpur: forest hospitality since 2015, with resorts at Tadoba and Pench, a homestay at Pangdi and safari booking across 8 tiger reserves.",
          [("Home", "index.html"), ("About", None)], "About Vasundhara",
          "A Nagpur hospitality group that works only in the forest: stays at the gates, safaris across central India.",
          body, [{"@type": "AboutPage", "@id": f"{SITE}/about.html#page", "url": f"{SITE}/about.html", "about": {"@id": f"{SITE}/#organization"}}],
          current="about",
          answer="<strong>Vasundhara Group of Hospitality</strong> (Nagpur) runs three forest stays across two tiger reserves in Maharashtra: <a href=\"vasundhara-retreat-tadoba.html\">Vasundhara Retreat Tadoba</a> near Moharli Core Gate, <a href=\"pangdi-homestay-tadoba.html\">Pangdi Homestay</a> near Pangdi Core Gate, and <a href=\"vasundhara-retreat-pench.html\">Vasundhara Retreat Pench</a> at Khursapar Gate. It also books jungle safaris across Vidarbha and Pench.",
          faqs=[("Which hospitality group has properties in both Tadoba and Pench?", "Vasundhara Group of Hospitality, Nagpur, runs Vasundhara Retreat Tadoba and Pangdi Homestay in Tadoba and Vasundhara Retreat Pench in Pench Maharashtra."),
                ("How do I book accommodation directly?", 'Call or WhatsApp +91 90215 61612, email contact@vasundhararetreat.com, or use the <a href="enquiry.html">enquiry form</a>. Include your dates, guest count, room needs and safari gate if known.')])


def dest_hub(kind):
    if kind == "tadoba":
        path, h1 = "tadoba-maharashtra.html", "Discover Tadoba in Maharashtra"
        title = "Tadoba Resorts, Jungle Safari &amp; Accommodation | Vasundhara".replace("&amp;", "&")
        desc = "Explore Tadoba-Andhari Tiger Reserve in Chandrapur, Maharashtra: safari gates by zone, where to stay near Moharli and Pangdi, how to reach from Nagpur, seasons and wildlife."
        lead = "Maharashtra's oldest tiger reserve: compare safari gates and find a stay near Moharli or Pangdi."
        ans = "<strong>Tadoba-Andhari Tiger Reserve</strong> is in Chandrapur district, Maharashtra, about 140 km from Nagpur. To stay near the gates, choose <a href=\"vasundhara-retreat-tadoba.html\">Vasundhara Retreat Tadoba</a>, about 50 m from Moharli Core Gate, or <a href=\"pangdi-homestay-tadoba.html\">Pangdi Homestay</a>, about 100 m from Pangdi Core and Pangdi Aswal Chuha Buffer gates. Safari permits are issued on <a href=\"https://mytadoba.mahaforest.gov.in/\" rel=\"noopener\">mytadoba.mahaforest.gov.in</a>."
        rows = [("Moharli Core Gate", "<a href=\"vasundhara-retreat-tadoba.html\">Vasundhara Retreat Tadoba</a>", "Resort with pool, about 50 m"),
                ("Pangdi Core &amp; Pangdi Aswal Chuha Buffer", "<a href=\"pangdi-homestay-tadoba.html\">Pangdi Homestay</a>", "Village homestay, about 100 m"),
                ("Other zones (Navegaon, Kolara, Zari)", "Ask us", "We suggest the closest stay")]
        links = [("Tadoba safari gates", "tadoba-safari-gates.html"), ("Tadoba core vs buffer", "tadoba-core-vs-buffer-safari.html"),
                 ("Tadoba safari guide: seasons, flora &amp; fauna", "tadoba-safari-guide.html"), ("Nagpur to Tadoba", "nagpur-to-tadoba.html"),
                 ("Tadoba safari booking", "tadoba-safari-booking.html"), ("Tadoba 2-night itinerary", "tadoba-2-night-itinerary.html")]
        faqs = [("Where can I stay near Moharli Core Gate?", "Vasundhara Retreat Tadoba is about 50 metres from Moharli Core Gate."),
                ("Where can I stay near Pangdi Core Gate?", "Pangdi Homestay is a village stay about 100 metres from Pangdi Core Gate and Pangdi Aswal Chuha Buffer Gate."),
                ("What is the best place to stay for an early safari?", "Choose lodging near the exact gate named on your permit, and confirm the reporting time and drop-off point."),
                ("Can I expect to see a tiger?", "Sightings depend on wildlife movement and conditions and can never be guaranteed. Tadoba is known for good sightings; plan several safaris and enjoy the whole forest.")]
        key = "tadoba"
    else:
        path, h1 = "pench-maharashtra.html", "Discover the Wild Side of Pench Maharashtra"
        title = "Pench Maharashtra Resorts & Jungle Stay | Vasundhara Retreat"
        desc = "Discover Pench Tiger Reserve on the Maharashtra side: eight safari entries, a jungle resort at Khursapar Gate, Nagpur access, seasons and how Maharashtra compares with Madhya Pradesh."
        lead = "The Maharashtra side of Pench, about two hours from Nagpur, with our jungle resort at Khursapar Gate."
        ans = "<strong>Pench Tiger Reserve, Maharashtra</strong> is in Nagpur district, about 75–90 km from Nagpur, with eight safari entries including Khursapar and Sillari. <a href=\"vasundhara-retreat-pench.html\">Vasundhara Retreat Pench</a> is a jungle resort with a pool at Khursapar Gate. Permits for the Maharashtra side follow the official <a href=\"https://penchtigerreserve.maharashtra.gov.in/ecotourism/\" rel=\"noopener\">Pench Tiger Reserve Maharashtra</a> instructions."
        rows = [("Khursapar", "<a href=\"vasundhara-retreat-pench.html\">Vasundhara Retreat Pench</a>", "Jungle resort with pool, 8 AC cottages"),
                ("Sillari, Chorbahuli, Kolitmara, Khubala, Surewani, Banera, Maudi", "Ask us", "We suggest the closest stay"),
                ("Turia (Madhya Pradesh)", "<a href=\"vasundhara-retreat-pench.html\">Vasundhara Retreat Pench</a>", "Short drive across the border")]
        links = [("Pench safari gates", "pench-safari-gates.html"), ("Pench Maharashtra safari booking", "pench-safari-booking-maharashtra.html"),
                 ("Pench MP safari booking", "pench-safari-booking-madhya-pradesh.html"), ("Nagpur to Pench", "nagpur-to-pench.html"),
                 ("Tadoba vs Pench", "tadoba-vs-pench.html"), ("Pench 2-night itinerary", "pench-2-night-itinerary.html")]
        faqs = [("Where should I stay for a Khursapar safari?", "Vasundhara Retreat Pench is at Khursapar Safari Gate on the Maharashtra side of Pench."),
                ("Where can I stay in Pench Maharashtra instead of Madhya Pradesh?", "Vasundhara Retreat Pench at Khursapar is on the Maharashtra side, right on the state border, so Turia in MP is also within reach."),
                ("Pench Maharashtra or Madhya Pradesh: which is better?", "Maharashtra gates are closer to Nagpur and quieter; MP's Turia is the busiest gate. Choose your safari entry first, then the stay closest to it."),
                ("When is the best time to visit Pench?", "October to June. Check the reserve's current gate openings and season rules before choosing dates.")]
        key = "pench-mh"
    body = f"""
    <section class="wrap" aria-labelledby="stay-heading">
      <h2 id="stay-heading">Where to Stay by Gate</h2>
{table(["Safari gate", "Stay", "Notes"], rows)}
    </section>
    <section class="wrap" aria-labelledby="plan-heading">
      <h2 id="plan-heading">Plan Your Trip</h2>
{cards([(n, h, "Guide", "") for n, h in links])}
    </section>
"""
    ld = [{"@type": "TouristDestination", "@id": f"{SITE}/{path}#destination", "name": h1.replace("Discover ", "").replace("the Wild Side of ", ""), "url": f"{SITE}/{path}",
           "containsPlace": [{"@id": f"{SITE}/vasundhara-retreat-tadoba.html#lodging"}, {"@id": f"{SITE}/pangdi-homestay-tadoba.html#lodging"}] if kind == "tadoba" else [{"@id": f"{SITE}/vasundhara-retreat-pench.html#lodging"}]}]
    build(path, title, desc, [("Home", "index.html"), (h1.replace("Discover ", "").replace("the Wild Side of ", ""), None)], h1, lead, body, ld,
          key=key, faqs=faqs, answer=ans, cta_name="your trip")


if __name__ == "__main__":
    dest_hub("tadoba")
    dest_hub("pench")
    for p in PARKS:
        park_page(p)
    hub()
    near_nagpur()
    tadoba_gates()
    core_vs_buffer()
    pench_gates()
    tadoba_vs_pench()
    nagpur_to("tadoba")
    nagpur_to("pench")
    for it in ITINS:
        itinerary_page(it)
    itineraries_hub()
    form_page("availability")
    form_page("planning-call")
    about()
    print("more pages written")
