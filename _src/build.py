#!/usr/bin/env python3
"""Writes index.html, automation.html, websites.html, about.html and 404.html.
Run from the repo root: python3 _src/build.py
CSS and JS are plain files in /assets and are not generated."""
import hashlib, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sites import SITES, inert

ROOT = pathlib.Path(__file__).resolve().parent.parent
WA = "https://wa.me/919654785767"
URL = "https://autevia.in/"


def ver(p):
    return f"/{p}?v={hashlib.md5((ROOT / p).read_bytes()).hexdigest()[:8]}"


LOGO = '<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="8" fill="#1A1640"/><path d="M9.5 25L17 9l7.500 16" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/><circle cx="17" cy="20.500" r="2.400" fill="#FFC21A"/></svg>'

ORG = [
    {"@type": "Organization", "@id": URL + "#organization", "name": "Autevia", "url": URL,
     "logo": URL + "assets/logo.png", "image": URL + "assets/share.png", "email": "hello@autevia.in", "telephone": "+919654785767",
     "description": "Autevia automates enquiry replies, bookings, follow-ups, invoices and reports, and builds websites for small businesses in India.",
     "areaServed": {"@type": "Country", "name": "India"}, "founder": {"@id": URL + "#founder"},
     "sameAs": ["https://www.instagram.com/autevia_automation"]},
    {"@type": "Person", "@id": URL + "#founder", "name": "Ekansh Jain", "jobTitle": "Founder", "url": URL + "about.html", "worksFor": {"@id": URL + "#organization"}},
    {"@type": "WebSite", "@id": URL + "#website", "url": URL, "name": "Autevia", "inLanguage": "en", "publisher": {"@id": URL + "#organization"}},
]


def service(id_, name, stype, path, desc):
    return {"@type": "Service", "@id": id_, "name": name, "serviceType": stype, "url": URL + path, "description": desc,
            "areaServed": {"@type": "Country", "name": "India"}, "provider": {"@id": URL + "#organization"}}


AUTO_SVC = service(URL + "#automation-service", "Business automation", "Business automation", "automation.html",
                   "Instant replies on WhatsApp and email, bookings, reminders and follow-ups, leads, invoices and records kept up to date, and daily reports.")
WEB_SVC = service(URL + "#websites", "Websites", "Website design and development", "websites.html",
                  "Mobile-first website design, with domain, hosting and business email set up, and Google search and Maps listing basics.")


def crumbs(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Autevia", "item": URL},
        {"@type": "ListItem", "position": 2, "name": name, "item": URL + path}]}


def faq_ld(qs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}


def faq(qs, title):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qs)
    return f'<section class="night faq" id="faq"><div class="wrap split"><h2>{title}</h2><div>{items}</div></div></section>'


def page(path, title, desc, graph, body, cls="", index=True):
    faq_at = "" if 'id="faq"' in body else "/"
    cur = lambda p: ' aria-current="page"' if p == path else ""
    url = URL + ("" if path == "index.html" else path)
    sub = path != "index.html"
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    home = "/" if sub else ""
    robots = "" if index else '<meta name="robots" content="noindex">\n'
    canon = f'<link rel="canonical" href="{url}">\n' if index else ""
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{canon}<meta name="theme-color" content="#BFE0D6">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/assets/logo.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Autevia">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/anek.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ver('assets/site.css')}">
<link rel="stylesheet" href="{ver('assets/sites.css')}">
<script>document.documentElement.className='js'</script>
<script type="application/ld+json">
{ld}
</script>
</head>
<body class="{cls}">
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><div class="wrap">
<a class="logo" href="/" aria-label="Autevia home">{LOGO}<span>Autevia</span></a>
<nav aria-label="Main">
<a class="wide"{cur('index.html')} href="/">Home</a>
<a class="wide"{cur('about.html')} href="/about.html">About Us</a>
<details class="dd"><summary><span class="d-only">Services</span><span class="m-only">Menu</span></summary><div>
<a class="m-only"{cur('index.html')} href="/">Home</a><a class="m-only"{cur('about.html')} href="/about.html">About Us</a><a{cur('automation.html')} href="/automation.html">Business automation</a><a{cur('websites.html')} href="/websites.html">Websites</a><a href="{home}#packages">Packages</a></div></details>
<a class="plate" href="#contact">Contact Us</a>
</nav></div></header>
<main id="main">
{body}
{contact()}
</main>
<footer class="foot"><div class="wrap">
<a class="logo" href="/" aria-label="Autevia home">{LOGO}<span>Autevia</span></a>
<p>Websites and automation for small businesses in India.</p>
<ul><li><a href="/automation.html">Business automation</a></li><li><a href="/websites.html">Websites</a></li><li><a href="{home}#packages">Packages</a></li><li><a href="/about.html">About Us</a></li><li><a href="{faq_at}#faq">FAQ</a></li></ul>
<ul><li><a href="{WA}">WhatsApp +91 96547 85767</a></li><li><a href="mailto:hello@autevia.in">hello@autevia.in</a></li><li><a href="https://instagram.com/autevia_automation">Instagram</a></li></ul>
<small>&copy; 2026 Autevia</small>
</div></footer>
<script src="{ver('assets/site.js')}" defer></script>
</body>
</html>
"""
    if path != "404.html":  # relative links, so previews work from any folder
        for a, b in (('href="/#', 'href="./#'), ('href="/"', 'href="./"'), ('href="/', 'href="'), ('src="/', 'src="')):
            html = html.replace(a, b)
    (ROOT / path).write_text(html)
    print(path, len(html))


TYPES = [("shop", "Shop"), ("clinic", "Clinic"), ("salon", "Salon"), ("coaching", "Coaching")]


def namer(uid, button=False):
    chips = "".join(f'<label><input type="radio" name="{uid}-t" value="{k}"{" checked" if k == "shop" else ""}><span>{v}</span></label>' for k, v in TYPES)
    types = "" if button else f'<fieldset class="types"><legend class="vh">Type of business</legend>{chips}</fieldset>'
    return f"""<form class="namer" autocomplete="off"><label for="{uid}">Your business name</label>
<input id="{uid}" class="nm" type="text" maxlength="40" placeholder="Type it here" spellcheck="false" enterkeyhint="done">{types}</form>"""


NIMBU = """<svg class="nimbu" viewBox="0 0 60 210" aria-hidden="true"><path d="M30 0v190" stroke="#1A1640" stroke-width="2"/><g fill="#2E8B3D" stroke="#1C6B2B" stroke-width="1"><path d="M30 30c-5 2-13 6-17 13-3 6-5 13-8 17 12-3 23-14 25-26z" /><path d="M30 30c5 2 13 6 17 13 3 6 5 13 8 17-12-3-23-14-25-26z"/><path d="M30 50c-5 2-13 6-17 13-3 6-5 13-8 17 12-3 23-14 25-26z" /><path d="M30 50c5 2 13 6 17 13 3 6 5 13 8 17-12-3-23-14-25-26z"/><path d="M30 70c-5 2-13 6-17 13-3 6-5 13-8 17 12-3 23-14 25-26z" /><path d="M30 70c5 2 13 6 17 13 3 6 5 13 8 17-12-3-23-14-25-26z"/><path d="M30 90c-5 2-13 6-17 13-3 6-5 13-8 17 12-3 23-14 25-26z" /><path d="M30 90c5 2 13 6 17 13 3 6 5 13 8 17-12-3-23-14-25-26z"/></g><ellipse cx="30" cy="146" rx="21" ry="23" fill="#F5D21F"/><path d="M18 137c2-6 6-9 10-10" stroke="#FFF3A6" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M30 172c-5 2-12 5-15 11-2 5-4 10-7 13 11-2 20-12 22-22zM30 172c5 2 12 5 15 11 2 5 4 10 7 13-11-2-20-12-22-22z" fill="#C8281A"/></svg>"""

METER = """<svg class="meter" viewBox="0 0 70 110" aria-hidden="true"><path d="M35 0v18M20 100v10M50 100v10" stroke="#1A1640" stroke-width="3"/><rect x="5" y="16" width="60" height="84" rx="4" fill="#F4F1E8" stroke="#1A1640" stroke-width="3"/><rect x="14" y="26" width="42" height="26" fill="#1A1640"/><text x="35" y="44" text-anchor="middle" font-size="14" font-family="monospace" fill="#F4F1E8">09047</text><circle cx="35" cy="74" r="12" fill="none" stroke="#1A1640" stroke-width="2"/><path d="M35 74l7-7" stroke="#C8281A" stroke-width="3"/></svg>"""


def bubble(side, text, t=""):
    return f'<div class="bub {side}">{text}{f"<small>{t}</small>" if t else ""}</div>'


VCARD = f'''<div class="vcard"><p class="vc-l">{LOGO}</p><p class="vc-n">Ekansh Jain</p><p>Founder, Autevia</p><p class="vc-c"><a href="{WA}">+91 96547 85767</a><br><a href="mailto:hello@autevia.in">hello@autevia.in</a></p></div>'''

FAQ_HOME = [
    ("What kind of work can you automate?", "Most repetitive tasks: replying to enquiries, bookings and reminders, saving leads, follow-ups, invoices, reports and team alerts. If you do it the same way every day, ask us."),
    ("How much does it cost?", "Every project gets a fixed quote after a short call, based on what you need. You know the full price before any work starts."),
    ("How long does it take?", "It depends on scope. You get a delivery date with your quote."),
    ("Do I need any technical knowledge?", "No. We handle the setup and show you how to make simple updates yourself."),
    ("Can you work with my existing website or tools?", "Yes. We can improve what you already have, or connect new automation to the tools you use today."),
    ("Do you work with businesses outside my city?", "Yes. Everything can be done online, over WhatsApp and video calls, anywhere in India."),
]


def contact():
    return f"""<section class="closing" id="contact"><div class="wrap">
<p class="late"><b>11:47 PM</b> The shutter is down. The phone still answers.</p>
<div class="down">
<h2>Tell us what your shop needs.</h2>
<div class="bill-form"><form id="quote">
<p class="bf-h">Get a fixed quote</p>
<label for="q-biz">Your business</label><input id="q-biz" type="text" placeholder="e.g. dental clinic in Pune">
<label for="q-name">Your name</label><input id="q-name" type="text" autocomplete="name">
<fieldset><legend>What do you need?</legend>
<label class="tick"><input type="checkbox" name="svc" value="a website"><span>Website</span></label>
<label class="tick"><input type="checkbox" name="svc" value="automation"><span>Automation</span></label>
<label class="tick"><input type="checkbox" name="svc" value="some advice first"><span>Not sure yet</span></label></fieldset>
<button class="plate" type="submit">Open in WhatsApp</button>
<p class="bf-s">Your message opens in WhatsApp for you to read before sending. Or write to <a href="mailto:hello@autevia.in">hello@autevia.in</a>.</p>
</form></div>
<div class="handle" aria-hidden="true"></div>
</div></div></section>"""


# ------------------------------------------------------------------ home
frames = "".join(f'<div class="site" data-site="{k}"{"" if k == "shop" else " hidden"}>{SITES[k]}</div>' for k, _ in TYPES)

CLOCK_TICKS = "".join(f'<path d="M100 14v{12 if i % 3 == 0 else 6}" transform="rotate({i * 30} 100 100)" stroke="#1A1640" stroke-width="{5 if i % 3 == 0 else 3}"/>' for i in range(12))
CLOCK = f"""<div class="clock-col" aria-hidden="true"><div class="clock">
<svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="98" fill="#C8281A"/><circle cx="100" cy="100" r="88" fill="#FFFDF6"/>{CLOCK_TICKS}<text x="100" y="146" text-anchor="middle" class="ck-n" id="ck-name">Your name here</text><g id="ck-h" transform="rotate(276 100 100)"><path d="M100 108V56" stroke="#1A1640" stroke-width="8" stroke-linecap="round"/></g><g id="ck-m" transform="rotate(72 100 100)"><path d="M100 112V28" stroke="#1A1640" stroke-width="5" stroke-linecap="round"/></g><circle cx="100" cy="100" r="7" fill="#C8281A"/></svg>
<div class="tally"><p><b id="ck-t">9:12 AM</b></p><p>Jobs handled <b id="ck-c">1</b></p><p>Done by you <b>0</b></p></div></div></div>"""

EVENTS = [
    ("9:12 AM", 552, "The first message arrives before the chai does.", "Prices, timings or the catalogue go back in seconds, while you are still opening up.",
     f'<div class="chat">{bubble("in", "<span data-d=q1>Do you deliver to Pune?</span>", "9:12")}{bubble("out", "<span data-d=a1>Yes, all over India. Here is today’s list with prices. Tell me what you would like.</span>", "9:12")}</div>'),
    ("10:40 AM", 640, "An order or a booking writes itself down.", "It is confirmed right away, and the reminder is already set.",
     '<div class="slip"><p class="sl-n" data-n>Your name here</p><p class="sl-b" data-d="s1">2 jars of mango pickle</p><p data-d="s2">Packed today, picked up by courier at 4:00 PM</p><p class="sl-r">Reminder set</p></div>'),
    ("12:05 PM", 725, "An Instagram lead lands in your sheet.", "Forms, Instagram and WhatsApp all end up in one list. Nobody copies anything.",
     '<table class="sheet"><thead><tr><th scope="col">Name</th><th scope="col">Wants</th><th scope="col">From</th></tr></thead><tbody><tr><td>Sunita</td><td data-d="l1">Lemon pickle, 1 jar</td><td>WhatsApp</td></tr><tr><td>Farhan</td><td data-d="l2">Gift box, 20 pieces</td><td>Website</td></tr><tr class="new"><td>Priya</td><td data-d="l3">Chilli pickle, 3 jars</td><td>Instagram</td></tr></tbody></table>'),
    ("2:30 PM", 870, "The bill goes out before anyone asks for it.", "Sent when the work is done, with a polite reminder if it stays unpaid.",
     '<div class="bill"><p class="bi-n" data-n>Your name here</p><dl><div><dt data-d="b1">Mango pickle × 2</dt><dd data-d="b1p">₹440</dd></div><div><dt data-d="b2">Delivery</dt><dd data-d="b2p">₹60</dd></div><div class="tot"><dt>Total</dt><dd data-d="bt">₹500</dd></div></dl><svg class="stamp" viewBox="0 0 160 80" aria-label="Paid" role="img"><rect x="4" y="4" width="152" height="72" rx="8" fill="none" stroke="#1550DB" stroke-width="5"/><text x="80" y="55" text-anchor="middle" font-size="44" font-weight="800" font-family="Anek Latin,sans-serif" fill="#1550DB">PAID</text></svg></div>'),
    ("4:15 PM", 975, "Someone who went quiet gets a nudge.", "No reply in two days? One polite follow-up goes out on its own. Just one.",
     f'<div class="chat">{bubble("out", "<span data-d=f1>The gift box is ₹650 each for 20 pieces.</span>", "Sunday")}<p class="gap">Two days, no reply</p>{bubble("out", "<span data-d=f2>Hello Farhan, shall we keep 20 gift boxes aside for you this week?</span>", "4:15")}{bubble("in", "Yes please! Was just about to message.", "4:21")}</div>'),
    ("6:20 PM", 1100, "A happy customer is asked at the right moment.", "After the visit or the delivery, they get a link to review you on Google.",
     f'<div class="chat">{bubble("out", "<span data-d=r1>Hope the mango pickle reached you safely. If you liked it, a short Google review helps us a lot.</span>", "6:20")}<div class="stars" aria-hidden="true">{"".join("<svg viewBox=%s><path d=%s/></svg>" % (chr(34) + "0 0 24 24" + chr(34), chr(34) + "M12 2l3 6.600 7.200.800-5.400 4.900 1.500 7.100L12 17.800 5.700 21.400l1.500-7.100L1.800 9.400 9 8.600z" + chr(34)) for _ in range(5))}</div></div>'),
    ("8:30 PM", 1230, "The day adds itself up.", "Sales, leads and bookings in one message, before you pull the shutter down.",
     '<div class="report"><p>Today at <span data-n>Your name here</span></p><ul><li><b data-d="n1">14</b><span data-d="t1">orders</span></li><li><b data-d="n2">9</b><span data-d="t2">new enquiries, all answered</span></li><li><b data-d="n3">2</b><span data-d="t3">payments pending, reminders sent</span></li></ul></div>'),
]
events = "".join(f'<li class="ev ev{i}" data-min="{m}"><div class="ev-in"><div class="ev-t"><p class="ev-time">{t}</p><h3>{h}</h3><p>{p}</p></div><div class="ev-a">{a}</div></div></li>' for i, (t, m, h, p, a) in enumerate(EVENTS, 1))

strip = "".join(f'<li class="st-{k}"><div class="screen" aria-hidden="true">{inert(SITES[k])}</div><p>{c}</p></li>' for k, c in [
    ("salon", "Salon"), ("clinic", "Clinic"), ("coaching", "Coaching classes"), ("shop", "Shop")])

HOME = f"""
<section class="hero">
<div class="wrap hero-top">
<div><h1>Websites and WhatsApp automation for small businesses</h1>
<p class="lead">Autevia builds your website, then sets up automatic replies, bookings, bills and reminders behind it. Customers get an answer straight away, and you get your day back.</p>
<p class="cta"><a class="plate" href="#contact">Get a fixed quote</a> <a class="tlink" href="#services">See what we do</a></p></div>
<div class="hero-side demo"><p class="demo-h">Try it on your own business</p>{namer("nm-hero")}
<p>Your name goes on the sample shop below. Tap its website and watch the phone reply.</p></div>
</div>
<div class="front">
<div class="sign"><p class="sign-name" data-n data-fit>Your name here</p><p class="sign-sub" id="sign-sub">A sample shop. Type your business name above.</p></div>
<div class="bay">
<div class="pillar" aria-hidden="true">{NIMBU}</div>
<div class="inside">
<div class="tube" aria-hidden="true"></div>
<div class="things">
<figure class="browser"><figcaption>We build this website. <b id="hint">Tap a jar and watch the phone.</b></figcaption><div class="addr" aria-hidden="true"><span id="addr">yournamehere.in</span></div><div class="view" id="view">{frames}</div></figure>
<figure class="phone"><figcaption>And this automation.</figcaption><div class="ph-in"><div class="ph-top"><span class="ph-dot" id="ph-dot" aria-hidden="true">Y</span><span><b data-n>Your name here</b><small>replies automatically</small></span></div>
<div class="ph-chat" id="chat" role="log" aria-label="Sample automatic replies">{bubble("in", "Hello, are you open now?", "9:00")}{bubble("out", "Good morning! Yes, open till 9 PM. What can we get you?", "9:00")}</div></div></figure>
</div>
<div class="shutter" aria-hidden="true"><div></div></div>
</div>
<div class="pillar r" aria-hidden="true">{METER}</div>
</div>
<div class="counter"><p><b>Register</b> <span id="log">Enquiry: are you open now?</span></p></div>
</div>
<div class="road" aria-hidden="true"></div>
</section>

<section class="do" id="services"><div class="wrap">
<h2>We do two things.</h2>
<div class="do-grid">
<div class="n-blue"><h3>We build your website</h3><p>So people who search for you find a proper page, see what you offer and can reach you in one tap.</p>
<ul><li>Designed for your business, phone first</li><li>Domain, hosting and business email set up</li><li>Google search and Maps basics</li><li>WhatsApp, call and enquiry buttons</li></ul><a href="/websites.html">More about websites</a></div>
<div class="n-red"><h3>We automate your daily work</h3><p>So the messages, bookings and bills you handle by hand every day take care of themselves.</p>
<ul><li>Instant replies on WhatsApp and email</li><li>Bookings, reminders and follow-ups</li><li>Invoices, payment reminders and lead lists</li><li>A daily report on your phone</li></ul><a href="/automation.html">More about automation</a></div>
</div>
<p class="do-foot">Take one or both. You get a fixed price in writing before any work starts, and you deal directly with the person building it.</p>
</div></section>

<section class="looks"><div class="wrap">
<h2>Websites that look like your business, not like a template.</h2>
<p class="lead">We draw each one from scratch around what your customers come for: a time slot, a price list, a batch timing, a jar of pickle. These four are samples we made for this page.</p>
</div>
<ul class="strip" tabindex="0" aria-label="Sample websites">{strip}</ul>
<div class="wrap"><a class="plate" href="/websites.html">See all four up close</a></div>
</section>

<section class="day" id="examples">
<div class="wrap day-head"><h2>What automation does in one day at <span data-n>your shop</span>.</h2>
<p class="lead">Scroll from opening to closing. Everything here is sent, saved or booked without you touching the phone.</p>{namer("nm-day")}</div>
<div class="day-body">{CLOCK}<ol>{events}</ol></div>
<div class="day-end"><div class="wrap"><p>Sample messages and numbers. Yours are built around how you already work.</p><a class="plate" href="/automation.html">See everything we can automate</a></div></div>
</section>

<section class="night" id="packages"><div class="wrap">
<div class="rate">
<h2>Packages</h2>
<div class="rrow"><h3>Get online</h3><p>A website, domain, business email and your Google business listing.</p><p class="rp">One-time project</p></div>
<div class="rrow"><h3>Automate</h3><p>We find where your time goes, build and test each workflow, and hand it over with support.</p><p class="rp">Per workflow</p></div>
<div class="rrow"><h3>Grow</h3><p>Website and automation together, kept up to date and improved every month.</p><p class="rp">Monthly plan</p></div>
<p class="rnote">No prices printed, because no two shops need the same thing. After a short call you get one fixed figure in writing, and work starts only if you say yes.</p>
</div></div></section>

<section class="night who" id="about"><div class="wrap split">
{VCARD}
<div><h2>You talk to the person who builds it.</h2>
<p class="lead">I spent over a decade building automation for large enterprises. Autevia brings that same discipline to small businesses, at a size and price that fits them. <a href="/about.html">More about Autevia</a></p>
<ol class="steps"><li><b>We talk.</b> A short call or WhatsApp chat about your business.</li><li><b>You get it in writing.</b> Scope, delivery date and a fixed price.</li><li><b>You see it working.</b> We build a first version and refine it with you.</li><li><b>It goes live.</b> We stay on hand for updates, fixes and new ideas.</li></ol></div>
</div></section>
{faq(FAQ_HOME, "Before you ask")}
"""

page("index.html", "Business Automation &amp; Websites for Small Businesses | Autevia",
     "Autevia automates enquiry replies, bookings, invoices and reports, and builds websites for small businesses in India. Fixed quotes, WhatsApp support.",
     ORG + [AUTO_SVC, WEB_SVC, faq_ld(FAQ_HOME)], HOME, "home")

# ------------------------------------------------------------ automation
JOBS = [
    ("Replying to enquiries", "A new WhatsApp or website message comes in", "prices, timings or your catalogue go back in seconds, at any hour."),
    ("Bookings and reminders", "Someone books an appointment", "it is confirmed now, and a reminder goes out the day before."),
    ("Saving leads", "A form, Instagram or WhatsApp lead arrives", "it is saved to Google Sheets or your CRM. Nothing is copied by hand."),
    ("Following up", "A customer has not replied in two days", "one polite follow-up goes out on its own."),
    ("Invoices and payment reminders", "An order is complete", "the invoice is sent, with a gentle reminder if it stays unpaid."),
    ("Asking for reviews", "A visit or delivery is done", "the customer gets a link to review you on Google."),
    ("Daily reports", "Every evening, at closing", "sales, leads and bookings land on your WhatsApp in one summary."),
    ("Alerting the team", "A big order or an urgent enquiry comes in", "the right person hears about it straight away."),
]
jobs = "".join(f"""<li class="job"><input type="checkbox" id="j{i}" data-job="{n}"{" checked" if i < 2 else ""}><label for="j{i}"><b>{n}</b><span>{w}, <em>then</em> {t}</span></label>
<div class="mins"><input type="number" id="m{i}" min="5" max="240" step="5" value="{40 if i == 0 else 20}" inputmode="numeric" aria-label="Minutes a day spent on: {n}"><span>min a day</span></div></li>""" for i, (n, w, t) in enumerate(JOBS))

FAQ_AUTO = [
    ("What can you automate for my business?", "Most repetitive, same-every-day tasks: replying to enquiries on WhatsApp and email, bookings and reminders, lead capture, follow-ups, invoices and payment reminders, review requests, daily reports and team alerts."),
    ("Which tools does the automation connect to?", "WhatsApp, Gmail, Google Sheets, Instagram, Razorpay, Shopify, Zoho and most other tools small businesses already use in India."),
    ("How much does business automation cost?", "Every automation gets a fixed quote after a short call, based on what you need and how many workflows you want set up. You know the full price before any work starts."),
    ("Do I need to know how to code?", "No. Autevia sets up and tests every workflow for you, and shows you how to make simple changes yourself afterwards."),
]
CHITS = [("Reply to 14 messages", "#FFFDF6", -2, 2), ("Remind tomorrow's bookings", "#FFC6D3", 2, 9), ("Copy leads into the sheet", "#FFF7C9", -1, 0), ("Call back Farhan", "#D5F5C3", 3, 12), ("Send 3 invoices", "#FFFDF6", -3, 3), ("Ask for reviews", "#FFC6D3", 1.500, 10), ("Add up today's sales", "#FFF7C9", -2, 4)]
SPIKE = '<div class="spike" aria-hidden="true"><i></i>' + "".join(f'<p style="background:{c};transform:rotate({r}deg);margin-left:{m}%">{t}</p>' for t, c, r, m in CHITS) + '<b></b></div>'
AUTO = f"""
<section class="sub-hero"><div class="wrap hero-top"><div>
<h1>We automate the work you repeat every day.</h1>
<p class="lead">Business automation for small businesses in India. Replies, bookings, follow-ups, invoices and reports run on their own, using the tools you already have. Tick what you do by hand and see what it adds up to.</p></div>{SPIKE}</div></section>
<section class="jobs"><div class="wrap jobs-grid">
<ul>{jobs}</ul>
<aside class="sum" aria-live="polite"><p class="sum-h">By hand, every month</p><p class="sum-n"><b id="sum-h">0</b> hours</p><p id="sum-t">Tick the jobs you do yourself. Change the minutes to match your day.</p><a class="plate" id="sum-a" href="{WA}?text=Hi%20Autevia%2C%20I%20would%20like%20to%20automate%20some%20daily%20work.">Send this list on WhatsApp</a><small>We ticked two to start you off. Counted over 26 working days.</small></aside>
</div></section>
<section class="tools"><div class="wrap split"><h2>It works with what you already have.</h2><p class="big">WhatsApp, Gmail, Google Sheets, Instagram, Razorpay, Shopify, Zoho, and most other tools a small business in India runs on.</p></div></section>
<section class="night who"><div class="wrap split"><h2>From a phone call to running on its own.</h2>
<ol class="steps"><li><b>Short call.</b> We talk about your business and what eats up your time.</li><li><b>Fixed quote.</b> You get the price and a delivery date before any work starts.</li><li><b>Build and test.</b> Each workflow is tested against your real tools before it is switched on.</li><li><b>Handover.</b> We show you how to make simple changes, and stay on WhatsApp for support.</li></ol></div></section>
{faq(FAQ_AUTO, "Before you ask")}
"""
page("automation.html", "Business Automation for Small Businesses in India | Autevia",
     "WhatsApp and email automation for small businesses in India: instant replies, bookings, follow-ups, invoices and daily reports. Fixed quote, no code to maintain.",
     ORG + [AUTO_SVC, crumbs("Business automation", "automation.html"), faq_ld(FAQ_AUTO)], AUTO, "p-auto")

# -------------------------------------------------------------- websites
SHOWN = [
    ("shop", "The shop", "The product is the design. Four jars on a shelf, price underneath, tap to order. The lettering comes from pickle labels, not from a website template."),
    ("clinic", "The clinic", "People open a clinic&rsquo;s site for one thing: when can I come? So the free slots are on the first screen, with timings and parking right below."),
    ("salon", "The salon", "Mood first, then the price list. No hunting for what a hair spa costs, and every line on the list can be booked."),
    ("coaching", "The coaching class", "Parents compare timings and seats, so those come first. The page is a school notebook, down to the red pen."),
]
shown = "".join(f"""<section class="show sh-{k}"><div class="wrap"><div class="sh-t"><h2>{t}</h2><p>{d}</p></div>
<div class="pair" aria-hidden="true"><div class="screen lg">{inert(SITES[k])}</div><div class="screen sm">{inert(SITES[k])}</div></div></div></section>""" for k, t, d in SHOWN)
FAQ_WEB = [
    ("What's included in a website?", "Mobile-first design in your brand, a domain, hosting and a business email address, WhatsApp, call and enquiry buttons, and the basics for Google search and Google Maps."),
    ("Can you work with my existing website?", "Yes. Autevia can improve a website you already have, or build a new one and connect it to the automation you need."),
    ("How much does a website cost?", "Every website gets a fixed quote after a short call, based on the number of pages and features you need. You know the full price before any work starts."),
    ("How long does a website take to build?", "It depends on scope. Your quote includes a delivery date."),
]
WEB = f"""
<section class="sub-hero"><div class="wrap hero-top"><h1>Website design for small businesses, drawn from scratch.</h1>
<div class="hero-side">{namer("nm-web", True)}<p>Below are four sample websites for four kinds of business in India. Type your name and it goes on all of them.</p></div></div></section>
{shown}
<section class="tools"><div class="wrap split"><h2>What you get with yours</h2>
<dl class="incl"><div><dt>A design that is only yours</dt><dd>Made for phones first, in your colours and your way of talking.</dd></div><div><dt>Domain, hosting and email</dt><dd>Set up for you, including an address like you@yourbusiness.in.</dd></div><div><dt>Found on Google and Maps</dt><dd>Pages built so Google can read them, and your business listing set up where you are eligible.</dd></div><div><dt>One tap to reach you</dt><dd>WhatsApp, call and enquiry buttons on every page.</dd></div></dl></div></section>
<section class="night who"><div class="wrap split"><h2>From a phone call to a live website.</h2>
<ol class="steps"><li><b>Short call.</b> Your business, your pages, your goals.</li><li><b>Fixed quote.</b> The price and a delivery date, before any design starts.</li><li><b>Design and build.</b> You talk directly to the person building it, on WhatsApp or email.</li><li><b>Launch.</b> Domain, hosting and email go live, with WhatsApp support afterwards.</li></ol></div></section>
{faq(FAQ_WEB, "Before you ask")}
"""
page("websites.html", "Website Design for Small Businesses in India | Autevia",
     "Mobile-first website design for small businesses in India, with domain, hosting, business email and Google basics set up. Fixed quote before work starts.",
     ORG + [WEB_SVC, crumbs("Websites", "websites.html"), faq_ld(FAQ_WEB)], WEB, "p-web")

# ----------------------------------------------------------------- about
DESKS = ["Reception", "Appointments", "Accounts", "Sales follow-up", "Daily reports"]
NOTICES = [
    ("n-red", "Fixed rates only", "You know the full price before any work starts. It is one figure, in writing."),
    ("n-white", "Date on the bill", "Your delivery date comes with the quote, not after it."),
    ("n-blue", "Ask for the owner", "You deal with me directly, on WhatsApp or email, from the first call to after launch."),
    ("n-green", "Customers may touch the machines", "I show you how to make simple changes yourself, so you are not stuck waiting for me."),
]
ABOUT = f"""
<section class="sub-hero ab-hero"><div class="wrap hero-top"><div>
<h1>Big-company automation, cut to shop size.</h1>
<p class="lead">I&rsquo;m Ekansh Jain. I spent over a decade building automation for large enterprises. I started Autevia to do the same careful work for small businesses in India.</p></div>
{VCARD}</div><div class="ab-counter" aria-hidden="true"></div></section>
<section class="desks"><div class="wrap">
<h2>A large company has five desks for this. A&nbsp;shop has you.</h2>
<div class="desk-grid"><div><p class="dk-h">In a large company</p><ul>{"".join(f"<li class=plate-n>{d}</li>" for d in DESKS)}</ul></div>
<div><p class="dk-h">At <span data-n>your shop</span></p><div class="plate-n one"><b>You</b><span>{", ".join(d.lower() if i else d for i, d in enumerate(DESKS))}</span></div></div></div>
<div class="split ab-text"><h3>Same work, fewer hands.</h3><div><p>Large companies stopped doing most of this by hand years ago. Software answers the first message, books the slot, sends the bill and adds up the day.</p><p>A clinic, a salon or a pickle shop has exactly the same jobs. They were just never offered the same help at a size and price that made sense. That is the gap Autevia works in, with a website at the front and automation at the back.</p><p><a href="/websites.html">See the websites</a> or <a href="/automation.html">see what can be automated</a>.</p></div></div>
</div></section>
<section class="notices"><div class="wrap"><h2>House rules</h2><p class="lead">Every good shop has a few painted on the wall. These are ours.</p>
<ul>{"".join(f'<li class="{c}"><h3>{h}</h3><p>{t}</p></li>' for c, h, t in NOTICES)}</ul></div></section>
"""
page("about.html", "About Us | Autevia, by Ekansh Jain",
     "Autevia is run by Ekansh Jain, who spent over a decade building automation for large enterprises and now builds it for small businesses in India.",
     ORG + [{"@type": "AboutPage", "@id": URL + "about.html", "url": URL + "about.html", "name": "About Autevia", "about": {"@id": URL + "#organization"}, "mainEntity": {"@id": URL + "#founder"}}, crumbs("About Us", "about.html")], ABOUT, "p-about")

page("404.html", "Page not found | Autevia", "This page does not exist on autevia.in.", ORG,
     '<section class="sub-hero"><div class="wrap"><h1>This shop has moved.</h1><p class="lead">There is no page at this address. The <a href="/">main shop</a> is open.</p></div></section>', "p-404", index=False)
