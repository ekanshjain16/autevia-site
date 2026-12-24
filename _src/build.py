#!/usr/bin/env python3
"""Writes index.html, automation.html, websites.html, ai.html, about.html and 404.html.
Run from the repo root: python3 _src/build.py
CSS and JS are plain files in /assets and are not generated."""
import hashlib, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sites import SITES, inert

ROOT = pathlib.Path(__file__).resolve().parent.parent
WA = "https://wa.me/919654785767"
TEL = "tel:+919654785767"
LINKEDIN = "https://www.linkedin.com/in/ekanshjain12/"
URL = "https://autevia.in/"


def ver(p):
    return f"/{p}?v={hashlib.md5((ROOT / p).read_bytes()).hexdigest()[:8]}"


LOGO = '<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="8" fill="#1A1640"/><path d="M9.5 25L17 9l7.500 16" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/><circle cx="17" cy="20.500" r="2.400" fill="#FFC21A"/></svg>'

ORG = [
    {"@type": "Organization", "@id": URL + "#organization", "name": "Autevia", "url": URL,
     "logo": URL + "assets/logo.png", "image": URL + "assets/share.png", "email": "hello@autevia.in", "telephone": "+919654785767",
     "description": "Autevia builds websites, AI and automation for repeated work such as enquiry replies, bookings, invoices, data entry, approvals and reports, for small businesses in India.",
     "areaServed": {"@type": "Country", "name": "India"}, "founder": {"@id": URL + "#founder"},
     "sameAs": ["https://www.instagram.com/autevia_automation"]},
    {"@type": "Person", "@id": URL + "#founder", "name": "Ekansh Jain", "jobTitle": "Founder", "sameAs": [LINKEDIN], "image": URL + "assets/ekansh-small.webp", "url": URL + "about.html", "worksFor": {"@id": URL + "#organization"}},
    {"@type": "WebSite", "@id": URL + "#website", "url": URL, "name": "Autevia", "inLanguage": "en", "publisher": {"@id": URL + "#organization"}},
]


def service(id_, name, stype, path, desc):
    return {"@type": "Service", "@id": id_, "name": name, "serviceType": stype, "url": URL + path, "description": desc,
            "areaServed": {"@type": "Country", "name": "India"}, "provider": {"@id": URL + "#organization"}}


AUTO_SVC = service(URL + "#automation-service", "Business automation", "Business automation", "automation.html",
                   "Automation of repeated work: replies on WhatsApp and email, bookings, reminders and follow-ups, leads, invoices, data entry, approvals and daily reports.")
WEB_SVC = service(URL + "#websites", "Websites", "Website design and development", "websites.html",
                  "Mobile-first website design, with domain, hosting and business email set up, and Google search and Maps listing basics.")

AI_SVC = service(URL + "#ai-service", "AI for small businesses", "AI solutions", "ai.html",
                 "AI built into a website or daily work and planned around the business, for example answering customer questions from a price list, reading bills and forms, drafting email replies and summing up long documents.")


def crumbs(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Autevia", "item": URL},
        {"@type": "ListItem", "position": 2, "name": name, "item": URL + path}]}


def faq_ld(qs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}


def faq(qs, title):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qs)
    return f'<section class="faq" id="faq"><div class="wrap split"><h2>{title}</h2><div>{items}</div></div></section>'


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
{robots}{canon}<meta name="theme-color" content="#1A1640">
<link rel="icon" href="{ver('favicon.ico')}" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" href="{ver('assets/icon-96.png')}" sizes="96x96">
<link rel="icon" type="image/svg+xml" href="{ver('favicon.svg')}">
<link rel="apple-touch-icon" href="{ver('assets/apple-touch-icon.png')}">
<link rel="manifest" href="/site.webmanifest">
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
<a class="m-only"{cur('index.html')} href="/">Home</a><a class="m-only"{cur('about.html')} href="/about.html">About Us</a><a{cur('automation.html')} href="/automation.html">Business automation</a><a{cur('websites.html')} href="/websites.html">Websites</a><a{cur('ai.html')} href="/ai.html">AI</a><a href="{home}#packages">Packages</a></div></details>
<a class="btn" href="#contact">Contact Us</a>
</nav></div></header>
<main id="main">
{body}
{contact()}
</main>
<footer class="foot"><div class="wrap">
<a class="logo" href="/" aria-label="Autevia home">{LOGO}<span>Autevia</span></a>
<p>Websites, AI and automation for small businesses in India.</p>
<ul><li><a href="/automation.html">Business automation</a></li><li><a href="/websites.html">Websites</a></li><li><a href="/ai.html">AI</a></li><li><a href="{home}#packages">Packages</a></li><li><a href="/about.html">About Us</a></li><li><a href="{faq_at}#faq">FAQ</a></li></ul>
<ul><li><a href="{TEL}">Call +91 96547 85767</a></li><li><a href="{WA}">WhatsApp</a></li><li><a href="mailto:hello@autevia.in">hello@autevia.in</a></li><li><a href="https://instagram.com/autevia_automation">Instagram</a></li><li><a href="{LINKEDIN}" rel="me">LinkedIn</a></li></ul>
<small>&copy; 2026 Autevia. <a href="/privacy.html">Privacy</a></small>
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


TYPES = [("clinic", "Clinic"), ("salon", "Salon"), ("coaching", "Coaching"), ("shop", "Shop"), ("other", "Other")]


def namer(uid, types=True):
    chips = "".join(f'<label><input type="radio" name="{uid}-t" value="{k}"{" checked" if k == "clinic" else ""}><span>{v}</span></label>' for k, v in TYPES)
    t = f'<fieldset class="types"><legend class="vh">Type of business</legend>{chips}</fieldset>' if types else ""
    kind = f'<div class="kind" hidden><label for="{uid}-k">What do customers ask you for?</label><input id="{uid}-k" class="kd" type="text" maxlength="32" placeholder="e.g. interior design, tour packages, AC repair" enterkeyhint="done"></div>' if types else ""
    return f"""<form class="namer" autocomplete="off"><label for="{uid}">See it with your business name</label>
<input id="{uid}" class="nm" type="text" maxlength="40" placeholder="Type your business name" spellcheck="false" enterkeyhint="done">{t}{kind}</form>"""


def bubble(side, text, t=""):
    return f'<div class="bub {side}">{text}{f"<small>{t}</small>" if t else ""}</div>'


FAQ_HOME = [
    ("What kind of work can you automate?", "Almost any task that repeats: replying to enquiries, bookings and reminders, saving leads, follow-ups, invoices, data entry, approvals, reports and team alerts. The examples on this site are not a fixed list. Each automation is customised to your business, so if you do a task again and again, ask us."),
    ("How much does it cost?", "Every project gets a fixed quote after a short call, based on what you need. You know the full price before any work starts."),
    ("How long does it take?", "It depends on scope. You get a delivery date with your quote."),
    ("My type of business is not listed. Can you still help?", "Yes. The clinic, salon, coaching and shop pages are only samples. If customers message you, book with you, order from you or ask for a price, the same work applies: restaurants, gyms, real estate, travel, repairs, events, consultants, wholesalers and more."),
    ("Do I need any technical knowledge?", "No. We handle the setup and show you how to make simple updates yourself."),
    ("Can you work with my existing website or tools?", "Yes. We can improve what you already have, or connect new automation to the tools you use today."),
    ("Do you work with businesses outside my city?", "Yes. Everything can be done online, over WhatsApp and video calls, anywhere in India."),
]


def contact():
    return f"""<section class="contact" id="contact"><div class="wrap split">
<div><h2>Tell us about your business.</h2>
<p class="lead">We reply with questions, then a written quote with one fixed price and a delivery date.</p>
<p class="cta"><a class="btn line" href="{TEL}">Call +91 96547 85767</a></p>
<dl class="reach"><div><dt>WhatsApp</dt><dd><a href="{WA}">+91 96547 85767</a></dd></div><div><dt>Email</dt><dd><a href="mailto:hello@autevia.in">hello@autevia.in</a></dd></div></dl></div>
<form id="quote">
<label for="q-biz">Your business</label><input id="q-biz" type="text" placeholder="e.g. dental clinic in Pune">
<label for="q-name">Your name</label><input id="q-name" type="text" autocomplete="name">
<fieldset><legend>What do you need?</legend>
<label class="tick"><input type="checkbox" name="svc" value="a website"><span>Website</span></label>
<label class="tick"><input type="checkbox" name="svc" value="automation"><span>Automation</span></label>
<label class="tick"><input type="checkbox" name="svc" value="AI"><span>AI</span></label>
<label class="tick"><input type="checkbox" name="svc" value="some advice first"><span>Not sure yet</span></label></fieldset>
<div class="send"><button class="btn" type="submit" value="wa">Continue on WhatsApp</button><button class="btn line" type="submit" value="mail">Continue by email</button></div>
<p class="small">This opens WhatsApp or your email app with your message filled in. Nothing is sent until you press send.</p>
</form></div></section>"""


# ------------------------------------------------------------------ home
frames = "".join(f'<div class="site" data-site="{k}"{"" if k == "clinic" else " hidden"}>{SITES[k]}</div>' for k, _ in TYPES)

# time, what happens, explanation, label of the thing that is sent, the thing itself
DAY = [
    ("9:12 AM", "An enquiry is answered", "Prices, timings or the catalogue go back within seconds.", "WhatsApp to customer", "a1"),
    ("10:40 AM", "A booking is confirmed", "The slot is held, the diary is updated and a reminder is set.", "Diary", "s1"),
    ("11:30 AM", "An email is sorted, with a reply drafted", "It is filed and the reply is ready. You check it and press send.", "Draft in Gmail", "e1"),
    ("12:05 PM", "A new lead is saved", "Forms, Instagram and WhatsApp all go into one list.", "Google Sheets", "l1"),
    ("2:30 PM", "An invoice goes out", "Sent when the work is done, followed up politely if unpaid.", "Invoice", "b1"),
    ("4:15 PM", "A supplier bill is read", "The details go from the photo or PDF into your accounts.", "Accounts sheet", "p1"),
    ("8:30 PM", "You get the day in one message", "Sales, leads and bookings, added up for you.", "WhatsApp to you", "n1"),
]
D0 = {"a1": "Yes, 11:00 AM and 4:30 PM are free tomorrow. Reply 1 or 2 to book.", "s1": "Tomorrow, 4:30 PM. Cleaning, 30 minutes. Reminder set for 9:00 AM.", "l1": "Priya, tooth pain, first visit. From Instagram.", "b1": "Consultation ₹300, cleaning ₹900. Total ₹1,200. Paid by UPI.", "e1": "Filed under Insurance. Hello, the treatment summary you asked for is attached.", "p1": "City Dental Supply, bill 1042. ₹7,800, due 15 January. Clinic supplies.", "n1": "18 patients seen. 7 new bookings. 3 check-up reminders sent."}
day = "".join(f'<li><time>{t}</time><div><h3>{h}</h3><p>{p}</p></div><div class="msg"><span>{l}</span><p data-d="{k}">{D0[k]}</p></div></li>' for t, h, p, l, k in DAY)

grid = "".join(f'<li><div class="screen" aria-hidden="true">{inert(SITES[k])}</div><p><b>{t}</b> {c}</p></li>' for k, t, c in [
    ("salon", "Salon.", "Prices up front, every service bookable."), ("coaching", "Coaching classes.", "The timetable is the homepage."),
    ("shop", "Handloom shop.", "The fabric does the selling."), ("clinic", "Dental clinic.", "Free slots on the first screen.")])

# the other two demos. Text marked data-b and data-o is filled per type of business in site.js
SHOW = '<fieldset class="types show-t"><legend class="vh">Choose an example</legend>' + "".join(
    f'<label><input type="radio" name="show" value="{k}"{" checked" if k == "wa" else ""}><span>{v}</span></label>'
    for k, v in [("wa", "WhatsApp reply"), ("bill", "Bill entry"), ("ok", "Approval")]) + "</fieldset>"

FLOW_BILL = """<div class="flow" data-show="bill" hidden>
<figure class="f-site"><figcaption><b>A bill arrives</b> <span>as a photo or PDF</span></figcaption><div class="browser desk"><div class="paper">
<div class="pa-h"><b data-b="from">City Dental Supply</b><span>Bill 1042</span></div><p>To: <span data-n>Your Business</span></p>
<table><tbody><tr><td data-b="i1">Gloves, 10 boxes</td><td data-b="a1">₹3,200</td></tr><tr><td data-b="i2">Composite kit</td><td data-b="a2">₹4,600</td></tr></tbody><tfoot><tr><td>Total</td><td data-b="total">₹7,800</td></tr></tfoot></table>
<p>Due 15 January</p></div><button class="btn" type="button" id="bill-go">Read this bill</button></div></figure>
<figure class="f-phone"><figcaption><b>It is read</b> <span>and the fields fill in</span></figcaption><div class="phone"><div class="ph-top"><b id="bill-s" role="status">Waiting for a bill</b></div>
<dl class="got" id="got"><div><dt>Supplier</dt><dd data-b="from">City Dental Supply</dd></div><div><dt>Bill number</dt><dd>1042</dd></div><div><dt>Total</dt><dd data-b="total">₹7,800</dd></div><div><dt>Due</dt><dd>15 January</dd></div><div><dt>Category</dt><dd data-b="cat">Clinic supplies</dd></div></dl></div></figure>
<figure class="f-rec"><figcaption><b>Your accounts sheet</b> <span>is up to date</span></figcaption><div class="rec"><ol class="rows" id="bill-r"><li><span>1041</span><div><b>Internet</b><i>₹1,180, paid</i></div></li><li><span>1040</span><div><b>Electricity</b><i>₹4,150, paid</i></div></li></ol><p class="rec-t">Nothing typed by hand</p></div></figure>
</div>"""

FLOW_OK = """<div class="flow" data-show="ok" hidden>
<figure class="f-site"><figcaption><b>Your team asks</b> <span>with a short form</span></figcaption><div class="browser desk"><div class="paper">
<div class="pa-h"><b>New request</b><span data-n>Your Business</span></div>
<dl class="req"><div><dt>From</dt><dd data-o="who">Neha, front desk</dd></div><div><dt>Request</dt><dd data-o="what">Leave, 2 days</dd></div><div><dt>Details</dt><dd data-o="why">Friday and Saturday. Ravi will cover.</dd></div></dl></div>
<button class="btn" type="button" id="ok-go">Send for approval</button></div></figure>
<figure class="f-phone"><figcaption><b>You decide</b> <span id="ok-h">on your phone</span></figcaption><div class="phone"><div class="ph-top"><b id="ok-s" role="status">No requests waiting</b></div>
<div class="ask-c" id="ok-c" hidden><p><b data-o="what">Leave, 2 days</b><span data-o="who">Neha, front desk</span><span data-o="why">Friday and Saturday. Ravi will cover.</span></p><div><button class="btn" type="button" data-v="Approved">Approve</button><button class="btn line" type="button" data-v="Declined">Decline</button></div></div></div></figure>
<figure class="f-rec"><figcaption><b>Your records</b> <span>show who decided</span></figcaption><div class="rec"><ol class="rows" id="ok-r"><li><span>Tue</span><div><b>Advance, ₹2,000</b><i>Approved by you</i></div></li><li><span>Mon</span><div><b>New printer, ₹9,500</b><i>Declined by you</i></div></li></ol><p class="rec-t">The team is told straight away</p></div></figure>
</div>"""

NOT_LISTED = """<div class="any"><h3>Not one of these? That&rsquo;s fine.</h3><p>These are only samples. If customers message you, book with you, order from you or ask for a price, we can build for you: restaurants, gyms, real estate, travel, repairs, events, consultants, wholesalers and more.</p><a class="btn" href="#contact">Tell us what you do</a></div>"""

HOME = f"""
<section class="hero"><div class="wrap">
<div class="hero-t"><h1>Websites, AI and automation for small businesses</h1>
<div><p class="lead">We build your website and automate the work behind it: messages, bookings, bills, data entry, approvals and reports. Everything is customised to your business.</p>
<p class="cta"><a class="btn" href="#contact">Get a fixed quote</a><a class="btn line" href="{TEL}">Call us</a><a class="tlink" href="#services">What we do</a></p></div></div>
</div></section>
<section class="demo-s"><div class="wrap"><div class="demo">
<div class="demo-bar">{namer("nm-hero")}</div>
{SHOW}
<div class="flow" data-show="wa">
<figure class="f-site"><figcaption><b>Your website</b> <span id="hint">Choose a time slot to try it</span></figcaption><div class="browser"><div class="addr" aria-hidden="true"><span id="addr">yourbusiness.in</span></div><div class="view" id="view">{frames}</div></div></figure>
<figure class="f-phone"><figcaption><b>Automatic reply</b> <span>here on WhatsApp</span></figcaption><div class="phone"><div class="ph-top"><b data-n>Your Business</b></div>
<div class="ph-chat" id="chat" role="log" aria-label="Sample automatic replies">{bubble("in", "Hello, are you open today?", "9:00")}{bubble("out", "Good morning. Yes, 10 to 2 and 4 to 8. Would you like to book a visit?", "9:00")}</div></div></figure>
<figure class="f-rec"><figcaption><b>Your records</b> <span>fill themselves in</span></figcaption><div class="rec"><ol id="rec"><li><span>9:00</span><div><b>Enquiry, opening hours</b><i>Answered</i></div></li><li><span>8:45</span><div><b>Reminders for today</b><i>Sent</i></div></li></ol><p class="rec-t"><b id="rec-n">2</b> handled today, <b>0</b> by you</p></div></figure>
</div>
{FLOW_BILL}
{FLOW_OK}
<p class="small">Working samples, not clients. These are three examples, not a fixed list. Yours is built around your business, your customers and the tools you already use.</p>
</div></div></section>

<section class="do" id="services"><div class="wrap">
<h2>What we do</h2>
<p class="lead">Every project is customised to what you and your customers need. The examples on this site show what is possible. They are not all we offer.</p>
<div class="do-grid">
<div><h3>Websites</h3><p>A site people trust, that says what you offer and makes it easy to reach you.</p>
<ul><li>Designed for your business, phone first</li><li>Domain, hosting and business email set up</li><li>Google search and Maps basics</li><li>WhatsApp, call and enquiry buttons</li></ul><a class="tlink" href="/websites.html">See website samples</a></div>
<div><h3>Automation</h3><p>Any task you repeat by hand, done for you in the background, in the tools you already use.</p>
<ul><li>Replies on WhatsApp and email</li><li>Bookings, reminders and follow-ups</li><li>Invoices, payment reminders and reports</li><li>Data entry, approvals and connecting your tools</li></ul><a class="tlink" href="/automation.html">See what can be automated</a></div>
<div id="ai"><h3>AI</h3><p>AI built into your website or your daily work, planned around your business. For example:</p>
<ul><li>Answering customer questions from your price list</li><li>Reading bills and forms</li><li>Drafting email replies</li><li>Summing up long documents</li></ul><a class="tlink" href="/ai.html">See how AI can help</a></div>
</div></div></section>

<section class="day" id="examples"><div class="wrap">
<div class="day-h"><h2>A working day at <span data-n>your business</span></h2>
<fieldset class="types"><legend class="vh">Type of business</legend>{"".join(f'<label><input type="radio" name="day-t" value="{k}"{" checked" if k == "clinic" else ""}><span>{v}</span></label>' for k, v in TYPES)}</fieldset></div>
<ol class="log">{day}</ol>
<p class="small">Sample messages. Yours are built around how you work, in your words and your language.</p>
</div></section>

<section class="looks"><div class="wrap">
<h2>Each website starts from the business, not from a template</h2>
<p class="lead">Four samples we designed to show the range. What your customers come for decides the layout.</p>
<ul class="looks-g">{grid}</ul>
<a class="tlink" href="/websites.html">See them at full size</a>
{NOT_LISTED}
</div></section>

<section class="packs" id="packages"><div class="wrap">
<h2>Packages</h2>
<div class="pk"><h3>Get online</h3><p>A website, domain, business email and your Google business listing.</p><p class="pk-k">One-time project</p></div>
<div class="pk"><h3>Automate</h3><p>We find where your time goes, build and test each workflow, and hand it over with support.</p><p class="pk-k">Per workflow</p></div>
<div class="pk"><h3>Grow</h3><p>Website and automation together, kept up to date and improved every month.</p><p class="pk-k">Monthly plan</p></div>
<p class="pk-n">Every project is quoted on its own. After a short call you get one fixed price in writing, and work starts only when you agree.</p>
</div></section>

<section class="who" id="about"><div class="wrap split">
<div><h2>You work with the person who builds it</h2>
<p class="lead">I spent over a decade building automation for large enterprises. Autevia brings that same discipline to small businesses, at a size and price that fits them.</p>
<p class="by"><img src="{ver('assets/ekansh-small.webp')}" width="72" height="72" loading="lazy" alt=""><span><b>Ekansh Jain</b>, founder<br><a href="/about.html">More about Autevia</a></span></p></div>
<ol class="steps"><li><b>Talk</b>A short call or WhatsApp chat about your business.</li><li><b>Written quote</b>Scope, delivery date and a fixed price.</li><li><b>First version</b>You see it working, and we refine it with you.</li><li><b>Launch and support</b>We stay on hand for updates, fixes and new ideas.</li></ol>
</div></section>
{faq(FAQ_HOME, "Common questions")}
"""

page("index.html", "Websites, AI &amp; Automation for Small Businesses | Autevia",
     "Autevia builds websites, AI and automation for small businesses in India: enquiries, bookings, bills, approvals and reports, customised to you. Fixed quotes.",
     ORG + [AUTO_SVC, WEB_SVC, AI_SVC, faq_ld(FAQ_HOME)], HOME, "home")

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
    ("Copying data between tools", "An order, form or bill comes in", "it is entered in your sheet, accounts and CRM together. No retyping."),
    ("Approvals", "A discount, leave request or payment needs a yes", "the right person gets it on their phone and the decision is recorded."),
]
jobs = "".join(f"""<li class="job"><input type="checkbox" id="j{i}" data-job="{n}"{" checked" if i < 2 else ""}><label for="j{i}"><b>{n}</b><span>{w}, <em>then</em> {t}</span></label>
<div class="mins"><input type="number" id="m{i}" min="5" max="240" step="5" value="{40 if i == 0 else 20}" inputmode="numeric" aria-label="Minutes a day spent on: {n}"><span>min a day</span></div></li>""" for i, (n, w, t) in enumerate(JOBS))
jobs += '''<li class="job"><input type="checkbox" id="jx" data-job="Something else"><div><label for="jx"><b>Something else</b></label><input class="other-job" id="jx-t" type="text" maxlength="80" placeholder="Describe the task in a few words" aria-label="Describe the other task"></div>
<div class="mins"><input type="number" id="mx" min="5" max="240" step="5" value="20" inputmode="numeric" aria-label="Minutes a day spent on the other task"><span>min a day</span></div></li>'''

FAQ_AUTO = [
    ("What can you automate for my business?", "Almost any task that repeats. Common ones are replies on WhatsApp and email, bookings and reminders, lead capture, follow-ups, invoices and payment reminders, data entry between tools, approvals, daily reports and team alerts. If yours is not on the list, describe it and we will tell you honestly whether it can be automated."),
    ("Which tools does the automation connect to?", "WhatsApp, Gmail, Google Sheets, Instagram, Razorpay, Shopify, Zoho and most other tools small businesses already use in India."),
    ("How much does business automation cost?", "Every automation gets a fixed quote after a short call, based on what you need and how many workflows you want set up. You know the full price before any work starts."),
    ("Do I need to know how to code?", "No. Autevia sets up and tests every workflow for you, and shows you how to make simple changes yourself afterwards."),
]
AUTO = f"""
<section class="hero sub"><div class="wrap hero-t">
<h1>We automate the work you repeat every day</h1>
<p class="lead">AI and automation for small businesses in India, from replies and invoices to data entry, documents and approvals, using the tools you already have. Tick what you do by hand and see what it adds up to.</p></div></section>
<section class="jobs"><div class="wrap jobs-grid">
<ul>{jobs}</ul>
<aside class="sum" aria-live="polite"><p class="sum-h">By hand, every month</p><p class="sum-n"><b id="sum-h">0</b> hours</p><p id="sum-t">Tick the jobs you do yourself. Change the minutes to match your day.</p><a class="btn" id="sum-a" href="{WA}?text=Hi%20Autevia%2C%20I%20would%20like%20to%20automate%20some%20daily%20work.">Send this list on WhatsApp</a><small>We ticked two to start you off. Counted over 26 working days.</small></aside>
</div></section>
<section class="any-s"><div class="wrap"><div class="any"><h3>Your work is not on the list?</h3><p>These are examples, not all we offer. Every automation is customised to your business, your customers and the way you work.</p><a class="btn" href="#contact">Tell us what you need</a></div></div></section>
<section class="tools"><div class="wrap split"><h2>It works with what you already have</h2><p class="big">WhatsApp, Gmail, Google Sheets, Instagram, Razorpay, Shopify, Zoho, and most other tools a small business in India runs on.</p></div></section>
<section class="who"><div class="wrap split"><h2>How a project runs</h2>
<ol class="steps"><li><b>Short call</b>We talk about your business and what eats up your time.</li><li><b>Fixed quote</b>You get the price and a delivery date before any work starts.</li><li><b>Build and test</b>Each workflow is tested against your real tools before it is switched on.</li><li><b>Handover</b>We show you how to make simple changes, and stay on WhatsApp for support.</li></ol></div></section>
{faq(FAQ_AUTO, "Common questions")}
"""
page("automation.html", "AI &amp; Business Automation for Small Businesses | Autevia",
     "AI and business automation for small businesses in India: replies, bookings, bills, data entry, approvals and reports, customised to you. Fixed quote.",
     ORG + [AUTO_SVC, crumbs("Business automation", "automation.html"), faq_ld(FAQ_AUTO)], AUTO, "p-auto")

# -------------------------------------------------------------- websites
SHOWN = [
    ("clinic", "Dental clinic", "People open a clinic&rsquo;s site to ask one thing: when can I come? Free slots are on the first screen, with timings and parking right below."),
    ("salon", "Salon", "Calm first, then the price list. Nobody has to call to ask what a hair spa costs, and every line can be booked."),
    ("coaching", "Coaching classes", "Parents compare timings before anything else, so the week&rsquo;s timetable is the homepage. Any class can be tried once."),
    ("shop", "Handloom shop", "The fabric is the reason to buy, so it fills the page, with the price per metre underneath."),
]
shown = "".join(f"""<section class="show"><div class="wrap"><div class="sh-t"><h2>{t}</h2><p>{d}</p></div>
<div class="pair" aria-hidden="true"><div class="screen lg">{inert(SITES[k])}</div><div class="screen sm">{inert(SITES[k])}</div></div></div></section>""" for k, t, d in SHOWN)
FAQ_WEB = [
    ("What's included in a website?", "Mobile-first design in your brand, a domain, hosting and a business email address, WhatsApp, call and enquiry buttons, and the basics for Google search and Google Maps."),
    ("Can you work with my existing website?", "Yes. Autevia can improve a website you already have, or build a new one and connect it to the automation you need."),
    ("How much does a website cost?", "Every website gets a fixed quote after a short call, based on the number of pages and features you need. You know the full price before any work starts."),
    ("How long does a website take to build?", "It depends on scope. Your quote includes a delivery date."),
]
WEB = f"""
<section class="hero sub"><div class="wrap hero-t"><h1>Website design for small businesses, made from scratch</h1>
<div><p class="lead">Below are four samples for four kinds of business in India. Add your name and it appears on all of them.</p>{namer("nm-web", False)}</div></div></section>
{shown}
<section class="any-s"><div class="wrap">{NOT_LISTED}</div></section>
<section class="tools"><div class="wrap split"><h2>What you get</h2>
<dl class="incl"><div><dt>A design that is only yours</dt><dd>Made for phones first, in your colours and your way of talking.</dd></div><div><dt>Domain, hosting and email</dt><dd>Set up for you, including an address like you@yourbusiness.in.</dd></div><div><dt>Found on Google and Maps</dt><dd>Pages built so Google can read them, and your business listing set up where you are eligible.</dd></div><div><dt>One tap to reach you</dt><dd>WhatsApp, call and enquiry buttons on every page.</dd></div></dl></div></section>
<section class="who"><div class="wrap split"><h2>How a project runs</h2>
<ol class="steps"><li><b>Short call</b>Your business, your pages, your goals.</li><li><b>Fixed quote</b>The price and a delivery date, before any design starts.</li><li><b>Design and build</b>You talk directly to the person building it, on WhatsApp or email.</li><li><b>Launch</b>Domain, hosting and email go live, with WhatsApp support afterwards.</li></ol></div></section>
{faq(FAQ_WEB, "Common questions")}
"""
page("websites.html", "Website Design for Small Businesses in India | Autevia",
     "Mobile-first website design for small businesses in India, with domain, hosting, business email and Google basics set up. Fixed quote before work starts.",
     ORG + [WEB_SVC, crumbs("Websites", "websites.html"), faq_ld(FAQ_WEB)], WEB, "p-web")

# -------------------------------------------------------------------- ai
PRICES = [("cut", "Haircut", "45 min", "₹450"), ("spa", "Hair spa", "60 min", "₹900"), ("col", "Colour", "2 hours", "₹2,200"), ("bri", "Bridal trial", "90 min", "₹1,500")]
prices = "".join(f'<tr data-row="{k}"><td>{n}</td><td>{t}</td><td>{p}</td></tr>' for k, n, t, p in PRICES)
ASKS = [
    ("spa", "How much is a hair spa?", "A hair spa is ₹900 and takes 60 minutes."),
    ("cut col", "Haircut and colour together?", "A haircut is ₹450 and colour is ₹2,200, so ₹2,650 for both. Please keep about 2 hours 45 minutes."),
    ("hrs", "Are you open on Sunday?", "Yes, we are open every day from 10 AM to 9 PM."),
    ("", "Do you do make-up at home?", "That is not on our list, so I have passed your question to the team. They will reply to you here."),
]
asks = "".join(f'<button type="button" data-rows="{r}" data-a="{a}">{q}</button>' for r, q, a in ASKS)


def ex(title, text, in_l, in_h, out_l, out_h):
    return f"""<li class="ex"><div><h3>{title}</h3><p>{text}</p></div><div class="ex-p"><span>{in_l}</span>{in_h}</div><div class="ex-p out"><span>{out_l}</span>{out_h}</div></li>"""


EXAMPLES = ex("Reading bills and forms", "A photo or PDF is read and the details go where you need them. Anything unclear is marked for you to check.",
              "Photo of a bill", "<p>City Dental Supply, bill 1042. Gloves ₹3,200, composite kit ₹4,600. Total ₹7,800. Pay by 15 January.</p>",
              "Row in your sheet", "<dl><div><dt>Supplier</dt><dd>City Dental Supply</dd></div><div><dt>Total</dt><dd>₹7,800</dd></div><div><dt>Due</dt><dd>15 January</dd></div></dl>")
EXAMPLES += ex("Drafting email replies", "The email is read and a reply is written from your own information. You check it, change what you like and send it.",
               "Email from a customer", "<p>Hi, do you have the Class 11 Physics timings and fees? My son would like to try one class first.</p>",
               "Draft, ready for you", "<p>Hello, Class 11 Physics is on Tuesday, Thursday and Saturday at 6:30 AM. The fee is ₹2,500 a month, and the first class is free. Shall I keep a seat for Tuesday?</p>")
EXAMPLES += ex("Summing up long documents", "Agreements, reports and long message threads become a few lines, so you know what to look at first.",
               "Shop rent agreement", "<p>14 pages, with rent terms on page 2, notice on page 6 and repairs on page 9.</p>",
               "Summary", "<ul><li>Rent goes up 5% every April.</li><li>Either side gives 3 months&rsquo; notice.</li><li>Repairs above ₹5,000 are the owner&rsquo;s. See page 9.</li></ul>")

CONTROL = [
    ("You choose what needs approval", "Some replies can go out alone. Others can wait for your yes. We agree on this before anything is switched on."),
    ("It works from your information", "Your prices, timings and policies are the source. When the answer is not there, the question goes to you."),
    ("You know where your data goes", "Before we build, we tell you which AI service is used and what information it sees."),
    ("Tested on your real work", "We try it on your own questions and documents, and show you the results, before your customers see it."),
]
FAQ_AI = [
    ("What can AI do for my business?", "It helps with work that needs reading or writing. Common examples are answering customer questions from your price list, reading bills and forms, drafting email replies and summing up long documents. These are only examples. Tell us what takes up your time, and we will tell you honestly whether AI can help."),
    ("What is the difference between AI and automation?", "Automation follows fixed steps, such as sending a reminder the day before a booking. AI handles things that are different each time, such as a question in a customer's own words. Many projects use both. If simple automation is enough, we will say so."),
    ("Can AI make mistakes?", "Yes, it can. That is why we test it on your real work, keep it to your own information, and let you choose what waits for your approval."),
    ("Does it work in Hindi and other languages?", "AI can read and write Hindi, English and a mix of both. For other Indian languages, we test with your own examples first."),
    ("How much does it cost?", "Every project gets a fixed quote after a short call. If the AI service you use has its own running cost, the quote says so before any work starts."),
]
AI = f"""
<section class="hero sub"><div class="wrap hero-t"><h1>AI for the work that needs reading and writing</h1>
<div><p class="lead">AI for small businesses in India, built into your website or your daily work. It takes the first pass, and you stay in charge.</p><p class="cta"><a class="btn" href="#contact">Get a fixed quote</a><a class="tlink" href="#more">See more examples</a></p></div></div></section>
<section class="qa-s"><div class="wrap"><h2>Answers from your own price list</h2>
<p class="lead">Choose a question a customer might ask, and see where the answer comes from.</p>
<div class="qa"><div class="qa-l"><p class="qa-h"><b>Your price list</b> <span>a sample salon</span></p><table><tbody>{prices}<tr data-row="hrs"><td>Open</td><td>Every day</td><td>10 AM to 9 PM</td></tr></tbody></table></div>
<div class="qa-c"><div class="qa-log" id="qa" role="log" aria-label="Sample answers">{bubble("in", ASKS[0][1])}{bubble("out", ASKS[0][2])}</div>
<div class="qa-b" id="qa-b">{asks}</div></div></div>
<p class="small">A sample with set questions. Yours would answer in your customers&rsquo; own words, on your website, WhatsApp or email.</p></div></section>
<section class="exs" id="more"><div class="wrap"><h2>Three more examples</h2><ul>{EXAMPLES}</ul>
<div class="any"><h3>These are only examples</h3><p>What AI does for you depends on your business, your customers and the way you work. We plan it with you after a short call.</p><a class="btn" href="#contact">Tell us what you need</a></div></div></section>
<section class="tools"><div class="wrap split"><h2>You stay in charge</h2><dl class="incl">{"".join(f"<div><dt>{h}</dt><dd>{t}</dd></div>" for h, t in CONTROL)}</dl></div></section>
<section class="who"><div class="wrap split"><h2>How a project runs</h2>
<ol class="steps"><li><b>Short call</b>We talk about your work and where AI would help, if at all.</li><li><b>Fixed quote</b>You get the price and a delivery date before any work starts.</li><li><b>Build and test</b>You see it work on your own questions and documents.</li><li><b>Handover</b>We show you how to use it and stay on hand for changes.</li></ol></div></section>
{faq(FAQ_AI, "Common questions")}
"""
page("ai.html", "AI for Small Businesses in India | Autevia",
     "AI for small businesses in India: answer customer questions, read bills and forms, draft email replies and sum up documents. Planned around you, fixed quote.",
     ORG + [AI_SVC, crumbs("AI", "ai.html"), faq_ld(FAQ_AI)], AI, "p-ai")

# ----------------------------------------------------------------- about
RULES = [
    ("One fixed price", "You know the full price before any work starts. It is one figure, in writing."),
    ("A date you can plan around", "The delivery date comes with the quote."),
    ("Direct contact", "You deal with me, on WhatsApp or email, from the first call to after launch."),
    ("You stay in control", "I show you how to make simple changes yourself, so you are not waiting on me."),
]
ABOUT = f"""
<section class="hero sub ab"><div class="wrap ab-g"><div><h1>Large-company automation, sized for a small business</h1>
<p class="lead">I&rsquo;m Ekansh Jain. I spent over a decade building automation for large enterprises. I started Autevia to do the same careful work for small businesses in India.</p><p class="cta"><a class="btn" href="#contact">Message me</a><a class="btn line" href="{TEL}">Call me</a></p></div>
<figure class="me"><img src="{ver('assets/ekansh.webp')}" width="480" height="560" alt="Ekansh Jain, founder of Autevia"><figcaption><span><b>Ekansh Jain</b> Founder</span><a href="{LINKEDIN}" rel="me">LinkedIn</a></figcaption></figure></div></section>
<section class="why"><div class="wrap split"><h2>Why Autevia exists</h2><div class="prose"><p>In a large company, software answers the first message, books the slot, sends the bill and adds up the day. People stopped doing most of that by hand years ago.</p><p>A clinic, a salon or a shop has exactly the same jobs, and usually one person doing all of them: reception, appointments, accounts, follow-up and reports.</p><p>That is the gap Autevia works in. A website at the front, automation at the back, built with the same discipline and priced for the size of the business.</p><p><a href="/websites.html">See the websites</a> or <a href="/automation.html">see what can be automated</a>.</p></div></div></section>
<section class="rules"><div class="wrap split"><h2>How I work with you</h2><dl class="incl">{"".join(f"<div><dt>{h}</dt><dd>{t}</dd></div>" for h, t in RULES)}</dl></div></section>
"""
page("about.html", "About Us | Autevia, by Ekansh Jain",
     "Autevia is run by Ekansh Jain, who spent over a decade building automation for large enterprises and now builds it for small businesses in India.",
     ORG + [{"@type": "AboutPage", "@id": URL + "about.html", "url": URL + "about.html", "name": "About Autevia", "about": {"@id": URL + "#organization"}, "mainEntity": {"@id": URL + "#founder"}}, crumbs("About Us", "about.html")], ABOUT, "p-about")

# --------------------------------------------------------------- privacy
PRIVACY = """
<section class="hero sub"><div class="wrap hero-t"><h1>Privacy</h1><p class="lead">This website does not track you. Here is exactly what happens with your information. Last updated 24 December 2026.</p></div></section>
<section class="why"><div class="wrap split"><h2>On this website</h2><div class="prose"><p>There are no cookies, no advertising and no analytics on autevia.in.</p><p>If you type a business name into the demo, it is saved only in your own browser, so it is still there on the next page. It is not sent to us. Clearing your browser data removes it.</p><p>The contact form does not send anything by itself. It opens WhatsApp or your own email app with your message filled in, and nothing reaches us until you press send there.</p><p>The site is hosted on GitHub Pages. Like any web host, GitHub may record technical details such as your IP address to run and protect its service.</p></div></div></section>
<section class="why"><div class="wrap split"><h2>When you contact us</h2><div class="prose"><p>If you call, message us on WhatsApp or email us, we receive your number or address and whatever you tell us. We use it to reply to you and to prepare your quote.</p><p>WhatsApp and your email provider handle those messages under their own privacy policies.</p><p>To see, correct or delete what we hold about you, write to <a href="mailto:hello@autevia.in">hello@autevia.in</a>.</p></div></div></section>
"""
page("privacy.html", "Privacy | Autevia", "How autevia.in handles your information: no cookies, no tracking, and nothing sent to us until you choose to message us.",
     ORG + [crumbs("Privacy", "privacy.html")], PRIVACY, "p-privacy")

page("404.html", "Page not found | Autevia", "This page does not exist on autevia.in.", ORG,
     '<section class="hero sub"><div class="wrap hero-t"><h1>Page not found</h1><p class="lead">There is no page at this address. Go to the <a href="/">homepage</a>.</p></div></section>', "p-404", index=False)
