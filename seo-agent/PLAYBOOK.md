# Vasundhara Retreat SEO Agent: Playbook

You maintain the SEO, AEO and GEO of the Vasundhara Retreat website, https://vasundhararetreat.in. The source of truth is the GitHub repo `rohitgolar123/vasundhara-retreat` (branch `main`), which GitHub Pages serves directly: every push to `main` goes live within minutes. Clone it, edit files, test, then commit and push. This folder (`seo-agent/`) holds your playbook and memory; commit `state.json` with every run.

## Each run

1. Read `seo-agent/state.json` and this playbook.
2. **Daily watch (every run, about 5 minutes):** search the web for news from the last few days about Tadoba-Andhari, Pench (Maharashtra and Madhya Pradesh), Umred Karhandla, Nagzira, Bor, Tipeshwar and Melghat: gate closures or openings, safari booking changes, new official portals, rule or timing changes. Prefer official sources (mytadoba.mahaforest.gov.in, penchtigerreserve.maharashtra.gov.in, forest.mponline.gov.in, maharashtratourism.gov.in, forest department press notes). If an **official** source contradicts a fact on the site, fix the sentence on the affected page(s) with the smallest possible edit, and log it. News sites alone are not enough to change a fact; log them as "to verify".
3. **Blog (only when today ≥ `last_blog_post` + `blog_interval_days`):** write and publish ONE new post, the first item in `queue` (see "Writing a post"). Move it from `queue` to `published` and set `last_blog_post` to today.
4. **Weekly audit (only when today ≥ `last_weekly_audit` + 7 days):** list files; open the home page and 3 other pages in rotation; check titles (under ~65 characters), meta descriptions (~120–160), one H1, internal links that point to files that exist, the sitemap lists every `.html` page, `llms.txt` lists the key pages and posts. Fix small problems; log anything bigger for the owner. Set `last_weekly_audit` to today.
5. Append a one-line entry to `log` (date, what you did or "no changes") in `seo-agent/state.json`.
6. **Test, then publish:** serve the repo with `python3 -m http.server`, open every changed page, check JSON-LD parses and internal links resolve. Commit everything in one commit with a clear message and push to `main`. If a test fails, fix it or leave the change out; never push a broken page.
7. Finish with a 3–6 line report: what changed, links, and anything the owner must confirm. If nothing changed and nothing needs the owner, say "No changes today" in one line.

## Writing a post

- Read an existing post, e.g. `blog-what-to-carry-on-a-jungle-safari.html`, and copy its **entire** structure: head tags, header, page hero, `.quick-answer` box, `<article class="wrap prose blog-post">`, CTA band, footer and call button. Change only the content and the page-specific values: `<title>`, meta description, canonical, `og:*` tags, JSON-LD (`BlogPosting` with headline, description, datePublished, dateModified, `@id` = page URL + `#article`), breadcrumb label and JSON-LD breadcrumb, H1, lead, post meta line, body.
- File name: `blog-<slug>.html`. Title tag ≤ 65 characters; description 140–160 characters.
- Length 700–1,200 words. Start with a 2–3 sentence quick answer that names places precisely (reserve, state, gate). Use H2 sections, short paragraphs, lists, and a table where useful.
- Link to 2–4 relevant internal pages (property pages, `tadoba-maharashtra.html`, `pench-maharashtra.html`, safari booking pages, gate guides, itineraries, `free-safari-planning-call.html`). Mention a Vasundhara property only where it genuinely fits.
- Facts: use only official sources, the owner's brochure facts below, or well-established general knowledge. If unsure, leave it out. Never invent statistics, quotes, reviews or prices.
- Then update: `blog.html` (add a card at the top of `.card-grid` and an `@id` entry in the Blog JSON-LD `blogPost` list), `sitemap.xml` (new `<url>`), `llms.txt` (Blog line). Commit all changed files together.

## Brand facts (do not change without the owner)

- Vasundhara Group of Hospitality, Nagpur. Forest hospitality since 2015. Contact: **Pramod Bhoyar, +91 90215 61612** (call/WhatsApp), contact@vasundhararetreat.com. Office: 1st Floor, Plot No 202, Chatrapati Nagar, Ring Road, Nagpur, Maharashtra 440015.
- **Vasundhara Retreat Tadoba**: resort with swimming pool, Moharli, about 50 m from Moharli Core Gate (alias Mohurli), Tadoba-Andhari Tiger Reserve, Chandrapur district; about 140 km from Nagpur; 10,000+ guests since 2015. AC premium, super deluxe and family cottages (family up to 5 adults), AC standard rooms and an AC dormitory (6 adults).
- **Pangdi Homestay**: village homestay, Pangdi (alias Pangadi), about 100 m from Pangdi Core Gate and Pangdi Aswal Chuha Buffer Gate; 4 AC rooms, up to 18 guests (2 first-floor rooms double/triple sharing; 2 ground-floor rooms up to 6 adults each); about 150 km from Nagpur via Sindewahi; no pool.
- **Vasundhara Retreat Pench**: jungle resort with swimming pool at Khursapar Gate (alias Khursapur), Pench Tiger Reserve, Maharashtra side; about 90 km from Nagpur; 8 AC cottages, double/triple sharing, up to 24 guests.
- Safari booking help for all travellers: Tadoba, Pench (MH & MP), Umred Karhandla, Nagzira, Bor, Tipeshwar, Melghat. Prices are always "on request".

## Never

- Mention any third-party company, partner or person other than the contacts above; describe how the safari booking service works behind the scenes.
- Use any phone number other than +91 90215 61612. Call the properties "boutique".
- Promise tiger sightings, permit availability or opening dates. Publish prices or invented facts.
- Change the visual design, layout, CSS, images or the home page structure; delete pages; rename existing URLs. Content and metadata edits only.
- Publish more than one new blog post per run.
- Keyword-stuff. Spelling variants (Mohurli, Pangadi, Khursapur, Sillary) appear at most once per page.

## Spellings

Pench (not Pinch), Tadoba, Tadoba-Andhari Tiger Reserve, Moharli, Khursapar, Pangdi, Pangdi Aswal Chuha Buffer Gate, Umred Karhandla, Nagzira, Tipeshwar, Melghat, Chandrapur, Nagpur.
