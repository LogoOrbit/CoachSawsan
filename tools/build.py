#!/usr/bin/env python3
"""Builds the static Coach Sawsan website into ../public.

Run:  python3 tools/build.py
All page text lives in this file. Images are in public/assets/img (sizes listed in tools/image-sizes.json).
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
SIZES = json.loads((ROOT / "tools" / "image-sizes.json").read_text())

SITE = "https://coachsawsan.com"
PHONE = "+1 (719) 225-6176"
TEL = "tel:+17192256176"
WA = "https://wa.me/17192256176"
EMAIL = "me@coachsawsan.com"
CALENDLY = "https://calendly.com/coach_sawsan"
SOCIAL = {
    "Facebook": "https://www.facebook.com/CoachSawsanEsbaitah/",
    "Instagram": "https://www.instagram.com/coachsawsan/",
    "TikTok": "https://www.tiktok.com/@swsan7175",
    "LinkedIn": "https://www.linkedin.com/in/coach-sawsan-72726410/",
    "Threads": "https://www.threads.com/@coachsawsan",
}
ASSET_V = "4"
e = html.escape

# ---------------------------------------------------------------- icons
ICON = {
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.98L2 22l5.17-1.5A9.9 9.9 0 1 0 12.04 2m0 18.1a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3.07.9.92-3-.2-.31a8.2 8.2 0 1 1 6.85 3.74m4.5-6.13c-.25-.12-1.46-.72-1.69-.8-.23-.09-.39-.13-.56.12-.16.24-.64.8-.78.96-.15.17-.29.19-.54.06a6.7 6.7 0 0 1-3.35-2.93c-.25-.44.25-.4.73-1.35.08-.16.04-.3-.02-.42l-.76-1.83c-.2-.48-.4-.41-.56-.42h-.47a.9.9 0 0 0-.65.3 2.7 2.7 0 0 0-.85 2.02 4.7 4.7 0 0 0 .99 2.5 10.8 10.8 0 0 0 4.13 3.65c1.54.66 2.14.72 2.91.6.47-.07 1.46-.6 1.66-1.17.2-.58.2-1.07.15-1.17-.07-.1-.23-.17-.48-.29"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/></svg>',
    "calendar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
    "Facebook": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.87.25-1.46 1.5-1.46H16.6V4.46A21 21 0 0 0 14.3 4.3c-2.3 0-3.8 1.4-3.8 3.95v2.25H7.9v3h2.6V21z"/></svg>',
    "Instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".9" fill="currentColor" stroke="none"/></svg>',
    "TikTok": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 3c.3 2.1 1.5 3.5 3.6 3.7v2.9a7 7 0 0 1-3.6-1.1v6.6c0 3.4-2.4 5.9-5.8 5.9A5.6 5.6 0 0 1 5.2 15.4c0-3.4 2.8-5.9 6.4-5.6v3a2.7 2.7 0 0 0-3.4 2.6 2.7 2.7 0 0 0 2.7 2.7c1.6 0 2.7-1.1 2.7-3V3z"/></svg>',
    "LinkedIn": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2 2 0 1 1 0 4 2 2 0 0 1 0-4M3.2 9h3.6v12H3.2zm6.1 0h3.4v1.65h.05c.48-.9 1.65-1.85 3.4-1.85 3.63 0 4.3 2.39 4.3 5.5V21h-3.58v-5.95c0-1.42-.03-3.25-1.98-3.25-1.98 0-2.29 1.55-2.29 3.15V21H9.3z"/></svg>',
    "Threads": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.9 11.1a6 6 0 0 0-.23-.1c-.13-2.47-1.48-3.88-3.75-3.9h-.03c-1.36 0-2.49.58-3.18 1.63l1.25.86c.52-.79 1.33-.96 1.93-.96h.02c.75 0 1.32.22 1.68.65.27.31.44.74.53 1.29a9.6 9.6 0 0 0-2.13-.1c-2.14.12-3.52 1.37-3.43 3.11.05.88.49 1.64 1.24 2.14.64.42 1.46.62 2.31.58 1.13-.06 2.01-.49 2.62-1.27.47-.6.76-1.36.89-2.33.54.33.94.76 1.16 1.27.38.88.4 2.32-.77 3.49-1.03 1.02-2.26 1.47-4.13 1.48-2.07-.02-3.64-.68-4.66-1.98-.96-1.22-1.45-2.97-1.47-5.22.02-2.25.51-4 1.47-5.22 1.02-1.3 2.59-1.96 4.66-1.98 2.09.02 3.68.68 4.74 1.99.52.64.91 1.44 1.17 2.38l1.47-.39a7.9 7.9 0 0 0-1.49-3.02C17.5 3.2 15.56 2.38 13.05 2.36h-.01c-2.5.02-4.43.84-5.73 2.46C6.15 6.27 5.55 8.29 5.53 10.83v.01c.02 2.54.62 4.56 1.78 6.01 1.3 1.63 3.23 2.46 5.73 2.47h.01c2.22-.01 3.79-.6 5.08-1.88 1.69-1.69 1.64-3.81 1.08-5.11-.4-.93-1.16-1.69-2.2-2.19zm-3.88 3.64c-.93.05-1.9-.37-1.95-1.27-.04-.66.47-1.4 2-1.49l.53-.01c.56 0 1.08.05 1.55.16-.18 2.2-1.21 2.56-2.13 2.61"/></svg>',
}

# ---------------------------------------------------------------- content
SPECIALTIES = [
    {
        "slug": "break-through", "name": "Breakthrough Coaching", "short": "Break Through",
        "img": "breakthrough-coaching", "alt": "Illustration of people working inside a mind, representing breakthrough coaching",
        "excerpt": "You need to be heard, seen, and understood. Breakthrough coaching uncovers the root causes behind the challenges you face.",
    },
    {
        "slug": "neuro-linguistic-programming-nlp", "name": "Neuro-Linguistic Programming (NLP)", "short": "NLP",
        "img": "nlp-two-minds", "alt": "Two minds connecting, illustrating neuro-linguistic programming",
        "excerpt": "Shift negative thought patterns and process loops by changing the way you speak to yourself.",
    },
    {
        "slug": "hypnotherapy", "name": "Hypnotherapy", "short": "Hypnotherapy",
        "img": "hypnotherapy", "alt": "Client relaxing during a hypnotherapy session",
        "excerpt": "For those who feel ready, hypnosis can be a powerful component of an effective plan for change.",
    },
    {
        "slug": "positive-psychology", "name": "Positive Psychology", "short": "Positive Psychology",
        "img": "positive-psychology", "alt": "Woman covered in colorful paint, representing positive transformation",
        "excerpt": "Step out of fix-it mode. What we focus on creates our reality, so we focus on what is working.",
    },
    {
        "slug": "psychoneuroimmunology-pni", "name": "Psychoneuroimmunology (PNI)", "short": "PNI",
        "img": "psychoneuroimmunology", "alt": "Illustration of mind and body connections, representing psychoneuroimmunology",
        "excerpt": "Explore how your mind can influence your physical health, pain and overall wellness.",
    },
    {
        "slug": "sound-healing", "name": "Sound Healing", "short": "Sound Healing",
        "img": "singing-bowl", "alt": "Tibetan singing bowl played during a sound healing session",
        "excerpt": "Tibetan singing bowls guide you into a calm, meditative state. In person near Tyler, Texas.",
    },
]

TESTIMONIALS = [
    ("Ahmed A.", "Feeling down 24/7 from everything and everyone around me: work, family or friends, so I decided to limit my relationships. Feeling that no one appreciated me was killing me every day, till I found my coach. She changed all my wrong beliefs. What a relief: I have changed 160% in 3 sessions. I would never have guessed that I had childhood issues, but I feel much more confident now. Thanks, coach."),
    ("Nadia H.", "I was afraid to die of my bulimia. I kept it a secret for years till I suffered from depression and anxiety. I never thought I would be fine and normal one day, but after the second session I had my first meal without throwing up or feeling guilty. It has been a year now and I am totally fine, thanks to God and Coach Sawsan."),
    ("Mona A.", "I managed to control my negative emotions. For the first time, talking to my husband didn’t end in a fight. That’s not all: I talked calmly and nicely, he listened, understood and agreed. It felt like heaven."),
    ("Sahar M.", "After the first session my mom looked different. She started smiling again. She overcame her fear of driving and went shopping the next day. The progress in her condition was amazing."),
]

SH_OFFERS = [
    ("Private Session", "$130", "", "1 hour · One-on-one", "Shaped around what you need that day."),
    ("Home Visit Session", "$150", "", "", "I bring the bowls to you, so you can relax in the comfort of your own home."),
    ("Group Sound Bath", "$100", "per person", "1 hour · Up to 3 people", "A shared, restful immersion in sound."),
    ("Events & Workplaces", "Inquire", "", "", "Sessions for retreats, teams and celebrations."),
]

SH_FAQ = [
    ("What is sound healing?", "Sound healing uses the vibration and resonance of Tibetan singing bowls to guide you into a calm, meditative state. You simply lie down, close your eyes and listen."),
    ("What happens during a sound healing session?", "We start with a short conversation about how you are feeling. Then you rest on a mat with blankets while the sound of the bowls washes over you. At the end you take a few quiet minutes before heading back into your day."),
    ("Do I need any experience?", "No. There is nothing to do and nothing to get right. You just lie down, close your eyes and listen."),
    ("What should I bring or wear?", "Comfortable clothes and an open mind. Mats, blankets and pillows are provided."),
    ("How much does a sound healing session cost?", "A 1-hour private session is $130. A home visit session is $150. A group sound bath is $100 per person for up to 3 people. Sessions for events, retreats and workplaces are priced on request."),
    ("Do you offer sound healing at home?", "Yes. With a home visit session ($150), Coach Sawsan brings the singing bowls to you so you can relax in the comfort of your own home."),
    ("Where are sessions held?", "Sound healing sessions are offered in person near Tyler, Texas, and as home visits."),
    ("Can I book sound healing for a group, retreat or workplace?", "Yes. Group sound baths are available for up to 3 people at $100 per person, and custom sessions are available for retreats, teams and celebrations. Call +1 (719) 225-6176 to inquire."),
    ("How do I book a sound healing session?", "Call or text +1 (719) 225-6176, or book online on the booking page."),
]

CERTS = {
    "hms": ("Harvard Medical School", "Continuing medical education", "logo-harvard-medical-school", [
        ("hms-coaching-leadership-healthcare", "Coaching in Leadership and Healthcare"),
        ("hms-cognitive-behavioral-therapy", "Cognitive Behavioral Therapy: Clinical State of the Art"),
        ("hms-neurology-psychiatry-women", "Update on Neurology and Psychiatry of Women"),
        ("hms-sex-sexuality-gender", "Sex, Sexuality, and Gender: The Transition to Adulthood"),
    ]),
    "rsci": ("Robert Simic Coaching Institute", "Coaching certifications", "logo-robert-simic", [
        ("rsci-life-coach", "Certified Life Coach"),
        ("rsci-nlp-coach", "NLP Coach"),
        ("rsci-nlp-practitioner", "NLP Practitioner"),
        ("rsci-hypnotist", "Hypnotist"),
        ("rsci-coach", "RSCI Coach"),
        ("rsci-time-paradigm-techniques", "Time Paradigm Techniques Practitioner"),
        ("rsci-personal-breakthrough-experience", "Personal Breakthrough Experience"),
    ]),
}

ABOUT_TEXT = "Life coaching is about taking you from where you are to where you want to be. Investing in yourself is important. Discerning your purpose in life requires clear direction. My role as a life coach is to guide you to release the negativity, embrace your true self, and build the life you’ve always wanted."

BUSINESS_LD = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": ["LocalBusiness", "ProfessionalService"], "@id": SITE + "/#business",
            "name": "Coach Sawsan", "url": SITE + "/",
            "description": "Certified life coach offering breakthrough coaching, NLP, hypnotherapy, positive psychology, PNI coaching and Tibetan singing bowl sound healing near Tyler, Texas and online worldwide.",
            "logo": SITE + "/assets/img/logo-ink-306.webp",
            "image": SITE + "/assets/img/hero-circle-900.webp",
            "telephone": "+1-719-225-6176", "email": EMAIL, "priceRange": "$100-$200",
            "address": {"@type": "PostalAddress", "addressLocality": "Tyler", "addressRegion": "TX", "addressCountry": "US"},
            "areaServed": [{"@type": "City", "name": "Tyler, Texas"}, {"@type": "State", "name": "Texas"}, "Worldwide (online coaching)"],
            "founder": {"@id": SITE + "/#sawsan"},
            "sameAs": list(SOCIAL.values()),
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Coaching & Sound Healing", "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Private Sound Healing Session", "url": SITE + "/sound-healing/"}, "price": "130", "priceCurrency": "USD"},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Home Visit Sound Healing Session", "url": SITE + "/sound-healing/"}, "price": "150", "priceCurrency": "USD"},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Group Sound Bath (per person)", "url": SITE + "/sound-healing/"}, "price": "100", "priceCurrency": "USD"},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Life Coaching / Breakthrough Session (online)", "url": SITE + "/coaching/"}, "price": "200", "priceCurrency": "USD"},
            ]},
        },
        {
            "@type": "Person", "@id": SITE + "/#sawsan", "name": "Sawsan Isbaitah", "alternateName": "Coach Sawsan",
            "jobTitle": "Certified Life Coach & Sound Healing Practitioner", "url": SITE + "/about/",
            "image": SITE + "/assets/img/sawsan-portrait-red-640.webp", "worksFor": {"@id": SITE + "/#business"},
            "sameAs": list(SOCIAL.values()), "award": "Johnson & Johnson Leadership Award",
            "hasCredential": [
                {"@type": "EducationalOccupationalCredential", "credentialCategory": "certificate", "name": t,
                 "recognizedBy": {"@type": "Organization", "name": org}}
                for key, (org, _, _, items) in CERTS.items() for _, t in items
            ],
        },
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Coach Sawsan", "publisher": {"@id": SITE + "/#business"}},
    ],
}


# ---------------------------------------------------------------- helpers
def img(base, alt, sizes="100vw", cls="", eager=False):
    """Responsive <img> from public/assets/img/<base>-<width>.webp files."""
    widths = sorted(SIZES[base], key=lambda d: d[0])
    ss = ", ".join(f"/assets/img/{base}-{w}.webp {w}w" for w, h in widths)
    w, h = widths[-1]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="/assets/img/{base}-{w}.webp" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" {load}{c}>'


SEAL = '<img src="/assets/img/seal-220.webp" width="220" height="217" alt="" aria-hidden="true" class="{cls}" loading="lazy">'


def seal(cls):
    return SEAL.replace("{cls}", cls)


def socials():
    return "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="Coach Sawsan on {n}">{ICON[n]}</a>' for n, u in SOCIAL.items())


NAV = [("/coaching/", "Life Coaching"), ("/sound-healing/", "Sound Healing"), ("/about/", "About"), ("/booking/", "Contact")]


def header(path):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if path.startswith(h) else ""}>{t}</a>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Coach Sawsan, home"><img src="/assets/img/logo-ink-306.webp" width="306" height="201" alt="Coach Sawsan: life is 10% what you take, 90% how you take it"></a>
    <button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Main">{links}<a class="btn btn-seal" href="/booking/">Book a session</a></nav>
  </div>
</header>'''


def footer():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-brand">
        <img src="/assets/img/logo-white-306.webp" width="306" height="201" alt="Coach Sawsan" loading="lazy">
        <p>Life coaching online, worldwide. Tibetan singing bowl sound healing near Tyler, Texas.</p>
        <div class="socials">{socials()}</div>
      </div>
      <div><h4>Work with me</h4><ul>
        <li><a href="/coaching/">Life Coaching</a></li><li><a href="/sound-healing/">Sound Healing</a></li><li><a href="/booking/">Book a session</a></li><li><a href="/about/">About Sawsan</a></li><li><a href="/about/#credentials">Credentials</a></li></ul></div>
      <div><h4>Specialties</h4><ul>
        <li><a href="/break-through/">Breakthrough Coaching</a></li><li><a href="/neuro-linguistic-programming-nlp/">NLP</a></li><li><a href="/hypnotherapy/">Hypnotherapy</a></li><li><a href="/positive-psychology/">Positive Psychology</a></li><li><a href="/psychoneuroimmunology-pni/">Psychoneuroimmunology</a></li></ul></div>
      <div><h4>Say hello</h4><ul>
        <li><a href="{TEL}">{PHONE}</a></li><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Tyler, Texas · serving the world</li></ul></div>
    </div>
    <div class="foot-word" aria-hidden="true">90% how you take it</div>
    <div class="foot-bottom"><span>© <span data-year>2026</span> Coach Sawsan. All rights reserved.</span><span>Life is 10% what you take, 90% how you take it.</span></div>
  </div>
</footer>
<div class="actionbar"><a class="btn btn-seal" href="{TEL}">{ICON["phone"]}Call</a><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">{ICON["whatsapp"]}WhatsApp</a></div>'''


def layout(path, title, desc, body, schema=(), og="/assets/img/hero-circle-900.webp", head_extra=""):
    ld = "".join('<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False, separators=(",", ":")) + "</script>\n" for s in schema)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta name="theme-color" content="#f6f1e9">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Coach Sawsan">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32">
<link rel="icon" href="/assets/img/favicon-192.png" sizes="192x192">
<link rel="apple-touch-icon" href="/assets/img/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&family=Raleway:wght@500;600;700&display=swap">
<link rel="stylesheet" href="/assets/css/site.css?v={ASSET_V}">
{head_extra}{ld}</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/js/site.js?v={ASSET_V}" defer></script>
</body>
</html>
'''


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}


def crumbs_html(items):
    return '<ol class="crumbs">' + "".join(
        f'<li><a href="{p}">{e(n)}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{e(n)}</li>'
        for i, (n, p) in enumerate(items)) + "</ol>"


def kicker(t):
    return f'<p class="kicker">{t}</p>'


def page_hero(items, label, h1, lede, ctas="", media=""):
    return f'''<section class="page-hero{'' if media else ' solo'}">
  <div class="wrap">
    <div class="rv">{crumbs_html(items)}{kicker(label)}<h1>{h1}</h1><p class="lede">{lede}</p>{ctas}</div>
    {media}
  </div>
</section>'''


def cta(title="Your next chapter starts with <em>one conversation.</em>", text="Book online, or call to talk it through first. No pressure, no script, just a conversation about where you are and where you want to be."):
    return f'''<section class="sec on-seal cta">
  <div class="wrap rv">
    {seal("cta-seal")}
    <h2>{title}</h2>
    <p class="lede">{text}</p>
    <div class="btns"><a class="btn btn-white" href="/booking/">{ICON["calendar"]}Book a session</a><a class="btn btn-line" href="{TEL}">{ICON["phone"]}{PHONE}</a></div>
  </div>
</section>'''


def offers_html(offers):
    out = ""
    for name, price, unit, meta, desc in offers:
        u = f"<small>{unit}</small>" if unit else ""
        m = f'<p class="offer-meta">{meta}</p>' if meta else ""
        out += f'<div class="offer"><h3>{e(name)}</h3><span class="offer-price">{price}{u}</span>{m}<p>{e(desc)}</p></div>'
    return f'<div class="offers">{out}</div>'


def menu_card(title="Choose your <em>experience.</em>"):
    return f'''<div class="menu-card rv">
  {seal("seal-top")}
  <h2>{title}</h2>
  <p class="lede">Tibetan singing bowl sessions near Tyler, Texas.</p>
  {offers_html(SH_OFFERS)}
  <div class="btns"><a class="btn btn-seal" href="{TEL}">{ICON["phone"]}Call to book</a><a class="btn btn-line" href="{CALENDLY}" target="_blank" rel="noopener">Book online</a></div>
  <p class="menu-note">Comfortable clothes and an open mind. Mats, blankets and pillows are provided.</p>
</div>'''


def specialty_rows(exclude=None):
    out, n = "", 0
    for s in SPECIALTIES:
        if s["slug"] == exclude:
            continue
        n += 1
        out += f'''<a class="row rv" href="/{s["slug"]}/"><span class="row-num">{n:02d}</span><h3>{e(s["name"]).replace("Psychoneuroimmunology", "Psycho&shy;neuro&shy;immunology")}</h3><p>{e(s["excerpt"])}</p><span class="row-thumb">{img(s["img"], s["alt"], sizes="110px")}</span></a>'''
    return f'<div class="list">{out}</div>'


def quotes_html():
    items = "".join(f'<figure class="quote{" is-active" if i == 0 else ""}"><blockquote>{e(q)}</blockquote><figcaption>{e(n)}</figcaption></figure>' for i, (n, q) in enumerate(TESTIMONIALS))
    dots = "".join(f'<button type="button" aria-label="Show testimonial {i + 1}"{" aria-current=\"true\"" if i == 0 else ""}></button>' for i in range(len(TESTIMONIALS)))
    return f'''<section class="sec on-dark" id="stories">
  <div class="wrap" data-quotes>
    <div class="split split-narrow top">
      <div class="quotes-side rv">
        <div>{kicker("Client stories")}<h2>Change, in <em>their</em> words.</h2></div>
        <div class="quotes-ctrl"><button class="nav-arrow" type="button" data-prev aria-label="Previous testimonial">←</button><button class="nav-arrow" type="button" data-next aria-label="Next testimonial">→</button><div class="dots">{dots}</div></div>
      </div>
      <div class="quotes rv d1" aria-live="polite">{items}</div>
    </div>
  </div>
</section>'''


def logos_html():
    cells = [
        ("logo-harvard-medical-school", "Harvard Medical School", "Continuing education in coaching, CBT and psychiatry", "/about/#hms"),
        ("logo-robert-simic", "Robert Simic Coaching Institute", "Certified Life Coach, NLP Practitioner, Hypnotist", "/about/#rsci"),
        ("logo-jj", "Johnson & Johnson", "Ten years at J&J MENA, Leadership Award", "/about/#jj"),
        ("logo-harvard", "Harvard University", "Continuing education certificates", "/about/#hms"),
    ]
    return '<div class="logos rv">' + "".join(f'<a class="logo-cell" href="{h}">{img(l, n + " logo", sizes="74px")}<strong>{e(n)}</strong><span>{e(s)}</span></a>' for l, n, s, h in cells) + "</div>"


RING_TEXT = "Life is 10% what you take · 90% how you take it · " * 2


def ring(photo_html, badge=""):
    return f'''<div class="ring" aria-hidden="false">
  <svg class="ring-text" viewBox="0 0 500 500" aria-hidden="true"><defs><path id="ringpath" d="M250,250 m-232,0 a232,232 0 1,1 464,0 a232,232 0 1,1 -464,0"/></defs><text><textPath href="#ringpath" textLength="1452" lengthAdjust="spacing">{RING_TEXT}</textPath></text></svg>
  <svg class="ring-c" viewBox="0 0 100 100" aria-hidden="true"><path d="M81.1 18.9 A44 44 0 1 0 81.1 81.1" fill="none" stroke="#161312" stroke-width="5.6"/></svg>
  <div class="ring-photo">{photo_html}</div>
  {seal("ring-seal")}
  {badge}
</div>'''


# ---------------------------------------------------------------- pages
def page_home():
    photo = img("hero-circle", "Coach Sawsan by the window with Tibetan singing bowls", sizes="(max-width: 920px) 300px, 380px", eager=True)
    badge = '<div class="ring-badge"><strong>11 certificates</strong>Harvard Medical School CME &amp; Robert Simic Coaching Institute</div>'
    marquee_items = "".join(f"<span>{t}</span>" for t in ["Breakthrough <i>coaching</i>", "Sound <i>healing</i>", "NLP", "Hypnotherapy", "Positive <i>psychology</i>", "Psychoneuroimmunology"])
    body = f'''<section class="hero">
  <div class="wrap">
    <div class="rv">
      {kicker("Life coach &amp; sound healer · Tyler, Texas")}
      <h1>Change how you <em>take</em> life.</h1>
      <p class="lede">I’m Sawsan, a certified life coach and sound healing practitioner. I help you release what holds you back and build the life you’ve always wanted, through coaching online and Tibetan singing bowl sessions near Tyler, Texas.</p>
      <div class="btns"><a class="btn btn-seal" href="/booking/">{ICON["calendar"]}Book a session</a><a class="btn btn-line" href="#approach">How I work</a></div>
      <div class="facts"><div><b>Online</b>Coaching worldwide</div><div><b>Tyler, TX</b>Sound healing in person</div><div><b>10 yrs</b>Johnson &amp; Johnson MENA</div></div>
    </div>
    <div class="rv d1">{ring(photo, badge)}</div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee_items}{marquee_items}</div></div>

<section class="sec on-dark" id="approach">
  <div class="wrap">
    <div class="head rv">{kicker("The approach")}<h2>Life is 10% what you take, <em>90% how you take it.</em></h2></div>
    <div class="ratio">
      <div class="rv"><div class="ratio-num ratio-10">10<sup>%</sup></div><p class="ratio-label">What happens</p><p>Work, family, loss, change. We can’t always choose what life hands us.</p></div>
      <div class="rv d1"><div class="ratio-num ratio-90">90<sup>%</sup></div><p class="ratio-label">How you take it</p><p>Your beliefs, your words, the way your body holds stress. This is where real change happens, and where we work together.</p></div>
    </div>
    <div class="pillars">
      <div class="pillar rv"><span class="tag">Beliefs</span><h3>Find the root</h3><p>Breakthrough coaching uncovers the limiting beliefs and past experiences behind what you feel today.</p></div>
      <div class="pillar rv d1"><span class="tag">Language</span><h3>Change the story</h3><p>NLP and hypnotherapy shift the patterns in how you speak to yourself, and so how you act.</p></div>
      <div class="pillar rv d2"><span class="tag">Body</span><h3>Let the body rest</h3><p>Sound healing and PNI work with the connection between mind, nervous system and wellbeing.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="head rv">{kicker("Ways to work together")}<h2>Two ways <em>to begin.</em></h2></div>
    <div class="paths">
      <a class="path rv" href="/coaching/">
        <div class="path-media">{img("sawsan-chair", "Coach Sawsan seated in an armchair", sizes="(max-width: 860px) 100vw, 600px")}<span class="path-chip">Online · Worldwide</span></div>
        <div class="path-body"><span class="path-for">For the mind</span><h3>Life Coaching</h3><p>One-on-one breakthrough sessions to uncover what holds you back and change it at the root, using NLP, hypnotherapy, positive psychology and PNI.</p><div class="path-foot"><span class="path-price"><b>$200</b>per session</span><span class="arrow">Explore coaching</span></div></div>
      </a>
      <a class="path rv d1" href="/sound-healing/">
        <div class="path-media">{img("singing-bowl", "Tibetan singing bowl played during a sound healing session", sizes="(max-width: 860px) 100vw, 600px")}<span class="path-chip">Near Tyler, Texas</span></div>
        <div class="path-body"><span class="path-for">For the body</span><h3>Sound Healing</h3><p>Lie down, close your eyes and listen. The vibration of Tibetan singing bowls guides you into a calm, meditative state.</p><div class="path-foot"><span class="path-price"><b>From $100</b>per person</span><span class="arrow">Explore sound healing</span></div></div>
      </a>
    </div>
  </div>
</section>

<section class="sec bg-paper2">
  <div class="wrap">
    <div class="head-row"><div class="head rv">{kicker("Specialties")}<h2>Tools for <em>lasting</em> change.</h2></div><p class="lede rv d1" style="max-width:40ch;margin:0">Every session is shaped around you. These are the approaches I draw on.</p></div>
    {specialty_rows()}
  </div>
</section>

<section class="sec bg-blush" id="sound-healing">
  <div class="wrap split split-narrow">
    <div class="frame tall rv">{img("sawsan-sound-healing", "Coach Sawsan with Tibetan singing bowls", sizes="(max-width: 880px) 90vw, 480px")}{seal("stamp")}</div>
    <div>{menu_card()}</div>
  </div>
</section>

<section class="sec" id="credentials">
  <div class="wrap">
    <div class="head-row"><div class="head rv">{kicker("Credentials")}<h2>Trained, certified, <em>trusted.</em></h2></div><a class="arrow rv" href="/about/#credentials">See all certificates</a></div>
    {logos_html()}
    <div class="numbers">
      <div class="number rv"><b>11</b><span>Professional certificates in coaching, NLP, hypnosis and clinical education</span></div>
      <div class="number rv d1"><b>10 yrs</b><span>At Johnson &amp; Johnson MENA, with the J&amp;J Leadership Award</span></div>
      <div class="number rv d2"><b>Worldwide</b><span>Online coaching for clients everywhere, from Tyler, Texas</span></div>
    </div>
  </div>
</section>

{quotes_html()}
{cta()}'''
    return layout("/", "Coach Sawsan | Life Coach & Sound Healing in Tyler, Texas",
                  "Coach Sawsan offers life coaching, breakthrough sessions and Tibetan singing bowl sound healing near Tyler, Texas and online. Call +1 (719) 225-6176 to book.",
                  body, [BUSINESS_LD],
                  head_extra='<link rel="preload" as="image" href="/assets/img/hero-circle-560.webp" imagesrcset="/assets/img/hero-circle-560.webp 560w, /assets/img/hero-circle-900.webp 900w" imagesizes="380px">\n')


def page_sound():
    items = [("Home", "/"), ("Sound Healing", "/sound-healing/")]
    faq = "".join(f'<details><summary><h3>{e(q)}</h3></summary><div class="answer"><p>{e(a)}</p></div></details>' for q, a in SH_FAQ)
    schema = [crumbs_ld(items),
              {"@context": "https://schema.org", "@type": "Service", "name": "Sound Healing with Tibetan Singing Bowls", "serviceType": "Sound healing",
               "provider": {"@id": SITE + "/#business"}, "areaServed": {"@type": "City", "name": "Tyler, Texas"}, "url": SITE + "/sound-healing/",
               "offers": [{"@type": "Offer", "name": n, "price": p.strip("$"), "priceCurrency": "USD"} for n, p, *_ in SH_OFFERS if p.startswith("$")]},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SH_FAQ]},
              {"@context": "https://schema.org", "@type": "VideoObject", "name": "Sound Healing with Coach Sawsan", "description": "Tibetan singing bowl sound healing with Coach Sawsan near Tyler, Texas.",
               "thumbnailUrl": SITE + "/assets/img/sound-healing-video-poster-480.webp", "uploadDate": "2024-09-27", "contentUrl": SITE + "/assets/video/sound-healing.mp4", "duration": "PT10S"}]
    hero = page_hero(items, "For the body", "Sound healing <em>near Tyler, Texas.</em>",
                     "Tibetan singing bowls guide you into a calm, meditative state. You simply lie down, close your eyes and listen. There’s nothing to do and nothing to get right.",
                     f'<div class="btns"><a class="btn btn-seal" href="{TEL}">{ICON["phone"]}Call to book</a><a class="btn btn-line" href="#offerings">See pricing</a></div>',
                     f'<div class="rv d1">{ring(img("hero-circle", "Coach Sawsan with Tibetan singing bowls", sizes="320px", eager=True))}</div>')
    body = f'''{hero}
<section class="sec bg-white">
  <div class="wrap split split-wide">
    <div class="rv">
      {kicker("The practice")}
      <h2>What is <em>sound healing?</em></h2>
      <p class="lede" style="color:var(--ink)">Sound healing is a therapeutic practice that uses sound vibrations to promote physical, emotional, and mental well-being.</p>
      <p>It involves using instruments, voice, or specific sound frequencies to create resonant vibrations that positively affect the mind and body. The principle behind sound healing is that everything in the universe, including the human body, vibrates at specific frequencies. When these frequencies are out of sync, it can lead to discomfort or illness. Sound healing aims to restore the natural vibrational harmony.</p>
      <h3 style="margin-top:1.6em">How it works</h3>
      <p>The vibrations from sound therapy may influence brain waves, circulation, and the nervous system, facilitating a state of relaxation, stress reduction, and healing. It is believed that sound waves penetrate deep into the body, helping to reduce blockages or energetic imbalances.</p>
      <div class="note" style="margin-top:28px">{kicker("My instrument")}<p>Traditional Tibetan singing bowls.</p></div>
    </div>
    <div class="rv d1"><div class="phone"><video src="/assets/video/sound-healing.mp4" poster="/assets/img/sound-healing-video-poster-480.webp" width="480" height="848" controls muted playsinline loop preload="metadata" aria-label="Sound healing with Coach Sawsan"></video>{seal("stamp")}</div></div>
  </div>
</section>
<section class="sec bg-blush" id="offerings">
  <div class="wrap narrow">{menu_card()}</div>
</section>
<section class="sec" id="what-to-expect">
  <div class="wrap">
    <div class="head rv">{kicker("Your session")}<h2>What to <em>expect.</em></h2></div>
    <ol class="steps">
      <li class="rv"><h3>Arrive &amp; settle</h3><p>A short conversation about how you’re feeling.</p></li>
      <li class="rv d1"><h3>Lie back &amp; listen</h3><p>Rest on a mat with blankets while the sound washes over you.</p></li>
      <li class="rv d2"><h3>Return gently</h3><p>Take a few quiet minutes before heading back into your day.</p></li>
    </ol>
  </div>
</section>
<section class="sec bg-paper2" id="faq">
  <div class="wrap narrow">
    <div class="head rv">{kicker("Questions")}<h2>Sound healing <em>FAQ.</em></h2></div>
    <div class="faq rv">{faq}</div>
  </div>
</section>
{cta("Give yourself an hour of <em>stillness.</em>", "Private sessions, home visits and group sound baths near Tyler, Texas. Call or book online.")}'''
    return layout("/sound-healing/", "Sound Healing in Tyler, TX | Tibetan Singing Bowls | Coach Sawsan",
                  "Relax deeply with Tibetan singing bowl sound healing near Tyler, Texas. Private sessions $130, home visits $150, group sound baths $100/person. Call +1 (719) 225-6176.",
                  body, schema)


def page_coaching():
    items = [("Home", "/"), ("Life Coaching", "/coaching/")]
    hero = page_hero(items, "For the mind", "Life coaching to <em>change from within.</em>", ABOUT_TEXT,
                     f'<div class="btns"><a class="btn btn-seal" href="{CALENDLY}" target="_blank" rel="noopener">{ICON["calendar"]}Book online</a><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">{ICON["whatsapp"]}Ask on WhatsApp</a></div>',
                     f'<div class="frame tall rv d1">{img("sawsan-chair", "Coach Sawsan seated in an armchair", sizes="(max-width: 880px) 90vw, 460px", eager=True)}{seal("stamp")}</div>')
    journey = [
        ("Building the foundation", "A trusting relationship where you feel safe and supported."),
        ("Exploring the surface", "We look at the challenges, symptoms and problems you’ve identified."),
        ("Identifying core issues", "We delve into the underlying causes: limiting beliefs, unresolved emotions, past experiences."),
        ("Achieving breakthroughs", "Moments of realization and clarity that let you see your situation from a new perspective."),
        ("Implementing solutions", "Strategies that address the root causes, so change is impactful and sustainable."),
        ("Sustaining change", "Support to integrate new insights and behaviors into your daily life."),
    ]
    jhtml = "".join(f'<li class="rv"><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for t, d in journey)
    body = f'''{hero}
<section class="sec bg-white">
  <div class="wrap split split-wide top">
    <div class="rv">
      {kicker("The session")}
      <h2>You need to be <em>heard, seen and understood.</em></h2>
      <p class="lede">This is the foundation for any relationship dynamic, and that includes the work we will do together.</p>
      <p>Coaching goes beyond surface-level solutions. We uncover and address the underlying issues behind the symptoms and problems you face, so the change you make lasts.</p>
      <p>Every session is tailored to you, drawing on breakthrough coaching, neuro-linguistic programming, hypnotherapy, positive psychology and psychoneuroimmunology.</p>
    </div>
    <aside class="price rv d1">
      {kicker("Life Coach / Breakthrough Session")}
      <div class="amount">$200<small>per session</small></div>
      <p style="color:var(--on-dark-2);margin:0">Online, one-on-one, from anywhere in the world.</p>
      <ul><li>Uncover the root of what holds you back</li><li>Personal tools you can use every day</li><li>Guidance to sustain the change</li></ul>
      <div class="btns"><a class="btn btn-seal" href="{CALENDLY}" target="_blank" rel="noopener">Book a session</a><a class="btn btn-line" href="{TEL}">Call first</a></div>
    </aside>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="head rv">{kicker("The journey")}<h2>From surface to <em>breakthrough.</em></h2></div>
    <ol class="journey">{jhtml}</ol>
  </div>
</section>
<section class="sec bg-paper2">
  <div class="wrap">
    <div class="head rv">{kicker("Specialties")}<h2>The tools <em>behind the work.</em></h2></div>
    {specialty_rows(exclude="sound-healing")}
  </div>
</section>
{quotes_html()}
{cta()}'''
    return layout("/coaching/", "Life Coaching Online | Breakthrough Sessions | Coach Sawsan",
                  "Online life coaching with certified coach Sawsan Isbaitah: breakthrough coaching, NLP, hypnotherapy, positive psychology and PNI. $200 per session.",
                  body, [crumbs_ld(items), {"@context": "https://schema.org", "@type": "Service", "name": "Life Coaching / Breakthrough Session", "serviceType": "Life coaching", "provider": {"@id": SITE + "/#business"}, "areaServed": "Worldwide", "offers": {"@type": "Offer", "price": "200", "priceCurrency": "USD"}, "url": SITE + "/coaching/"}],
                  og="/assets/img/sawsan-chair-720.webp")


SPEC = {
    "break-through": ("Breakthrough Coaching | Find the Root Cause | Coach Sawsan",
        "Breakthrough coaching with certified life coach Coach Sawsan uncovers the root causes behind your challenges so you can make lasting change. Online sessions.",
        "Breakthrough <em>coaching.</em>", "Discovering the core of your challenges. Real change often requires more than surface-level solutions.",
        """<div class="prose">
<p class="lede">Breakthrough Coaching is designed to uncover and address the underlying issues that are contributing to the symptoms and problems you face. It is a pivotal part of the coaching journey, aimed at identifying and resolving the root causes of your challenges.</p>
<h2>What is breakthrough coaching?</h2>
<p>A transformative approach that goes beyond conventional methods to reveal the true nature of the issues you are experiencing. It’s not just a technique; it’s a crucial step in the coaching journey that lets us delve deeper into your situation.</p>
<div class="cards-3">
<div><h3>Uncovering root causes</h3><p>We look beyond the symptoms to the limiting beliefs, unresolved emotions or past experiences influencing your current challenges.</p></div>
<div><h3>Gaining deep insights</h3><p>Targeted questioning and reflective exercises help you gain a profound understanding of the core issues.</p></div>
<div><h3>Facilitating profound change</h3><p>Addressing root causes empowers significant shifts in your mindset, behaviors and actions.</p></div>
</div>
<h2>Why breakthrough coaching?</h2>
<ul>
<li><strong>Comprehensive approach:</strong> we go beyond the surface to address the real issues affecting your life.</li>
<li><strong>Expert guidance:</strong> proven methods to uncover and resolve core problems.</li>
<li><strong>Personalized solutions:</strong> an approach tailored to your unique situation.</li>
<li><strong>Long-term impact:</strong> by addressing root causes, change lasts.</li>
</ul>
</div>"""),
    "neuro-linguistic-programming-nlp": ("NLP Coaching (Neuro-Linguistic Programming) | Coach Sawsan",
        "Shift negative thought patterns with Neuro-Linguistic Programming (NLP) coaching. Build awareness and new habits with certified life coach Coach Sawsan.",
        "Neuro-Linguistic <em>Programming.</em>", "NLP is a tool that helps you shift negative thought patterns and process loops. It focuses specifically on our language.",
        """<div class="prose">
<p class="lede">Through this reprogramming, we build awareness and tools for shifting how you talk about yourself and, consequently, your behaviors.</p>
<p>This method can bust through tough mental barriers and give you more control over your thoughts and emotions, instead of letting them run you down.</p>
<h2>NLP in your sessions</h2>
<p>NLP is one of the approaches I draw on during one-on-one coaching. I am certified as both an <strong>NLP Practitioner</strong> and an <strong>NLP Coach</strong> by the Robert Simic Coaching Institute.</p>
</div>"""),
    "hypnotherapy": ("Hypnotherapy Sessions | Coach Sawsan, Life Coach in Texas",
        "Hypnotherapy with Coach Sawsan as part of a personal coaching plan. A gentle, focused approach for those who feel ready.",
        "Hypno<em>therapy.</em>", "Hypnosis isn’t for everyone, but for those who feel ready, it can be a powerful component of an effective plan for change.",
        """<div class="prose">
<p class="lede">Research has shown its effectiveness in positively progressing a variety of psychological and medical conditions, including physical pain relief.</p>
<h2>Hypnotherapy in your sessions</h2>
<p>Hypnotherapy is one of the approaches I may draw on during coaching, only when you feel ready for it. I am a certified <strong>Hypnotist</strong> through the Robert Simic Coaching Institute.</p>
</div>"""),
    "positive-psychology": ("Positive Psychology Coaching | Coach Sawsan",
        "Move out of fix-it mode with positive psychology coaching. Focus on your strengths and build the life you want with certified life coach Coach Sawsan.",
        "Positive <em>psychology.</em>", "It’s easy to get caught up in fix-it mode: what is wrong and how we are failing.",
        """<div class="prose">
<p class="lede">This default mode of thinking keeps us in negative patterns, because what we focus on creates our reality.</p>
<h2>Positive psychology in your sessions</h2>
<p>Positive psychology shifts your attention toward what is working: your strengths, your values and the life you want to build. It is one of the approaches I draw on during one-on-one coaching.</p>
</div>"""),
    "psychoneuroimmunology-pni": ("Psychoneuroimmunology (PNI) Coaching | Coach Sawsan",
        "Explore how your mind influences your physical health and wellness with psychoneuroimmunology (PNI) coaching from Coach Sawsan.",
        "Psychoneuro<em>immunology.</em>", "If part of what’s making you feel out of control and stuck is physical pain or dysfunction, we can explore psychoneuroimmunology (PNI) together.",
        """<div class="prose">
<p class="lede">PNI examines the relationships between the nervous system, immune system, and other internal functions.</p>
<p>Together we explore how your mind can influence and affect your physical health and wellness. Like other systems in the body, these are connected too.</p>
<h2>PNI in your sessions</h2>
<p>PNI is one of the approaches I draw on during one-on-one coaching, alongside breakthrough coaching, NLP, hypnotherapy and positive psychology.</p>
</div>"""),
}


def page_spec(slug):
    s = next(x for x in SPECIALTIES if x["slug"] == slug)
    title, desc, h1, lede, prose = SPEC[slug]
    items = [("Home", "/"), ("Life Coaching", "/coaching/"), (s["name"], f"/{slug}/")]
    hero = page_hero(items, "Specialty", h1, lede,
                     f'<div class="btns"><a class="btn btn-seal" href="{CALENDLY}" target="_blank" rel="noopener">{ICON["calendar"]}Book a session · $200</a><a class="btn btn-line" href="{TEL}">{ICON["phone"]}Call</a></div>',
                     f'<div class="frame rv d1">{img(s["img"], s["alt"], sizes="(max-width: 880px) 90vw, 460px", eager=True)}{seal("stamp")}</div>')
    body = f'''{hero}
<section class="sec bg-white"><div class="wrap narrow rv">{prose}
<div class="btns" style="margin-top:40px"><a class="btn btn-seal" href="{CALENDLY}" target="_blank" rel="noopener">{ICON["calendar"]}Book online coaching</a><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">{ICON["whatsapp"]}Ask a question</a></div></div></section>
<section class="sec bg-paper2"><div class="wrap"><div class="head rv">{kicker("Related")}<h2>Explore other <em>approaches.</em></h2></div>{specialty_rows(exclude=slug)}</div></section>
{cta()}'''
    big = max(SIZES[s["img"]])[0]
    return layout(f"/{slug}/", title, desc, body,
                  [crumbs_ld(items), {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"], "provider": {"@id": SITE + "/#business"}, "url": SITE + f"/{slug}/", "description": desc, "areaServed": "Worldwide"}],
                  og=f"/assets/img/{s['img']}-{big}.webp")


def page_about():
    items = [("Home", "/"), ("About", "/about/")]
    groups = ""
    for key, (org, sub, logo, certs) in CERTS.items():
        figs = "".join(f'<figure class="cert rv"><button type="button" data-full="/assets/img/cert-{f}-845.webp" data-alt="{e(org)}: {e(t)}" aria-label="Enlarge certificate: {e(t)}">{img("cert-" + f, f"{org} certificate awarded to Sawsan Isbaitah: {t}", sizes="(max-width: 760px) 45vw, 280px")}</button><figcaption>{e(t)}</figcaption></figure>' for f, t in certs)
        groups += f'<div class="cert-group" id="{key}"><div class="cert-head rv">{img(logo, org + " logo", sizes="54px")}<div><h3>{e(org)}</h3><p>{e(sub)}</p></div></div><div class="cert-grid">{figs}</div></div>'
    hero = page_hero(items, "About", "Hello, I’m <em>Sawsan.</em>", ABOUT_TEXT,
                     f'<div class="btns"><a class="btn btn-seal" href="/booking/">{ICON["calendar"]}Book a session</a><a class="btn btn-line" href="#credentials">My credentials</a></div>',
                     f'<div class="frame tall rv d1">{img("sawsan-portrait-red", "Portrait of Coach Sawsan", sizes="(max-width: 880px) 90vw, 440px", eager=True)}{seal("stamp")}</div>')
    body = f'''{hero}
<section class="sec bg-white">
  <div class="wrap split split-wide">
    <div class="rv">
      {kicker("My story")}
      <h2>From corporate leadership to helping people <em>change from within.</em></h2>
      <p class="lede" style="color:var(--ink)">Before becoming a certified life coach, I spent ten years at Johnson &amp; Johnson MENA, where I received the J&amp;J Leadership Award.</p>
      <p>Today I am a certified Life Coach, NLP Coach, NLP Practitioner and Hypnotist through the Robert Simic Coaching Institute, and I have completed continuing medical education at Harvard Medical School in coaching, cognitive behavioral therapy and psychiatry.</p>
      <p>I work with clients online around the world, and offer Tibetan singing bowl sound healing in person near Tyler, Texas. From Texas, serving the world.</p>
    </div>
    <div class="note rv d1" id="jj" style="text-align:center;padding:40px 32px">
      {img("logo-jj", "Johnson & Johnson logo", sizes="96px", cls="")}
      <p style="font:400 26px/1.3 var(--accent);font-style:italic;margin:22px 0 14px">“Ten years at Johnson &amp; Johnson MENA. Received the J&amp;J Leadership Award for her excellent work.”</p>
      <p class="kicker" style="margin:0;justify-content:center">J&amp;J Leadership Award</p>
    </div>
  </div>
</section>
<section class="sec" id="credentials">
  <div class="wrap">
    <div class="head rv">{kicker("Credentials")}<h2>Certifications &amp; <em>continuing education.</em></h2><p class="lede">Eleven professional certificates. Select one to see it full size.</p></div>
    {groups}
  </div>
</section>
{quotes_html()}
{cta()}
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Certificate"><button type="button" aria-label="Close">×</button><img alt=""><p></p></div>'''
    person = dict(BUSINESS_LD["@graph"][1]); person["@context"] = "https://schema.org"
    return layout("/about/", "About Coach Sawsan | Certified Life Coach & Credentials",
                  "Meet Coach Sawsan (Sawsan Isbaitah): certified life coach, NLP practitioner and hypnotist with Harvard Medical School continuing education and a decade at Johnson & Johnson.",
                  body, [crumbs_ld(items), person], og="/assets/img/sawsan-portrait-red-640.webp")


def page_booking():
    items = [("Home", "/"), ("Contact & Booking", "/booking/")]
    hero = page_hero(items, "Contact &amp; booking", "Let’s <em>begin.</em>",
                     "Choose sound healing near Tyler, Texas, or a life coaching session online. Prefer to talk first? Call, text or WhatsApp, and we’ll find the right fit together.",
                     f'<div class="btns"><a class="btn btn-seal" href="{TEL}">{ICON["phone"]}{PHONE}</a><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">{ICON["whatsapp"]}WhatsApp</a></div>')
    body = f'''{hero}
<section class="sec" style="padding-top:0">
  <div class="wrap book">
    <div class="book-card rv">
      {kicker("For the body · Near Tyler, Texas")}
      <h2>Sound <em>Healing</em></h2>
      <p class="muted">Tibetan singing bowl sessions. Comfortable clothes and an open mind are all you need.</p>
      {offers_html(SH_OFFERS)}
      <div class="btns"><a class="btn btn-seal" href="{TEL}">{ICON["phone"]}Call to book</a><a class="btn btn-line" href="{CALENDLY}" target="_blank" rel="noopener">Book online</a></div>
    </div>
    <div class="book-card rv d1">
      {kicker("For the mind · Online, worldwide")}
      <h2>Life <em>Coaching</em></h2>
      <p class="muted">One-on-one breakthrough sessions, drawing on NLP, hypnotherapy, positive psychology and PNI.</p>
      <div class="offers"><div class="offer"><h3>Life Coach / Breakthrough Session</h3><span class="offer-price">$200</span><p class="offer-meta">Online · One-on-one</p><p>Uncover the root of what holds you back and leave with tools for lasting change.</p></div></div>
      <div class="btns"><a class="btn btn-seal" href="{CALENDLY}" target="_blank" rel="noopener">{ICON["calendar"]}Book online</a><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">WhatsApp first</a></div>
    </div>
  </div>
</section>
<section class="sec on-dark" id="contact">
  <div class="wrap">
    <div class="head rv">{kicker("Say hello")}<h2>Still wondering how coaching <em>can help?</em></h2><p class="lede">Send a message and I’ll get back to you. From Texas, serving the world.</p></div>
    <div class="contacts">
      <a class="contact rv" href="{TEL}">{ICON["phone"]}<small>Call or text</small><strong>{PHONE}</strong></a>
      <a class="contact rv d1" href="{WA}" target="_blank" rel="noopener">{ICON["whatsapp"]}<small>WhatsApp</small><strong>Message me</strong></a>
      <a class="contact rv d2" href="mailto:{EMAIL}">{ICON["mail"]}<small>Email</small><strong>{EMAIL}</strong></a>
      <a class="contact rv d3" href="{CALENDLY}" target="_blank" rel="noopener">{ICON["calendar"]}<small>Online booking</small><strong>Calendly</strong></a>
    </div>
  </div>
</section>'''
    return layout("/booking/", "Book a Session | Coach Sawsan",
                  "Book sound healing or life coaching with Coach Sawsan. Private, home visit and group sound healing near Tyler, Texas, and online coaching. Call +1 (719) 225-6176.",
                  body, [crumbs_ld(items)])


def page_404():
    body = f'''<section class="nf"><div class="wrap narrow rv">{seal("cta-seal")}<h1 style="font-size:clamp(44px,6vw,80px)">This page took <em>another path.</em></h1><p class="lede" style="margin:0 auto 34px">The page you’re looking for has moved or no longer exists.</p><div class="btns" style="justify-content:center"><a class="btn btn-seal" href="/">Back home</a><a class="btn btn-line" href="/booking/">Book a session</a></div></div></section>'''
    return layout("/404", "Page not found | Coach Sawsan", "This page could not be found.", body)


# ---------------------------------------------------------------- write
def write(rel, text):
    p = PUB / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def main():
    pages = {"index.html": page_home(), "sound-healing/index.html": page_sound(), "coaching/index.html": page_coaching(),
             "about/index.html": page_about(), "booking/index.html": page_booking(), "404.html": page_404()}
    for slug in SPEC:
        pages[f"{slug}/index.html"] = page_spec(slug)
    for rel, t in pages.items():
        write(rel, t)
    urls = ["/", "/coaching/", "/sound-healing/", "/about/", "/booking/"] + [f"/{s}/" for s in SPEC]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Bingbot", "Applebot"]
    write("robots.txt", "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE}/sitemap.xml\n")
    llms = (f"# Coach Sawsan\n\n> Coach Sawsan (Sawsan Isbaitah) is a certified life coach and sound healing practitioner near Tyler, Texas, USA. Life coaching online worldwide; Tibetan singing bowl sound healing in person near Tyler, Texas. Motto: \"Life is 10% what you take, 90% how you take it.\" Phone: {PHONE}. Email: {EMAIL}.\n\n## Sound Healing (near Tyler, Texas)\n"
            + "".join(f"- {n}: {p}{(' ' + u) if u else ''}. {(m + '. ') if m else ''}{d}\n" for n, p, u, m, d in SH_OFFERS)
            + "- What to bring: comfortable clothes and an open mind. Mats, blankets and pillows are provided.\n\n## Life Coaching (online, worldwide)\n- Life Coach / Breakthrough Session: $200, online.\n- Approaches: breakthrough coaching, NLP, hypnotherapy, positive psychology, psychoneuroimmunology (PNI).\n\n## Credentials\n"
            + "- Robert Simic Coaching Institute: Certified Life Coach, NLP Coach, NLP Practitioner, Hypnotist, RSCI Coach, Time Paradigm Techniques Practitioner, Personal Breakthrough Experience.\n- Harvard Medical School continuing education: Coaching in Leadership and Healthcare; Cognitive Behavioral Therapy: Clinical State of the Art; Update on Neurology and Psychiatry of Women; Sex, Sexuality, and Gender: The Transition to Adulthood.\n- Ten years at Johnson & Johnson MENA; J&J Leadership Award.\n\n## Pages\n"
            + "".join(f"- {SITE}{u}\n" for u in urls) + f"\n## Contact\n- Phone / WhatsApp: {PHONE}\n- Email: {EMAIL}\n- Booking: {CALENDLY}\n" + "".join(f"- {n}: {u}\n" for n, u in SOCIAL.items()))
    write("llms.txt", llms)
    print(f"Built {len(pages)} pages")


if __name__ == "__main__":
    main()
