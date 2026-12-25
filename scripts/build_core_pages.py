from __future__ import annotations

from html import escape
from field_video import youtube_preview
from pathlib import Path
import json

from sapw_gallery import render as render_sapw_gallery
from business_credentials import government_buyer_block
from site_components import ROOT, BASE_URL, page, three_pillars, credentials, compact_credentials, INQUIRY, customer_map, species_reference_gallery

UFMP_RESOURCE = json.loads((ROOT / "site-config" / "ufmp_resource.json").read_text(encoding="utf-8"))
POSITIONING = json.loads((ROOT / "site-config" / "positioning.json").read_text(encoding="utf-8"))


def section(eyebrow: str, heading: str, intro: str, content: str, classes: str = "") -> str:
    return f'<section class="section {classes}"><div class="section-intro"><p class="eyebrow">{escape(eyebrow)}</p><h2>{escape(heading)}</h2><p>{escape(intro)}</p></div>{content}</section>'


def cards(items: list[tuple[str, str]], cls: str = "service-grid") -> str:
    count_class = f" {cls}--{len(items)}" if cls == "service-grid" else ""
    return f'<div class="{cls}{count_class}">' + "".join(f'<article class="service-card"><h3>{escape(h)}</h3><p>{escape(p)}</p></article>' for h, p in items) + "</div>"


def process(items: list[tuple[str, str]]) -> str:
    return '<div class="process">' + "".join(f'<div><h3>{escape(h)}</h3><p>{escape(p)}</p></div>' for h, p in items) + "</div>"


def visit_record() -> str:
    return section("After each visit", "Someone needs to notice when the palm changes.",
        "A visit should leave more than an invoice. I photograph the whole palm and its crown, then compare those views when I return. That is how I keep the next decision connected to what came before.",
        cards([
            ("Dated photographs", "Whole-palm and crown views, plus visible concerns where access safely permits. Repeat views help us compare changes."),
            ("Work and observations", "The service performed, visible findings and the history you supplied. An observation is kept separate from a confirmed diagnosis."),
            ("The next step", "The next scheduled visit and any recommended action. If you see a concerning change between visits, contact me rather than waiting."),
        ]) + '<p class="section-proof-link"><a href="./palm-proof-examples.html">See field photographs and a public documentation example</a> · <a href="./quarterly-palm-care-san-diego.html">Explore the annual program</a></p>', "section-tint")


def treatment_nutrition_case() -> str:
    return section("Treatment and palm nutrition", "Palm treatment and fertilization in Del Mar.",
        "In Del Mar, I treated a Canary Island date palm and applied palm-specific fertilizer during the same visit. I recorded both services and put the next recommended treatment date on the invoice.",
        youtube_preview('LeOwNMANzOI', 'SDPP palm treatment in Del Mar', './images/field-video/del-mar-treatment.jpg', 'A short field clip from palm treatment in Del Mar.', portrait=True) +
        '<div class="button-row"><a class="button" data-conversion="del-mar-case-open" href="./palm-journal/del-mar-canary-island-date-palm-treatment-fertilization.html">See the Del Mar field note</a><a class="text-arrow" data-conversion="homeowner-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">Discuss care for your palm</a><a class="text-arrow" data-conversion="del-mar-case-pdf-view" href="./sdpp-palm-treatment-fertilization-case.pdf" target="_blank" rel="noopener noreferrer">Download the one-page case <span class="sr-only">(PDF, opens in a new tab)</span></a></div><p class="note">Fertilization is discussed and quoted for the palm and site; it is not a substitute for pest treatment or automatically included in an annual plan. This completed visit does not establish a recovery outcome.</p>', "section-tint")


def starting_process() -> str:
    return section("Getting started", "Know the scope before deciding.",
        "Send your city, palm count, concern and any treatment history you know. We can discuss a single important palm or a managed property.",
        process([
            ("Talk with John", "I review your inquiry and explain the appropriate assessment or property walkthrough. Any assessment fee and visit scope are discussed before scheduling."),
            ("Review the property", "I look at the palms, visible condition and access, and explain the treatment or monitoring options that fit."),
            ("Agree on the work", "The quote defines the palms, service scope and schedule. Additional work or visits are discussed before being added."),
        ]) + '<p><a class="button" data-conversion="homeowner-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">Request a Palm Assessment</a></p>')


def priority_palms() -> str:
    return section(
        "Three palms I prioritize",
        "Canary Island date palms first. Chilean wine and Bismarck palms belong in the plan.",
        "Canary Island date palms remain the primary local target. Chilean wine palms and Bismarck palms are also confirmed California hosts, and their value and slow replacement make a preventive review worth discussing.",
        '''<div class="service-lines service-lines--3"><article><h3>Canary Island date palm</h3><p>The headline species for SDPP prevention and treatment because SAPW attacks it most heavily in San Diego.</p></article><article><h3>Chilean wine palm</h3><p>A slow-growing specimen palm already lost to SAPW in San Diego and worth protecting before visible decline.</p></article><article><h3>Bismarck palm</h3><p>A high-value specimen and confirmed California SAPW host that should not be left out of a property protection plan.</p></article></div><p class="section-proof-link"><a href="https://www.ucanr.edu/site/south-american-palm-weevil/hosts">Review the University of California host list</a></p>''',
        "section-tint",
    )


def orange_county_sapw_resource() -> str:
    return section(
        "County authority resource",
        "Orange County's homeowner pest alert.",
        "Orange County Agriculture, Weights & Measures published this July 2026 South American palm weevil pest alert for property owners. Its pest biology, warning signs, pruning caution, and management guidance are relevant across Southern California.",
        '''<p><a class="button" data-conversion="pdf-view" href="./output/pdf/orange-county-sapw-homeowner-pest-alert-july-2026.pdf" target="_blank" rel="noopener noreferrer">View the Orange County SAPW Pest Alert <span class="sr-only">(PDF, opens in a new tab)</span></a></p><p class="note">The reporting phone number and email in this flyer are for Orange County. San Diego County residents should use the guidance as an authority resource and contact the appropriate local agency or qualified provider for a local concern.</p>''',
        "section-tint",
    )


def commercial_engagement_paths() -> str:
    return '''<section class="section section-tint commercial-engagements" aria-labelledby="commercial-engagements-heading">
  <div class="section-intro"><p class="eyebrow">Two engagement paths</p><h2 id="commercial-engagements-heading">Start with a baseline or build the annual relationship.</h2><p>A property should know what it has before deciding how to care for it. Begin with a baseline, or agree on an annual relationship that keeps the work and decisions connected.</p></div>
  <div class="audience-grid audience-grid--2">
    <article class="audience-card" data-engagement-path="palm-portfolio-baseline"><h3>Palm Portfolio Baseline</h3><p>The documented starting point for a property. Baseline establishes the record and plan.</p><ul><li>Palm inventory</li><li>Identifying and location information within the agreed scope</li><li>Photographic baseline</li><li>Visible-condition observations</li><li>Existing treatment and service history, where available</li><li>Priority identification</li><li>Recommended next actions</li></ul></article>
    <article class="audience-card" data-engagement-path="annual-palm-stewardship-program"><h3>Annual Palm Stewardship Program</h3><p>An ongoing annual engagement with four scheduled stewardship visits per year. Annual Stewardship maintains the record, protects the palms, identifies change, and keeps responsibility for the next action.</p><p>Protect the palms. Track change. Maintain the record. Own the next action.</p><ul><li>Four scheduled stewardship visits per year</li><li>Preventive treatment of priority palms when appropriate and label-compliant</li><li>Monitoring of all palms within the agreed property scope</li><li>Palm inventory and photographic baseline</li><li>Condition, treatment, and service records</li><li>Identification and documentation of changes between visits</li><li>Nutrient, irrigation, and maintenance observations</li><li>Prioritized recommendations and next actions</li><li>Continuity when prior providers, landscape crews, or property personnel change</li><li>One accountable palm specialist maintaining oversight of the program</li></ul></article>
  </div>
</section>'''


def sapw_visual_guide() -> str:
    return '''<section class="section sapw-photo-guide" id="weevil-photos" aria-labelledby="weevil-photos-heading">
  <div class="section-intro"><p class="eyebrow">Photographed in Old Escondido</p><h2 id="weevil-photos-heading">Meet the weevil.</h2><p>These are adults I captured and photographed at my own property. The close-up shows the long snout, dark body, and legs clearly.</p></div>
  <nav class="sapw-guide-nav" aria-label="Palm weevil field guide"><a href="#weevil-photos">Weevil photos</a><a href="#palm-damage">Decline and loss</a><a href="#palm-next-step">What to do next</a></nav>
  <div class="sapw-specimen-grid">
    <figure><a href="./images/sapw-gallery/weevil-8b030c3b8e67.webp" aria-label="Open full-size front view of an adult palm weevil"><img src="./images/sapw-gallery/weevil-8b030c3b8e67.webp" alt="Front view of a captured adult South American palm weevil, showing its long snout and dark body" width="1992" height="2000" loading="lazy" decoding="async"></a><figcaption><strong>The adult, up close.</strong> An owner-documented capture photographed in Old Escondido. Select a photo to see the full-size image.</figcaption></figure>
    <figure><a href="./images/sapw-gallery/weevil-d10bd110d497.webp" aria-label="Open full-size overhead view of an adult palm weevil"><img src="./images/sapw-gallery/weevil-d10bd110d497.webp" alt="Overhead view of a captured adult South American palm weevil with one wing extended" width="1940" height="2000" loading="lazy" decoding="async"></a><figcaption><strong>Structure from above.</strong> This owner-documented view preserves the body, snout, legs, and extended wing without presenting a laboratory identification.</figcaption></figure>
  </div>
  <p class="section-proof-link"><a href="./palm-journal/when-sapw-became-local.html">Read the dated capture record and watch the adult moving on a palm trunk</a></p>
</section>
<section class="section section-tint" id="palm-damage" aria-labelledby="palm-damage-heading">
  <div class="section-intro"><p class="eyebrow">From crown decline to an empty place</p><h2 id="palm-damage-heading">What losing a mature palm looks like.</h2><p>South American palm weevil larvae feed inside a palm. Damage to the growing point can kill a Canary Island date palm, and an infestation can be missed until severe damage has occurred. <a href="https://ipm.ucanr.edu/home-and-landscape/giant-palm-weevils/">UC IPM explains the damage and warning signs.</a></p></div>
  <p class="sapw-case-note">The photographs below show one documented palm at Las Palmas in Old Escondido: visible crown decline, a closer view, and the stump after removal. SAPW was suspected in this record; the photographs alone do not confirm the cause.</p>
  <div class="sapw-damage-sequence">
    <figure><a href="./images/las-palmas/04-exact-subject-20260710-193355.jpg" aria-label="Open full-size view of the Las Palmas palm before removal"><img src="./images/las-palmas/04-exact-subject-20260710-193355.jpg" alt="Canary Island date palm at Las Palmas before removal, with green outer fronds and declining central growth" width="3000" height="4000" loading="lazy" decoding="async"></a><figcaption><span class="eyebrow">01 / The whole palm</span><strong>Green fronds can hide the concern.</strong> The outer canopy still carries green fronds while the center looks different.</figcaption></figure>
    <figure><a href="./images/las-palmas/09-severe-decline-2026-07-10-las-palmas-declining-palm-central-frond-necrosis-detail-03.jpg" aria-label="Open full-size close-up of declining central fronds"><img src="./images/las-palmas/09-severe-decline-2026-07-10-las-palmas-declining-palm-central-frond-necrosis-detail-03.jpg" alt="Close view of brown and failing central fronds on the same Las Palmas Canary Island date palm" width="3000" height="4000" loading="lazy" decoding="async"></a><figcaption><span class="eyebrow">02 / A closer look</span><strong>The center tells a different story.</strong> This detail preserves the visible browning and deterioration in the crown.</figcaption></figure>
    <figure><a href="./images/las-palmas/12-stump-20260713-184911.jpg" aria-label="Open full-size view of the stump after palm removal"><img src="./images/las-palmas/12-stump-20260713-184911.jpg" alt="Fresh stump on the sloped bed where the documented Las Palmas palm stood" width="3000" height="4000" loading="lazy" decoding="async"></a><figcaption><span class="eyebrow">03 / After removal</span><strong>The palm is gone.</strong> The stump records the loss of the mature palm from this landscape.</figcaption></figure>
  </div>
  <p class="section-proof-link"><a href="./palm-journal/las-palmas-no-reply-then-the-saws.html">See the complete Las Palmas photo sequence</a> · <a href="./palm-journal/documented-loss/">Explore the Palm Loss Record</a></p>
</section>
<section class="section" id="palm-next-step" aria-labelledby="palm-next-step-heading">
  <div class="section-intro"><p class="eyebrow">A concern about your palm</p><h2 id="palm-next-step-heading">Get the palm looked at before the picture gets worse.</h2><p>Tell me your city, what changed, and any treatment history you know. I can look at the palm, document its condition, and explain the protection or response options that fit.</p></div>
  <div class="button-row"><a class="button" data-conversion="homeowner-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">Request a Palm Assessment</a><a class="button button-quiet" href="./south-american-palm-weevil-treatment-san-diego.html">Prevention &amp; treatment options</a><a class="text-link" data-conversion="call" href="tel:2624923135">Call 262-492-3135</a><a class="text-link" data-conversion="text" href="sms:+12624923135">Text John</a></div>
</section>'''


def inquiry_source(prefix: str) -> str:
    options = ["Google Search", "Google ad / Sponsored result", "Google Maps", "ChatGPT or another AI assistant", "Referral", "Social media", "Other", "Not sure"]
    return f'<div><label for="{prefix}-source">How did you find SDPP? (optional)</label><select id="{prefix}-source" name="discovery_source"><option value="">Select if known</option>' + ''.join(f'<option>{escape(option)}</option>' for option in options) + f'</select></div><div><label for="{prefix}-source-detail">Anything else about how you found me? (optional)</label><input id="{prefix}-source-detail" name="discovery_detail" maxlength="200" placeholder="Search phrase, AI assistant, or referral"></div>'


def inquiry_paths() -> str:
    explanation = escape(INQUIRY["public_explanation"])
    return f'''<div class="inquiry-paths">
<details class="inquiry-panel" id="homeowner-inquiry" name="inquiry-audience">
  <summary><span class="eyebrow">For homeowners</span><span class="inquiry-summary-title">Request a Palm Assessment</span><span>For one palm or a small residential group.</span></summary>
  <form data-inquiry-direct data-inquiry-type="homeowner" data-fallback-conversion="homeowner-inquiry-email-prepared" action="/api/inquiry" method="post">
    <input type="hidden" name="inquiry_type" value="homeowner">
    <div class="form-trap" aria-hidden="true"><label for="home-website">Website</label><input id="home-website" name="website" tabindex="-1" autocomplete="off"></div>
    <div class="form-grid">
      <div><label for="home-name">Name</label><input id="home-name" name="name" autocomplete="name" required></div>
      <div><label for="home-email">Email</label><input id="home-email" name="email" type="email" autocomplete="email" required></div>
      <div><label for="home-city">Property city</label><input id="home-city" name="property_city" autocomplete="address-level2" required></div>
      <div class="full"><label for="home-concern">What would you like help with?</label><textarea id="home-concern" name="concern" placeholder="For example: preventive care for a healthy Canary palm, or a change in its crown." required></textarea></div>
    </div>
    <div class="faq-list"><details class="inquiry-extras">
      <summary>Add palm details or a phone number (optional)</summary>
      <div class="form-grid">
      <div><label for="home-phone">Phone (optional)</label><input id="home-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div><label for="home-species">Palm type, if known</label><input id="home-species" name="palm_type"></div>
      <div><label for="home-count">Number of palms</label><input id="home-count" name="number_of_palms" inputmode="numeric"></div>
      <div><label for="home-contact">Preferred contact method</label><select id="home-contact" name="preferred_contact"><option>Email</option><option>Text</option><option>Phone</option></select></div>
      <div><label for="home-timing">Timing or urgency</label><input id="home-timing" name="timing"></div>
      {inquiry_source("home")}
      </div>
    </details></div>
    <p class="form-help">Have photos? <a data-conversion="text" href="sms:+12624923135">Text John at 262-492-3135</a> with your city and palm count. You can start by text instead of completing this form.</p>
    <p class="form-help">SDPP uses your information to respond and evaluate the requested service. Your inquiry may include the referring website, landing page, and campaign identifiers to help us understand how you found us.</p>
    <label class="ads-measurement-choice"><input type="checkbox" data-ads-measurement><span>Allow Google to use a hashed version of my email and phone number to measure SDPP ads. Optional; my inquiry is sent either way. SDPP does not send my name, address, or inquiry message to Google.</span></label>
    <p class="form-help">{explanation}</p>
    <div data-turnstile-container></div>
    <button class="button" type="submit">Submit Homeowner Inquiry</button>
    <p><a data-conversion="direct-email-fallback" href="mailto:sandiegopalmprotection@gmail.com?subject=Homeowner%20palm%20inquiry">Prefer email? Send your inquiry directly</a><br><small>Your email application will open. Your inquiry is not sent until you send it.</small></p>
    <p class="form-status" data-form-status aria-live="polite"></p>
  </form>
</details>
<details class="inquiry-panel" id="organization-inquiry" name="inquiry-audience">
  <summary><span class="eyebrow">For commercial and managed properties</span><span class="inquiry-summary-title">Discuss Your Palm Portfolio</span><span>For managed properties, portfolios, and estates.</span></summary>
  <form data-inquiry-direct data-inquiry-type="organization" data-fallback-conversion="organization-inquiry-email-prepared" action="/api/inquiry" method="post">
    <input type="hidden" name="inquiry_type" value="organization">
    <div class="form-trap" aria-hidden="true"><label for="org-website">Website</label><input id="org-website" name="website" tabindex="-1" autocomplete="off"></div>
    <div class="form-grid">
      <div><label for="org-name">Contact name</label><input id="org-name" name="contact_name" autocomplete="name" required></div>
      <div><label for="org-email">Work email</label><input id="org-email" name="email" type="email" autocomplete="email" required></div>
      <div><label for="org-phone">Phone</label><input id="org-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div><label for="org-organization">Property or organization name</label><input id="org-organization" name="organization" autocomplete="organization" required></div>
      <div><label for="org-role">Your role</label><input id="org-role" name="role" required></div>
      <div><label for="org-property">Property address or city</label><input id="org-property" name="property_or_service_area" required></div>
      <div><label for="org-count">Approximate number of palms</label><input id="org-count" name="approximate_palm_count" inputmode="numeric"></div>
      <div><label for="org-species">Known palm species, if any</label><input id="org-species" name="known_palm_species"></div>
      <div><label for="org-contractor">Existing landscape or tree contractor, if relevant</label><input id="org-contractor" name="existing_contractor"></div>
      <div><label for="org-service">Desired service</label><select id="org-service" name="desired_service" required><option value="">Select one</option><option>Palm portfolio walkthrough</option><option>Palm inventory or baseline</option><option>Preventive treatment</option><option>Recurring monitoring</option><option>Palm stewardship</option><option>Decline or removal coordination</option></select></div>
      <div><label for="org-contact">Preferred contact method</label><select id="org-contact" name="preferred_contact"><option>Phone</option><option>Text</option><option>Email</option></select></div>
      <div class="full"><label for="org-scope">Current concern or property objective</label><textarea id="org-scope" name="support_requested" required></textarea></div>
      <div class="full"><label for="org-timing">Timing or procurement context</label><input id="org-timing" name="timing"></div>
      {inquiry_source("org")}
    </div>
    <p class="form-help">Supporting-file uploads are not enabled. SDPP can request photographs or records during follow-up.</p>
    <p class="form-help">SDPP uses your information to respond and evaluate the requested service. Your inquiry may include the referring website, landing page, and campaign identifiers to help us understand how you found us.</p>
    <label class="ads-measurement-choice"><input type="checkbox" data-ads-measurement><span>Allow Google to use a hashed version of my email and phone number to measure SDPP ads. Optional; my inquiry is sent either way. SDPP does not send my name, address, or inquiry message to Google.</span></label>
    <p class="form-help">{explanation}</p>
    <div data-turnstile-container></div>
    <button class="button" type="submit">Discuss Your Palm Portfolio</button>
    <p><a data-conversion="direct-email-fallback" href="mailto:sandiegopalmprotection@gmail.com?subject=Managed-property%20palm%20portfolio%20inquiry">Prefer email? Tell me about the palm portfolio</a><br><small>Your email application will open. Your inquiry is not sent until you send it.</small></p>
    <p class="form-status" data-form-status aria-live="polite"></p>
  </form>
</details>
</div>'''


def approved_ufmp_resource() -> str:
    resource = UFMP_RESOURCE
    sections = "".join(
        f'<section class="ufmp-copy-block"><h3>{escape(item["heading"])}</h3><p>{escape(item["body"])}</p></section>'
        for item in resource["sections"]
    )
    figures = "".join(
        f'''<figure>
  <img src="./images/old-escondido-urban-forest-documentation/{escape(item["filename"])}" alt="{escape(item["alt"])}" loading="lazy" decoding="async">
  <figcaption>{escape(item["caption"])}</figcaption>
</figure>'''
        for item in resource["media"]
    )
    capability = "".join(f"<p>{escape(item)}</p>" for item in resource["large_property_civic_capability"])
    journal = "".join(f"<p>{escape(item)}</p>" for item in resource["palm_journal"]["paragraphs"])
    return f'''<section class="section ufmp-approved-resource" id="old-escondido-documentation-method" aria-labelledby="old-escondido-documentation-heading">
  <div class="section-intro">
    <p class="eyebrow">Approved civic documentation resource</p>
    <h2 id="old-escondido-documentation-heading">{escape(resource["title"])}</h2>
    <p>{escape(resource["summary"])}</p>
    <div class="button-row">
      <a class="button" href="./{escape(resource["pdf"]["filename"])}" target="_blank" rel="noopener noreferrer">Download the civic documentation packet <span class="sr-only">(PDF, opens in a new tab)</span></a>
      <a class="sample-request-link" href="{escape(resource["page_action"]["href"])}">{escape(resource["page_action"]["label"])}</a>
    </div>
    <p class="note">{escape(resource["page_action"]["supporting_copy"])}</p>
  </div>
  <div class="ufmp-copy-grid">{sections}</div>
  <div class="ufmp-photo-grid">{figures}</div>
</section>
<section class="section section-tint" id="large-property-civic-capability">
  <div class="section-intro"><p class="eyebrow">Large-property and civic documentation capability</p><h2>Records that keep each palm and decision connected.</h2></div>
  <div class="article-shell">{capability}</div>
</section>
<section class="section" id="old-escondido-palm-journal-fragment">
  <div class="section-intro"><p class="eyebrow">Palm Journal fragment</p><h2>{escape(resource["palm_journal"]["heading"])}</h2></div>
  <div class="article-shell">{journal}</div>
</section>
<section class="section section-tint" aria-labelledby="ufmp-related-resources">
  <div class="section-intro"><p class="eyebrow">Related resources</p><h2 id="ufmp-related-resources">Continue through the existing documentation pathways.</h2></div>
  <div class="field-links">
    <a href="./palm-records-monitoring-verification.html">Services</a>
    <a href="./palm-proof-examples.html">Field Work</a>
    <a href="./palm-journal-new.html">Palm Journal</a>
    <a href="./palm-journal/documented-loss/">Documented Loss</a>
  </div>
</section>'''


PAGES: dict[str, dict] = {
    "index.html": {
        "title": "Palm Weevil Prevention & Licensed Palm Treatment San Diego | SDPP",
        "description": "Owner-led South American palm weevil prevention and licensed treatment for high-value Canary Island date, Chilean wine, and Bismarck palms in San Diego County.",
        "eyebrow": "South American palm weevil specialist · Old Escondido",
        "h1": "Preventive Treatment for San Diego’s Most Valuable Palms",
        "lede": POSITIONING["homepage_supporting_copy"],
        "image": "images/field-gallery/cidp-estate-wide-landscape.webp",
        "hero_position": "center 8%",
        "hero_position_mobile": "62% 36%",
        "body": section("Annual Mature Palm Protection Program", "Decades of growth deserve a plan.", "I believe a palm worth keeping deserves attention before obvious decline. SAPW can advance inside the palm before severe crown changes are visible. My annual program puts four visits on the calendar, with treatment, photographs and someone to call between visits.", '<div class="field-split field-split--full-frame"><figure><img src="./images/field-gallery/cidp-san-marcos-treatment.webp" alt="SDPP preventive-treatment equipment beside a mature Canary Island date palm during a San Marcos field visit" loading="lazy" decoding="async"><figcaption class="image-caption">A scheduled SDPP treatment visit in San Marcos.</figcaption></figure><div class="luxury-copy"><p class="display-line">I want to know your palm when I return.</p><ul class="clean-list"><li>Four scheduled visits per year</li><li>Licensed preventive SAPW treatment</li><li>Visual inspection, repeat photographs, and service records</li><li>SDPP reminders and priority response when symptoms appear</li><li>Direct service from owner and Qualified Applicator John Krause</li></ul><div class="gallery-links"><a class="text-arrow" href="./south-american-palm-weevil-treatment-san-diego.html">Explore palm weevil treatment</a><a href="./quarterly-palm-care-san-diego.html">See annual protection</a></div></div></div>') +
        section("From my field work", "San Diego Botanic Garden called. I was there the next day.", "I responded to an active South American palm weevil infestation and carried out licensed protective treatment for Chilean wine palms, Canary Island date palms, and Sylvester palms.", '<div class="field-split field-split--full-frame"><figure><img src="./images/field-gallery/john-botanic-fieldwork.webp" alt="John Krause carrying out SDPP field work at San Diego Botanic Garden" loading="lazy" decoding="async"><figcaption class="image-caption">At work at San Diego Botanic Garden.</figcaption></figure><div><h3>You deal directly with me.</h3><p>I visit the property, carry out the treatment and keep the photographs and service records. If something changes between visits, call or text me.</p><p><a class="text-arrow" href="./palm-proof-examples.html">See my field work</a></p><p><a href="./palm-journal/september-treatment-day.html">Read my September treatment notes</a></p></div></div>', "section-tint") +
        treatment_nutrition_case() + visit_record() + priority_palms() +
        section("Palm landscapes", "The landscapes worth protecting.", "A mature crown gives a property a presence that new landscaping takes years to earn. That is what I work to protect, from Canary Island date palms to valuable Chilean wine and Bismarck palms.", '<div class="visual-gallery" aria-label="Palm landscape gallery"><figure><img src="./two-statement-cidp-mansion-poway.jpg" alt="Mature Canary Island date palms defining an established Poway property landscape" loading="lazy" decoding="async"></figure><figure><img src="./images/field-gallery/cidp-hillside-specimen.webp" alt="Mature Canary Island date palm with its complete crown visible in a hillside property landscape" loading="lazy" decoding="async"></figure><figure><img src="./images/field-gallery/bismarck-mature-property-october-2026.webp" alt="Mature silver Bismarck palm with its complete crown visible in a San Diego County property landscape" loading="lazy" decoding="async"></figure></div><div class="gallery-links"><a class="text-arrow" href="./palm-proof-examples.html">Field Work</a><a class="text-arrow" href="./palm-journal-new.html">Palm Journal</a></div>', "gallery-section") + section("When plans change", "From an existing palm to a carefully chosen replacement.", "If a palm needs removal or you are planning a new specimen, I can help review the options and coordinate the next step.", '<div class="service-lines service-lines--3"><article><h3>Review the existing palm</h3><p>Start with visible condition, known history and the decision you need to make.</p><a href="./palm-records-monitoring-verification.html#homeowner-inquiry" data-conversion="homeowner-inquiry-initiation">Request a Palm Assessment</a></article><article><h3>Coordinate removal</h3><p>Agree on access, crew responsibilities, hauling and any stump work before scheduling.</p><a data-conversion="removal-service-page-open" href="./palm-removal-coordination.html">Palm &amp; tree removal services</a></article><article><h3>Choose the next palm</h3><p>Compare the actual specimen, site fit and installation scope, then plan continuing care.</p><a href="./palm-sourcing-installation.html">Palm sourcing &amp; replacement planning</a></article></div>'),
    },
    "about.html": {
        "title": "About San Diego Palm Protection | Owner-Led Palm Services",
        "description": "Meet John Krause, San Diego’s South American palm weevil specialist for high-value Canary Island date, Chilean wine, and Bismarck palms.",
        "eyebrow": "About San Diego Palm Protection",
        "h1": "I built SDPP to protect the palms around me.",
        "lede": "SDPP began after South American palm weevil activity and palm loss reached my own Old Escondido property.",
        "image": "Felicita_CIDP_healthy.jpg",
        "body": section("About John", "These are the palms I live among.", "When a familiar palm disappears, the street changes. I started SDPP because I care about what happens to the palms around me, and I believe someone should take their continuing care personally.", '''<div class="about-john-profile">
<figure class="about-john-photo">
  <picture>
    <source type="image/webp" srcset="./images/about-john/john-krause-palm-640.webp 640w, ./images/about-john/john-krause-palm-960.webp 960w, ./images/about-john/john-krause-palm-1280.webp 1280w" sizes="(max-width: 700px) calc(100vw - 32px), 42vw">
    <img src="./images/about-john/john-krause-palm-960.jpg" width="960" height="1280" alt="John Krause standing beneath a mature Canary Island date palm at his Old Escondido property" loading="eager" decoding="async" fetchpriority="high">
  </picture>
</figure>
<div class="about-john-story">
  <div class="about-john-copy">
    <p>I started SDPP after confronting South American palm weevil activity and palm loss on my own Old Escondido property. That experience made the threat very real to me&mdash;and made me look more closely at how many mature palms across our neighborhoods could be lost without earlier attention.</p>
    <p>Wisconsin native with an Environmental Science B.S. from the University of Minnesota and time in the Naval Service.</p>
    <p>Today, based in Old Escondido, I specialize in South American palm weevil prevention and licensed treatment for high-value palms throughout San Diego County. Canary Island date palms remain my primary focus; I also protect Chilean wine and Bismarck palms where the species, site, pest pressure, and treatment label support the work. I visit your property, carry out the treatment, keep the photographs and service records, and answer your questions between visits.</p>
    <p><a href="https://nextdoor.com/page/san-diego-palm-protection-escondido-ca/">Find SDPP on Nextdoor</a> for neighborhood palm-care posts.</p>
  </div>
</div>
</div>''') +
        '''<section class="section section-tint"><div class="article-shell">
<h2>A mature palm deserves attention while there are choices.</h2>
<p>Southern California’s mature palms define estates, resorts, communities, civic spaces, and historic neighborhoods. They represent decades of growth and cannot be replaced on demand.</p>
<p>I believe waiting for an unmistakable problem is a poor plan for a palm you want to keep. South American palm weevil activity can narrow the opportunity for preservation before a response is organized. I start with its condition, history and appropriate preventive care, then return to see what changed.</p>
</div></section>
<section class="section"><div class="article-shell">
<h2>Someone should know what happened last time.</h2>
<p>Palm care is often fragmented among landscapers, arborists, applicators, researchers, and public agencies. No one necessarily maintains continuous responsibility for the palm itself—its identity, condition, history, treatment record, and next action.</p>
<p>If you call me about a change, I want to be able to look back at your palm and the work I did. I keep the photographs, treatment history and next steps together because the next visit should build on the last one.</p>
<p>You deserve a straight answer about what I see, what I think it means and what still needs confirmation. I will explain uncertainty where it affects the decision.</p>
<p>I work alongside your landscaper and other professionals. Within my agreed scope, I keep the palm’s history and next step from getting lost between visits or contractors.</p>
<p>That is palm stewardship.</p>
</div></section>''' +
        section("Qualification and scope", "Qualified, insured, and operating within a defined service boundary.", "San Diego Palm Protection holds California Pest Control Business License No. 47756. I hold California Qualified Applicator License No. 175295, Category B — Landscape Maintenance. These licenses support appropriate treatment within a broader owner-led palm stewardship service.", '<p class="note">Treatment follows the pesticide label, applicable law, site conditions, and agreed scope. I do not promise diagnosis from photographs, treatment efficacy, palm recovery, or guaranteed outcomes.</p>') +
        section("Start a conversation", "Choose the inquiry path that fits.", "Homeowners can request an assessment. Managers, HOAs, institutions, and other property stakeholders can discuss a palm portfolio.", '<div class="button-row"><a class="button" data-conversion="homeowner-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">Request a Palm Assessment</a><a class="button" data-conversion="organization-inquiry-initiation" href="./palm-records-monitoring-verification.html#organization-inquiry">Discuss a Property or Palm Portfolio</a></div>', "section-tint"),
    },
    "residential-palm-assessment.html": {
        "title": "Palm Health Assessment San Diego | Residential Palm Care",
        "description": "On-site palm health assessment for declining, damaged, or changing mature palms, with dated photographs, written findings, and practical next steps.",
        "eyebrow": "On-site residential service", "h1": "Palm Health Assessment for Mature Palms",
        "lede": "I come to the property, look at the whole palm from the ground, photograph what concerns you, and explain whether monitoring, treatment, confirmation, or urgent response fits what I find.",
        "image": "images/palm-journal/the-palm-is-only-part-of-the-site/september-complete-crown.webp",
        "hero_position": "center 34%",
        "hero_position_mobile": "center 30%",
        "body": section("What I deliver", "Your concern deserves a closer look.", "I photograph the entire palm, its crown, trunk, base, and any concern I can safely see. Those photographs give us something real to compare later.", cards([
            ("The palm and its setting", "I note where it stands, what can be accessed safely, and what prompted the visit."),
            ("Dated photographs", "I take whole-palm and detail views that can be repeated during a future visit."),
            ("What I observed", "I separate what I saw from what you reported, what I suspect, and what would need confirmation."),
            ("Your written report", "You receive the photographs, findings, limits of the visit, and the next steps I recommend."),
        ]) + '''<aside class="residential-proof-inline" aria-labelledby="old-escondido-proof-title">
  <div><p class="eyebrow">Field work example</p><h3 id="old-escondido-proof-title">Old Escondido palm documentation</h3></div>
  <p>A sanitized, multi-palm example showing dated observations, photographs, limits, and monitoring value.</p>
  <div class="residential-proof-inline__links"><a href="./old-escondido-urban-forest-documentation.pdf" target="_blank" rel="noopener noreferrer">View the PDF <span class="sr-only">(opens in a new tab)</span></a><a href="./palm-proof-examples.html">More field work</a></div>
</aside>''') + section("What it is not", "Useful because its limits are explicit.", "A visual assessment cannot promise tree safety, uncover hidden conditions, replace laboratory confirmation, or guarantee an outcome.", '<p class="note">Urgent structural or life-safety concerns may require an emergency contractor or other specialist.</p>', "section-tint") +
        section("If the palm needs watching", "The first visit becomes the comparison point.", "When I return, I try to repeat the same views. That makes it easier to see whether the crown, trunk, or surrounding conditions have changed.", process([("Before the visit", "Tell me what changed and send any older photographs you have."), ("At the property", "I observe and photograph the areas I can access safely."), ("Afterward", "You receive the dated report and a recommended time for another look, if one is useful.")]) + '<p class="section-proof-link"><a href="./about.html">Learn more about John Krause</a></p>')
    },
    "palm-records-monitoring-verification.html": {
        "title": "Palm Weevil Treatment & Annual Care | San Diego Palm Protection",
        "description": "Preventive SAPW treatment for high-value specimens in San Diego. South American palm weevil protection with scheduled visits, photographs and owner-led care.",
        "eyebrow": "Annual preventive treatment in San Diego County", "h1": "Protect valuable palms from SAPW.",
        "lede": "A palm that matters to you deserves more than an occasional response to trouble. My Annual Mature Palm Protection Program puts preventive South American palm weevil care on the calendar, with me doing the work and following the changes.",
        "image": "images/field-gallery/cidp-estate-records-banner.webp",
        "hero_position": "center 34%",
        "hero_position_mobile": "center 29%",
        "body": section("Annual Mature Palm Protection Program", "I treat the palm and keep paying attention.", "I make four scheduled visits each year to treat your palms, check for visible changes, and keep their photographs and service records up to date.", '<div class="field-split field-split--full-frame"><figure><img src="./images/field-gallery/chilean-wine-treatment.webp" alt="SDPP equipment beside a labeled Chilean wine palm during a San Diego Botanic Garden service visit" loading="lazy" decoding="async"><figcaption class="image-caption">Actual SDPP field-work context at San Diego Botanic Garden.</figcaption></figure><div class="luxury-copy"><ul class="clean-list"><li>Four scheduled visits per year</li><li>Preventive SAPW treatment by a licensed Qualified Applicator</li><li>Visual health and infestation review</li><li>Repeat photographs and service records</li><li>SDPP scheduling reminders</li><li>Priority response when symptoms appear</li></ul></div></div>') +
        visit_record() + starting_process() + section("Additional help", "Sometimes clients need more.", "When needs extend beyond treatment, SDPP may help coordinate the next step.", '<div class="service-lines"><article><h3>Coordinating removals</h3><p>SDPP can arrange and coordinate removal services with a suitable removal crew. <a href="./palm-removal-coordination.html">Discuss a removal</a>.</p></article><article><h3>Coordinating replacements</h3><p>Helping organize specimen selection, sourcing, and installation.</p></article><article><h3>Other palm goals</h3><p>Practical guidance and coordination when the need falls outside treatment.</p></article></div><div class="service-image-band" aria-label="Palm landscapes photographed by SDPP"><img src="./images/field-gallery/chilean-wine-label.webp" alt="Labeled Chilean wine palm photographed during an SDPP San Diego Botanic Garden service visit" loading="lazy" decoding="async"><img src="./images/field-gallery/cidp-san-marcos-context.webp" alt="Mature Canary Island date palm and its San Marcos property setting" loading="lazy" decoding="async"><img src="./images/luxury-landscapes/coastal-palm-landscape.webp" alt="Palm-rich coastal San Diego County landscape" loading="lazy" decoding="async"></div>', "section-tint") +
        section("One clear program", "Annual protection, sized to the property.", "The same preventive-treatment relationship serves homeowners, estates, HOAs, institutions, and selected managed properties.", '<div class="audience-grid audience-grid--2"><article class="audience-card" data-engagement-path="palm-portfolio-baseline"><h3>Annual Mature Palm Protection Program</h3><p>Four scheduled visits for one mature palm or a small residential group.</p></article><article class="audience-card" data-engagement-path="annual-palm-stewardship-program"><h3>Managed-property protection</h3><p>The annual program scaled to an agreed portfolio of valuable palms.</p></article></div><p><a href="./SDPP-Commercial-Palm-Stewardship.pdf" target="_blank" rel="noopener noreferrer">View Commercial Overview <span class="sr-only">(PDF, opens in a new tab)</span></a> · <a href="./SDPP-Commercial-Palm-Stewardship.pdf" download>Download Commercial Overview</a></p>') +
        section("Request", "Tell me about your palms.", "Choose the form for your property.", f'{compact_credentials("BUSINESS_CREDENTIALS_CONTACT")}{inquiry_paths()}<p class="section-proof-link"><a href="./palm-removal-coordination.html">Removal coordination</a> · <a href="./palm-sourcing-installation.html">Palm sourcing and installation</a> · <a href="./specimen-palms-cycads.html">Specimen palms and cycads</a> · <a href="./palm-journal/documented-loss/">Palm Loss Record</a></p>').replace('<section class="section ">', '<section class="section " id="request">', 1)
    },
    "quarterly-palm-care-san-diego.html": {
        "title": "Annual Mature Palm Protection Program San Diego | SDPP",
        "description": "Annual palm protection in Escondido, Poway and North County San Diego. Four visits with preventive SAPW treatment, photos and records. Request an assessment.",
        "eyebrow": "Recurring SAPW protection", "h1": "Annual Mature Palm Protection Program",
        "lede": "A treatment schedule is a start. Someone still needs to notice when the palm changes. I return every three months for scheduled care, compare its condition and keep the next visit on the calendar.",
        "image": "images/field-gallery/cidp-estate-property-landscape.webp",
        "hero_position": "center 38%",
        "hero_position_mobile": "center 32%",
        "body": section("Four visits each year", "The next visit should build on the last one.", "I want to recognize your palm when I return. Each visit connects the preventive treatment with what I saw before, what has changed and what needs attention next.", process([
            ("Review", "Inspect the palm for visible health changes and signs that may require a different response."),
            ("Treat", "Perform the scheduled preventive SAPW treatment within label, legal, site, and agreed-scope requirements."),
            ("Record", "Add repeat photographs and the completed service to the palm's history."),
            ("Schedule", "Set the next visit and keep the reminder with SDPP."),
        ])) + section("Built for valuable palms", "Simple for the owner. Consistent for the palm.", "The program is designed for mature Canary Island date palms and other appropriate high-value specimens where recurring preventive protection is warranted.", cards([
            ("Home and estate palms", "A straightforward annual relationship for one mature palm or a small group."),
            ("Managed properties", "The same program scaled to an agreed portfolio and efficient service route."),
            ("Priority response", "Program clients receive priority attention when concerning symptoms appear between scheduled visits."),
        ]), "section-tint") +
        section("Before the first treatment", "Tell me about the palms you want to protect.", "Start with your city, the number of palms, any visible changes, and the treatment history you know. I review the palm and site before recommending the work and quoting the annual scope.", '<div class="faq-list"><details><summary>Does every palm need the same treatment?</summary><p>No. Species, size, condition, access, irrigation, prior treatment and the product label affect the plan. Four scheduled visits keep the review and service on the calendar; the treatment at each visit must fit the palm and site.</p></details><details><summary>What if the palm changes between visits?</summary><p>Call or text me when you notice a change. Program clients receive priority attention, and we can decide whether the palm needs a visit before its next scheduled treatment. Do not wait for the quarterly visit if the crown changes quickly.</p></details><details><summary>Where do you work?</summary><p>I am based in Escondido and serve North County and selected San Diego County properties. See local palm care in <a href="./palm-care-escondido.html">Escondido</a>, <a href="./palm-care-poway.html">Poway</a> and <a href="./palm-care-rancho-santa-fe.html">Rancho Santa Fe</a>, or send your city with the inquiry.</p></details></div><div class="button-row"><a class="button" data-conversion="homeowner-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">Request a Palm Assessment</a><a class="button" data-conversion="call" href="tel:2624923135">Call 262-492-3135</a><a class="text-link" data-conversion="text" href="sms:+12624923135">Text John</a></div>') +
        treatment_nutrition_case() + visit_record() + section("From recent field work", "See what a treatment visit looks like.", "My September field notes show mature palms and equipment during preventive-treatment visits. They document the work, not a promise that a palm will never decline.", '<p><a class="text-arrow" href="./palm-journal/september-treatment-day.html">See September treatment photographs</a></p><p><a href="./south-american-palm-weevil-treatment-san-diego.html">Read treatment methods, timing and common questions</a> · <a href="./palm-proof-examples.html">View Field Work</a></p>', "section-tint")
    },
    "managed-property-palm-services.html": {
        "title": "Palm Portfolio Stewardship for Managed Properties | SDPP",
        "description": "Owner-led palm portfolio stewardship, asset records, recurring care planning, licensed treatment, and coordinated response for managed properties in San Diego.",
        "eyebrow": "Commercial and managed properties", "h1": "Palm Portfolio Stewardship for Managed Properties",
        "lede": POSITIONING["canonical_position"],
        "image": "Las Palmas_Appartments_Healthy-CIDP.jpg",
        "body": section("For property managers", "The palms stay when the management team changes.", "Their history should stay with them. I keep the agreed palm work, photographs and next steps together so a change of staff or landscape contractor does not mean starting from memory.", cards([
            ("Stewardship & Palm Health", "Protect the value, appearance, and continuity of mature palms through direct owner involvement and recurring care."),
            ("Protection & Treatment", "Reduce avoidable exposure with preventive care, licensed treatment, and timely response when the evidence supports action."),
            ("Documentation & Portfolio Management", "Give management a defensible palm-level record for planning, budgeting, communication, and follow-through."),
            ("Response, Removal & Renewal", "Keep responsibility moving through decline, contractor coordination, removal documentation, and replacement planning."),
        ])) + commercial_engagement_paths() +
        section("Defined deliverables", "What ongoing stewardship can include.", "Deliverables follow the agreed property scope.", cards([
            ("Palm asset register", "Stable IDs, locations, supportable species, and current status."),
            ("Baseline condition record", "Dated photographs, visible observations, known history, and priorities."),
            ("Recurring stewardship plan", "A schedule for observation, care, protection, treatment, and review."),
            ("Dated visit and treatment records", "SDPP service records, supplied contractor history, and completed actions."),
            ("Material-change alerts", "Significant visible change and the recommended next action."),
            ("Periodic portfolio summary", "Priorities, unresolved items, planned work, and budgeting considerations."),
        ]) + '''<div class="document-preview-shell commercial-overview-inline" aria-label="Commercial overview">
  <object class="document-preview" data="./SDPP-Commercial-Palm-Stewardship.pdf#view=FitH&amp;toolbar=1" type="application/pdf" aria-label="SDPP Commercial Palm Stewardship overview"><p>Your browser cannot display the PDF here. Use the links below.</p></object>
  <div class="document-actions"><a class="button" href="./SDPP-Commercial-Palm-Stewardship.pdf" target="_blank" rel="noopener noreferrer">View Commercial Overview <span class="sr-only">(PDF, opens in a new tab)</span></a><a class="text-link" href="./SDPP-Commercial-Palm-Stewardship.pdf" download>Download Commercial Overview</a></div>
</div>''') +
        section("Representative proof", "See the record behind the accountability.", "This sanitized Old Escondido example shows how a repeatable palm-level record supports decisions without exposing private client information.", '<p><a class="button" href="./old-escondido-mature-palm-documentation-example.pdf" target="_blank" rel="noopener noreferrer">View the representative documentation example <span class="sr-only">(PDF, opens in a new tab)</span></a> <a href="./palm-proof-examples.html">View Field Work</a></p>', "section-tint") +
        section("Next step", "Start with the property and the business risk.", "A walkthrough identifies the valuable palms, current exposure, immediate priorities, and the record management needs.", '<p><a class="button" data-conversion="organization-inquiry-initiation" href="./palm-records-monitoring-verification.html#organization-inquiry">Discuss Your Palm Portfolio</a> <a href="./urban-forest-palm-documentation.html">Municipal and urban-forest support</a></p><p class="property-team-line">SDPP works alongside existing landscapers and property teams while remaining directly accountable for the agreed palm scope.</p><details class="scope-boundaries"><summary>Scope and professional boundaries</summary><p>Monitoring and treatment cannot guarantee survival or pest exclusion. Coordination does not imply supervision or verification of hidden work, workmanship, structural safety, code compliance, licensing, efficacy, or outcomes.</p></details>')
    },
    "urban-forest-palm-documentation.html": {
        "title": UFMP_RESOURCE["metadata"]["title"],
        "description": UFMP_RESOURCE["metadata"]["description"],
        "eyebrow": "Municipal and managed-property support",
        "h1": "Palm Inventory, Condition Documentation & Urban Forest Support",
        "lede": "Specialized palm-focused field information and records for municipalities, public agencies, historic districts, managed properties, institutions, consultants, and contractors responsible for mature palms.",
        "image": "Old-Escondido_full-CIDP.jpg",
        "body": section("Who this is for", "Support for people responsible for public or shared landscapes.", "Projects are scoped for cities and public agencies, urban forestry teams, parks and public works departments, historic districts, HOAs, commercial portfolios, schools and campuses, landscape architects, arborists, consultants, and palm-maintenance contractors.", cards([
            ("Public and civic stakeholders", "Palm-focused records for defined public properties, corridors, districts, or implementation priorities."),
            ("Managed and institutional portfolios", "Repeatable information for boards, managers, campuses, commercial owners, and facilities teams."),
            ("Consultants and contractors", "A consistent palm record that can support planning, communication, and documented follow-through."),
        ])) +
        section("What SDPP documents", "Field information designed to remain useful.", "The agreed data structure can connect a palm’s identity, place, visible condition, work history, and next review.", cards([
            ("Identity and location", "Stable palm IDs, species records where supportable, location descriptions, and requested spreadsheet- or GIS-ready fields defined by contract."),
            ("Photographic baseline", "Dated overview, crown, trunk, site, and visible-condition photographs where access safely permits."),
            ("Condition observations", "Defined observation categories, priority or escalation flags, limitations, and recommended next actions."),
            ("Repeat records", "Monitoring comparisons, treatment history when supplied, work status, removals, documented loss, and replacement tracking."),
        ]), "section-tint") +
        section("Example deliverables", "Palm-level detail and portfolio-level summaries.", "Deliverables are selected for the project rather than implied as a universal package.", cards([
            ("Palm inventory", "Stable IDs, species and location fields, dated photographs, observation categories, and current status."),
            ("Priority and portfolio summary", "Grouped findings, escalation flags, maintenance priorities, unresolved items, and planned revisit points."),
            ("Contractor verification record", "Before-and-after photographs, supplied service information, visible completion, and discrepancies within scope."),
            ("Export-ready records", "Spreadsheet-ready tables and, when specifically requested and contractually defined, fields prepared for GIS use."),
        ])) +
        section("Field workflow", "From project definition to a maintained record.", "A concise workflow keeps data collection tied to the decisions it is intended to support.", process([
            ("Define", "Confirm geography, palm population, fields, access, stakeholders, and required outputs."),
            ("Inventory", "Assign stable IDs and record location, species fields, photographs, and visible conditions."),
            ("Prioritize", "Separate routine items, monitoring needs, escalation flags, and evidence gaps."),
            ("Report", "Deliver palm-level records, portfolio summaries, limitations, and recommended next actions."),
            ("Maintain", "Add repeat monitoring, work verification, removal, loss, or replacement records when commissioned."),
        ])) +
        section("UFMP and urban-forest implementation support", "Specialized palm information can support a broader program.", "SDPP can provide palm-focused inventory fields, condition documentation, monitoring records, priority information, and implementation follow-through that may support an Urban Forest Management Plan or consultant-led program.", '<p class="note">SDPP does not represent this service as preparation of a complete municipal Urban Forest Management Plan, a formal tree-risk assessment, laboratory diagnosis, structural engineering, or municipal-code determination.</p>', "section-tint") +
        section("Municipal context", "Accurate participation wording.", "San Diego Palm Protection submitted mature-palm documentation for consideration during the City of Escondido Urban Forest Management Plan process.", '<p class="note">This statement describes a submission for consideration. It does not state or imply City endorsement, partnership, selection, approval, or adoption.</p>') +
        approved_ufmp_resource()
    },
    "palm-removal-coordination.html": {
        "title": "Palm & Tree Removal Services | San Diego Palm Protection",
        "description": "SDPP can arrange and coordinate palm and tree removal services in San Diego County. Discuss the scope, access, removal crew, debris, and stump work with John.",
        "eyebrow": "Removal services", "h1": "Palm & Tree Removal Services",
        "lede": "Need a palm or tree removed? SDPP can arrange the removal and coordinate the work with a suitable removal crew.",
        "image": "dead-cidp-healthy-cidp-poway.jpg",
        "body": section("Start with John", "A removal deserves as much thought as a treatment.", "When removal is the right next step, the owner should know who is doing what before the crew arrives. Tell me what needs to come down and where it stands. I can help coordinate the scope, access, scheduling, removal crew and cleanup.", '<p>Debris hauling, stump grinding, and replacement planting can be discussed as part of the agreed job. I will explain what is included before work is scheduled.</p><div class="button-row"><a class="button" data-conversion="removal-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">Discuss a removal</a><a class="button" data-conversion="call" href="tel:2624923135">Call John</a><a class="text-link" data-conversion="text" href="sms:+12624923135">Text John</a></div>') +
        section("How it works", "Agree on the job before the crew arrives.", "Each property has different access, nearby structures, and removal needs.", process([
            ("Review the site", "Discuss the palm or tree, its location, access, and the owner's priorities."),
            ("Agree on scope", "Confirm the removal work, crew responsibilities, and whether hauling or stump work is included."),
            ("Arrange the work", "Coordinate scheduling and the appropriate removal crew for the agreed job."),
            ("Follow through", "Document visible completion and discuss any agreed next steps."),
        ]), "section-tint") +
        section("Recent work", "SDPP’s first palm removal: a Bismarck.", "On October 11, SDPP coordinated the removal of a weevil-infested Bismarck palm in Black Mountain Ranch. Danny Juarez Tree Service performed the removal. The field record includes photographs and four videos of the palm, the removal, and the material found inside.", '<p><a class="text-arrow" href="./palm-journal/black-mountain-ranch-bismarck-palm-removal.html">See the removal record</a></p><p>SDPP is your contact for arranging and coordinating the removal. The removal crew carries out the cutting and equipment work.</p>')
    },
    "palm-proof-examples.html": {
        "title": "Palm Field Work & Documentation | San Diego Palm Protection",
        "description": "See SDPP palm field work, broader-area documentation, dated observations, and public Palm Journal records.",
        "eyebrow": "Field work and reporting", "h1": "See what I photograph and what I put in writing.",
        "lede": "These public examples show the kind of palm views I take, how I describe what I saw, and how a field visit becomes a report the owner can use.",
        "image": "images/palm-journal/palms-complete-old-escondido-homes/06-old-escondido-palm-street-pattern.webp",
        "hero_position": "center 38%",
        "hero_position_mobile": "69% 39%",
        "body": '''<section class="section section-tint" aria-labelledby="field-record-heading">
<div class="section-intro"><p class="eyebrow">Documented field work</p><h2 id="field-record-heading">What I photograph in the field.</h2><p>I record the crown, the trunk and the setting so I can compare what changes on a later visit.</p></div>
<div class="field-photo-selection">
  <figure><img src="./images/field-gallery/john-botanic-fieldwork.webp" width="1350" height="1800" alt="John Krause carrying out SDPP field work at San Diego Botanic Garden" loading="lazy" decoding="async"><figcaption>Owner-led SDPP field work in an established botanical collection.</figcaption></figure>
  <figure><img src="./images/field-gallery/chilean-wine-full.webp" width="1350" height="1800" alt="Trunk and visible crown of a labeled Chilean wine palm at San Diego Botanic Garden" loading="lazy" decoding="async"><figcaption>A Chilean wine palm photographed during an SDPP service visit.</figcaption></figure>
  <figure><img src="./images/field-gallery/bismarck-young-landscape-october-2026.webp" width="1600" height="1200" alt="Young Bismarck palm with its complete silver crown visible in a San Diego County residential landscape" loading="lazy" decoding="async"><figcaption>A Bismarck palm crown in its landscape setting.</figcaption></figure>
</div>
<p><a class="text-arrow" href="./palm-journal/fallbrook-five-canary-palms-first-visit.html">See the recent Fallbrook treatment photo</a></p>
</section>''' +
        '<section class="section section-tint" id="del-mar-treatment-fertilization-case" aria-labelledby="del-mar-case-heading">\n<div class="section-intro"><p class="eyebrow">Capability case · Del Mar · October 17, 2026</p><h2 id="del-mar-case-heading">Treatment, palm nutrition and a written next step.</h2><p>One Canary Island date palm. One completed visit. A service record the owner can refer to.</p></div>\n<div class="article-shell"><h3>Work completed</h3><p>I treated the palm and applied about nine pounds of PolyPlus Opti Palm fertilizer. The amount is specific to this recorded job; it is not an application recommendation for other palms.</p>\n<h3>How the work stays connected</h3><p>The treatment and fertilizer application are recorded together, with the next recommended treatment date on the invoice. The owner has a record of what was done and a next step. This was a one-time visit, not an annual-plan enrollment or a confirmed return appointment.</p>\n<h3>What this case establishes</h3><p>It demonstrates treatment, palm-specific fertilization, service documentation and follow-up planning. A same-day record does not establish improved growth, corrected deficiency, confirmed infestation or lasting pest protection.</p>\n<p><a class="text-arrow" href="./palm-journal/del-mar-canary-island-date-palm-treatment-fertilization.html">Read the Del Mar treatment and fertilization field note</a></p><p><a href="./quarterly-palm-care-san-diego.html">Explore continuing palm stewardship</a> or <a data-conversion="homeowner-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">request a palm assessment</a>.</p></div></section>' +
        '''<section class="section section-tint sample-assessment" id="mature-palm-documentation-example" aria-labelledby="mature-palm-documentation-heading">
<div class="sample-assessment-grid">
  <div>
    <p class="eyebrow">Broader-area documentation</p>
    <h2 id="mature-palm-documentation-heading">Mature Palm Documentation Example</h2>
    <p class="sample-assessment-lede">See a sanitized example of broader-area palm documentation prepared to support preservation, monitoring, loss records, and urban-forest implementation.</p>
    <p class="note">This limited Old Escondido field sample is not a complete inventory, municipal plan, formal tree-risk assessment, laboratory report, or City-endorsed document.</p>
    <div class="button-row"><a class="button" href="./old-escondido-urban-forest-documentation.pdf" target="_blank" rel="noopener noreferrer">View Civic Documentation Example <span class="sr-only">(PDF, opens in a new tab)</span></a><a class="sample-request-link" href="./urban-forest-palm-documentation.html">Explore urban forest documentation</a></div>
  </div>
  <aside class="sample-document-card" aria-label="Sanitized mature palm documentation example PDF">
    <span class="sample-document-type" aria-hidden="true">PDF</span><h3>Old Escondido mature palm documentation</h3><p>Eight-page public example with a repeatable field structure, monitoring value, decline and loss documentation, and explicit limitations.</p><a href="./urban-forest-palm-documentation.html#old-escondido-documentation-method">Review the documentation pathway</a> · <a href="./old-escondido-urban-forest-documentation.pdf" target="_blank" rel="noopener noreferrer">Open the PDF <span class="sr-only">(opens in a new tab)</span></a>
  </aside>
</div>
</section>''' +
        section("Continue from the field", "Examples, report scope, and privacy in one place.", "The Palm Journal and Documented Loss preserve dated local context. A client report can connect the purpose of the visit, baseline photographs, visible findings, limitations, recommendations, and follow-through without exposing private source records.", '<div class="field-links"><a href="./palm-journal-new.html">Read the Palm Journal</a><a href="./palm-journal/las-palmas-no-reply-then-the-saws.html">View the Las Palmas entry</a><a href="./palm-journal/documented-loss/">Visit Documented Loss</a></div><p class="note">Only separately approved, sanitized material appears publicly. Client identity, address, contact details, private notes, and unapproved photographs remain outside the website.</p><p><a class="button" data-conversion="homeowner-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">Request a Palm Assessment</a></p>', "section-tint")
    },
    "palm-stewardship-plans.html": {
        "title": "Palm Tree Treatment & Preventive Protection San Diego | SDPP",
        "description": "Palm tree treatment and preventive protection for mature palms in San Diego and North County, based on an on-site assessment, label requirements, and site conditions.",
        "eyebrow": "Protection and treatment", "h1": "Palm treatment and preventive protection in San Diego.",
        "lede": "I assess the palm and site, explain the protection options, and provide pesticide treatment when it is appropriate for the species, condition, property, and agreed scope.",
        "image": "images/field-gallery/cidp-san-marcos-crown-landscape.webp",
        "hero_position": "center 48%",
        "hero_position_mobile": "center 42%",
        "body": section("Protection and treatment", "I start with the palm and the site.", "I review visible conditions, known pest pressure, treatment history, access, and the owner's goals before recommending a plan.", '<p class="note">Protection and treatment services are available when they are appropriate for the palm and property.</p>') +
        section("When protection may be considered", "The recommendation follows the palm and the evidence.", "Mature Canary Island date palms, locally significant palms, known pest pressure, visible change, or a prevention objective may warrant assessment. A symptom or photograph alone does not establish a diagnosis or automatically justify treatment.", cards([
            ("Assessment and observation", "Document visible condition, property context, history, access, and the decision the client needs to make."),
            ("Diagnosis and confirmation", "Separate observed or reported information from suspected causes; recommend laboratory or specialist confirmation when needed."),
            ("Treatment decision", "Use the site history, observed condition, label requirements, and property priorities to decide whether SDPP treatment is appropriate."),
        ]), "section-tint") +
        section("From assessment to follow-up", "Keep the work connected.", "A visible-condition record and treatment history help me choose and track the work.", process([("Assess", "Review the palm, site, history, and visible concern."), ("Plan", "Choose the protection or treatment approach that fits."), ("Treat", "Perform the agreed work when applicable."), ("Monitor", "Add comparable photographs at a useful interval.")])) +
        section("Records and follow-through", "The history remains understandable over time.", "The written record can identify the palm, visible condition, reported or supplied treatment history, limitations, and recommended monitoring or escalation.", '<p><a href="./quarterly-palm-care-san-diego.html">Explore recurring palm stewardship</a> · <a href="./palm-proof-examples.html">View sample work</a> · <a href="./palm-journal/monitoring-mature-cidp-after-palm-weevil-activity.html">See a local monitoring field record</a></p>') +
        section("Clear boundaries", "You deserve a straight answer about the limits.", "No pesticide treatment guarantees prevention, complete control, recovery, survival, or any other outcome, and a visual visit cannot reveal every hidden condition.", cards([
            ("Current scope", "I provide protection and treatment services when they are appropriate for the palm and site."),
            ("Coordinated work", "SDPP may coordinate pruning, removal, planting, or other contractor work but does not represent that work as directly performed when it falls outside the approved scope."),
            ("Professional referrals", "Formal tree-risk, structural, engineering, laboratory, municipal-code, or other specialist opinions are referred when they exceed the service scope."),
        ]), "section-tint")
    },
    "south-american-palm-weevil-treatment-san-diego.html": {
        "title": "South American Palm Weevil Treatment San Diego | SDPP",
        "description": "South American palm weevil treatment in San Diego for high-value Canary Island date, Chilean wine, and Bismarck palms.",
        "eyebrow": "Protection and treatment",
        "h1": "South American Palm Weevil Treatment in San Diego",
        "lede": "If you want to protect a Canary Island date palm from South American palm weevil, I’d look at it before the crown starts to decline. I assess the crown, take photographs and explain what I’d do next and when I’d check it again. I provide licensed treatment in North County San Diego, including Escondido, Rancho Bernardo and Fallbrook.",
        "image": "images/field-gallery/cidp-treatment-crown-banner.webp",
        "hero_position": "center 34%",
        "hero_position_mobile": "center 28%",
        "body": section("Customer reviews", "What customers say about the first visit.", "", """<div class="service-lines service-lines--3">
          <article><p>“I appreciated his quick response and fair pricing.”</p><p>Tim, Google review</p></article>
          <article><p>“john was great help in helping us diagnose and figure out best course of action for a palm weevil issue.”</p><p>Lauren, Google review</p></article>
          <article><h3>Check the source</h3><p><a href="https://www.google.com/maps?cid=17789654907188802512">Read SDPP’s Google reviews</a></p><p><a href="https://apps.cdpr.ca.gov/docs/license/pdf/Valid_Licenses_%28San_Diego_County%29-Business.pdf">Verify SDPP’s business license with California DPR</a></p></article>
        </div>""") + section(
            "First visit and pricing", "I quote the work after I’ve seen the palm.",
            "Tell me what changed, how many palms you want me to look at and when they were last treated. If you’re calling after a nearby palm declined, tell me that too.",
            '<p>I’ll explain any assessment fee and what the visit covers before we schedule. The treatment quote depends on the palm’s size and condition, access, how many palms are in scope and what work fits the site. If you want continuing care, I’ll explain the visit schedule and what I’ll compare when I return.</p><p><a href="./palm-care-escondido.html">Palm weevil treatment in Escondido</a> · <a href="./palm-journal/fallbrook-five-canary-palms-first-visit.html">See what a first treatment visit looked like in Fallbrook</a></p>',
        ) + treatment_nutrition_case() + section("SAPW field guide", "Understand the pest before choosing a response.", "The SDPP guide explains how South American palm weevil reached San Diego, why Canary Island date palms are especially vulnerable, what changes to watch for, and how preventive management routes differ.", '<p><a class="button" data-conversion="pdf-view" href="./output/pdf/sdpp-sapw-prevention-management-guide.pdf" download>Download the SAPW Prevention &amp; Management Guide (PDF)</a></p>') +
        orange_county_sapw_resource() +
        priority_palms() +
        section("Before treatment", "A recommendation should start with your palm.", "The review considers palm species, visible condition, reported history, known pest pressure, access, timing, prior treatment information, and client objectives. Preventive treatment is available when appropriate, but photographs or a single symptom do not establish SAPW or another diagnosis.", cards([
            ("Document", "Establish dated photographs, observations, reported history, and limitations."),
            ("Prepare", "Separate monitoring, confirmation, preventive treatment, and urgent response paths."),
            ("Record", "Document SDPP treatment where applicable, supplied prior history, and the recommended follow-up or monitoring point."),
        ])) +
        section("Why prevention matters", "A healthy crown can become a documented loss.", "This short field sequence moves from a healthy Canary Island date palm to South American palm weevil evidence, severe decline, and removal. It is a reminder to assess valuable palms before the crown collapses—not a diagnosis of any other palm.", '<div class="vertical-video-feature"><iframe src="https://www.youtube-nocookie.com/embed/gyZdrI4qjdo" title="Why preventive South American palm weevil treatment matters for Canary Island date palms" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div><p class="section-proof-link"><a href="https://youtube.com/shorts/gyZdrI4qjdo">Watch this field sequence on YouTube</a></p>', "section-tint") +
        section("Questions before treatment", "Straight answers about SAPW treatment.", "The palm, site, treatment history, and pesticide label determine the recommendation. These are the questions I hear most often.", '<div class="faq-list"><details><summary>Can you treat a Canary Island date palm that still looks healthy?</summary><p>Yes. Young weevils can feed inside the crown before you see a change from the ground. That is why I favor scheduled systemic protection while the palm still looks healthy. I first review the palm, site, known local pressure, access, and treatment history to decide whether treatment is appropriate.</p></details><details><summary>Can you protect my palm without drilling into the trunk?</summary><p>Yes. A soil-applied systemic treatment reaches the palm through its roots without drilling into the trunk. I check irrigation, soil conditions and the product label before recommending that approach.</p></details><details><summary>The upright center fronds are gone. Is a crown drench worth it?</summary><p>Send me a photo of the whole palm and a closer view of the crown from the ground. A drench can help some infested palms, but it cannot restore a destroyed growing point. If I think treatment is unlikely to help, I will tell you before you spend money.</p></details><details><summary>How often does preventive SAPW treatment need to be applied?</summary><p>There is no responsible one-size-fits-all interval. UC guidance notes that preventive protection may require three to four treatments per year. SDPP offers four scheduled visits through the <a href="./quarterly-palm-care-san-diego.html">Annual Mature Palm Protection Program</a>, but the actual product, route, timing, and legal use must follow the label and fit the palm and site.</p></details><details><summary>What SAPW treatment methods are available?</summary><p>Management may use soil-applied systemic treatment, a label-approved trunk or basal route, crown treatment, or a combined response. Uptake speed, residual period, palm height, irrigation, slope, weather, access, and crown condition all matter. The <a href="./output/pdf/sdpp-sapw-prevention-management-guide.pdf">SDPP prevention and management guide</a> compares the approaches.</p></details><details><summary>When do you use Safari for palm weevil?</summary><p id="safari-dinotefuran">Safari 20 SG contains dinotefuran. It dissolves readily in water, which helps it move through the palm toward the growing tissue where weevil larvae feed. I consider it when quick uptake matters and the palm, site and California-registered label support that choice. The application method and the palm’s condition affect how quickly it reaches the crown and how long the treatment can help protect it.</p><p>UC guidance gives a rough two-to-three-month estimate for the particular trunk or basal spray approach it describes. I set the follow-up based on the palm, the method used and what I observe at the visit. <a href="https://ucanr.edu/site/south-american-palm-weevil/management-options">Read UC’s palm weevil management guidance</a>.</p></details><details><summary>How much does palm weevil treatment cost in San Diego?</summary><p>Cost depends on the number and size of the palms, access, treatment route, site conditions, and whether the work is preventive or responding to visible decline. I assess the actual palm and scope before quoting the work rather than publishing a price that may not fit the property.</p></details><details><summary>What happens at the first visit?</summary><p>I look at the palm and site, take dated photographs, review the history you can provide, and explain the next steps. Treatment depends on the findings, applicable label, access, and agreed scope.</p></details><details><summary>Can a declining palm always be saved?</summary><p>No. Visible decline can have different causes, and treatment cannot guarantee recovery. Once the growing point is badly damaged or the palm may be unstable, urgent evaluation and removal coordination may be more responsible than treatment.</p></details><details><summary>What warning signs deserve a prompt assessment?</summary><p>New browning or failure in the center of the crown, a flattened or asymmetric crown, rapid change, frass, odor, holes, pupal cases, or adult weevils deserve attention. None of those signs alone confirms SAPW. See the <a href="./sapw.html">SAPW and CIDP photographs</a>.</p></details></div><p><a class="button" data-conversion="homeowner-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">Request a Palm Assessment</a></p>') +
        section("Local evidence", "What this work looks like in San Diego County.", "These field notes show the pest, the palms, and preventive treatment through photographs from my own work.", '<div class="service-grid service-grid--3"><article class="service-card"><h3>Treatment visits</h3><p><a href="./palm-journal/fallbrook-five-canary-palms-first-visit.html">Read the first-visit field note on five Fallbrook Canaries</a>.</p><p><a href="./palm-journal/september-treatment-day.html">See more mature palms under preventive treatment</a>.</p></article><article class="service-card"><h3>When SAPW became local</h3><p><a href="./palm-journal/when-sapw-became-local.html">See dated adult-weevil photographs and video from Old Escondido</a>.</p></article><article class="service-card"><h3>Why local continuity matters</h3><p><a href="./palm-journal/local-is-the-point.html">Read why I stay close to the palms between visits</a>.</p></article></div>', "section-tint") +
        section("Protection and treatment", "The palm and site determine the plan.", "I review the palm, its history, current pressure, access, and site conditions before recommending protection or treatment.", '<p><a href="./palm-stewardship-plans.html">Review general palm treatment and preventive protection</a> · <a href="./quarterly-palm-care-san-diego.html">Review recurring palm stewardship</a> · <a href="./sapw.html">See South American palm weevil photographs</a> · <a href="./palm-proof-examples.html">See local field work and reporting examples</a></p>', "section-tint")
    },
    "sapw.html": {
        "title": "South American Palm Weevil Photos & Signs in San Diego | SDPP",
        "description": "See local South American palm weevil photos, warning signs, and prevention options for Canary Island date, Chilean wine, and Bismarck palms.",
        "eyebrow": "High-value palm risk", "h1": "South American Palm Weevil in San Diego: Signs, Prevention, and Response",
        "lede": "Canary Island date palms remain the primary local target. Chilean wine palms and Bismarck palms are confirmed California hosts too. If one of these valuable palms looks different, I will examine the whole palm, photograph the change, and explain the next responsible step.",
        "image": "south-american-palm-weevil-cidp-poway.jpg",
        "body": section("Free field guide", "What SAPW is, how it reached San Diego, and what prevention involves.", "This seven-page SDPP guide covers the local history, warning signs, preventive management program, treatment routes, monitoring, removal response, and questions to ask a provider.", '<p><a class="button" data-conversion="pdf-view" href="./output/pdf/sdpp-sapw-prevention-management-guide.pdf" download>Download the SAPW Prevention &amp; Management Guide (PDF)</a></p>') + sapw_visual_guide() + section("What I watch for", "A change in the crown deserves a closer look.", "A drooping or thinning crown, unusual frond behavior, damage, odor, or debris may deserve attention. None of those signs alone proves South American palm weevil.", cards([("Look at the whole palm", "I review the crown, trunk, base, nearby ground, access, and the timeline the owner reports."), ("Photograph the change", "Dated views help show whether the palm is stable or continuing to decline."), ("Choose the response", "I explain whether monitoring, protection, treatment, decline response, or contractor coordination fits what I find.")])) +
        section("Prevention and treatment timing", "Earlier protection preserves more options.", "Canary Island date palms may merit preventive protection before obvious crown collapse. Chilean wine and Bismarck palms also deserve a site-specific review where local pressure, specimen value, nearby losses, or property responsibility justify it. Treatment timing, product selection, and application must follow the label and site conditions.", '<p><a href="./south-american-palm-weevil-treatment-san-diego.html">See South American palm weevil treatment services</a> · <a href="https://www.ucanr.edu/site/south-american-palm-weevil/hosts">Review the University of California host list</a> · <a href="./palm-journal/when-sapw-became-local.html">Read the local field chronology</a></p>') +
        section("Safety and certainty", "Do not turn a checklist into a diagnosis.", "Hidden decay, structural stability, pest confirmation, and treatment outcome may require different evidence or qualified specialists.", '<p class="note">Keep people away from a visibly unstable or actively failing palm and contact the appropriate emergency or tree-risk professional when life safety may be involved.</p>', "section-tint")
    },
    "old-escondido-palm-preservation.html": {
        "title": "Mature Palm Preservation in Old Escondido | SDPP",
        "description": "John Krause documents and follows mature palms in Old Escondido, where he lives and has dealt with South American palm weevil activity firsthand.",
        "eyebrow": "Based in Old Escondido", "h1": "These palms are part of my neighborhood.",
        "lede": "I live in Old Escondido, photograph its mature palms, and have dealt with South American palm weevil activity on my own property.",
        "image": "historic_escondido-cidp.jpg",
        "body": section("Why I pay attention", "A mature palm can change faster than people expect.", "I have seen important neighborhood palms decline and disappear. I want owners to have dated photographs before memory becomes the only baseline.", three_pillars()) +
        section("Municipal context", "Accurate participation wording.", "San Diego Palm Protection submitted mature-palm documentation for consideration during the City of Escondido Urban Forest Management Plan process.", '<p class="note">This statement describes a submission for consideration. It does not state or imply City endorsement, partnership, selection, approval, or adoption.</p>', "section-tint")
    },
    "report-a-palm.html": {
        "title": "Report a Palm | San Diego Palm Protection",
        "description": "Report a declining palm on the community map. Just choose a location. No name, email, or photo needed.",
        "eyebrow": "Community map", "h1": "Report a palm",
        "lede": "See a declining palm? Add its location to the map.",
        "image": "driveway-cidp-poway.jpg",
        "body": '<section class="section"><h2>Just a location.</h2><p>Choose the palm’s location on the map and tap Submit. No name, email, or photo needed.</p><p class="note">Reports appear publicly at an approximate location. They are unverified observations, not confirmed infestations.</p></section>'
    },
}


GENERIC = {
    "canary-island-date-palm-care-san-diego.html": ("Canary Island Date Palm Care & Treatment in San Diego", "Species pathway", "Canary Island date palm assessment, treatment, recurring care, nutrition and irrigation review, preservation planning, and decline response in San Diego.", "mansion_healthy_cidp_poway_three.jpg"),
    "cidp-risk-checklist.html": ("Canary Island Date Palm Risk Checklist", "Educational checklist", "A practical observation checklist to prepare for an assessment without substituting a diagnosis or safety evaluation.", "poway-what-does-sapw-look-like-cidp.jpg"),
    "palm-care-escondido.html": ("Palm Weevil Treatment in Escondido", "Based in Old Escondido", "I work from Old Escondido and provide licensed South American palm weevil treatment and continuing palm care, with a focus on mature Canary Island date palms.", "mature-cidp-old-escondido-san-diego-palm-protection.jpg"),
    "palm-care-poway.html": ("Palm Care & Treatment in Poway", "Local service pathway", "South American palm weevil prevention, licensed treatment, and recurring care in Poway, with a primary focus on mature Canary Island date palms.", "lake-poway-1-palm-san-diego-palm-protection.jpg"),
    "palm-care-rancho-santa-fe.html": ("Palm Care & Treatment in Rancho Santa Fe", "Local service pathway", "South American palm weevil prevention and licensed treatment for Rancho Santa Fe estates and managed properties, with a primary focus on mature Canary Island date palms.", "healthy-canary-island-date-palm-in-rancho-santa-fe-landscape.webp"),
    "palm-faq-san-diego.html": ("Palm Care, Treatment & Assessment FAQ", "Education & decision support", "Answers about palm assessments, treatment, monitoring, reporting, managed properties, visible decline, service limits, and next steps in San Diego.", "journal-overview.jpg"),
    "palm-sourcing-installation.html": ("Palm Sourcing, Installation & Replacement Planning", "Response, Removal & Replacement", "Replacement planning connects site constraints, appropriate selection, sourcing questions, installation responsibilities, baseline documentation, and establishment monitoring.", "majestic_cidp_poway_mansion.jpg"),
    "specimen-palms-cycads.html": ("High-Value Palms Under SAPW Pressure", "Species protection", "South American palm weevil prevention, treatment, monitoring, sourcing, and replacement planning for high-value Canary Island date, Chilean wine, and Bismarck palms.", "images/field-gallery/bismarck-property-hero-october-2026.webp"),
}


def generic_body(name: str) -> str:
    local_openings = {
        "palm-care-escondido.html": (
            "Working from Old Escondido",
            "I know how much mature palms shape this city.",
            "These crowns are part of what makes Escondido look like Escondido. I believe keeping that character deserves active care. My field photographs track palms in older neighborhoods, apartment properties and commercial landscapes.",
        ),
        "palm-care-poway.html": (
            "Palm work in Poway",
            "A statement palm deserves individual attention.",
            "A palm can define the approach to a Poway home. I believe its care should account for that role, its actual condition and the site around it. I keep dated photographs so our next decision has a starting point.",
        ),
        "palm-care-rancho-santa-fe.html": (
            "Palm work in Rancho Santa Fe",
            "A significant palm deserves an unhurried visit.",
            "On estate properties, I pay attention to the palm's place in the landscape, access around it, earlier care, and the question the owner or manager needs answered.",
        ),
        "canary-island-date-palm-care-san-diego.html": (
            "Canary Island date palms",
            "The crown tells part of the story.",
            "I photograph the whole palm and the crown carefully, because changes near the growing point can matter and older photographs are often the best comparison available.",
        ),
        "cidp-risk-checklist.html": (
            "Before the visit",
            "Write down what changed and when you first noticed it.",
            "Older photographs, dates, recent pruning or treatment history, fallen material, and a description of the change can make an on-site assessment more useful. A checklist is not a diagnosis.",
        ),
        "palm-faq-san-diego.html": (
            "Questions I hear",
            "What can you tell from the ground?",
            "I can describe what I can see, photograph the palm, compare earlier images, and explain what deserves another look. I cannot see hidden decay or certify structural safety from a routine visit.",
        ),
        "palm-sourcing-installation.html": (
            "After a palm is lost",
            "Replacement starts with the site, not the catalog.",
            "Before choosing another palm, I look at space, long-term scale, access, irrigation, installation responsibilities, and how the new palm will be photographed after planting.",
        ),
        "specimen-palms-cycads.html": (
            "High-value palms",
            "Three species deserve particular attention.",
            "Canary Island date palms remain the primary SAPW target in San Diego. Chilean wine and Bismarck palms are confirmed California hosts and can represent decades of growth that cannot be quickly replaced.",
        ),
    }
    eyebrow, heading, intro = local_openings[name]
    if name == "palm-sourcing-installation.html":
        return section("Mature CIDP sourcing", "From finding the palm to planning its arrival.", "I have helped an Oceanside homeowner source and select a mature Canary Island date palm through Landscape Center. Removal and installation coordination are underway.", '<p>I visited the nursery on October 24 and met with Mark. A smaller specimen was selected than originally considered. The next steps are the revised proposal, removal plan, delivery and installation. <a href="./palm-journal/mature-canary-island-date-palm-sourcing-landscape-center.html">Follow the project in the Palm Journal</a>.</p>') + section(eyebrow, heading, intro, cards([
            ("Sourcing guidance", "Define the species, size, condition questions, site limits, and documentation to request before selecting a palm."),
            ("Re-homing and transplant review", "Document the candidate palm and receiving site, flag visible health concerns, and organize questions for the nursery or relocation contractor."),
            ("Planting coordination", "Keep supplier information, site preparation, installer responsibilities, and the agreed planting scope clear."),
            ("Establishment baseline", "Photograph the palm after planting and follow visible condition, irrigation questions, and establishment concerns over time."),
        ]) + '<p class="note">SDPP does not claim to own nursery inventory, trucks, cranes, or relocation crews. I provide palm-focused assessment, guidance, documentation, and coordination; qualified suppliers and contractors remain responsible for the inventory, transport, lifting, installation, and work they perform.</p>') + section("Continuing stewardship", "The record should continue after planting or relocation.", "A transplant-health assessment and repeat photographs can document visible condition, establishment concerns, supplied work history, and the next review without promising transplant success.", process([
            ("Before", "Record the palm, proposed site, access, visible condition, and open technical questions."),
            ("During", "Keep supplier and contractor roles, supplied records, and approved scope attached to the project."),
            ("After", "Establish dated whole-palm and detail photographs at the receiving site."),
            ("Follow", "Compare visible condition and decide whether care, confirmation, or contractor follow-up is needed."),
        ]), "section-tint") + section("Choosing the specimen", "Compare the actual palm and the complete scope.", "A per-foot price is only one part of selecting a mature palm. I help organize the questions before you commit to a specimen.", cards([
            ("The palm itself", "Review photographs from more than one side, trunk height and caliper, crown condition, trunk shape and visible injuries. Confirm how the supplier measures billable trunk height."),
            ("The complete proposal", "Identify the selected palm and clarify digging, transport, crane access, installation, irrigation, cleanup and any written supplier or installer terms."),
            ("Care after planting", "Keep the known treatment history with the palm. Discuss establishment monitoring and appropriate preventive SAPW protection as part of the receiving-site plan."),
        ]) + '<p>Before sourcing or coordination begins, we agree on my role, scope and fee. The proposal identifies the supplier and contractor responsibilities.</p><p><a class="button" data-conversion="homeowner-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">Discuss a replacement palm</a></p>')
    if name == "specimen-palms-cycads.html":
        species_lines = '''<div class="service-lines service-lines--3"><article><h3>Canary Island date palm</h3><p>The primary local target and the center of SDPP preventive treatment work.</p></article><article><h3>Chilean wine palm</h3><p>A confirmed California SAPW host and a slow-growing specimen that deserves early attention.</p></article><article><h3>Bismarck palm</h3><p>A confirmed California SAPW host whose scale and character make replacement a poor substitute for prevention.</p></article></div>'''
        return section(eyebrow, heading, intro, species_lines + species_reference_gallery()) + section("Protection before replacement", "Start with the palm that is already there.", "I review the species, visible condition, site, pest pressure, and treatment history before recommending preventive treatment, monitoring, or another response.", '<p><a href="./south-american-palm-weevil-treatment-san-diego.html">See SAPW protection and treatment</a> · <a href="./palm-sourcing-installation.html">See replacement planning</a></p>', "section-tint")
    local_field_notes = {
        "palm-care-escondido.html": (
            "Mature palms in Old Escondido",
            "The crown on my own Canary is where I start.",
            "I’ve photographed and treated my Old Escondido Canary after adult weevil activity. A clear crown photo gives me something to compare when I return. When a homeowner calls, I start with the same questions about what changed and when.",
            '<div class="field-split"><figure><img src="./images/old-escondido-own-cidp-crown-health-monitoring-02.jpg" alt="Crown of John Krause’s Canary Island date palm under monitoring in Old Escondido" loading="lazy" decoding="async"><figcaption class="image-caption">My Old Escondido Canary. This crown view gives me a reference for a later visit.</figcaption></figure><div><h3>Show me the palm before we decide what it needs.</h3><p>Send your city, a photo of the whole palm and a clearer crown view from the ground. I’ll ask about earlier work and explain when an on-site assessment makes sense.</p><div class="button-row"><a class="button" data-conversion="homeowner-inquiry-initiation" href="./palm-records-monitoring-verification.html#homeowner-inquiry">Request a Palm Assessment</a><a class="text-arrow" data-conversion="text" href="sms:+12624923135">Text a Palm Photo</a></div><p><a href="./palm-journal/monitoring-mature-cidp-after-palm-weevil-activity.html">Follow my Old Escondido palm monitoring record</a> · <a href="./south-american-palm-weevil-treatment-san-diego.html">See palm weevil treatment options</a></p></div></div>',
        ),
        "palm-care-poway.html": (
            "What I have seen in Poway",
            "A mature Canary deserves a plan before its crown changes.",
            "Around Old Winery Road, I photographed established Canary Island date palm landscapes and nearby palms with visible decline. That contrast is why I believe trimming alone is not a care plan. These are neighborhood observations, not a diagnosis or a claim that the properties shown are SDPP clients.",
            '<p><a href="./palm-journal/poway-old-winery-cidp.html">See my Old Winery Road palm observations and photographs</a>. For your own palm, <a href="./south-american-palm-weevil-treatment-san-diego.html">review South American palm weevil prevention and treatment</a> or <a href="./quarterly-palm-care-san-diego.html">four scheduled annual care visits</a>.</p><p><a data-conversion="text" href="sms:+12624923135">Text me your Poway palm photos</a> with the number of palms, earlier treatment dates and what has changed. Tell me if you want treatment or an ongoing program; I will review the palm and site before recommending the work.</p><p><a href="./cidp-risk-checklist.html">Use the Canary Island date palm observation checklist</a> for useful whole-palm and crown views taken from the ground.</p>',
        ),
        "palm-care-rancho-santa-fe.html": (
            "Photographed in Rancho Santa Fe",
            "A full crown, canopy loss, and a monitoring trap on one walk.",
            "My Rancho Santa Fe field note compares visible crown condition and pruning along one walk. The photographs are local observations, not a diagnosis of the properties shown or a claim that they are clients.",
            '<p><a href="./palm-journal/rancho-santa-fe-palm-walk.html">See the Rancho Santa Fe palm walk and photographs</a>. If you notice a change on your property, <a href="./palm-records-monitoring-verification.html#homeowner-inquiry">request an on-site palm assessment</a>.</p>',
        ),
    }
    local_evidence = section(*local_field_notes[name], classes="section-tint") if name in local_field_notes else ""
    overview = three_pillars()
    if name == "palm-faq-san-diego.html":
        overview += '<p><a href="./south-american-palm-weevil-treatment-san-diego.html#safari-dinotefuran">Read when I consider Safari and what affects treatment timing</a>.</p>'
    return section(eyebrow, heading, intro, overview) + local_evidence + section("What to expect", "I start with your question and the palm in front of me.", "Tell me what you noticed, what has been done recently, and what you need to decide.", cards([
        ("At the property", "I examine what can be seen safely from the ground and take the photographs the question requires."),
        ("After the visit", "I explain what I observed, what remains uncertain, and what I recommend next."),
        ("If another professional is needed", "I keep the handoff focused on the facts and photographs already gathered."),
    ]), "section-tint")


def write_pages() -> None:
    retired = {"managed-property-palm-services.html", "residential-palm-assessment.html"}
    pages = {name: dict(data) for name, data in PAGES.items() if name not in retired}
    for filename, (h1, eyebrow, lede, image) in GENERIC.items():
        pages[filename] = {
            "title": f"{h1} | SDPP",
            "description": lede,
            "eyebrow": eyebrow, "h1": h1, "lede": lede, "image": image,
            "body": generic_body(filename),
        }
    scheduling = json.loads((ROOT / "site-config" / "business_status.json").read_text(encoding="utf-8"))["treatment_scheduling"]
    availability_routes = {"index.html", "south-american-palm-weevil-treatment-san-diego.html", "palm-care-escondido.html", "palm-care-poway.html", "palm-records-monitoring-verification.html"}
    availability = section("Treatment availability", scheduling["heading"], scheduling["summary"],
        f'<p>{escape(scheduling["detail"])}</p><p>{escape(scheduling["qualification"])}</p><div class="button-row"><a class="button" data-conversion="call" href="tel:+12624923135">Call John: 262-492-3135</a><a class="button button-secondary" data-conversion="text" href="sms:+12624923135">Text Palm Photos &amp; Check Availability</a></div>', "section-tint")
    for filename in availability_routes:
        pages[filename]["body"] = availability + pages[filename]["body"]
    # Rounded down from documented recurring care scopes, reviewed December 2026.
    management = """
    <section class="managed-palms" aria-label="Ongoing palm care" style="display:flex;flex-wrap:wrap;gap:1rem 2rem;align-items:center;justify-content:center;background:#103f33;color:white;padding:2rem 5%">
      <span style="font:normal clamp(3.5rem,6vw,5rem)/1 Georgia,serif;color:#eac980">110+</span>
      <div style="border-left:1px solid #eac980;padding-left:clamp(1rem,3vw,2rem)">
        <h2 style="margin:0;color:inherit;font:normal clamp(1.55rem,3.3vw,2.65rem)/1.15 Georgia,serif">Palms Under Management</h2>
        <p style="margin:.5rem 0 0;color:inherit;text-wrap:balance">On active treatment plans in San Diego County</p>
      </div>
    </section>
    """
    pages["index.html"]["body"] = management.strip() + "\n  " + pages["index.html"]["body"]
    pages["palm-care-escondido.html"]["description"] = "Palm care and licensed palm weevil treatment in Escondido. Same-day or next-day treatment often available; call to confirm."
    pages["palm-care-poway.html"]["description"] = "Palm care and licensed palm weevil treatment in Poway. Same-day or next-day treatment often available; call to confirm."
    pages["south-american-palm-weevil-treatment-san-diego.html"]["description"] = "South American palm weevil prevention and licensed treatment in San Diego. Same-day or next-day treatment often available; call to confirm."
    hero_images = [data["image"] for data in pages.values()]
    pages["index.html"]["body"] += government_buyer_block() + customer_map()
    pages["urban-forest-palm-documentation.html"]["body"] = government_buyer_block() + pages["urban-forest-palm-documentation.html"]["body"]
    duplicate_hero_images = sorted({image for image in hero_images if hero_images.count(image) > 1})
    if duplicate_hero_images:
        raise SystemExit(f"Core page hero images must be unique: {', '.join(duplicate_hero_images)}")
    for filename, data in pages.items():
        if filename == "urban-forest-palm-documentation.html":
            schema = {
                "@context": "https://schema.org", "@type": "Article",
                "headline": UFMP_RESOURCE["title"],
                "description": UFMP_RESOURCE["summary"],
                "url": f"{BASE_URL}/urban-forest-palm-documentation.html#old-escondido-documentation-method",
                "image": [
                    f"{BASE_URL}/images/old-escondido-urban-forest-documentation/{item['filename']}"
                    for item in UFMP_RESOURCE["media"]
                ],
                "author": {"@type": "Organization", "name": "San Diego Palm Protection", "url": BASE_URL},
                "about": UFMP_RESOURCE["metadata"]["about"],
                "isPartOf": {"@type": "WebPage", "url": f"{BASE_URL}/urban-forest-palm-documentation.html"},
            }
        else:
            schema = {
                "@context": "https://schema.org", "@type": "Service",
                "provider": {
                    "@type": "LocalBusiness",
                    "@id": BASE_URL + "/#business",
                    "name": "San Diego Palm Protection",
                    "url": BASE_URL,
                    "telephone": "+1-262-492-3135",
                    "email": "sandiegopalmprotection@gmail.com",
                    "areaServed": ["San Diego County", "North County San Diego"],
                },
                "name": data["h1"], "serviceType": data["h1"],
                "areaServed": ["San Diego County", "North County San Diego"],
                "description": data["description"],
            }
        if filename == "about.html":
            schema = {
                "@context": "https://schema.org",
                "@type": "Person",
                "name": "John Krause",
                "jobTitle": "Owner",
                "worksFor": {
                    "@type": "Organization",
                    "name": "San Diego Palm Protection",
                    "url": BASE_URL,
                },
                "url": f"{BASE_URL}/about.html",
            }
        if filename == "sapw.html":
            (ROOT / filename).write_text(render_sapw_gallery(), encoding="utf-8")
            continue
        (ROOT / filename).write_text(page(filename=filename, extra_schema=schema, publish_extra_schema=filename == "about.html", **data), encoding="utf-8")
    (ROOT / "site-config" / "core_routes.json").write_text(json.dumps(sorted(list(pages) + __import__("jacksonville_pages").render()), indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(pages)} canonical core pages.")


if __name__ == "__main__":
    write_pages()
