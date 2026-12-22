"""The four sample websites. Each is real HTML that takes the visitor's shop name.

data-n   = element whose text is the shop name
data-ask = tapping it sends this message to the phone in the hero
data-rep = the automatic reply
data-log = what gets written in the register
"""


def _jar(body, fill, lid="#C8281A", bits=""):
    return f"""<svg viewBox="0 0 120 160" aria-hidden="true"><ellipse cx="60" cy="152" rx="46" ry="6" fill="#7A3B00" opacity=".22"/><path d="M22 44c-8 6-10 14-10 24v66c0 10 6 16 16 16h64c10 0 16-6 16-16V68c0-10-2-18-10-24z" fill="#FFF6DC"/><path d="M12 74v60c0 10 6 16 16 16h64c10 0 16-6 16-16V74c-16 6-32-5-48 0s-34 5-48 0z" fill="{fill}"/>{bits}<path d="M20 60c-2 4-2 8-2 14v54" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".55"/><path d="M26 30h68l4 16H22z" fill="{lid}"/><path d="M30 14c10-7 50-7 60 0l6 18H24z" fill="{lid}"/><path d="M24 32h72" stroke="#FFD23F" stroke-width="4"/><rect x="28" y="88" width="64" height="40" fill="#FFF6DC"/><rect x="31.500" y="91.500" width="57" height="33" fill="none" stroke="{lid}" stroke-width="1.500"/><text x="60" y="113" text-anchor="middle" font-family="Shrikhand,serif" font-size="15" fill="{lid}">{body}</text></svg>"""


_mango = '<path d="M34 78l14 10-12 4zM74 82l16-4-6 12zM88 132l12-6-2 14zM22 134l12-4 4 12z" fill="#8A4B00" opacity=".5"/>'
_lemon = '<circle cx="24" cy="92" r="8" fill="#FFF3A6"/><circle cx="98" cy="88" r="9" fill="#FFF3A6"/><circle cx="50" cy="139" r="8" fill="#FFF3A6"/><circle cx="98" cy="136" r="7" fill="#FFF3A6"/>'
_chilli = '<path d="M20 88c8-4 12 6 6 12M96 84c10 4 6 14 0 16M40 136c8 8 20 6 24-2M84 138c8 4 14-2 14-8" stroke="#1F7A3D" stroke-width="6" stroke-linecap="round" fill="none"/>'
_garlic = '<path d="M20 96c0-10 12-10 12 0s-12 8-12 0zM92 90c0-10 12-10 12 0s-12 8-12 0zM52 142c0-9 14-9 14 0s-14 7-14 0z" fill="#FFF6DC"/>'


def _jarbtn(name, price, svg):
    return f"""<button type="button" class="jar" data-ask="1 jar of {name.lower()} pickle, please" data-rep="Added: {name.lower()} pickle, {price}. Send your address and the payment link comes right here." data-log="Order: {name.lower()} pickle, {price}">{svg}<b>{name}</b><span>{price}</span></button>"""


SHOP = f"""<div class="ms ms-shop"><div class="ms-in">
<div class="ms-top"><b data-n>Your name here</b><span class="ms-nav">Pickles&emsp;Masala&emsp;Papad</span><span class="ms-cta">Cart (0)</span></div>
<div class="ms-h">Pickles that take<br>their own sweet time.</div>
<div class="shelf">{_jarbtn("Mango", "₹220", _jar("Aam", "#E8890C", bits=_mango))}{_jarbtn("Lemon", "₹180", _jar("Nimbu", "#E9C21A", "#1F7A3D", _lemon))}{_jarbtn("Chilli", "₹200", _jar("Mirchi", "#D9421E", "#1F7A3D", _chilli))}{_jarbtn("Garlic", "₹240", _jar("Lahsun", "#B5521B", bits=_garlic))}</div>
<div class="ms-foot"><span>Sun-dried 21 days. Packed the day you order.</span><span>Delivery across India</span></div>
</div></div>"""


def _slot(t, off=False):
    if off:
        return f'<span class="slot off">{t}</span>'
    return f'<button type="button" class="slot" data-ask="Can I come tomorrow at {t}?" data-rep="Done. You are booked for {t} tomorrow. A reminder will come in the morning." data-log="Booking: tomorrow, {t}">{t}</button>'


CLINIC = f"""<div class="ms ms-clinic"><div class="ms-in">
<div class="ms-top"><b data-n>Your name here</b><span class="ms-nav">Treatments&emsp;Doctors&emsp;Find us</span><span class="ms-cta">Call the clinic</span></div>
<div class="cl-grid"><div><div class="ms-h">Lean back.<br>Open wide.<br>That&rsquo;s the hard part&nbsp;done.</div>
<div class="cl-sub">Free tomorrow</div><div class="slots">{_slot("10:00 AM", True)}{_slot("10:30 AM")}{_slot("11:30 AM")}{_slot("12:00 PM", True)}{_slot("4:30 PM")}{_slot("5:15 PM")}</div></div>
<svg class="smile" viewBox="0 0 400 400" aria-hidden="true"><circle cx="200" cy="200" r="196" fill="#FFC9BD"/><path d="M52 176c40-26 90-18 148 4 58-22 108-30 148-4-8 92-68 152-148 152S60 268 52 176z" fill="#E2553F"/><path d="M76 184c40-16 80-8 124 10 44-18 84-26 124-10-14 76-62 116-124 116S90 260 76 184z" fill="#7C1524"/><path d="M80 184c40-14 78-6 120 11 42-17 80-25 120-11-2 14-6 26-10 36-34-10-72-8-110 4-38-12-76-14-110-4-4-10-8-22-10-36z" fill="#fff"/><path d="M116 180v36M156 184v36M200 195v28M244 184v36M284 180v36" stroke="#CBDCF3" stroke-width="3"/><path d="M130 280c40-30 100-30 140 0-40 26-100 26-140 0z" fill="#F58C7C"/><path d="M318 74l6 18 18 6-18 6-6 18-6-18-18-6 18-6z" fill="#fff"/></svg></div>
<div class="ms-foot"><span>Mon to Sat, 10 to 2 and 4 to 8</span><span>Ground floor, parking outside</span></div>
</div></div>"""


def _svc(n, m, p):
    return f'<button type="button" class="svc" data-ask="Can I get a {n.lower()} today?" data-rep="Yes. 3:00 PM and 6:30 PM are open for a {n.lower()}. Reply 1 or 2 to book." data-log="Enquiry: {n.lower()}, today"><b>{n}</b><i>{m}</i><span>{p}</span></button>'


SALON = f"""<div class="ms ms-salon"><div class="ms-in">
<svg class="hair" viewBox="0 0 600 700" preserveAspectRatio="xMaxYMid slice" aria-hidden="true"><g fill="none" stroke-linecap="round"><path d="M620-20C420 60 520 230 400 340S300 600 420 740" stroke="#6E2338" stroke-width="110"/><path d="M640 20C470 110 580 260 460 380S380 620 480 740" stroke="#A33B3B" stroke-width="62"/><path d="M590-30C390 60 480 220 360 330S250 590 370 740" stroke="#D96C3F" stroke-width="26"/><path d="M640-30C440 70 540 230 420 345S320 600 440 740" stroke="#F2A65A" stroke-width="12"/><path d="M660 30C490 120 600 270 480 390S400 630 500 740" stroke="#F7C98B" stroke-width="6"/><path d="M560-30C360 50 440 220 325 325S215 590 335 740" stroke="#8E2F3C" stroke-width="16"/><path d="M690 40C530 130 640 280 520 400S440 640 545 740" stroke="#D96C3F" stroke-width="20"/><path d="M540-30C340 50 415 215 300 318S190 585 310 740" stroke="#F2A65A" stroke-width="4"/></g></svg>
<div class="ms-top"><b data-n>Your name here</b><span class="ms-nav">Services&emsp;Bridal&emsp;Gallery</span><span class="ms-cta">Book a chair</span></div>
<div class="ms-h">Come in tired.<br>Leave with<br>good hair.</div>
<div class="svcs">{_svc("Haircut", "45 min", "₹450")}{_svc("Hair spa", "60 min", "₹900")}{_svc("Colour", "2 hours", "₹2,200")}{_svc("Bridal trial", "90 min", "₹1,500")}</div>
</div></div>"""


def _batch(c, d, t, s):
    return f'<button type="button" class="batch" data-ask="Is there a seat in {c}?" data-rep="Yes. You can sit in on one class free before joining. Shall I save you a seat for {dict(Mon="Monday",Tue="Tuesday")[d[:3]]} at {t}?" data-log="Trial class: {c}"><b>{c}</b><i>{d}</i><i>{t}</i><span>{s}</span></button>'


COACHING = f"""<div class="ms ms-coach"><div class="ms-in">
<div class="ms-top"><b data-n>Your name here</b><span class="ms-nav">Batches&emsp;Teachers&emsp;Results</span><span class="ms-cta">Free trial class</span></div>
<div class="ms-h">Small batches.<br><span class="circ">Silly doubts<svg viewBox="0 0 300 90" preserveAspectRatio="none" aria-hidden="true"><path d="M150 8C60 4 8 22 8 46s60 38 146 36 140-20 138-42S220 2 120 12" fill="none" stroke="#D92B2B" stroke-width="4" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg></span> welcome.</div>
<div class="batches">{_batch("Class 10 Maths", "Mon, Wed, Fri", "5:00 PM", "4 seats left")}{_batch("Class 11 Physics", "Tue, Thu, Sat", "6:30 AM", "7 seats left")}{_batch("Class 12 Chemistry", "Mon, Wed, Fri", "6:30 PM", "2 seats left")}</div>
<svg class="sums" viewBox="0 0 260 300" aria-hidden="true"><g fill="none" stroke="#1D3E9E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M30 250V40M30 250h210"/><path d="M30 250C90 250 100 70 150 70s50 140 86 170" stroke="#D92B2B" stroke-width="4"/><path d="M150 70v180" stroke-dasharray="4 8"/><path d="M22 52l8-12 8 12M228 242l12 8-12 8"/></g><g font-family="Anek Latin,sans-serif" font-size="22" fill="#1D3E9E" font-style="italic"><text x="158" y="60">v = 0 here</text><text x="6" y="34">y</text><text x="244" y="272">t</text></g></svg>
</div></div>"""

SITES = {"shop": SHOP, "clinic": CLINIC, "salon": SALON, "coaching": COACHING}


def inert(html):
    """Display-only copy: buttons become spans so nothing is focusable."""
    import re
    html = re.sub(r'<button type="button"', "<span", html).replace("</button>", "</span>")
    return re.sub(r' data-(ask|rep|log)="[^"]*"', "", html)
