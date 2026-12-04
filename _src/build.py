"""Builds every page of madebyoddwell.com.

Run from the repo root:  python3 _src/build.py
Edit copy in this file (pages) or _src/posts.py (blog), then run it and push.
"""
import json, os, html, datetime, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from posts import POSTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://madebyoddwell.com"
EMAIL = "emily@madebyoddwell.com"
IG = "https://www.instagram.com/madebyoddwell/"
LEGAL_NAME = "Oddwell"          # TODO: the LLC's legal name for the footer and legal pages
TODAY = "2026-12-03"
POST_DATE = "2026-12-01"

# ---------------------------------------------------------------- apps
# store: App Store URL, or "" while it's missing
APPS = [
    {"key": "wove", "name": "Wove", "letter": "W", "icon": "/img/apps/wove.jpg", "live": True,
     "store": "https://apps.apple.com/us/app/wove-score/id6755356871",
     "line": "Decodes fabric labels so you can shop with intention.",
     "promise": "Know what's in your clothes."},
    {"key": "cook", "name": "Cook Club", "letter": "C", "icon": "/img/apps/cook.jpg", "live": True,
     "store": "https://apps.apple.com/us/app/cook-club-meal-planner-list/id6829914322",
     "line": "Takes the deciding out of weeknight dinners.",
     "promise": "Less “what's for dinner?” More dinner."},
    {"key": "nell", "name": "Saved by Nell", "letter": "N", "live": False, "store": "",
     "line": "",
     "promise": ""},
]
APP_COUNT_WORD = "Two"

OFFERS = [
    {"id": "app-rescue", "name": "App Rescue", "price": "$400", "time": "About 1 week",
     "for": "You started an app in Lovable, Rork or another AI app builder and got stuck. I'll get it working.",
     "inc": ["A look at what you've built", "Fixes for what has you stuck", "The missing pieces finished", "Ready to submit to the App Store"]},
    {"id": "app-store-ready", "name": "App Store Ready", "price": "$500", "time": "1–2 weeks",
     "for": "Your app works. I'll get it launched and found.",
     "inc": ["App Store listing and keywords", "Screenshots", "Review prompt", "Paywall check", "Submission to App Review"]},
    {"id": "starter-app", "name": "Starter App", "price": "$1,500", "time": "2–3 weeks", "featured": True,
     "for": "One great idea, built and launched.",
     "inc": ["One core feature, done well", "Paywall so you can charge", "App Store listing and screenshots", "App Store launch"]},
    {"id": "custom-app", "name": "Custom App", "price": "$3,500", "time": "Quoted per project",
     "for": "A bigger app with more moving parts.",
     "inc": ["More screens and features", "Backend and accounts", "Integrations with other tools", "App Store launch"]},
]

KIT_MODULES = [
    ("Pick an idea worth paying for", "Prompts to pressure-test your idea and find competitors you didn't know about"),
    ("Name your app", "Names people can spell, find and remember, plus how to check they're available"),
    ("Set up the right way", "Apple Developer account, personal or LLC, GitHub, and your project brain file"),
    ("Build with Claude Code", "The prompt sequence from blank folder to a working app on your phone"),
    ("Get paid and get reviews", "Paywall, review prompt and share card, built in"),
    ("App Store SEO", "The fields that decide your ranking, with a keyword worksheet"),
    ("Pass App Review", "The checklist and what to do if you're rejected"),
    ("Grow it", "The faceless growth system I'm testing now, updated with real results"),
]

# ---------------------------------------------------------------- shell
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Instrument+Serif:ital@0;1&display=swap">')

# Analytics: paste the snippet from your analytics tool here (Plausible or GoatCounter).
ANALYTICS = ""

e = html.escape

import hashlib
ASSET_V = hashlib.md5((open(os.path.join(ROOT, "styles.css"), "rb").read() + open(os.path.join(ROOT, "site.js"), "rb").read())).hexdigest()[:8]

def mark():
    return '<span class="mark" aria-hidden="true">ow.</span>'

def header(current=""):
    items = [("/work/", "Work", "work"), ("/services/", "Services", "services"),
             ("/launch-kit/", "Launch Kit", "kit"), ("/blog/", "Blog", "blog"), ("/about/", "About", "about")]
    cur = ' aria-current="page"'
    lis = "\n        ".join(
        f'<li><a href="{h}"{cur if k == current else ""}>{l}</a></li>' for h, l, k in items)
    return f'''<header class="nav">
  <div class="wrap">
    <a class="logo" href="/" aria-label="Oddwell home">{mark()}<span class="wordmark-sm">oddwell.</span></a>
    <nav aria-label="Main">
      <ul>
        {lis}
        <li><a class="nav-cta" href="/start/">Start a project</a></li>
      </ul>
    </nav>
  </div>
</header>'''

FOOTER = f'''<footer>
  <div class="wrap foot">
    <div>
      <a class="logo" href="/">{mark()}<span class="wordmark-sm">oddwell.</span></a>
      <p class="small">Your Roman empires, <span class="solved">solved.</span><br>© 2026 {LEGAL_NAME} · {EMAIL}</p>
    </div>
    <ul>
      <li><a href="/work/">Work</a></li>
      <li><a href="/services/">Services</a></li>
      <li><a href="/start/">Start a project</a></li>
      <li><a href="/launch-kit/">Launch Kit</a></li>
      <li><a href="/blog/">Blog</a></li>
      <li><a href="/about/">About</a></li>
      <li><a href="{IG}" target="_blank" rel="noopener">Instagram</a></li>
      <li><a href="/privacy/">Privacy</a></li>
      <li><a href="/terms/">Terms</a></li>
    </ul>
  </div>
</footer>'''

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "Oddwell", "url": SITE + "/",
       "email": EMAIL, "founder": {"@type": "Person", "name": "Emily Hemphill"}, "sameAs": [IG]}

written = []

ROBOTS_NOINDEX = '\n<meta name="robots" content="noindex">'

def page(path, title, description, body, current="", schema=None, og_type="website", scripts=False, noindex=False):
    url = SITE + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": [ORG] + (schema or [])}, indent=1, ensure_ascii=False)
    js = f'\n<script src="/site.js?v={ASSET_V}" defer></script>' if scripts else ""
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">{ROBOTS_NOINDEX if noindex else ""}
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Oddwell">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#243126">
{FONTS}
<link rel="stylesheet" href="/styles.css?v={ASSET_V}">{js}
{ANALYTICS}
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
{header(current)}

{body}

{FOOTER}
</body>
</html>
'''
    out = os.path.join(ROOT, path.lstrip("/"))
    if out.endswith("/"):
        out += "index.html"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(doc)
    written.append(path)

# ---------------------------------------------------------------- pieces
def signup(id_suffix, button="Join the waitlist"):
    return f'''<form class="signup" data-form="waitlist" novalidate>
          <label for="wl-{id_suffix}">Email address</label>
          <input id="wl-{id_suffix}" name="email" type="email" autocomplete="email" placeholder="you@email.com" required>
          <button class="btn solid" type="submit">{button}</button>
        </form>'''

def waitlist_box(id_suffix, heading="Build and launch your app with AI. <span class=\"solved\">Step by step.</span>"):
    return f'''<aside class="waitlist-box" aria-label="Launch Kit waitlist">
        <p class="label">The App Launch Kit · Opening January</p>
        <h2>{heading}</h2>
        <p>The system behind my App Store apps, built with AI. Waitlist members get the founding price and first access.</p>
        {signup(id_suffix)}
        <p class="small-print">No spam. One email when the kit opens, plus the occasional build update. <a href="/launch-kit/">What's inside →</a></p>
      </aside>'''

def app_icon(a, size=""):
    if a.get("icon"):
        return f'<img class="app-icon img {size}" src="{a["icon"]}" alt="" width="64" height="64" loading="lazy">'
    return f'<span class="app-icon i-{a["key"]} {size}" aria-hidden="true">{a["letter"]}</span>'

def cap(s):
    return s[0].upper() + s[1:]

def post_list(posts):
    lis = []
    for p in posts:
        lis.append(f'''        <li><a href="/blog/{p["slug"]}/">
          <span class="meta">{p["category"]} · {p["minutes"]} min read</span>
          <div><h2>{cap(p["h1"])}</h2><p>{p["lede"]}</p></div>
          <span class="arrow" aria-hidden="true">→</span>
        </a></li>''')
    return '<ul class="post-list">\n' + "\n".join(lis) + "\n      </ul>"

# ---------------------------------------------------------------- home
strip = "\n          ".join(
    f'<a class="app-chip" href="/work/#{a["key"]}">{app_icon(a)}<span>{a["name"]}{"" if a.get("live") else " <em>(coming soon)</em>"}</span></a>' for a in APPS)

HOME_WL = waitlist_box("home", 'Rather build it yourself? <span class="solved">Join the waitlist.</span>')

home = f'''<main>
  <section class="hero">
    <div class="wrap">
      <p class="eyebrow label">An independent app studio</p>
      <div class="wordmark" aria-hidden="true">oddwell.</div>
      <div class="hero-grid">
        <h1 class="tagline">Your Roman empires, <span class="solved">solved.</span></h1>
        <div>
          <p class="lede">Some people can't stop thinking about the Roman Empire. We can't stop thinking about what's really in this sweater, or what's for dinner again. So we build apps for those things, with AI. Got a Roman empire of your own? We'll help you build it.</p>
          <div class="cta-row">
            <a class="btn solid" href="/start/">Start a project →</a>
            <a class="btn ghost" href="/launch-kit/">Join the Launch Kit waitlist</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <div class="ticker" aria-label="Everyday questions behind our apps">
    <div class="ticker-track">
      <ul><li>What is this sweater actually made of?</li><li>What are we eating tonight?</li><li>Where did I save that newborn sleep post?</li><li>Is linen worth it?</li><li>Why is deciding dinner harder than making it?</li><li>Does expensive mean natural fibers?</li><li>What should we build next?</li></ul>
      <ul aria-hidden="true"><li>What is this sweater actually made of?</li><li>What are we eating tonight?</li><li>Where did I save that newborn sleep post?</li><li>Is linen worth it?</li><li>Why is deciding dinner harder than making it?</li><li>Does expensive mean natural fibers?</li><li>What should we build next?</li></ul>
    </div>
  </div>

  <div class="wrap">
    <div class="app-strip home-strip">
      <span class="label lbl">Our apps</span>
      {strip}
    </div>
  </div>

  <section class="block" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head">
        <h2>How we work</h2>
        <p>The same three steps for my own apps and for yours.</p>
      </div>
      <div class="how">
        <div><span class="n">01</span><h3>Plan</h3><p>We pin down the one thing your app has to do well, who it's for and how it will make money. You get a clear scope and price before anything is built.</p></div>
        <div><span class="n">02</span><h3>Build</h3><p>I build it, and you test it on your own phone as it comes together. Nothing ships until it actually works.</p></div>
        <div><span class="n">03</span><h3>Launch</h3><p>Listing, keywords, screenshots and App Review, handled. Your app goes live in your own Apple Developer account.</p></div>
      </div>
      <div class="cta-row" style="margin-top:28px"><a class="btn solid" href="/services/">See services and prices →</a></div>
    </div>
  </section>

  <section class="block maker">
    <div class="wrap">
      {HOME_WL}
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="sec-head">
        <h2>From the blog</h2>
        <p>Honest notes on turning an idea into a real app.</p>
      </div>
      {post_list(POSTS[:3])}
      <p style="margin-top:24px"><a class="btn ghost" href="/blog/">All articles →</a></p>
    </div>
  </section>
</main>'''
page("/", "Oddwell | iOS Apps Built and Launched With AI",
     "Oddwell is an independent app studio. We build and launch iOS apps with AI for clients, and we're opening the App Launch Kit so you can build your own.",
     home, scripts=True, schema=[{"@type": "WebSite", "name": "Oddwell", "url": SITE + "/"}])

# ---------------------------------------------------------------- services
def offer_html(o):
    inc = "".join(f"<li>{i}</li>" for i in o["inc"])
    feat = " featured" if o.get("featured") else ""
    return f'''        <article class="offer{feat}" id="{o["id"]}">
          <span class="kicker">{o["time"]}</span>
          <h3>{o["name"]}</h3>
          <p class="for">{o["for"]}</p>
          <div class="price">From <strong>{o["price"]}</strong></div>
          <ul>{inc}</ul>
          <div class="meta"><span>Timeline</span><span>{o["time"]}</span></div>
          <a class="btn solid" href="/start/?offer={o["id"]}">Start a project →</a>
        </article>'''

services = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      <p class="eyebrow label">Services</p>
      <h1>Your app, built and <span class="solved">launched.</span></h1>
      <p class="lede">Four ways to work together, with clear starting prices. AI keeps the work fast and affordable, and I make sure your app actually works and gets approved. Stuck in Lovable, Rork or another AI app builder? Start with App Rescue.</p>
    </div>
  </section>

  <section class="block" style="padding-top:0">
    <div class="wrap">
      <div class="offers">
{chr(10).join(offer_html(o) for o in OFFERS)}
      </div>
      <div class="own-note">
        <p><strong>Your app lives in your own Apple Developer account.</strong> Oddwell builds and manages it as part of your team, so you always own it.</p>
        <p>Rather not manage an Apple account yourself? I can publish and host your app under Oddwell's developer account for an ongoing monthly fee. Just mention it when you start a project.</p>
      </div>
    </div>
  </section>

  <section class="block maker">
    <div class="wrap">
      <div class="sec-head"><h2>How a project runs</h2><p>Plan, build, launch. You see progress the whole way.</p></div>
      <div class="how">
        <div><span class="n">01</span><h3>Plan</h3><p>You fill in the project form. I reply within 2 business days, we talk it through, and you get a written scope and price.</p></div>
        <div><span class="n">02</span><h3>Build</h3><p>I build quickly and send test versions to your phone, so you can give feedback early.</p></div>
        <div><span class="n">03</span><h3>Launch</h3><p>I prepare your listing, keywords and screenshots, submit to App Review, and stay with you through launch.</p></div>
      </div>
    </div>
  </section>

  <section class="block" id="faq">
    <div class="wrap">
      <div class="sec-head"><h2>Questions</h2><p>Don't see yours? Ask it on the project form.</p></div>
      <div class="faq">
      <details><summary>What does “from” mean in the price?</summary><p>It's the starting price for that type of project. Your exact price depends on what your app needs, and you'll have it in writing before any work starts.</p></details>
      <details><summary>Do you build for Android?</summary><p>Oddwell focuses on iOS apps for iPhone. If you need Android too, mention it on the project form and we'll talk about options.</p></details>
      <details><summary>I already built an app with AI. Can you help me launch it?</summary><p>Yes. That's exactly what App Store Ready is for: listing, keywords, screenshots, a review prompt, a paywall check and submission.</p></details>
      <details><summary>I built my app in Lovable. Can you get it on the App Store?</summary><p>Often, yes. Lovable builds web apps, and Apple usually rejects apps that are just a website inside an app. So I look at what you've built and tell you the best path: turn it into a real iPhone app with the features Apple expects, or rebuild its core for iPhone. Either way, you get the plan and price before any work starts. App Rescue is the place to start.</p></details>
      <details><summary>Who owns the app?</summary><p>You do. By default your app lives in your own Apple Developer account. If you'd rather not run an account, Oddwell can host it under ours for a monthly fee.</p></details>
      </div>
    </div>
  </section>

  <section class="build-band">
    <div class="wrap">
      <h2>Ready to talk about your app? <span class="solved">Start here.</span></h2>
      <div>
        <p>Tell me what your app does and who it's for. I'll reply within 2 business days.</p>
        <div class="cta-row"><a class="btn cream" href="/start/">Start a project →</a></div>
      </div>
    </div>
  </section>
</main>'''
page("/services/", "App Development Services: Build and Launch Your iOS App | Oddwell",
     "App Rescue from $400, App Store Ready from $500, Starter App from $1,500, Custom App from $3,500. Oddwell builds and launches iOS apps with AI, and your app lives in your own Apple Developer account.",
     services, current="services",
     schema=[{"@type": "Service", "name": o["name"], "provider": {"@id": SITE + "/#org"},
              "description": o["for"] + " Includes: " + ", ".join(o["inc"]) + ".",
              "offers": {"@type": "Offer", "priceCurrency": "USD", "price": o["price"].replace("$", "").replace(",", ""),
                         "priceSpecification": {"@type": "PriceSpecification", "minPrice": o["price"].replace("$", "").replace(",", ""), "priceCurrency": "USD"}}}
             for o in OFFERS])

# ---------------------------------------------------------------- work
def work_card(a, n):
    status = '<span class="status live">On the App Store</span>' if a.get("live") else '<span class="status">Coming soon</span>'
    store = (f'<a class="store" href="{a["store"]}" target="_blank" rel="noopener"> View on the App Store</a>'
             if a["store"] else "")
    return f'''        <article class="tag {a["key"] if a["key"] != "nell" else "faith"}" id="{a["key"]}">
          <div class="tag-top"><span class="num">No. {n:03d}</span>{status}</div>
          <div class="tag-head">{app_icon(a, "lg")}<h3>{a["name"]}</h3></div>
          {f'<p class="promise">{a["promise"]}</p>' if a["promise"] else ""}
          {f'<p style="margin:0">{a["line"]}</p>' if a["line"] else ""}
          {store}
        </article>'''

work = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      <p class="eyebrow label">Work</p>
      <h1>Apps I've built and <span class="solved">launched.</span></h1>
      <p class="lede">Every Oddwell app started as an everyday question. Here's what we've made so far.</p>
    </div>
  </section>
  <section class="block" style="padding-top:0">
    <div class="wrap">
      <div class="tags three">
{chr(10).join(work_card(a, i + 1) for i, a in enumerate(APPS))}
      </div>
    </div>
  </section>
  <section class="build-band">
    <div class="wrap">
      <h2>Want yours on this page? <span class="solved">Let's build it.</span></h2>
      <div>
        <p>Client apps get launched in your own Apple Developer account, with Oddwell as part of your team.</p>
        <div class="cta-row"><a class="btn cream" href="/start/">Start a project →</a><a class="btn on-dark" href="/services/">See services</a></div>
      </div>
    </div>
  </section>
</main>'''
page("/work/", "Work: iOS Apps Built With AI by Oddwell",
     "Wove, Cook Club and Saved by Nell: iOS apps built and launched with AI by Oddwell.",
     work, current="work")

# ---------------------------------------------------------------- start
offer_opts = "".join(f'<option value="{o["name"]}" data-id="{o["id"]}">{o["name"]} (from {o["price"]})</option>' for o in OFFERS)
start = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      <p class="eyebrow label">Start a project</p>
      <h1>Tell me about your <span class="solved">app.</span></h1>
      <p class="lede">A few details help me give you a useful answer. I read every message myself and reply within 2 business days.</p>
    </div>
  </section>
  <section class="block" style="padding-top:0">
    <div class="wrap start-grid">
      <div>
        <form class="form" data-form="inquiry">
          <div class="field-row">
            <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
            <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          </div>
          <div class="field">
            <label for="f-app">What does the app do?</label>
            <span class="hint" id="f-app-hint">A few sentences is perfect. What problem does it solve?</span>
            <textarea id="f-app" name="app" aria-describedby="f-app-hint" required></textarea>
          </div>
          <div class="field"><label for="f-audience">Who is it for?</label><input id="f-audience" name="audience" required></div>
          <div class="field">
            <label for="f-offer">Which offer are you interested in?</label>
            <select id="f-offer" name="offer" required><option value="">Choose one</option>{offer_opts}<option value="Not sure yet">Not sure yet</option></select>
          </div>
          <div class="field-row">
            <div class="field">
              <label for="f-timeline">Timeline</label>
              <select id="f-timeline" name="timeline" required><option value="">Choose one</option><option>As soon as possible</option><option>In the next 1–2 months</option><option>In the next 3–6 months</option><option>Just exploring</option></select>
            </div>
            <div class="field">
              <label for="f-budget">Budget range</label>
              <select id="f-budget" name="budget" required><option value="">Choose one</option><option>Under $500</option><option>$500–$1,500</option><option>$1,500–$3,500</option><option>$3,500–$6,000</option><option>$6,000+</option><option>Not sure yet</option></select>
            </div>
          </div>
          <div class="field"><label for="f-notes">Anything else? <span style="font-weight:400;color:var(--ink-soft)">(optional)</span></label><textarea id="f-notes" name="notes" style="min-height:90px"></textarea></div>
          <button class="btn solid" type="submit">Send project details</button>
        </form>
      </div>
      <aside class="start-aside">
        <h2>What happens next</h2>
        <ol>
          <li>I read your details and reply within 2 business days.</li>
          <li>We talk through the idea and what version one needs.</li>
          <li>You get a written scope, timeline and price.</li>
        </ol>
        <p style="margin:0;color:var(--ink-soft)">Prefer email? Write to <strong style="color:var(--ink)">{EMAIL}</strong></p>
      </aside>
    </div>
  </section>
</main>
<script>
  (function () {{
    var id = new URLSearchParams(location.search).get("offer");
    if (!id) return;
    var opt = document.querySelector('#f-offer option[data-id="' + id + '"]');
    if (opt) opt.selected = true;
  }})();
</script>'''
page("/start/", "Start a Project | Oddwell",
     "Tell Oddwell about your app idea. Share what it does, who it's for, your timeline and budget, and get a reply within 2 business days.",
     start, scripts=True)

# ---------------------------------------------------------------- launch kit (waitlist)
mods = "\n".join(f"        <li><strong>{t}</strong><span>{d}</span></li>" for t, d in KIT_MODULES)
kit = f'''<main>
  <section class="kit-hero">
    <div class="wrap">
      <p class="eyebrow label">The Oddwell App Launch Kit · Waitlist</p>
      <h1>Build and launch your app with AI. <span class="solved">Step by step.</span></h1>
      <p class="lede">The Oddwell App Launch Kit is the exact system behind the Oddwell apps on the App Store, built with AI alongside a full-time job.</p>
      {signup("kit-top")}
      <p class="small-print">Waitlist members get the founding price and first access in January.</p>
    </div>
  </section>

  <section class="block" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head"><h2>What's inside</h2><p>Eight modules, from idea to growth.</p></div>
      <ol class="modules">
{mods}
      </ol>
      <p class="delivered">Delivered as a Notion template, a prompt library and starter files, with free updates.</p>
    </div>
  </section>

  <section class="why-box">
    <div class="wrap">
      <h2>Why a waitlist?</h2>
      <div>
        <p>I'm testing every step on a brand-new app build right now, so nothing in the kit is untested when it reaches you.</p>
        {signup("kit-bottom")}
        <p class="small-print">No spam. One email when the kit opens, plus the occasional build update.</p>
        <p class="sig" style="margin-top:22px">— Emily, founder of Oddwell</p>
      </div>
    </div>
  </section>
</main>'''
page("/launch-kit/", "The App Launch Kit: Build and Launch Your App With AI | Oddwell",
     "Join the waitlist for the Oddwell App Launch Kit: the step-by-step system for building and launching an iOS app with AI. Founding price and first access in January.",
     kit, current="kit", scripts=True)

# ---------------------------------------------------------------- blog index + posts
def fmt_date(d):
    return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")

blog = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      <p class="eyebrow label">The Oddwell blog</p>
      <h1>Build an app <span class="solved">with AI.</span></h1>
      <p class="lede">Honest, specific notes on building and launching iOS apps with AI, from someone doing it with a full-time job.</p>
    </div>
  </section>
  <section class="block" style="padding-top:0">
    <div class="wrap">
      {post_list(POSTS)}
      {waitlist_box("blog")}
    </div>
  </section>
</main>'''
page("/blog/", "Blog: Build and Launch an App With AI | Oddwell",
     "Guides to building and launching an iOS app with AI: turning an idea into an app, what it costs, choosing how to build, and validating your idea.",
     blog, current="blog", scripts=True,
     schema=[{"@type": "Blog", "name": "The Oddwell blog", "url": SITE + "/blog/", "publisher": {"@id": SITE + "/#org"}}])

for i, p in enumerate(POSTS):
    rel = POSTS[(i + 1) % len(POSTS)]
    h1 = cap(p["h1"])
    body = f'''<main>
  <article class="article">
    <div class="wrap">
      <p class="crumbs"><a href="/blog/">Blog</a> / {p["category"]}</p>
      <h1>{h1}</h1>
      <p class="lede">{p["lede"]}</p>
      <div class="byline">{mark()}<span>By Emily Hemphill, founder of Oddwell · <time datetime="{p.get("date", POST_DATE)}">{fmt_date(p.get("date", POST_DATE))}</time> · {p["minutes"]} min read</span></div>
      <div class="prose">
{p["body"].strip()}
      </div>
      {waitlist_box("post")}
      <nav class="related" aria-label="More articles"><h2>Read next</h2><ul><li><a href="/blog/{rel["slug"]}/">{cap(rel["h1"])} →</a></li><li><a href="/services/">Want it built for you? See services →</a></li></ul></nav>
    </div>
  </article>
</main>'''
    schema = [{"@type": "BlogPosting", "headline": h1, "description": p["meta"],
               "datePublished": p.get("date", POST_DATE), "dateModified": TODAY,
               "author": {"@type": "Person", "name": "Emily Hemphill"},
               "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + f'/blog/{p["slug"]}/'}]
    page(f'/blog/{p["slug"]}/', p["title"] + " | Oddwell", p["meta"], body, current="blog",
         schema=schema, og_type="article", scripts=True)

# ---------------------------------------------------------------- about
about = f'''<main>
  <article class="article">
    <div class="wrap">
      <p class="eyebrow label">About</p>
      <h1>Hi, I'm Emily. I turn everyday frustrations into <span class="solved" style="color:var(--terracotta);font-weight:400">apps.</span></h1>
      <div class="prose">
        <p>I have a full-time job, a family, and a habit of falling down rabbit holes. Oddwell is where a few of those rabbit holes turned into real apps.</p>
        <p><strong>Wove started with my fertility journey.</strong> I was reading about everything that might affect my hormones, and I kept running into the synthetic fabrics and microplastics in our clothes. Then I spent hours trying to find plain cotton trousers and found mostly polyester, plus labels I couldn't decode. So I built Wove to tell you what's actually in your clothes.</p>
        <p><strong>Cook Club was my husband's idea.</strong> He's the one in our house who always has a new idea, and then expects me to deliver on it. Probably smart, because I always do. One night he pitched a social platform for chefs and food bloggers, and that conversation grew into Cook Club.</p>
        <p><strong>Saved by Nell came from all those saved recipes.</strong> Once I started saving recipes, I realized I save a <em>lot</em>: screenshots, links, and that one post about newborn sleep I swore I'd come back to. I could never find any of it again, so I built Nell.</p>
        <p>I build every app with AI, and along the way I've learned what works, what doesn't and what the App Store actually expects. Now I'm sharing that two ways: building apps for people who'd rather have it done for them, and putting my process into the App Launch Kit for people who want to build their own.</p>
        <p>No hype and no income promises. Just honest, specific help getting a real app into the App Store.</p>
      </div>
      <div class="both-ctas">
        <a class="btn solid" href="/start/">Start a project →</a>
        <a class="btn ghost" href="/launch-kit/">Join the Launch Kit waitlist</a>
      </div>
    </div>
  </article>
</main>'''
page("/about/", "About Oddwell and Founder Emily Hemphill",
     "Oddwell is an independent app studio founded by Emily Hemphill. We build and launch iOS apps with AI.",
     about, current="about")

# ---------------------------------------------------------------- legal
privacy = f'''<main>
  <article class="article legal">
    <div class="wrap">
      <p class="eyebrow label">Legal</p>
      <h1>Privacy policy</h1>
      <p class="updated">Last updated {fmt_date(TODAY)}</p>
      <div class="prose">
        <p>This policy explains what information {LEGAL_NAME} (“Oddwell,” “I,” “we”) collects through madebyoddwell.com and how it's used.</p>
        <h2>What I collect</h2>
        <ul>
          <li><strong>Email signups:</strong> your email address (and first name, if you give it) when you join the waitlist or request a download.</li>
          <li><strong>Project inquiries:</strong> the details you enter on the Start a project form, such as your name, email and app idea.</li>
          <li><strong>Website analytics:</strong> anonymous, aggregated visit data such as pages viewed and the site that referred you. This doesn't use advertising cookies or identify you personally.</li>
        </ul>
        <h2>How I use it</h2>
        <ul>
          <li>To send the emails you signed up for, such as Launch Kit news and build updates</li>
          <li>To reply to your project inquiry</li>
          <li>To understand which pages are useful and improve the site</li>
        </ul>
        <p>I don't sell your personal information.</p>
        <h2>Services that process your information</h2>
        <p>Email signups and inquiries are stored with my email marketing provider, Kit. Inquiry details may also be delivered to my inbox by a form-delivery service. These providers process your information on my behalf.</p>
        <h2>Unsubscribing and your choices</h2>
        <p>Every email includes an unsubscribe link. You can also ask me to see, correct or delete the information I hold about you by emailing <strong>{EMAIL}</strong>.</p>
        <h2>Children</h2>
        <p>This site isn't directed to children under 13, and I don't knowingly collect their information.</p>
        <h2>Changes</h2>
        <p>If this policy changes, I'll update the date at the top of this page.</p>
        <h2>Contact</h2>
        <p>Questions? Email <strong>{EMAIL}</strong>.</p>
      </div>
    </div>
  </article>
</main>'''
page("/privacy/", "Privacy Policy | Oddwell", "How Oddwell collects and uses information from madebyoddwell.com.", privacy)

terms = f'''<main>
  <article class="article legal">
    <div class="wrap">
      <p class="eyebrow label">Legal</p>
      <h1>Terms of use</h1>
      <p class="updated">Last updated {fmt_date(TODAY)}</p>
      <div class="prose">
        <p>These terms apply to your use of madebyoddwell.com, operated by {LEGAL_NAME}. By using the site, you agree to them.</p>
        <h2>Content on this site</h2>
        <p>Articles and guides are for general information. They're based on my own experience building apps and aren't legal, tax or financial advice. Results vary, and nothing on this site is a promise of income, downloads or any other outcome.</p>
        <h2>Client projects</h2>
        <p>Prices shown on the Services page are starting prices. Each client project is covered by its own written agreement, which sets out the scope, price, timeline and ownership.</p>
        <h2>Digital products</h2>
        <p>Purchases of digital products, such as the App Launch Kit, are licensed for your personal use and may not be resold or shared. Specific purchase and refund terms are shown at checkout.</p>
        <h2>Intellectual property</h2>
        <p>The Oddwell name, logo and site content belong to {LEGAL_NAME}. Please don't copy or republish them without permission.</p>
        <h2>Limitation of liability</h2>
        <p>The site is provided “as is.” To the extent the law allows, {LEGAL_NAME} isn't liable for losses arising from your use of the site or its content.</p>
        <h2>Changes</h2>
        <p>I may update these terms and will change the date at the top when I do.</p>
        <h2>Contact</h2>
        <p>Email <strong>{EMAIL}</strong>.</p>
      </div>
    </div>
  </article>
</main>'''
page("/terms/", "Terms of Use | Oddwell", "Terms for using madebyoddwell.com and Oddwell's content and products.", terms)

# ---------------------------------------------------------------- redirect old /build/ to /services/
os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
with open(os.path.join(ROOT, "build", "index.html"), "w") as f:
    f.write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Moved to Services | Oddwell</title>
<link rel="canonical" href="{SITE}/services/">
<meta http-equiv="refresh" content="0; url=/services/">
<meta name="robots" content="noindex">
</head><body><p>This page moved to <a href="/services/">Services</a>.</p></body></html>
''')

# ---------------------------------------------------------------- 404
page("/404.html", "Page not found | Oddwell", "This page could not be found.", '''<main>
  <section class="page-hero">
    <div class="wrap">
      <p class="eyebrow label">Page not found</p>
      <h1>This page wandered <span class="solved">off.</span></h1>
      <p class="lede">The link may be old or mistyped. Try the homepage, the blog, or start a project.</p>
      <div class="cta-row"><a class="btn solid" href="/">Go to the homepage →</a><a class="btn ghost" href="/blog/">Read the blog</a></div>
    </div>
  </section>
</main>''')

# ---------------------------------------------------------------- waitlist confirmed (Kit redirects here)
page("/youre-in/", "You're In | Oddwell App Launch Kit", "You're confirmed on the Oddwell App Launch Kit waitlist.", f'''<main>
  <section class="page-hero">
    <div class="wrap">
      <p class="eyebrow label">App Launch Kit waitlist</p>
      <h1>You're <span class="solved">in.</span></h1>
      <p class="lede">Thanks for confirming. You're on the App Launch Kit waitlist, and I'll email you the day it opens with first access and the founding price.</p>
      <p class="lede">While you wait, the blog covers how to turn an idea into a real app, what it costs and how to tell if your idea is worth building.</p>
      <div class="cta-row"><a class="btn solid" href="/blog/">Read the blog →</a><a class="btn ghost" href="/work/">See the Oddwell apps</a></div>
      <p class="lede" style="font-size:1rem">Say hi on <a href="{IG}" target="_blank" rel="noopener">Instagram</a>, or just reply to any email from me.</p>
    </div>
  </section>
</main>''', noindex=True)

# ---------------------------------------------------------------- sitemap + robots
urls = ["/", "/work/", "/services/", "/start/", "/launch-kit/", "/blog/", "/about/", "/privacy/", "/terms/"] + \
       [f'/blog/{p["slug"]}/' for p in POSTS]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
sm += "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls)
sm += "</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /_src/\n\nSitemap: {SITE}/sitemap.xml\n")

print("\n".join(written))
