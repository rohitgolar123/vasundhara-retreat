# Vasundhara Retreat website — handoff

## Source of truth

- `docs/design-reference.png` is the final approved design. Match it; do not redesign, modernize or simplify.
- Make targeted edits to existing files. Do not regenerate unchanged assets or rewrite the project for small fixes.

## Run it

Plain HTML, CSS, JavaScript and SVG with no build step. Fonts are self-hosted, so serve over HTTP to test: `python3 -m http.server 8000`, then open `http://localhost:8000`.

## Files

| Path | What it is |
| --- | --- |
| `index.html` | Page markup, including the interactive map as inline SVG (reserves, trees, deer, tiger, routes, distance badges, gates, pins, labels) |
| `css/style.css` | Design tokens at the top, then header, hero, map, retreat columns, footer, breakpoints |
| `js/main.js` | Mobile menu, and map-stop highlighting synced with the URL hash |
| `assets/fonts/` | Playfair Display (400/500/600) and DM Sans (400/500/700), Latin subsets, OFL licences included |
| `assets/svg/wildlife-lineart.svg` | Bottom line art, vector-traced from the approved reference |
| `assets/images/hero-forest.webp`, `hero-forest-mobile.webp` | Owner-supplied aerial forest-road photo (desktop 1672 px; mobile crop 799 px) |
| `assets/svg/hero-edge.svg` | Illustrated stand-in for the watercolor transition |
| `assets/images/tadoba.webp`, `pench.webp`, `pangdi.webp` | Property photos, ready for future property pages (not shown on the home page, which follows the reference) |
| `assets/images/logo-vgh.webp` | Original Vasundhara Group of Hospitality logo, used in the contact band |
| `assets/originals/` | Unmodified property photos and the supplied logo and Tadoba gate map |

## Pages (SEO)

| Page | Purpose |
| --- | --- |
| `index.html` | Home, matching the approved design |
| `tadoba-maharashtra.html`, `pench-maharashtra.html` | Destination hubs: where to stay by gate, planning links |
| `vasundhara-retreat-tadoba.html` | Resort near Moharli Gate: overview, rooms, gallery, getting here, FAQ |
| `vasundhara-retreat-pench.html` | Jungle resort at Khursapar Gate |
| `pangdi-homestay-tadoba.html` | Village homestay near Pangdi Gate |
| `tadoba-safari-guide.html` | All reserve information from the brochures: season, timings, gates, distances, history, flora, fauna, birds, FAQ |
| `enquiry.html` | Enquiry form that opens WhatsApp (+91 90215 61612) with the details pre-filled; `?stay=tadoba` / `pench` / `pangdi` preselects a property |

- Every page has a unique title and description, a canonical URL, Open Graph tags, JSON-LD (Organization, Resort or LodgingBusiness, BreadcrumbList, FAQPage or Article), the same header, the wildlife footer, footer links and a fixed "Call us" button.
- `sitemap.xml` and `robots.txt` use `https://vasundhararetreat.in`. If the live domain differs (for example www.), find and replace it across the HTML files, the sitemap and robots.txt.
- The inner pages were generated with `docs/build_pages.py` (needs `/tmp/gallery.json`). Small text fixes can be made directly in the HTML. To regenerate, run it from a copy and diff the output first.
- Gallery images live in `assets/images/<tadoba|pench|pangdi>/` at 1200 px and 600 px. The first image of each gallery is that page's hero. The car number plate in the Pangdi entrance photo is blurred.

## Safari booking, keyword and itinerary pages (added 3 Dec 2026)

- Positioning: a Nagpur forest hospitality group (stays plus safari booking for every traveller). Use only verifiable claims: since 2015, 10,000+ guests at the Tadoba retreat, 3 properties, ADTOI member, registered with the Ministry of Tourism and Maharashtra Tourism. Safari prices are always "on request". Keep safari booking copy focused on the service to the traveller.
- Spellings: Pench, Tadoba, Moharli, Khursapar, Pangdi, Umred Karhandla, Nagzira, Tipeshwar, Melghat.
- Safari hub `jungle-safari-booking.html`, plus one booking page per park: tadoba, pench-maharashtra, pench-madhya-pradesh, umred-karhandla, nagzira, bor-tiger-reserve, tipeshwar, melghat (`*-safari-booking*.html`).
- Keyword pages: tiger-safari-near-nagpur, tadoba-safari-gates, tadoba-core-vs-buffer-safari, pench-safari-gates, tadoba-vs-pench, nagpur-to-tadoba, nagpur-to-pench.
- Itineraries: `itineraries.html` hub; tadoba-2-night, pench-2-night, tadoba-pench-5-day, nri-wildlife-tour-tadoba-pench, vidarbha-tiger-trail-8-day.
- Lead forms (WhatsApp, no backend): `safari-availability.html` (`?park=` preselects) and `free-safari-planning-call.html` (callback date, IST time slot, country, parks). Handled by the generic `form.wa-form` code in `js/main.js`.
- Official booking portals referenced: mytadoba.mahaforest.gov.in (Tadoba), forest.mponline.gov.in (Pench MP). Maharashtra sanctuaries are described as booked through the Maharashtra Forest Department's system. Park facts were researched on 3 Dec 2026 (gates, distances, closures); re-check them each season.
- Generators: `docs/build_pages.py` (stays, guide, enquiry) and `docs/build_more.py` (everything above). Park and itinerary content lives in the PARKS and ITINS lists there.

## SEO, AEO & GEO rules (from the private SEO brief, applied 3 Dec 2026)

- Direct contact everywhere: Pramod Bhoyar, **+91 90215 61612** (tel:+919021561612, wa.me/919021561612), contact@vasundhararetreat.com. The old number 98222 38151 must not reappear.
- Official gate names: "Pangdi Aswal Chuha Buffer Gate"; Moharli (alias Mohurli); Pangdi (alias Pangadi); Khursapar (alias Khursapur); Sillari (alias Sillary). Mention aliases once in answers or FAQs, never as keyword stuffing.
- Tadoba zones and gates follow the official list on mytadoba.mahaforest.gov.in/touristhub-wildlifesafaris. Pench Maharashtra has eight entries (Khursapar, Sillari, Chorbahuli, Kolitmara, Khubala, Surewani, Banera, Maudi); link penchtigerreserve.maharashtra.gov.in.
- Every property, hub and the About page opens with a one-paragraph "quick answer" (`.quick-answer`): named property, reserve, state, gate relationship, distance. Keep it factual and consistent with JSON-LD.
- JSON-LD ids: `https://vasundhararetreat.in/#organization` and `<property url>#lodging`. Destination hubs: `tadoba-maharashtra.html`, `pench-maharashtra.html`.
- Never promise tiger sightings, permit availability or opening dates. Prices on request.
- `robots.txt` explicitly allows AI crawlers (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and others) and blocks /docs/ and /assets/originals/. `llms.txt` summarises the site for AI assistants; update it when facts or pages change.
- `js/main.js` pushes `click_to_call`, `click_whatsapp`, `click_email` and `enquiry_submit` events to `window.dataLayer` for GA4 or GTM.
- The brief's keyword appendices (6,096 phrases) and 80 editorial topics are research only. Use them to plan future articles (P4: biodiversity, photography, seasonal), one owner URL per intent.

## Blog and SEO agent

- Blog index `blog.html` ("Jungle Journal") and posts `blog-<slug>.html` (generator: `docs/build_blog.py`). "Blog" is in the main menu and footer.
- A scheduled SEO agent works on the live artifact copy of the site. Its rules, queue and log live in the private `seo-agent/` files of the Claude artifact (not in this public repo). It runs a daily news and facts watch, writes one blog post every 15 days and does a weekly technical audit. It edits content and metadata only. `/seo-agent/` is disallowed in robots.txt.
- If you edit the site locally, re-upload changed files to the artifact (or vice versa) so the agent and the deployed site stay in sync.

## Missing assets (drop in, no code change needed)

- `assets/images/watercolor-transition.webp`: the original watercolor edge, as a transparent WebP. If supplied, point `.hero-edge` in `css/style.css` at it.
- `assets/images/logo.webp`: not needed; the header leaf-and-wordmark logo is inline SVG matching the reference.

## Content rules

- Property types: Tadoba is a resort with a swimming pool, Pench is a jungle resort with a swimming pool, and Pangdi is a village homestay with no pool. Never call them "boutique".

- Property names: Vasundhara Retreat Tadoba (Moharli Gate), Pangdi Homestay (Pangdi Gate), Vasundhara Retreat Pench (Khursapar Gate).
- Keep Nagpur City Centre and Nagpur Airport (NAG) on the map. The map is a tourism illustration, not navigation-grade.
- Brochure-confirmed: 50 m from Moharli Core Gate, 100 m from Pangdi Core Gate & Aswal Chuha Pangdi Buffer Gate, Pench about 90 km from Nagpur at Khursapar Gate. Still unconfirmed: the "≈ 2 hr", "≈ 140 km" and "≈ 2.5 hr" badges. The leaflet gives Nagpur–Pangdi as 150 km via Sindewahi.
- `docs/brochure-content.md` holds all brochure and reserve-leaflet content (room tables, safari timings, flora, fauna, history) for future pages. Do not change the home page layout to fit it.
- `index.html` carries schema.org JSON-LD for the organisation and the three properties. Keep it in sync with visible facts.
- Booking contact: Pramod Bhoyar, Vasundhara Group of Hospitality, +91 90215 61612, contact@vasundhararetreat.com; office at 1st Floor, Plot No 202, Chatrapati Nagar, Ring Road, Nagpur, Maharashtra 440015. Book Now and the column arrows open WhatsApp with a prefilled enquiry.
- Never name any third-party booking partner or contact other than Pramod Bhoyar, and never use forest-gate photos.

## Before handoff

Check desktop, tablet and mobile widths; click all three map stops (`#map-tadoba`, `#map-pench`, `#map-pangdi`), which focus their columns; confirm the WhatsApp, phone and email links; compare the desktop render against the reference.

## Hosting

- GitHub Pages from the `main` branch root of this repo. `CNAME` holds `vasundhararetreat.in`; `.nojekyll` makes Pages serve files as-is.
- DNS at Hostinger: A records for `@` → 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153; CNAME `www` → `rohitgolar123.github.io`.
