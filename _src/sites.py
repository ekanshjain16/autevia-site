"""The four sample websites. Each is real HTML that takes the visitor's business name.

data-n   = element whose text is the business name
data-ask = tapping it sends this message to the phone in the demo
data-rep = the automatic reply
data-rec = what is added to the records, as "what|status"
"""
import random
import re


def top(links, cta):
    return f'<div class="ms-top"><b data-n>Your Business</b><span class="ms-nav">{"".join(f"<span>{l}</span>" for l in links)}</span><span class="ms-cta">{cta}</span></div>'


def btn(cls, ask, rep, rec, inner):
    return f'<button type="button" class="{cls}" data-ask="{ask}" data-rep="{rep}" data-rec="{rec}">{inner}</button>'


# ---- clinic
def _slot(t, off=False):
    if off:
        return f'<span class="slot off">{t}</span>'
    return btn("slot", f"Can I come tomorrow at {t}?", f"Your visit is booked for tomorrow, {t}. We will send a reminder in the morning.", f"Visit, tomorrow {t}|Booked", t)


CLINIC = f"""<div class="ms ms-clinic"><div class="ms-in">{top(["Treatments", "Doctors", "Contact"], "Call")}
<div class="cl"><div><p class="ms-h">Dental care, on time.</p><p class="ms-p">Check-ups, root canals, braces and implants. If you are in pain, call and we will see you today.</p></div>
<div class="book"><p><b>Book a visit</b><span>Tomorrow</span></p><div class="slots">{_slot("10:00 AM", True)}{_slot("10:30 AM")}{_slot("11:30 AM")}{_slot("12:00 PM")}{_slot("4:30 PM")}{_slot("5:15 PM", True)}</div></div></div>
<div class="facts"><p><b>Timings</b>Mon to Sat, 10 to 2 and 4 to 8</p><p><b>First visit</b>Bring old X-rays if you have them</p><p><b>Parking</b>Free, behind the building</p></div>
</div></div>"""


# ---- salon
def _hair():
    r = random.Random(4)
    out = []
    for i in range(64):
        x = 60 + i * 5.2
        j = r.uniform(-9, 9)
        c = ["#5B3A2E", "#7B5140", "#9A6B54", "#B98C72", "#3F2720"][r.randrange(5)]
        out.append(f'<path d="M{x + 110 + j:.0f}-10C{x - 60 + j:.0f} 150 {x + 150:.0f} 290 {x + 20 + j:.0f} 420S{x - 70:.0f} 640 {x + 60 + j * 2:.0f} 720" stroke="{c}" stroke-width="{r.uniform(.8, 2.6):.1f}" opacity="{r.uniform(.55, 1):.2f}"/>')
    return "".join(out)


def _svc(n, m, p):
    return btn("svc", f"Can I get a {n.lower()} today?", f"Yes. 3:00 PM and 6:30 PM are open for a {n.lower()}. Reply 1 or 2 to book.", f"{n}, today|Slot offered", f"<b>{n}</b><i>{m}</i><span>{p}</span>")


SALON = f"""<div class="ms ms-salon"><div class="ms-in"><svg class="hair" viewBox="0 0 440 700" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="none">{_hair()}</g></svg>{top(["Services", "Bridal", "Visit"], "Book")}
<div class="sa"><p class="ms-h">Hair that behaves long after you leave.</p><div class="svcs">{_svc("Haircut", "45 min", "₹450")}{_svc("Hair spa", "60 min", "₹900")}{_svc("Colour", "2 hours", "₹2,200")}{_svc("Bridal trial", "90 min", "₹1,500")}</div></div>
</div></div>"""


# ---- coaching
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
ROWS = [("Class 10 Maths", "5:00", "PM", (0, 2, 4)), ("Class 11 Physics", "6:30", "AM", (1, 3, 5)), ("Class 12 Chemistry", "6:30", "PM", (0, 2, 4))]


def _cell(c, t, ap, d):
    full = dict(Mon="Monday", Tue="Tuesday", Wed="Wednesday", Thu="Thursday", Fri="Friday", Sat="Saturday")[d]
    return btn("cell", f"Is there a seat in {c}?", f"Yes. The first class is free. I have kept a seat for {full}, {t} {ap}.", f"{c}, {d} {t}|Trial seat", f"{t}<small>{ap}</small>")


COACHING = f"""<div class="ms ms-coach"><div class="ms-in">{top(["Batches", "Teachers", "Fees"], "Free trial class")}
<div class="co"><p class="ms-h">Twelve students to a batch. Every doubt answered.</p><p class="ms-p">Maths, Physics and Chemistry for Classes 10 to 12.</p></div>
<div class="tt"><span class="hd"></span>{"".join(f'<span class="hd">{d}</span>' for d in DAYS)}{"".join(f'<b>{c}</b>' + "".join(_cell(c, t, ap, d) if i in on else '<span class="cell none"></span>' for i, d in enumerate(DAYS)) for c, t, ap, on in ROWS)}</div>
<p class="tt-note">Pick a class to sit in on. The first one is free.</p>
</div></div>"""

# ---- shop: handloom fabric, drawn as weaves
PAT = {
    "ind": '<rect width="200" height="240" fill="#22365C"/><g stroke="#C9D3E4" stroke-width="1.2">' + "".join(f'<path d="M{x} 0v240"/>' for x in (12, 16, 40, 68, 72, 96, 124, 128, 152, 180, 184)) + "</g>",
    "mad": '<rect width="200" height="240" fill="#EFE3D6"/><g fill="#9C3B2C" opacity=".62">' + "".join(f'<rect x="{x}" width="16" height="240"/>' for x in range(12, 200, 40)) + "".join(f'<rect y="{y}" width="200" height="16"/>' for y in range(8, 240, 40)) + "</g>",
    "nat": '<rect width="200" height="240" fill="#E9E4D8"/><g stroke="#C7BDA6" stroke-width="1">' + "".join(f'<path d="M0 {y}h200"/>' for y in range(4, 240, 7)) + "</g>" + '<rect y="196" width="200" height="22" fill="#B08A3C"/><rect y="188" width="200" height="3" fill="#B08A3C"/>',
    "grn": '<rect width="200" height="240" fill="#40564A"/><g fill="#DCE3D2">' + "".join(f'<path d="M{x + (12 if (y // 24) % 2 else 0)} {y - 4}l4 4-4 4-4-4z"/>' for y in range(12, 240, 24) for x in range(12, 210, 24)) + "</g>",
}


def _cloth(name, kind, price, pat):
    return btn("cloth", f"Do you have the {name.lower()} in stock?", f"Yes, {name.lower()} is in stock at {price} a metre. How many metres shall I keep aside?", f"{name}, {price}/m|Enquiry", f'<svg viewBox="0 0 200 240" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{PAT[pat]}</svg><b>{name}</b><span>{kind}</span><span>{price} a metre</span>')


SHOP = f"""<div class="ms ms-shop"><div class="ms-in">{top(["Fabric", "Saris", "Our weavers"], "Order")}
<div class="sh"><p class="ms-h">Handloom cotton, by the metre.</p><p class="ms-p">Woven in small lots. Order one metre or a hundred.</p></div>
<div class="cloths">{_cloth("Indigo stripe", "Cotton", "₹480", "ind")}{_cloth("Madder check", "Cotton", "₹520", "mad")}{_cloth("Gold border", "Cotton silk", "₹890", "nat")}{_cloth("Forest buti", "Cotton", "₹560", "grn")}</div>
</div></div>"""


# ---- any other business: {k} is replaced by what the visitor types
def _need(title, note, ask, rep, rec):
    return btn("need", ask, rep, rec, f"<b>{title}</b><i>{note}</i>")


OTHER = f"""<div class="ms ms-other"><div class="ms-in">{top(["Services", "Our work", "About"], "Contact")}
<div class="ot"><div><p class="ms-h" data-k>Your service here</p><p class="ms-p">Tell us what you need. You will hear back right away, at any hour.</p></div>
<div class="needs"><p>How can we help?</p>{_need("Get a price", "Tell us what you need", "Hello, I need a price for {k}.", "Thank you for asking about {k}. Please share your area and what you need, and the estimate comes here today.", "Price enquiry|Details asked")}{_need("Book a call", "Pick a time that suits you", "Can someone call me about {k}?", "Of course. 11:30 AM or 5:00 PM tomorrow? Reply 1 or 2 and we will call you.", "Call back, tomorrow|Slot offered")}{_need("Plan a visit", "Address and timings", "Can I visit you this week?", "Yes, any day from 10 AM to 7 PM. Here is the location. Which day shall I note down?", "Visit this week|Location sent")}</div></div>
</div></div>"""

SITES = {"other": OTHER, "clinic": CLINIC, "salon": SALON, "coaching": COACHING, "shop": SHOP}


def inert(html):
    """Display-only copy: buttons become spans so nothing is focusable."""
    html = re.sub(r'<button type="button"', "<span", html).replace("</button>", "</span>")
    return re.sub(r' data-(ask|rep|rec)="[^"]*"', "", html)
