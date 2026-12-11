"""Generates the Aldermere concept site (fictional clinic) into ../concepts/aldermere/.
Run: python3 _tools/gen_aldermere.py   (no dependencies)"""
import os
OUT=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','concepts','aldermere'))
NAME='Aldermere'
PHONE='(615) 555-0142'; TEL='+16155550142'
NAV=[('index.html','Home'),('treatments.html','Treatments'),('team.html','Our team'),('book.html','Visit &amp; book')]
BOOK='book.html#book'

SPRITE='''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<symbol id="mark" viewBox="0 0 40 48"><g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M5 46V20a15 15 0 0 1 30 0v26"/><path d="M11 46V21a9 9 0 0 1 18 0v25" opacity=".55"/><path d="M12 33h16M15 37.5h10M18 42h4"/></g><circle cx="20" cy="22" r="3.4" fill="#B89763"/></symbol>
<symbol id="arrow" viewBox="0 0 16 16"><path d="M2 8h11M9 3.5 13.5 8 9 12.5"/></symbol>
<symbol id="phone" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></symbol>
<symbol id="i-tox" viewBox="0 0 48 48"><path d="M8 18c5-5 11-5 16 0M24 18c5-5 11-5 16 0M10 30c4 4 9 4 14 0 5 4 10 4 14 0"/><circle cx="24" cy="24" r="1.4"/></symbol>
<symbol id="i-fill" viewBox="0 0 48 48"><path d="M24 7c8 10 12 16 12 22a12 12 0 0 1-24 0c0-6 4-12 12-22z"/><path d="M18 30c0 3.5 2.5 6 6 6" opacity=".7"/></symbol>
<symbol id="i-needle" viewBox="0 0 48 48"><g><circle cx="12" cy="12" r="1.3"/><circle cx="24" cy="12" r="1.3"/><circle cx="36" cy="12" r="1.3"/><circle cx="12" cy="24" r="1.3"/><circle cx="24" cy="24" r="1.3"/><circle cx="36" cy="24" r="1.3"/><circle cx="12" cy="36" r="1.3"/><circle cx="24" cy="36" r="1.3"/><circle cx="36" cy="36" r="1.3"/></g><path d="M6 6l36 36" opacity=".45"/></symbol>
<symbol id="i-peel" viewBox="0 0 48 48"><path d="M6 16l18-8 18 8-18 8z"/><path d="M6 24l18 8 18-8" opacity=".75"/><path d="M6 32l18 8 18-8" opacity=".5"/></symbol>
<symbol id="i-facial" viewBox="0 0 48 48"><path d="M24 40C12 36 8 26 12 14c8 0 14 4 12 26zM24 40c12-4 16-14 12-26-8 0-14 4-12 26z"/></symbol>
<symbol id="i-light" viewBox="0 0 48 48"><circle cx="24" cy="24" r="7"/><path d="M24 6v6M24 36v6M6 24h6M36 24h6M11.5 11.5l4 4M32.5 32.5l4 4M36.5 11.5l-4 4M15.5 32.5l-4 4"/></symbol>
<symbol id="i-laser" viewBox="0 0 48 48"><path d="M10 40L38 8M18 42L42 14M6 30L28 6" /></symbol>
</defs></svg>'''

HERO_ART='''<svg viewBox="0 0 340 420" role="img" aria-label="Abstract illustration: an arched window with a rising sun above still water">
  <defs>
    <linearGradient id="g-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3DDD5"/><stop offset=".45" stop-color="#D9AFA9"/><stop offset=".7" stop-color="#9C6E7C"/><stop offset="1" stop-color="#5A3C55"/></linearGradient>
    <linearGradient id="g-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A3C55"/><stop offset="1" stop-color="#30202E"/></linearGradient>
    <radialGradient id="g-sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#F3E3C3"/><stop offset=".6" stop-color="#D9C197"/><stop offset="1" stop-color="#B89763"/></radialGradient>
    <clipPath id="c-arch"><path d="M36 420V170a134 134 0 0 1 268 0v250z"/></clipPath>
    <filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7" result="n"/><feColorMatrix type="matrix" values="0 0 0 0 .19  0 0 0 0 .12  0 0 0 0 .18  0 0 0 .55 -.12"/></filter>
  </defs>
  <path d="M16 420V170a154 154 0 0 1 308 0v250" fill="none" stroke="#B89763" stroke-width="1"/>
  <g clip-path="url(#c-arch)">
    <rect x="0" y="0" width="340" height="420" fill="url(#g-sky)"/>
    <circle cx="170" cy="236" r="58" fill="url(#g-sun)"/>
    <rect x="0" y="262" width="340" height="170" fill="url(#g-water)"/>
    <g stroke="#D9C197" stroke-linecap="round" fill="none">
      <path d="M118 276h104" stroke-width="2.4"/><path d="M130 292h80" stroke-width="2" opacity=".85"/><path d="M144 308h52" stroke-width="1.8" opacity=".7"/><path d="M156 324h28" stroke-width="1.6" opacity=".55"/>
      <path d="M60 300h30M250 296h34M74 334h46M222 340h40M46 372h60M240 380h56" stroke-width="1" opacity=".35"/>
    </g>
    <rect x="0" y="0" width="340" height="420" filter="url(#grain)" opacity=".5"/>
  </g>
  <path d="M52 420V172a118 118 0 0 1 236 0v248" fill="none" stroke="#F8F3EE" stroke-opacity=".55" stroke-width="1"/>
</svg>'''

MAP='''<svg viewBox="0 0 400 260" role="img" aria-label="Simplified map placeholder showing a pin near a main street">
  <rect width="400" height="260" fill="#E6DEE8"/>
  <g stroke="#F8F3EE" stroke-width="10" fill="none" stroke-linecap="round"><path d="M-10 70L410 40"/><path d="M-10 190L410 170"/><path d="M110 -10L90 270"/><path d="M290 -10L310 270"/></g>
  <g stroke="#F8F3EE" stroke-width="4" fill="none"><path d="M-10 130L410 110"/><path d="M200 -10L200 270"/></g>
  <path d="M150 190q40-30 90-10t100-20" stroke="#C9A39F" stroke-width="14" opacity=".35" fill="none"/>
  <g transform="translate(200 118)"><path d="M0 0c-14-18-20-26-20-36a20 20 0 0 1 40 0c0 10-6 18-20 36z" fill="#30202E"/><circle cy="-36" r="7" fill="#D9C197"/></g>
</svg>'''

def brand(light=False):
    return f'<a class="brand" href="index.html" aria-label="{NAME}, home"><svg class="mk" aria-hidden="true"><use href="#mark"/></svg><span class="wm"><span class="w1">{NAME}</span><span class="w2">Medical aesthetics</span></span></a>'

def header(cur):
    links=''.join(f'<a class="link" href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a>' for h,t in NAV[1:])
    mlinks=''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}<span>0{i+1}</span></a></li>' for i,(h,t) in enumerate(NAV))
    return f'''<div class="ribbon" role="note"><a href="../../index.html">Kindline Studio</a> concept &middot; fictional clinic</div>
<header class="site-header" data-name="Header">
  <div class="wrap hdr">
    {brand()}
    <nav class="nav" aria-label="Main">{links}<a class="btn btn-sm" href="{BOOK}">Book a consultation</a></nav>
    <button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><span class="lbl">Menu</span><i aria-hidden="true"></i></button>
  </div>
</header>
<div class="menu" id="menu" aria-hidden="true" aria-label="Site menu">
  <nav aria-label="Mobile"><ul>{mlinks}</ul></nav>
  <div class="menu-foot">
    <a class="btn btn-champ" href="{BOOK}">Book a consultation</a>
    <p>Tue&ndash;Sat &middot; Downtown Franklin, Tennessee<br><a href="tel:{TEL}">{PHONE}</a></p>
  </div>
</div>'''

def footer():
    pages=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    return f'''<footer class="foot" data-name="Footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>{brand()}<p class="blurb">Provider-led aesthetic medicine in downtown Franklin, Tennessee.</p></div>
      <div><h4>Explore</h4><ul>{pages}</ul></div>
      <div><h4>Visit</h4><ul><li><span>Downtown Franklin, TN 37064</span></li><li><span>Tue&ndash;Fri 9&ndash;6 &middot; Sat 9&ndash;3</span></li><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:hello@aldermere.example">hello@aldermere.example</a></li></ul></div>
      <div><h4>Legal</h4><ul><li><span>Privacy policy [at launch]</span></li><li><span>Terms &amp; cancellation [at launch]</span></li><li><span>Accessibility statement [at launch]</span></li></ul></div>
    </div>
    <p class="disclaimer">Treatment descriptions are educational and are not medical advice. Individual outcomes vary, and every treatment carries risks that your provider will review with you. Some treatments are not suitable for everyone. Prices shown are starting prices; your provider confirms a plan and price at your consultation.</p>
    <p class="concept-line">Concept site by <a href="../../index.html">Kindline Studio</a>. {NAME} is a fictional clinic.</p>
  </div>
</footer>'''

def sticky():
    return f'''<div class="sticky" id="sticky" role="region" aria-label="Quick booking">
  <a class="s-main" href="{BOOK}">Book a consultation <svg aria-hidden="true"><use href="#arrow"/></svg></a>
  <a class="s-call" href="tel:{TEL}" aria-label="Call {NAME}, {PHONE}"><svg aria-hidden="true"><use href="#phone"/></svg></a>
</div>'''

def page(fname,title,desc,pagename,body):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#30202E">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="preload" href="fonts/cormorant.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
</head>
<body data-page="{pagename}">
<a class="skip" href="#main">Skip to content</a>
{SPRITE}
{header(fname)}
<main id="main">
{body}
</main>
{footer()}
{sticky()}
<script src="site.js" defer></script>
<script src="../../shared/comment/comment.js" data-comments="review" data-site="concepts/aldermere" defer></script>
</body>
</html>
'''

ARROW='<svg aria-hidden="true"><use href="#arrow"/></svg>'

def cta_band(h2,lede):
    return f'''<section class="sec dark cta-band" data-name="Book a consultation" data-hide-sticky>
  <svg class="arch-bg" viewBox="0 0 40 48" aria-hidden="true"><use href="#mark"/></svg>
  <div class="wrap">
    <p class="eyebrow">Next step</p>
    <h2>{h2}</h2>
    <p class="lede">{lede}</p>
    <a class="btn btn-champ" href="{BOOK}">Book a consultation {ARROW}</a>
  </div>
</section>'''

# ---------- treatment data ----------
T=[
 dict(id='neuromodulators',name='Neuromodulators',icon='i-tox',art='a1',grp='Injectables',price='$14 per unit',
  desc='Prescription injectables that temporarily relax specific facial muscles. They are commonly discussed for expression lines on the forehead, between the brows and around the eyes.',
  often='Frown lines, forehead lines, crow&rsquo;s feet',visit='About 30 minutes, including your review',dur='Temporary; many people repeat treatment every few months',
  risk='Possible bruising, swelling, headache or uneven effect. Rare, more serious side effects are reviewed at consultation.'),
 dict(id='fillers',name='Dermal fillers',icon='i-fill',art='a2',grp='Injectables',price='$725 per syringe',
  desc='Hyaluronic acid gels placed beneath the skin to add volume or soften the look of lines in areas such as the lips, cheeks and smile lines.',
  often='Volume loss, lip definition, smile lines',visit='45&ndash;60 minutes',dur='Varies by product, area and individual',
  risk='Possible swelling, bruising, tenderness or lumps. Rarely, serious vascular complications can occur; your provider explains the warning signs.'),
 dict(id='microneedling',name='Microneedling',icon='i-needle',art='a3',grp='Skin renewal',price='$350 per session',
  desc='Fine needles create controlled micro-channels in the skin, prompting its natural healing response. Often considered for skin texture and the look of fine lines and some scars.',
  often='Uneven texture, fine lines, some scarring',visit='About 75 minutes, including numbing time',dur='A series of sessions is common',
  risk='Redness and sensitivity for a day or two are typical. Not suitable for everyone, including some active skin conditions.'),
 dict(id='peels',name='Chemical peels',icon='i-peel',art='a4',grp='Skin renewal',price='$165',
  desc='A professional-strength solution that exfoliates the upper layers of skin. Depths range from light to medium, and your provider chooses based on your skin type, history and sun exposure.',
  often='Dullness, uneven tone, congestion',visit='30&ndash;45 minutes',dur='Light peels can be repeated on a schedule your provider sets',
  risk='Dryness, flaking and sun sensitivity are common. Daily sunscreen is essential afterward.'),
 dict(id='facial',name='Signature hydrating facial',icon='i-facial',art='a6',grp='Skin renewal',price='$185',
  desc='A 60-minute clinical facial with cleansing, gentle exfoliation, extractions, hydrating serums and sunscreen. A calm way to meet the team or to keep up a regular skin routine.',
  often='Dry or tired-looking skin, routine maintenance',visit='60 minutes, no consultation required',dur='Many people book seasonally or monthly',
  risk='Mild redness is possible. Tell us about allergies and skincare you use.'),
 dict(id='ipl',name='IPL photofacial',icon='i-light',art='a5',grp='Light &amp; laser',price='$375',
  desc='Broad-spectrum light is delivered to the skin and is often discussed for the look of sun spots, redness and uneven tone. Suitability depends on skin type, medications and recent sun exposure.',
  often='Sun spots, redness, uneven tone',visit='45 minutes',dur='A series of treatments is typical',
  risk='Temporary redness, swelling or darkening of spots can occur. Skin type and tanning history are assessed first.'),
 dict(id='laser-hair',name='Laser hair removal',icon='i-laser',art='a7',grp='Light &amp; laser',price='$85 for small areas',
  desc='Laser energy targets pigment in the hair follicle to reduce hair growth over a series of treatments. Suitability depends on hair colour, skin type and medications, and a patch test may be advised.',
  often='Underarms, lip, bikini line, legs',visit='15&ndash;90 minutes, depending on area',dur='A series of sessions is typical',
  risk='Redness and sensitivity are common. Sun exposure around the time of treatment is limited.'),
]

def tcard(t,href=None):
    return f'''<a class="t-card" href="treatments.html#{t['id']}"><div class="t-art {t['art']}" aria-hidden="true"><svg><use href="#{t['icon']}"/></svg></div><div class="t-body"><h3>{t['name']}</h3><p class="from">Starting at <b>{t['price']}</b></p></div></a>'''

# ---------- HOME ----------
home=f'''<section class="hero" data-name="Hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">Franklin, Tennessee</p>
      <h1>Aesthetic medicine, <em>considered.</em></h1>
      <p class="sub">Provider-led injectables, skin treatments and light-based care, planned around your health history and your goals. It begins with an unhurried consultation.</p>
      <div class="cta-row" id="hero-cta" data-hide-sticky>
        <a class="btn" href="{BOOK}">Book a consultation {ARROW}</a>
        <a class="textlink" href="treatments.html">View treatments</a>
      </div>
    </div>
    <div class="hero-art">{HERO_ART}</div>
  </div>
  <div class="wrap"><ul class="hero-facts" aria-label="At a glance">
    <li><b>Oversight</b><span>Physician-supervised care team</span></li>
    <li><b>First step</b><span>Consultation before every injectable</span></li>
    <li><b>Pricing</b><span>Starting prices listed up front</span></li>
  </ul></div>
</section>

<section class="sec statement" data-name="Approach">
  <div class="wrap">
    <p class="eyebrow">Our approach</p>
    <p class="big">We believe good aesthetic care starts with a conversation, and that <em>you should always know what is being recommended, and why.</em></p>
    <div class="pair">
      <div><h3>Your history comes first</h3><p>Every plan begins with your health history, medications and goals, reviewed by a licensed provider.</p></div>
      <div><h3>Options, not obligations</h3><p>You receive written options with starting prices. Take the time you need to decide.</p></div>
    </div>
  </div>
</section>

<section class="sec blush" data-name="Treatments" style="padding-top:64px">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Treatments</p><h2>A focused menu, <em>explained plainly.</em></h2></div>
    <div class="t-grid">
      {tcard(T[0])}{tcard(T[1])}{tcard(T[2])}{tcard(T[4])}
    </div>
    <div class="more"><a class="textlink" href="treatments.html">See all treatments {ARROW}</a></div>
  </div>
</section>

<section class="sec dark" data-name="Providers">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Your care team</p><h2>Licensed providers, <em>by name.</em></h2><p class="lede">You will know who is treating you, and what they are licensed to do.</p></div>
    <div class="prov-grid">
      <div class="prov"><div class="avatar" aria-hidden="true"><span>LA</span></div><div><h3>Dr. Lena Ashworth, MD</h3><p class="role">Medical director</p><p>Provides medical oversight and reviews treatment protocols for the practice.</p></div></div>
      <div class="prov"><div class="avatar v2" aria-hidden="true"><span>ME</span></div><div><h3>Margot Eastlin, APRN</h3><p class="role">Nurse practitioner &middot; Lead injector</p><p>Leads consultations and performs injectable treatments.</p></div></div>
    </div>
    <div class="more"><a class="textlink" href="team.html">Meet the team {ARROW}</a></div>
  </div>
</section>

<section class="sec" data-name="First visit">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Your first visit</p><h2>What to <em>expect.</em></h2></div>
    <ol class="steps">
      <li><h3>Consultation</h3><p>Share your goals and health history. Ask anything.</p></li>
      <li><h3>Your plan</h3><p>Your provider explains the options, risks and starting prices in writing.</p></li>
      <li><h3>Treatment</h3><p>Performed by a licensed clinician, with aftercare explained before you leave.</p></li>
      <li><h3>Follow-up</h3><p>A check-in afterward, and a straightforward way to reach us with questions.</p></li>
    </ol>
  </div>
</section>

<section class="sec blush" data-name="Visit">
  <div class="wrap visit" style="display:block">
    <div>
      <p class="eyebrow">Visit</p>
      <h2 style="margin-bottom:22px">Come and <em>visit.</em></h2>
      <p class="addr">Downtown Franklin, TN 37064</p>
      <p class="addr-sub">Street address shown here at launch. Free parking on site.</p>
      <table class="hours"><caption class="sr" style="position:absolute;left:-9999px">Hours</caption>
        <tr><th scope="row">Tuesday &ndash; Friday</th><td>9 am &ndash; 6 pm</td></tr>
        <tr><th scope="row">Saturday</th><td>9 am &ndash; 3 pm</td></tr>
        <tr><th scope="row">Sunday &ndash; Monday</th><td>Closed</td></tr>
      </table>
      <p class="access">Step-free entrance and an accessible treatment room. Tell us if there is anything we can arrange ahead of your visit.</p>
    </div>
  </div>
</section>

{cta_band('Begin with a conversation.','A consultation is complimentary, and you are never expected to book a treatment at the same visit.')}
'''

# ---------- TREATMENTS ----------
def titem(t):
    return f'''<article class="t-item" id="{t['id']}">
  <header><div class="ico" aria-hidden="true"><svg><use href="#{t['icon']}"/></svg></div><div><h3>{t['name']}</h3><p class="price">Starting at <b>{t['price']}</b></p></div></header>
  <p class="desc">{t['desc']}</p>
  <details class="t-more"><summary>What to know<i aria-hidden="true"></i></summary>
  <dl class="t-meta">
    <div><dt>Often discussed for</dt><dd>{t['often']}</dd></div>
    <div><dt>Typical visit</dt><dd>{t['visit']}</dd></div>
    <div><dt>How long it lasts</dt><dd>{t['dur']}</dd></div>
    <div><dt>Worth knowing</dt><dd>{t['risk']}</dd></div>
  </dl></details>
  <div class="t-foot"><a class="textlink" href="{BOOK}">Ask about this treatment {ARROW}</a></div>
</article>'''

def grp(name,sub,items):
    return f'<div class="t-group"><h2>{name} <small>{sub}</small></h2><div class="t-list">'+''.join(titem(t) for t in items)+'</div></div>'

treat=f'''<section class="page-hero" data-name="Treatments hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Treatments</p>
    <h1>Treatments, <em>explained plainly.</em></h1>
    <p class="lede">What each treatment is, what a visit involves, and what to know before you decide. Starting prices are shown; your provider confirms your plan at consultation.</p>
  </div>
</section>
<section class="sec" data-name="Treatment list" style="padding-top:56px">
  <div class="wrap">
    {grp('Injectables','Consultation required',T[0:2])}
    {grp('Skin renewal','Most can be booked directly',T[2:5])}
    {grp('Light &amp; laser','Skin assessment first',T[5:7])}
    <div class="t-group"><p class="note">Treatment descriptions are educational. They are not a recommendation, and results differ from person to person. Some treatments are not suitable during pregnancy or breastfeeding, or with certain medications and conditions, so please share your full history with your provider.</p>
    <p class="note">Prices are starting prices and may vary by area treated, product and provider time.</p></div>
  </div>
</section>
{cta_band('Not sure where to start?','Book a consultation and your provider will talk through your options, at no charge.')}
'''

# ---------- TEAM ----------
team=f'''<section class="page-hero" data-name="Team hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Our team</p>
    <h1>The people <em>behind your care.</em></h1>
    <p class="lede">Every treatment at {NAME} is performed by a licensed Tennessee clinician working within the scope of their license and under medical oversight.</p>
  </div>
</section>
<section class="sec" data-name="Providers" style="padding-top:56px">
  <div class="wrap">
    <div class="prov-grid">
      <div class="prov"><div class="avatar" aria-hidden="true"><span>LA</span></div><div><h3>Dr. Lena Ashworth, MD</h3><p class="role">Medical director</p><p>Dr. Ashworth oversees clinical protocols, reviews complex cases and is available to the team for medical questions. She joined {NAME} after a career in family medicine.</p><p class="cred">Credentials: MD &middot; Board certification: [specialty] &middot; Tennessee license no. [on file]</p></div></div>
      <div class="prov"><div class="avatar v2" aria-hidden="true"><span>ME</span></div><div><h3>Margot Eastlin, MSN, APRN, FNP-BC</h3><p class="role">Nurse practitioner &middot; Lead injector</p><p>Margot leads most consultations and performs injectable treatments. She trained in emergency nursing, and calm, clear explanation is a habit she brought with her.</p><p class="cred">Credentials: MSN, APRN, FNP-BC &middot; Tennessee license no. [on file]</p></div></div>
      <div class="prov"><div class="avatar v3" aria-hidden="true"><span>TL</span></div><div><h3>Tessa Linden</h3><p class="role">Licensed aesthetician</p><p>Tessa performs facials, peels and microneedling, and builds home-care routines that fit your skin and your schedule.</p><p class="cred">Credentials: Licensed aesthetician, Tennessee &middot; License no. [on file]</p></div></div>
    </div>
  </div>
</section>
<section class="sec blush" data-name="Standards">
  <div class="wrap two">
    <div>
      <p class="eyebrow">How we practice</p>
      <h2>Clear consent, <em>plain answers.</em></h2>
      <p class="lede" style="margin-top:18px">We keep our standards short enough to read in full, and we are glad to talk any of them through.</p>
    </div>
    <ul class="values">
      <li><h3>Consent in plain language</h3><p>Before any treatment you receive the risks, alternatives and aftercare in writing, and a chance to ask questions.</p></li>
      <li><h3>No pressure to buy</h3><p>We do not run countdown promotions or quote prices that change in the room.</p></li>
      <li><h3>Honest about suitability</h3><p>Sometimes the right answer is a different treatment, or to wait. We will say so.</p></li>
      <li><h3>Privacy by default</h3><p>Health information is collected at your visit, not through web forms or text messages.</p></li>
    </ul>
  </div>
</section>
<section class="sec" data-name="Oversight">
  <div class="wrap two">
    <div class="oversight"><h3>Medical oversight</h3><p>{NAME} is supervised by a Tennessee-licensed physician. Credentials and license numbers for every provider are listed here and can be checked with the relevant Tennessee licensing board.</p></div>
    <div class="oversight"><h3>Meet us first</h3><p>Not ready to book a treatment? A consultation is a conversation only. Bring your questions and, if you like, a list of your current medications.</p></div>
  </div>
</section>
{cta_band('Come and meet the team.','Book a complimentary consultation with Margot or Dr. Ashworth.')}
'''

# ---------- BOOK ----------
FAQS=[
 ('Do I need a consultation first?','For injectables, microneedling, IPL and laser treatments, yes. Your provider reviews your history and goals before recommending anything. Facials and light peels can often be booked directly.'),
 ('What does a consultation cost?','Consultations are complimentary. You are never expected to book a treatment at the same visit.'),
 ('Who performs my treatment?','A licensed clinician working within the scope of their Tennessee license and under medical oversight. Each provider&rsquo;s credentials are listed on our team page.'),
 ('Is every treatment suitable for me?','No. Some treatments are not recommended during pregnancy or breastfeeding, or with certain medications and conditions. Your provider will tell you honestly if a treatment is not a good fit.'),
 ('How should I prepare?','Arrive with clean skin, bring a list of medications and supplements, and tell us about recent sun exposure or skin treatments. We send specific instructions once you book.'),
 ('What is your cancellation policy?','We ask for 24 hours&rsquo; notice so we can offer your time to someone else. A fee of [amount] may apply to late cancellations.'),
 ('Is it safe to share my health information through this website?','Please do not send medical details through this form or by text. We collect your health history securely at your consultation.'),
]
faq=''.join(f'<details><summary>{q}<i aria-hidden="true"></i></summary><div class="ans"><p>{a}</p></div></details>' for q,a in FAQS)

book=f'''<section class="page-hero" data-name="Book hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Visit &amp; book</p>
    <h1>Book a <em>consultation.</em></h1>
    <p class="lede">Tell us a little about what you are curious about and when suits you. We will reply during business hours to confirm.</p>
  </div>
</section>
<section class="sec" data-name="Booking form" style="padding-top:48px">
  <div class="wrap book-grid">
    <div class="book-panel" id="book" data-hide-sticky>
      <h2>Request a time</h2>
      <p class="lede">Complimentary &middot; about 30 minutes</p>
      <form id="book-form" novalidate>
        <label class="field"><span>Name</span><input type="text" name="name" autocomplete="name" required></label>
        <label class="field"><span>Mobile</span><input type="tel" name="tel" autocomplete="tel" inputmode="tel" required></label>
        <label class="field"><span>Email</span><input type="email" name="email" autocomplete="email" inputmode="email"></label>
        <label class="field"><span>I am curious about</span>
          <select name="interest"><option>Not sure yet</option><option>Neuromodulators</option><option>Dermal fillers</option><option>Microneedling</option><option>Chemical peels</option><option>Hydrating facial</option><option>IPL photofacial</option><option>Laser hair removal</option></select></label>
        <fieldset class="fieldset"><legend>Preferred days</legend>
          <div class="chips">
            <label><input type="checkbox" name="d" value="tue"><span>Tue</span></label><label><input type="checkbox" name="d" value="wed"><span>Wed</span></label><label><input type="checkbox" name="d" value="thu"><span>Thu</span></label><label><input type="checkbox" name="d" value="fri"><span>Fri</span></label><label><input type="checkbox" name="d" value="sat"><span>Sat</span></label>
          </div></fieldset>
        <button class="btn" type="submit" style="width:100%">Request consultation {ARROW}</button>
        <p class="fine">Please do not include medical details. We will collect your health history securely at your visit.</p>
        <p class="form-msg" id="form-msg" tabindex="-1" role="status">This is a concept site, so nothing was sent. On a real {NAME} site, this step connects to the clinic&rsquo;s booking platform.</p>
      </form>
    </div>
    <div class="visit-side" data-name="Location and hours">
      <p class="eyebrow">Visit</p>
      <p class="addr">Downtown Franklin, TN 37064</p>
      <p class="addr-sub">Street address shown here at launch. Free parking on site.</p>
      <table class="hours"><caption style="position:absolute;left:-9999px">Hours</caption>
        <tr><th scope="row">Tuesday &ndash; Friday</th><td>9 am &ndash; 6 pm</td></tr>
        <tr><th scope="row">Saturday</th><td>9 am &ndash; 3 pm</td></tr>
        <tr><th scope="row">Sunday &ndash; Monday</th><td>Closed</td></tr>
      </table>
      <p class="access">Prefer to talk? Call <a href="tel:{TEL}">{PHONE}</a>. Step-free entrance and an accessible treatment room.</p>
      <figure class="map" style="margin:26px 0 0">{MAP}<figcaption>Map placeholder</figcaption></figure>
    </div>
  </div>
</section>
<section class="sec blush faq" data-name="FAQ">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Before you book</p><h2>Good things <em>to ask first.</em></h2></div>
    {faq}
  </div>
</section>
'''

PAGES=[
 ('index.html',f'{NAME} | Medical aesthetics in Franklin, TN (concept)','Provider-led aesthetic medicine in Franklin, Tennessee. Concept site by Kindline Studio; Aldermere is a fictional clinic.','Home',home),
 ('treatments.html',f'Treatments | {NAME} (concept)','Injectables, skin renewal and light-based treatments, explained plainly, with starting prices.','Treatments',treat),
 ('team.html',f'Our team | {NAME} (concept)','Licensed providers and medical oversight at Aldermere, a fictional concept clinic.','Our team',team),
 ('book.html',f'Visit &amp; book | {NAME} (concept)','Request a complimentary consultation, find hours and location, and read common questions.','Visit & book',book),
]
for f,t,d,n,b in PAGES:
    open(os.path.join(OUT,f),'w').write(page(f,t,d,n,b))
# favicon
open(os.path.join(OUT,'favicon.svg'),'w').write('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 48"><rect width="40" height="48" rx="8" fill="#30202E"/><g fill="none" stroke="#F8F3EE" stroke-width="1.8" stroke-linecap="round"><path d="M8 42V22a12 12 0 0 1 24 0v20"/><path d="M13 32h14M16 36.5h8"/></g><circle cx="20" cy="22" r="3.2" fill="#D9C197"/></svg>
''')
open(os.path.join(OUT,'logo-mark.svg'),'w').write('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 48" width="80" height="96"><g fill="none" stroke="#30202E" stroke-width="1.7" stroke-linecap="round"><path d="M5 46V20a15 15 0 0 1 30 0v26"/><path d="M11 46V21a9 9 0 0 1 18 0v25" opacity=".55"/><path d="M12 33h16M15 37.5h10M18 42h4"/></g><circle cx="20" cy="22" r="3.4" fill="#B89763"/></svg>
''')
print('written',[p[0] for p in PAGES])
