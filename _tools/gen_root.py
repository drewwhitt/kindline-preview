import os
# Writes the Kindline root pages into the repo root (one level above _tools/).
OUT=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
STAR='<span class="star4" aria-hidden="true"></span>'
ARROW='<svg aria-hidden="true"><use href="#arrow"/></svg>'
NAV=[('index.html','Home'),('process.html','How it works'),('pricing.html','Pricing'),('about.html','About'),('faq.html','FAQ'),('book.html','Book a call')]

SPRITE='''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
  <defs>
    <!-- Locked Kindline mark (v4 mark-2, architectural K). K strokes use currentColor: forest on light, linen on forest. -->
    <symbol id="mark" viewBox="18 3 38 52">
      <g fill="none" stroke="currentColor" stroke-width="4.6" stroke-linecap="butt" stroke-linejoin="miter"><path d="M22 10 L22 54"/><path d="M22 38 L42 16"/><path d="M30 30 L42 50"/></g>
      <path d="M48 4.5 Q49.43 9.57 54.5 11 Q49.43 12.43 48 17.5 Q46.57 12.43 41.5 11 Q46.57 9.57 48 4.5 Z" fill="#C96A3D"/>
    </symbol>
    <!-- K strokes only (background motif) -->
    <symbol id="kline" viewBox="18 3 38 52"><g fill="none" stroke="currentColor" stroke-width="1.1"><path d="M22 10 L22 54"/><path d="M22 38 L42 16"/><path d="M30 30 L42 50"/></g></symbol>
    <symbol id="star" viewBox="-7 -7 14 14"><path d="M0 -6.5Q1.43 -1.43 6.5 0Q1.43 1.43 0 6.5Q-1.43 1.43 -6.5 0Q-1.43 -1.43 0 -6.5Z" fill="#C96A3D"/></symbol>
    <symbol id="tick" viewBox="0 0 24 24"><path d="M3 12.5 L9.5 19 L21 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="square"/></symbol>
    <symbol id="arrow" viewBox="0 0 16 16"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" fill="none" stroke="currentColor" stroke-width="1.8"/></symbol>
  </defs>
</svg>'''

def brand(aria='Kindline Studio home'):
    return f'<a class="brand" href="index.html" aria-label="{aria}"><svg class="mk" aria-hidden="true"><use href="#mark"/></svg><span class="wm"><span class="w1">kindline</span><span class="w2">STUDIO</span></span></a>'

def header(cur):
    links=''.join(f'<a class="link" href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}{STAR}</a>' for h,t in NAV[1:5])
    mlinks=''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}{STAR}</a></li>' for h,t in NAV[:5])
    return f'''<div class="concept" id="concept" role="region" aria-label="Mockup notice">
  <p>Concept mockup for review. <span class="ph">[Bracketed items]</span> are placeholders Drew still needs to supply.</p>
  <button type="button" aria-label="Dismiss notice" onclick="document.getElementById('concept').remove()">&times;</button>
</div>
<header class="site-header">
  <div class="wrap hdr">
    {brand()}
    <nav class="nav" aria-label="Main">{links}<a class="btn btn-sm" href="book.html">Book a free call</a></nav>
    <button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><span class="lbl">Menu</span> <i></i></button>
  </div>
</header>
<div class="menu" id="menu" aria-hidden="true" aria-label="Site menu">
  <svg class="kline" aria-hidden="true"><use href="#kline"/></svg>
  <ul>{mlinks}</ul>
  <div class="menu-foot">
    <a class="btn" href="book.html">Book a free call</a>
    <p>Websites for med spas.</p>
  </div>
</div>'''

def footer():
    pages=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV[1:5])
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>{brand('Kindline Studio home')}<p class="tag2">Websites for med spas.</p></div>
      <div><h4>Studio</h4><ul>{pages}</ul></div>
      <div><h4>Contact</h4><ul><li><a href="book.html">Book a free call</a></li><li><span class="ph">[Placeholder: email]</span></li><li><span class="ph">[Placeholder: privacy policy &amp; terms]</span></li></ul></div>
    </div>
    <div class="fine"><span>&copy; 2026 Kindline Studio &middot; Tennessee</span><span class="mid">{STAR}Kindline is a web studio and does not provide medical or legal advice.</span></div>
  </div>
</footer>'''

def sticky(alt_href='pricing.html',alt='Pricing'):
    return f'''<div class="sticky" id="sticky" role="region" aria-label="Quick booking">
  <a class="s-main" href="book.html">Book a free call {ARROW}</a>
  <a class="s-alt" href="{alt_href}">{alt}</a>
</div>'''

def cta_band(h2,lede,name='Call to action'):
    return f'''<section class="sec dark cta-band" data-name="{name}" data-hide-sticky>
  <svg class="kbg" aria-hidden="true"><use href="#mark"/></svg>
  <div class="wrap"><div class="in">
    <p class="eyebrow">{STAR}Next step</p>
    <h2>{h2}</h2>
    <p class="lede">{lede}</p>
    <div class="cta-row"><a class="btn btn-light" href="book.html">Book a free call {ARROW}</a></div>
  </div></div>
</section>'''

def page_hero(eyebrow,h1,lede,name,extra=''):
    return f'''<section class="page-hero" data-name="{name}">
  <div class="wrap"><div class="in">
    <p class="eyebrow">{STAR}{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>{extra}
  </div></div>
</section>'''

def page(fname,title,desc,pagename,body,sticky_html=None):
    sticky_html=sticky() if sticky_html is None else sticky_html
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#23433A">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Fraunces:ital,opsz,wght@0,9..144,400..600;1,9..144,400..600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<link rel="stylesheet" href="shared/comment/comment.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body data-page="{pagename}">
<a class="skip" href="#main">Skip to content</a>
{SPRITE}
{header(fname)}
<main id="main">
{body}
</main>
{footer()}
{sticky_html}
<script src="site.js" defer></script>
<script src="shared/comment/comment.js" data-comments="always" data-site="kindline" defer></script>
</body>
</html>
'''

# ---------------- HOME ----------------
home=f'''<section class="hero" data-name="Hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="tagline">Websites for med spas.</p>
      <h1>Your clinic is careful. <em>Your website should be, too.</em></h1>
      <p class="sub">Kindline Studio builds websites for med spas and independent injectors, then looks after them once they&rsquo;re live. Booking works on a phone, and the copy stays on the right side of compliance.</p>
      <div class="cta-row" id="hero-cta" data-hide-sticky>
        <a class="btn" href="book.html">Book a free call {ARROW}</a>
        <a class="textlink" href="pricing.html">See pricing <svg aria-hidden="true"><use href="#arrow"/></svg></a>
      </div>
      <div class="byline">
        <svg aria-hidden="true"><use href="#mark"/></svg>
        <span>Built by <strong>Drew</strong>, a registered nurse who works in health IT. Based in Tennessee, starting with Tennessee clinics.</span>
      </div>
    </div>
    <div class="art">
      <svg class="art-k" aria-hidden="true"><use href="#kline"/></svg>
      <div class="phone" role="img" aria-label="Illustration of a mobile med spa website with a booking button at the top and a booking bar pinned to the bottom of the screen">
        <div class="ph-bar"><span class="lg"><i></i><s></s></span><span class="bg"></span></div>
        <div class="ph-hero"><span class="bar b1"></span><span class="bar b2"></span><span class="bar b3"></span><span class="bar b4"></span><span class="ph-pill">Book consultation</span></div>
        <div class="ph-list">
          <div class="ph-row"><span class="l"><span class="bar"></span><span class="bar"></span></span><span class="bar p"></span></div>
          <div class="ph-row"><span class="l"><span class="bar"></span><span class="bar"></span></span><span class="bar p"></span></div>
          <div class="ph-row"><span class="l"><span class="bar"></span><span class="bar"></span></span><span class="bar p"></span></div>
          <div class="ph-row"><span class="l"><span class="bar"></span><span class="bar"></span></span><span class="bar p"></span></div>
        </div>
        <div class="ph-dock"><span class="ph-pill">Book now</span><span class="ph-pill o">Call</span></div>
      </div>
      <p class="note n1">{STAR}<span>The booking button, right up top</span></p>
      <p class="note n2">{STAR}<span>Book and call, pinned within thumb&rsquo;s reach</span></p>
      <p class="cap">Illustration of a layout approach, not a client site.</p>
    </div>
  </div>
</section>

<section class="sec white" data-name="Who it&rsquo;s for">
  <div class="wrap who-grid">
    <div>
      <p class="eyebrow">{STAR}Who it&rsquo;s for</p>
      <h2>Med spas and injectors whose website <em>hasn&rsquo;t kept up.</em></h2>
    </div>
    <div>
      <ul class="signs">
        <li>{STAR}<span>The site still looks like the clinic you were five years ago.</span></li>
        <li>{STAR}<span>&ldquo;Book&rdquo; opens the wrong page, or the widget won&rsquo;t fit a phone.</span></li>
        <li>{STAR}<span>Pages crawl on mobile, which is where most people find you first.</span></li>
        <li>{STAR}<span>Swap the logo and it could be any clinic in town.</span></li>
      </ul>
      <p class="pivot">Fixing that isn&rsquo;t about trends. It&rsquo;s about a site that works the way your clinic does.</p>
    </div>
  </div>
</section>

<section class="sec dark" data-name="Why a nurse built it">
  <div class="wrap nurse-grid">
    <div>
      <p class="eyebrow">{STAR}Why a nurse built it</p>
      <h2>Built by someone who&rsquo;s worked <em>on your side of the room.</em></h2>
      <p class="lede" style="margin-top:18px">I&rsquo;m a registered nurse, and I work in health IT. I know how a consultation actually runs, and how quickly a confusing website gets in the way of it.</p>
    </div>
    <div>
      <div class="pillars">
        <div class="pillar"><h3>The booking path comes first</h3><p>Where the button sits and what it opens on a small screen get more thought than anything else on the page.</p></div>
        <div class="pillar"><h3>Copy your medical director can sign off on</h3><p>Treatments are described plainly, with no overpromised results. The final wording is always yours.</p></div>
      </div>
      <a class="textlink" href="about.html">More about Drew <svg aria-hidden="true"><use href="#arrow"/></svg></a>
    </div>
  </div>
</section>

<section class="sec tight" data-name="Explore">
  <div class="wrap">
    <div class="teasers">
      <a class="teaser" href="process.html"><span class="t">How it works <svg aria-hidden="true"><use href="#arrow"/></svg></span><p>Four steps. You review the site on your own phone while it&rsquo;s built.</p></a>
      <a class="teaser" href="pricing.html"><span class="t">Pricing <svg aria-hidden="true"><use href="#arrow"/></svg></span><p>$1,497 introductory build. Care plans from $99 a month.</p></a>
      <a class="teaser" href="about.html"><span class="t">About <svg aria-hidden="true"><use href="#arrow"/></svg></span><p>Nurse first, web builder second.</p></a>
      <a class="teaser" href="faq.html"><span class="t">FAQ <svg aria-hidden="true"><use href="#arrow"/></svg></span><p>Straight answers to what clinics ask first.</p></a>
    </div>
  </div>
</section>

{cta_band("Let&rsquo;s look at your site <em>together.</em>","A free call about your clinic and your current website. No obligation, and no pressure.")}'''

# ---------------- PROCESS ----------------
process=page_hero('How it works','Four steps, <em>no guesswork.</em>','From the first call to the months after launch, you always know what happens next.','Intro') + f'''
<section class="sec white" data-name="Steps">
  <div class="wrap">
    <ol class="steps">
      <li class="step"><svg class="mkr" aria-hidden="true"><use href="#star"/></svg><p class="lab">Step 1</p><h3>Discovery call</h3><p>A free call about your clinic and what frustrates you about your current site. No pitch deck.</p></li>
      <li class="step"><svg class="mkr" aria-hidden="true"><use href="#star"/></svg><p class="lab">Step 2</p><h3>Build, with you in it</h3><p>I design the site and connect your booking. From the first draft you get a private preview link, so you and your staff can tap any spot on the page and leave a note.</p><span class="confirm">Includes 2 feedback rounds [confirm: 2 rounds]</span></li>
      <li class="step"><svg class="mkr" aria-hidden="true"><use href="#star"/></svg><p class="lab">Step 3</p><h3>Launch &amp; verification</h3><p>We go live. Then I walk the full booking path on the live site, and check every link, before the final payment is due.</p></li>
      <li class="step"><svg class="mkr" aria-hidden="true"><use href="#star"/></svg><p class="lab">Step 4</p><h3>Ongoing care</h3><p>An optional care plan keeps things current after launch. <a href="pricing.html#care">See care plans</a>.</p></li>
    </ol>
  </div>
</section>

<section class="sec dark" data-name="You&rsquo;re part of the build">
  <div class="wrap review-grid">
    <div>
      <p class="eyebrow">{STAR}Your feedback, built in</p>
      <h2>You&rsquo;re part of <em>the build.</em></h2>
      <p class="lede" style="margin-top:18px">While your site is in progress, it lives at a private preview link. Open it on your phone and tap anything that feels off to leave a note right on that spot. Your front desk can do the same.</p>
      <p class="lede">Every note comes straight to me, pinned to the spot you tapped. No long email threads, and no guessing which button you meant.</p>
      <p class="rounds">Feedback rounds included: 2 <span class="confirm">[confirm: 2 rounds]</span></p>
    </div>
    <div class="mini" role="img" aria-label="Illustration of a preview site on a phone with numbered comment pins and a note">
      <div class="ph-bar"><span class="lg"><i></i><s></s></span><span class="bg"></span></div>
      <div class="ph-hero"><span class="bar b1"></span><span class="bar b2"></span><span class="bar b3"></span><span class="ph-pill">Book consultation</span></div>
      <div class="ph-list">
        <div class="ph-row"><span class="l"><span class="bar"></span><span class="bar"></span></span><span class="bar p"></span></div>
        <div class="ph-row"><span class="l"><span class="bar"></span><span class="bar"></span></span><span class="bar p"></span></div>
      </div>
      <span class="mpin" style="left:150px;top:112px"><span></span><b>1</b></span>
      <span class="mpin" style="left:40px;top:238px"><span></span><b>2</b></span>
      <div class="mbubble"><b>Note 2</b>Can we list lip filler before Botox?</div>
    </div>
  </div>
</section>

<section class="sec" data-name="What&rsquo;s included">
  <div class="wrap inc-grid">
    <div>
      <p class="eyebrow">{STAR}What&rsquo;s included</p>
      <h2>What a clinic site <em>actually needs.</em></h2>
      <p class="lede" style="margin-top:16px">One clear build, with no surprise add-ons for the essentials.</p>
    </div>
    <div>
      <div class="inc-list">
        <div class="inc"><svg class="tick" aria-hidden="true"><use href="#tick"/></svg><div><h3>Designed on a phone first</h3><p>Every page starts at phone size and scales up to desktop. It loads fast and is easy to tap.</p></div></div>
        <div class="inc"><svg class="tick" aria-hidden="true"><use href="#tick"/></svg><div><h3>Booking that goes where it should</h3><p>Your existing booking platform, connected cleanly from every page.</p></div></div>
        <div class="inc"><svg class="tick" aria-hidden="true"><use href="#tick"/></svg><div><h3>Service and pricing pages</h3><p>A clear page for each treatment, with prices shown the way you want them shown.</p></div></div>
        <div class="inc"><svg class="tick" aria-hidden="true"><use href="#tick"/></svg><div><h3>Basic SEO</h3><p>Sensible page titles and structure, so search engines know who you are and where to find you.</p></div></div>
        <div class="inc own"><svg class="tick" aria-hidden="true"><use href="#tick"/></svg><div><h3>Your domain stays yours <span class="tag">Always</span></h3><p>The domain is registered to the clinic, not to Kindline. If we ever stop working together, it&rsquo;s still yours.</p></div></div>
      </div>
      <p class="inc-note"><span class="ph">[Placeholder: Drew to confirm what is not included, e.g. photography, logo design, copywriting from scratch.]</span></p>
    </div>
  </div>
</section>

''' + cta_band("Start with <em>a conversation.</em>","Step one is a free call. Bring your current site, and we&rsquo;ll look at it together.")

# ---------------- PRICING ----------------
pricing=page_hero('Pricing','Simple, <em>upfront</em> pricing.','One price for the build. Clear rates for everything after.','Intro',
  '\n    <nav class="jump" aria-label="On this page"><a href="#build">The build</a><a href="#care">After launch</a></nav>') + f'''
<section class="sec tight white" id="build" data-name="Website build">
  <div class="wrap">
    <div class="price-card">
      <div class="pc-l">
        <span class="badge">{STAR}Introductory price</span>
        <p class="amt"><sup>$</sup>1,497</p>
        <p class="was">One-time website build. Normally <s>$2,500</s>.</p>
        <p class="until">Introductory price through <span class="ph">[end date TBD]</span>.</p>
        <ul class="starlist">
          <li>{STAR}<span>A phone-first design with your booking connected</span></li>
          <li>{STAR}<span>Service and pricing pages, with basic SEO</span></li>
          <li>{STAR}<span>A private preview link with tap-to-comment, plus 2 feedback rounds <span class="confirm">[confirm: 2 rounds]</span></span></li>
          <li>{STAR}<span>A domain the clinic owns. Always.</span></li>
        </ul>
      </div>
      <div class="pc-r">
        <p class="pay-h">How payment works</p>
        <div class="split" aria-hidden="true"><i></i><i></i></div>
        <div class="pay">
          <div><span class="pct">50% &middot; TO START</span><h4>Deposit</h4><p>Due to begin the build.</p></div>
          <div><span class="pct">50% &middot; AFTER LAUNCH</span><h4>Final payment</h4><p>Due after launch and post-launch verification, not before.</p></div>
        </div>
        <p class="stripe">Payments run through Stripe.</p>
        <a class="btn" href="book.html">Book a free call {ARROW}</a>
      </div>
    </div>
    <p class="price-foot">Pricing shown is for a standard build. <span class="ph">[Placeholder: Drew to confirm what counts as &ldquo;standard&rdquo;, such as the number of pages, and how extra revision rounds are handled.]</span></p>
  </div>
</section>

<section class="sec" id="care" data-name="Care plans">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{STAR}Care plans</p>
      <h2>After launch, <em>I keep it current.</em></h2>
      <p class="lede">Your site shouldn&rsquo;t go stale the week it launches. Pick a plan, or ask for work as you need it.</p>
    </div>
    <div class="care-grid">
      <article class="plan">
        <p class="kind">Care</p>
        <p class="pr">$99<small>/ month</small></p>
        <ul class="starlist">
          <li>{STAR}<span>Up to 3 small requests a month</span></li>
          <li>{STAR}<span>2&#8209;business&#8209;day turnaround</span></li>
        </ul>
      </article>
      <article class="plan hl">
        <p class="kind">Care Plus</p>
        <p class="pr">$199<small>/ month</small></p>
        <ul class="starlist">
          <li>{STAR}<span>Unlimited small requests, same 2&#8209;business&#8209;day turnaround</span></li>
          <li>{STAR}<span>A monthly check of your site and booking flow</span></li>
        </ul>
        <p class="small"><span class="ph">[Placeholder: Drew to confirm what the monthly check covers]</span></p>
      </article>
    </div>
    <div class="examples">
      <h3>What counts as a small request?</h3>
      <ul class="chips">
        <li>Updating a treatment price</li>
        <li>Adding a new provider bio</li>
        <li>Changing holiday hours</li>
        <li>Swapping photos</li>
        <li>Adding a promo banner</li>
      </ul>
      <p class="small"><span class="ph">[Placeholder: Drew to confirm the full definition of &ldquo;small request&rdquo;]</span></p>
    </div>
  </div>
</section>

<section class="sec white" id="bigger" data-name="Bigger projects">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{STAR}Bigger projects</p>
      <h2>Bigger changes, <em>priced before I start.</em></h2>
      <p class="lede">Anything beyond a small request gets a clear quote up front.</p>
    </div>
    <div class="rates">
      <div class="rate"><h3>A new service page</h3><p>Say you add microneedling and want a page for it.</p><span class="amt2">$150<small>per page</small></span></div>
      <div class="rate"><h3>A before-and-after gallery section</h3><p>Added to an existing page.</p><span class="amt2">$75<small>per section</small></span></div>
      <div class="rate"><h3>Switching booking platforms</h3><p>Reconnecting every &ldquo;Book&rdquo; button and testing the new flow.</p><span class="amt2">$75<small>per hour</small></span></div>
    </div>
  </div>
</section>

''' + cta_band("Have a project <em>in mind?</em>","Tell me about it on a free call, and you&rsquo;ll leave with a clear price.")

# ---------------- ABOUT ----------------
about=f'''<section class="sec" data-name="About Drew">
  <div class="wrap about-grid">
    <div class="photo" role="img" aria-label="Placeholder for a photo of Drew">
      <svg class="wm" aria-hidden="true"><use href="#mark"/></svg>
      <span class="ph">[Placeholder: photo of Drew. A friendly, natural headshot, ideally 4:5]</span>
    </div>
    <div class="about-copy">
      <p class="eyebrow">{STAR}About</p>
      <h1>Hi, I&rsquo;m Drew. <em>Nurse first, web builder second.</em></h1>
      <p><span class="ph">[Placeholder bio. Drew to rewrite in his own voice.]</span> I&rsquo;m a registered nurse in Tennessee who works in health IT. I started Kindline Studio because I kept seeing good clinics held back by websites that didn&rsquo;t reflect the care behind them.</p>
      <p>I work with a small number of clinics at a time, so you talk to me, not a ticket queue.</p>
      <ul class="creds"><li>{STAR}Registered Nurse</li><li>Based in Tennessee</li></ul>
      <p style="font-size:.88rem"><span class="ph">[Placeholder: RN license state/number, if Drew wants it shown]</span></p>
    </div>
  </div>
</section>

<section class="sec dark" data-name="How I work">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{STAR}How I work</p>
      <h2>Clinical sense, <em>applied to the web.</em></h2>
    </div>
    <div class="two">
      <article><h3>I speak your language</h3><p>I understand treatments and providers&rsquo; scope, so your pages explain things the way your team would at the front desk.</p></article>
      <article><h3>Careful with claims</h3><p>No overpromised results, and no miracle language. Your medical director has the final say on wording.</p></article>
    </div>
    <p class="disclaimer">Kindline is a web studio, not a law firm. I write with compliance in mind, but I can&rsquo;t provide legal advice. Your medical director or counsel has the last word on claims.</p>
  </div>
</section>

''' + cta_band("Want to talk it through? <em>I&rsquo;d like that.</em>","A free call, just you and me. No obligation.")

# ---------------- FAQ ----------------
MORPH='<svg class="morph" viewBox="-8 -8 16 16" aria-hidden="true"><path d="M0 -7Q0 -3.5 0 0Q3.5 0 7 0Q3.5 0 0 0Q0 3.5 0 7Q0 3.5 0 0Q-3.5 0 -7 0Q-3.5 0 0 0Q0 -3.5 0 -7Z" stroke-width="2.2"/></svg>'
faqs=[
 ('Who owns my domain?','<p>You do, always. Your domain is registered to the clinic, and I never hold it on your behalf. If we stop working together, it stays yours.</p>'),
 ('How long does a build take?','<p><span class="ph">[Placeholder: Drew to confirm a typical timeline, e.g. &ldquo;X&ndash;Y weeks from kickoff.&rdquo;]</span></p><p>It also depends on how quickly photos and approvals come back from your team.</p>'),
 ('Can my staff give feedback while it&rsquo;s being built?','<p>Yes. You get a private preview link where anyone on your team can tap a spot on the page and leave a note. Two feedback rounds are included. <span class="confirm">[confirm: 2 rounds]</span></p>'),
 ('Which booking tools does it work with?','<p>Most clinics already have a booking platform, and I connect the site to it with a link or an embedded booking page. I won&rsquo;t ask you to switch tools just for a website.</p><p><span class="ph">[Placeholder: Drew to list the platforms he is confident integrating with.]</span></p>'),
 ('What happens if something breaks?','<p>Tell me. I verify the site after launch, and fixing something I built is my job. On a care plan, requests are handled within 2 business days.</p><p><span class="ph">[Placeholder: Drew to confirm support terms for clinics without a care plan, and how urgent outages are handled.]</span></p>'),
 ('How does payment work?','<p>A 50% deposit to begin, and the final 50% after launch and post-launch verification. Payments run through Stripe. <a href="pricing.html">See pricing</a>.</p>'),
 ('Will a new site bring me more clients?','<p>I can&rsquo;t promise rankings or revenue, and no honest studio can. What I can do is make your site clear and easy to book from, so it isn&rsquo;t the thing in your way.</p>'),
]
items='\n'.join(f'      <details{" open" if i==0 else ""}><summary><span>{q}</span>{MORPH}</summary><div class="ans">{a}</div></details>' for i,(q,a) in enumerate(faqs))
faq=page_hero('Questions','Good things to <em>ask first.</em>','Don&rsquo;t see yours? Ask it on the free call.','Intro') + f'''
<section class="sec tight white" data-name="Questions">
  <div class="wrap">
    <div class="faq-list">
{items}
    </div>
  </div>
</section>

''' + cta_band("Still wondering <em>about something?</em>","Bring the question to a free call.")

# ---------------- BOOK ----------------
book=page_hero('Book a call','Let&rsquo;s look at your site <em>together.</em>','A free call about your clinic and your current website. No obligation, and no pressure.','Intro') + f'''
<section class="sec tight" data-name="Booking" data-hide-sticky>
  <div class="wrap book-grid">
    <div class="sched">
      <svg class="kbg" aria-hidden="true"><use href="#kline"/></svg>
      <h2>Pick a time</h2>
      <div class="slot">
        <span class="ph">[Placeholder: booking link or scheduler embed. Drew to supply]</span>
        <a class="btn" href="#" aria-disabled="true" onclick="return false">Book a free call {ARROW}</a>
      </div>
    </div>
    <div class="side">
      <div class="card">
        <h3>What we&rsquo;ll talk about</h3>
        <ul class="starlist">
          <li>{STAR}<span>Your clinic, and the treatments you most want people to book</span></li>
          <li>{STAR}<span>What&rsquo;s working on your current site, and what isn&rsquo;t</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>Prefer to reach out directly?</h3>
        <dl class="contact">
          <dt>Email</dt><dd><span class="ph">[Placeholder: email]</span></dd>
          <dt>Phone</dt><dd><span class="ph">[Placeholder: phone]</span></dd>
        </dl>
      </div>
    </div>
  </div>
</section>'''

pages=[
 ('index.html','Kindline Studio | Websites for med spas','Kindline Studio builds and looks after websites for med spas. Built by Drew, a registered nurse who works in health IT.','Home',home,None),
 ('process.html','How it works | Kindline Studio','Four steps from a free call to launch, with a private preview link so your team can comment on the site while it is built.','How it works',process,None),
 ('pricing.html','Pricing | Kindline Studio','Introductory website build price of $1,497, care plans from $99 a month, and clear rates for bigger projects.','Pricing',pricing,sticky('process.html','How it works')),
 ('about.html','About Drew | Kindline Studio','Kindline Studio is a solo web studio run by Drew, a registered nurse in Tennessee who works in health IT.','About',about,None),
 ('faq.html','FAQ | Kindline Studio','Straight answers to the questions med spa owners ask before a website build.','FAQ',faq,None),
 ('book.html','Book a free call | Kindline Studio','Book a free call with Kindline Studio about your clinic and your current website.','Book a call',book,''),
]
for f,t,d,n,b,s in pages:
    open(os.path.join(OUT,f),'w').write(page(f,t,d,n,b,s))
print('written',[p[0] for p in pages])
