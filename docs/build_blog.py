"""Blog index and posts for Vasundhara (same template as the rest of the site)."""
import sys
sys.argv = [sys.argv[0], sys.argv[1]]
import build_pages as B
import build_more as M
from build_pages import SITE, escape, table, write

POSTS = [
    dict(slug="what-to-carry-on-a-jungle-safari", date="2026-12-03", mins=6, tag="Safari tips",
         title="What to Carry on a Morning Jungle Safari in Tadoba & Pench",
         seo="What to Carry on a Jungle Safari | Tadoba & Pench Checklist",
         desc="Morning jungle safari checklist for Tadoba and Pench: permit ID, layers for cold dawns, sun protection, binoculars, camera tips and safari etiquette.",
         lead="A simple checklist so your first gypsy safari is comfortable, legal and full of sightings.",
         answer="For a morning safari in Tadoba or Pench, carry the <strong>original photo ID used on your permit</strong>, warm layers for the cold open-jeep start (winter dawns can drop to about 5 °C), sun protection for late-morning heat, water, binoculars and a camera with a zoom lens. Wear muted forest colours and keep noise to a minimum.",
         body="""
        <h2>The one thing you must not forget</h2>
        <p>Safari permits in Tadoba and Pench are issued in each guest's name. Carry the <strong>same original photo ID</strong> (passport for foreign nationals) that was used when the permit was booked. Without it, entry can be refused at the gate.</p>

        <h2>Clothing</h2>
        <ul>
          <li><strong>Layers:</strong> open gypsies are cold at sunrise from November to February. A fleece, a windcheater, a cap and gloves make a big difference.</li>
          <li><strong>Colours:</strong> olive, khaki, brown and grey. Avoid white and bright colours that stand out to animals.</li>
          <li><strong>Summer:</strong> from March to May temperatures climb past 40 °C. Wear light full-sleeve cotton, a wide-brim hat and sunglasses.</li>
          <li><strong>A scarf or buff:</strong> the red soil roads are dusty; cover your nose and mouth when vehicles pass.</li>
        </ul>

        <h2>Gear</h2>
        <ul>
          <li><strong>Binoculars:</strong> 8x or 10x is ideal for spotting birds, deer on the meadow edge and the tiger your guide points out across the lake.</li>
          <li><strong>Camera:</strong> a zoom lens in the 100–400 mm range works for most sightings. Carry a spare battery and memory card, and a small bag or cloth to protect gear from dust.</li>
          <li><strong>Phone:</strong> fully charged, on silent.</li>
          <li><strong>Water:</strong> a refillable bottle. Avoid plastic litter inside the reserve.</li>
        </ul>

        <h2>Safari etiquette</h2>
        <ul>
          <li>Stay seated and inside the vehicle at all times.</li>
          <li>Speak softly and never call out to animals.</li>
          <li>Do not feed wildlife or throw anything from the vehicle.</li>
          <li>Follow your forest guide's and driver's instructions; they know the rules and the animals.</li>
        </ul>

        <h2>Before you leave your room</h2>
        <p>Reporting times are early, often before sunrise. Staying close to your gate removes the long pre-dawn drive: <a href="vasundhara-retreat-tadoba.html">Vasundhara Retreat Tadoba</a> is about 50 m from Moharli Core Gate, <a href="pangdi-homestay-tadoba.html">Pangdi Homestay</a> about 100 m from Pangdi Core Gate, and <a href="vasundhara-retreat-pench.html">Vasundhara Retreat Pench</a> is at Khursapar Gate.</p>
"""),
    dict(slug="family-jungle-holidays-near-nagpur", date="2026-12-03", mins=7, tag="Families",
         title="Family Jungle Holidays Near Nagpur: A Parent's Planning Guide",
         seo="Family Jungle Holidays Near Nagpur | Tadoba & Pench with Kids",
         desc="Plan a family jungle holiday near Nagpur: Umred, Bor, Pench or Tadoba, pacing safaris for children, stays with a pool and what to confirm first.",
         lead="Tiger country is a wonderful first adventure for children, if you plan the pace and the stay well.",
         answer="For a family jungle holiday near Nagpur, choose a reserve by drive time (Umred Karhandla and Bor are about an hour away, Pench about two, Tadoba about three), plan one safari a day for young children, and stay close to your safari gate in a place with space to relax. Both Vasundhara resorts, at Moharli (Tadoba) and Khursapar (Pench), have swimming pools.",
         body=f"""
        <h2>Pick the reserve by drive time</h2>
{table(["Reserve", "From Nagpur", "Good for"], [
            ("<a href='umred-karhandla-safari-booking.html'>Umred Karhandla</a>", "About 58 km", "A day trip with very young children"),
            ("<a href='bor-tiger-reserve-safari-booking.html'>Bor</a>", "About 60 km", "A short, quiet first safari"),
            ("<a href='pench-maharashtra.html'>Pench Maharashtra</a>", "About 85–90 km", "A relaxed 2-night weekend"),
            ("<a href='tadoba-maharashtra.html'>Tadoba</a>", "About 140 km", "Older children keen on tigers"),
        ])}

        <h2>Pace the safaris</h2>
        <p>Each safari lasts several hours in an open vehicle. For children under ten, one safari a day (usually the morning) is plenty, with an afternoon nap or swim. Teenagers often love doing both slots on the same day.</p>

        <h2>Choose the right stay</h2>
        <ul>
          <li><strong>Close to the gate:</strong> less driving before sunrise means fewer grumpy mornings.</li>
          <li><strong>Room to unwind:</strong> <a href="vasundhara-retreat-tadoba.html">Vasundhara Retreat Tadoba</a> has AC family cottages for up to 5 adults and a pool; <a href="vasundhara-retreat-pench.html">Vasundhara Retreat Pench</a> has AC cottages and a pool.</li>
          <li><strong>Bigger families:</strong> <a href="pangdi-homestay-tadoba.html">Pangdi Homestay</a> has ground-floor rooms that sleep up to 6 adults each, plus a taste of village life.</li>
        </ul>

        <h2>Confirm before you book</h2>
        <ul>
          <li>The reserve's current rules for children on safari permits. Rules and ID requirements can differ by park.</li>
          <li>Beds, occupancy, meals and any dietary needs with the stay.</li>
          <li>Transfer times from Nagpur and the exact reporting point on your permit.</li>
        </ul>

        <h2>Keep it fun</h2>
        <p>Give children their own small binoculars and a checklist of animals and birds to tick off: chital, sambar, gaur, langur, peafowl, kingfisher, and the tiger, if luck allows. Sightings can never be guaranteed, so celebrate every animal you see.</p>
        <p>Want help choosing? <a href="free-safari-planning-call.html">Talk to a jungle expert</a> on a free planning call, or see our <a href="itineraries.html">ready-made itineraries</a>.</p>
"""),
    dict(slug="pench-and-the-jungle-book", date="2026-12-03", mins=5, tag="Stories",
         title="Pench and The Jungle Book: Walking Through Mowgli's Forest",
         seo="Pench and The Jungle Book | Mowgli's Forest in Central India",
         desc="How Pench and the Seoni hills inspired Kipling's The Jungle Book, and which of Mowgli's animal friends you can still look for on safari today.",
         lead="The forests around Pench are the landscape of Kipling's stories, and many of their characters still live here.",
         answer="Rudyard Kipling set much of <em>The Jungle Book</em> (1894) in the Seoni hills of central India, the landscape around today's Pench Tiger Reserve on the Madhya Pradesh–Maharashtra border, and named the Waingunga (Wainganga) river of the region. Kipling never visited Seoni himself; he drew on written accounts of the area. Tigers, sloth bears, leopards, wolves, wild dogs and pythons, the real counterparts of his characters, still live in these forests.",
         body="""
        <h2>Kipling's Seoni</h2>
        <p>The Jungle Book places Mowgli among the hills, ravines and rivers of the Seoni region of central India. Kipling never travelled there; he built his jungle from descriptions written by naturalists and officers who knew the area. Yet his picture of teak forest, rocky streams and village fields still fits the landscape you drive through today on the way to Pench.</p>

        <h2>Meet the real characters</h2>
        <ul>
          <li><strong>Shere Khan, the tiger:</strong> Pench is a tiger reserve, and both the Maharashtra and Madhya Pradesh sides see regular tiger movement.</li>
          <li><strong>Baloo, the bear:</strong> sloth bears forage across Pench, especially in the dry season.</li>
          <li><strong>Bagheera, the black panther:</strong> leopards live here. A black (melanistic) leopard is extremely rare, but spotted leopards are seen.</li>
          <li><strong>Akela and the wolf pack:</strong> Indian wolves are rare in the forest today, but packs of dholes, the "red dogs" of Kipling's story, hunt here.</li>
          <li><strong>Kaa, the python:</strong> Indian rock pythons live in the reserve, though they are seldom seen.</li>
        </ul>

        <h2>Seeing Pench today</h2>
        <p>Pench spans two states. On the Maharashtra side, gates like Khursapar and Sillari are about two hours from Nagpur; on the Madhya Pradesh side, Turia is the busiest gate. <a href="vasundhara-retreat-pench.html">Vasundhara Retreat Pench</a> sits at Khursapar Gate, right on the border, so you can explore both sides of Mowgli's forest.</p>
        <p>Plan your trip with our <a href="pench-safari-gates.html">Pench safari gates guide</a>, or let us <a href="pench-safari-booking-maharashtra.html">book your Pench safari</a>.</p>
"""),
]


def post_page(p):
    path = f"blog-{p['slug']}.html"
    url = f"{SITE}/{path}"
    crumbs = [("Home", "index.html"), ("Blog", "blog.html"), (p["title"], None)]
    nice_date = {"2026-12-03": "3 December 2026"}.get(p["date"], p["date"])
    body = f'''
    <article class="wrap prose blog-post" aria-labelledby="page-heading">
      <p class="post-meta">{escape(p["tag"])} · {nice_date} · {p["mins"]} min read · By Vasundhara Group of Hospitality</p>
{p["body"]}
    </article>
'''
    ld = [{"@type": "BlogPosting", "@id": f"{url}#article", "headline": p["title"], "description": p["desc"],
           "datePublished": p["date"], "dateModified": p["date"], "inLanguage": "en-IN",
           "author": {"@id": f"{SITE}/#organization"}, "publisher": {"@id": f"{SITE}/#organization"},
           "image": f"{SITE}/assets/images/og-image.jpg", "mainEntityOfPage": url, "isPartOf": {"@id": f"{SITE}/blog.html#blog"}}]
    M.build(path, p["seo"], p["desc"], crumbs, p["title"], p["lead"], body, ld, current="blog",
            answer=p["answer"], cta_name="your jungle trip")


def index_page():
    items = [(p["title"], f"blog-{p['slug']}.html", f"{p['tag']} · {p['mins']} min read", p["desc"]) for p in POSTS]
    body = f'''
    <section class="wrap" aria-labelledby="posts-heading">
      <div class="prose">
        <h2 id="posts-heading">Stories &amp; Guides from the Forest</h2>
        <p>Practical safari advice, wildlife stories and trip ideas from our team at Tadoba and Pench. New posts every few weeks.</p>
      </div>
{M.cards(items)}
    </section>
'''
    ld = [{"@type": "Blog", "@id": f"{SITE}/blog.html#blog", "name": "Vasundhara Retreat Blog", "url": f"{SITE}/blog.html",
           "publisher": {"@id": f"{SITE}/#organization"},
           "blogPost": [{"@id": f"{SITE}/blog-{p['slug']}.html#article"} for p in POSTS]}]
    M.build("blog.html", "Jungle Safari Blog | Tadoba, Pench & Vidarbha Stories",
            "Safari tips, family jungle holidays, wildlife stories and trip ideas for Tadoba, Pench and Vidarbha from Vasundhara Group of Hospitality, Nagpur.",
            [("Home", "index.html"), ("Blog", None)], "Jungle Journal",
            "Safari tips, wildlife stories and trip ideas from Tadoba and Pench.", body, ld, current="blog", cta_name="your jungle trip")


if __name__ == "__main__":
    for p in POSTS:
        post_page(p)
    index_page()
    print("blog written")
