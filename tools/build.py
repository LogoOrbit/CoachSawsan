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
BOOK_SH = "/booking/?service=private#book"
BOOK_CO = "/booking/?service=coaching#book"
FORM_ACTION = "https://formsubmit.co/me@coachsawsan.com"
SOCIAL = {
    "Facebook": "https://www.facebook.com/CoachSawsanEsbaitah/",
    "Instagram": "https://www.instagram.com/coachsawsan/",
    "TikTok": "https://www.tiktok.com/@swsan7175",
    "LinkedIn": "https://www.linkedin.com/in/coach-sawsan-72726410/",
    "Threads": "https://www.threads.com/@coachsawsan",
}
ASSET_V = "16"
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
def img(base, alt, sizes="100vw", cls="", eager=False, pos=""):
    """Responsive <img> from public/assets/img/<base>-<width>.webp files."""
    widths = sorted(SIZES[base], key=lambda d: d[0])
    ss = ", ".join(f"/assets/img/{base}-{w}.webp {w}w" for w, h in widths)
    w, h = widths[-1]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    st = f' style="object-position:{pos}"' if pos else ""
    return f'<img src="/assets/img/{base}-{w}.webp" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" {load}{c}{st}>'


SEAL = '<img src="/assets/img/seal-220.webp" width="220" height="217" alt="" aria-hidden="true" class="{cls}" loading="lazy">'


def seal(cls):
    return SEAL.replace("{cls}", cls)


def socials():
    return "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="Coach Sawsan on {n}">{ICON[n]}</a>' for n, u in SOCIAL.items())


NAV = [("/coaching/", "Life Coaching"), ("/sound-healing/", "Sound Healing"), ("/specialities/", "Specialities"), ("/quotes/", "Quotes"), ("/about/", "About"), ("/booking/#contact", "Contact")]


def header(path):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if path.startswith(h) else ""}>{t}</a>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Coach Sawsan, home"><img src="/assets/img/logo-ink-306.webp" width="306" height="201" alt="Coach Sawsan: life is 10% what you take, 90% how you take it"></a>
    <button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Main">{links}<a class="btn btn-seal" href="/booking/#book">Book a session</a></nav>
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
        <li><a href="/coaching/">Life Coaching</a></li><li><a href="/sound-healing/">Sound Healing</a></li><li><a href="/specialities/">Specialities</a></li><li><a href="/quotes/">Quotes</a></li><li><a href="/booking/">Book a session</a></li><li><a href="/about/">About Sawsan</a></li><li><a href="/about/#credentials">Credentials</a></li></ul></div>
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


def layout(path, title, desc, body, schema=(), og="/assets/img/hero-circle-900.webp", head_extra="", scripts="", body_class=""):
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Raleway:wght@500;600;700&display=swap">
<link rel="stylesheet" href="/assets/css/site.css?v={ASSET_V}">
{REEL_BOOT if path == "/" else ""}
{head_extra}{ld}</head>
<body{(" class=\"" + body_class + "\"") if body_class else ""}>
{REEL if path == "/" else ""}{header(path)}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/js/site.js?v={ASSET_V}" defer></script>
{scripts}</body>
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
    # Section eyebrows were removed on purpose: headings stand on their own.
    return ""


def label(t):
    return f'<p class="label">{t}</p>'


def page_hero(items, label, h1, lede, ctas="", media=""):
    return f'''<section class="page-hero{'' if media else ' solo'}">
  <div class="wrap">
    <div class="rv">{crumbs_html(items)}{kicker(label)}<h1>{h1}</h1><p class="lede">{lede}</p>{ctas}</div>
    {media}
  </div>
</section>'''


def cta(title="Your next chapter starts with one conversation.", text="Book online, or call to talk it through first. No pressure, no script, just a conversation about where you are and where you want to be."):
    return f'''<section class="sec on-seal cta">
  <div class="wrap rv">
    {seal("cta-seal")}
    <h2>{title}</h2>
    <p class="lede">{text}</p>
    <div class="btns"><a class="btn btn-white" href="/booking/#book">{ICON["calendar"]}Book a session</a><a class="btn btn-line" href="{TEL}">{ICON["phone"]}{PHONE}</a></div>
  </div>
</section>'''


def offers_html(offers):
    out = ""
    for name, price, unit, meta, desc in offers:
        u = f"<small>{unit}</small>" if unit else ""
        m = f'<p class="offer-meta">{meta}</p>' if meta else ""
        out += f'<div class="offer"><h3>{e(name)}</h3><span class="offer-price">{price}{u}</span>{m}<p>{e(desc)}</p></div>'
    return f'<div class="offers">{out}</div>'


def menu_card(title="Choose your experience."):
    return f'''<div class="menu-card rv">
  {seal("seal-top")}
  <h2>{title}</h2>
  <p class="lede">Tibetan singing bowl sessions near Tyler, Texas.</p>
  {offers_html(SH_OFFERS)}
  <div class="btns"><a class="btn btn-seal" href="{TEL}">{ICON["phone"]}Call to book</a><a class="btn btn-line" href="{BOOK_SH}">Book online</a></div>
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
        <div>{kicker("Client stories")}<h2>Change, in their words.</h2></div>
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
  <svg class="ring-c" viewBox="0 0 100 100" aria-hidden="true"><path d="M81.1 18.9 A44 44 0 1 0 81.1 81.1" fill="none" stroke="#161312" stroke-width="5.6" pathLength="1"/></svg>
  <div class="ring-photo">{photo_html}</div>
  {seal("ring-seal")}
  {badge}
</div>'''


# ---------------------------------------------------------------- pages
REEL_BOOT = '<script>try{if(!sessionStorage.getItem("cs-reel")&&!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("reel-on")}catch(e){}</script>'
REEL = '<div class="reel" aria-hidden="true">\n  <div class="reel-logo">\n    <img class="rl rl-ring" src="/assets/img/logo-ring.png" width="611" height="402" alt="">\n    <img class="rl rl-top" src="/assets/img/logo-top.png" width="611" height="402" alt="">\n    <img class="rl rl-bottom" src="/assets/img/logo-bottom.png" width="611" height="402" alt="">\n    <img class="rl rl-word" src="/assets/img/logo-word.png" width="611" height="402" alt="">\n    <img class="rl rl-seal" src="/assets/img/logo-seal.png" width="611" height="402" alt="">\n  </div>\n  <button type="button" class="reel-skip" tabindex="-1">Skip</button>\n</div>'


def page_home():
    photo = img("hero-circle", "Coach Sawsan by the window with Tibetan singing bowls", sizes="(max-width: 920px) 300px, 380px", eager=True)
    badge = '<div class="ring-badge"><strong>11 certificates</strong>Harvard Medical School CME &amp; Robert Simic Coaching Institute</div>'
    marquee_items = "".join(f"<span>{t}</span>" for t in ["Breakthrough coaching", "Sound healing", "NLP", "Hypnotherapy", "Positive psychology", "Psychoneuroimmunology"])
    body = f'''<section class="hero" data-parallax>
  <div class="wrap">
    <div class="rv">
      {kicker("Life coach &amp; sound healer · Tyler, Texas")}
      <h1 class="split" aria-label="Change how you take life."><span class="w"><span>Change</span></span> <span class="w"><span>how</span></span> <span class="w"><span>you</span></span> <span class="w"><span>take</span></span> <span class="w"><span>life.</span></span></h1>
      <p class="lede">I’m Sawsan, a certified life coach and sound healing practitioner. I help you release what holds you back and build the life you’ve always wanted, through coaching online and Tibetan singing bowl sessions near Tyler, Texas.</p>
      <div class="btns"><a class="btn btn-seal" href="/booking/#book">{ICON["calendar"]}Book a session</a><a class="btn btn-line" href="#approach">How I work</a></div>
      <div class="facts"><div><b>Online</b>Coaching worldwide</div><div><b>Tyler, TX</b>Sound healing in person</div><div><b>10 yrs</b>Johnson &amp; Johnson MENA</div></div>
    </div>
    <div class="rv d1">{ring(photo, badge)}</div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee_items}{marquee_items}</div></div>

<section class="sec on-dark" id="approach">
  <div class="wrap">
    <div class="head rv">{kicker("The approach")}<h2>Life is 10% what you take, 90% how you take it.</h2></div>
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
    <div class="head rv">{kicker("Ways to work together")}<h2>Two ways to begin.</h2></div>
    <div class="paths">
      <a class="path rv" href="/coaching/">
        <div class="path-media">{img("sawsan-chair", "Coach Sawsan seated in an armchair", sizes="(max-width: 860px) 100vw, 600px", pos="50% 4%")}<span class="path-chip">Online · Worldwide</span></div>
        <div class="path-body"><span class="path-for">For the mind</span><h3>Life Coaching</h3><p>One-on-one breakthrough sessions to uncover what holds you back and change it at the root, using NLP, hypnotherapy, positive psychology and PNI.</p><div class="path-foot"><span class="path-price"><b>$200</b>per session</span><span class="arrow">Explore coaching</span></div></div>
      </a>
      <a class="path rv d1" href="/sound-healing/">
        <div class="path-media">{img("singing-bowl", "Tibetan singing bowl played during a sound healing session", sizes="(max-width: 860px) 100vw, 600px", pos="50% 60%")}<span class="path-chip">Near Tyler, Texas</span></div>
        <div class="path-body"><span class="path-for">For the body</span><h3>Sound Healing</h3><p>Lie down, close your eyes and listen. The vibration of Tibetan singing bowls guides you into a calm, meditative state.</p><div class="path-foot"><span class="path-price"><b>From $100</b>per person</span><span class="arrow">Explore sound healing</span></div></div>
      </a>
    </div>
  </div>
</section>

<section class="sec bg-paper2">
  <div class="wrap">
    <div class="head-row"><div class="head rv">{kicker("Specialties")}<h2>Tools for lasting change.</h2></div><p class="lede rv d1" style="max-width:40ch;margin:0">Every session is shaped around you. These are the approaches I draw on.</p></div>
    {specialty_rows()}
  </div>
</section>

<section class="sec bg-blush" id="sound-healing">
  <div class="wrap split split-narrow">
    <div class="frame tall rv">{img("sawsan-sound-healing", "Coach Sawsan with Tibetan singing bowls", sizes="(max-width: 880px) 90vw, 480px", pos="42% 20%")}</div>
    <div>{menu_card()}</div>
  </div>
</section>

<section class="sec" id="credentials">
  <div class="wrap">
    <div class="head-row"><div class="head rv">{kicker("Credentials")}<h2>Trained, certified, trusted.</h2></div><a class="arrow rv" href="/about/#credentials">See all certificates</a></div>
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
    hero = page_hero(items, "For the body", "Sound healing near Tyler, Texas.",
                     "Tibetan singing bowls guide you into a calm, meditative state. You simply lie down, close your eyes and listen. There’s nothing to do and nothing to get right.",
                     f'<div class="btns"><a class="btn btn-seal" href="{TEL}">{ICON["phone"]}Call to book</a><a class="btn btn-line" href="#offerings">See pricing</a></div>',
                     f'<div class="rv d1">{ring(img("hero-circle", "Coach Sawsan with Tibetan singing bowls", sizes="320px", eager=True))}</div>')
    body = f'''{hero}
<section class="sec bg-white">
  <div class="wrap split split-wide">
    <div class="rv">
      {kicker("The practice")}
      <h2>What is sound healing?</h2>
      <p class="lede" style="color:var(--ink)">Sound healing is a therapeutic practice that uses sound vibrations to promote physical, emotional, and mental well-being.</p>
      <p>It involves using instruments, voice, or specific sound frequencies to create resonant vibrations that positively affect the mind and body. The principle behind sound healing is that everything in the universe, including the human body, vibrates at specific frequencies. When these frequencies are out of sync, it can lead to discomfort or illness. Sound healing aims to restore the natural vibrational harmony.</p>
      <h3 style="margin-top:1.6em">How it works</h3>
      <p>The vibrations from sound therapy may influence brain waves, circulation, and the nervous system, facilitating a state of relaxation, stress reduction, and healing. It is believed that sound waves penetrate deep into the body, helping to reduce blockages or energetic imbalances.</p>
      <div class="note" style="margin-top:28px">{label("My instrument")}<p>Traditional Tibetan singing bowls.</p></div>
    </div>
    <div class="rv d1"><div class="phone"><video src="/assets/video/sound-healing.mp4" poster="/assets/img/sound-healing-video-poster-480.webp" width="480" height="848" controls muted playsinline loop preload="metadata" aria-label="Sound healing with Coach Sawsan"></video></div></div>
  </div>
</section>
<section class="sec bg-blush" id="offerings">
  <div class="wrap narrow">{menu_card()}</div>
</section>
<section class="sec" id="what-to-expect">
  <div class="wrap">
    <div class="head rv">{kicker("Your session")}<h2>What to expect.</h2></div>
    <ol class="steps">
      <li class="rv"><h3>Arrive &amp; settle</h3><p>A short conversation about how you’re feeling.</p></li>
      <li class="rv d1"><h3>Lie back &amp; listen</h3><p>Rest on a mat with blankets while the sound washes over you.</p></li>
      <li class="rv d2"><h3>Return gently</h3><p>Take a few quiet minutes before heading back into your day.</p></li>
    </ol>
  </div>
</section>
<section class="sec bg-paper2" id="faq">
  <div class="wrap narrow">
    <div class="head rv">{kicker("Questions")}<h2>Sound healing FAQ.</h2></div>
    <div class="faq rv">{faq}</div>
  </div>
</section>
{cta("Give yourself an hour of stillness.", "Private sessions, home visits and group sound baths near Tyler, Texas. Call or book online.")}'''
    return layout("/sound-healing/", "Sound Healing in Tyler, TX | Tibetan Singing Bowls | Coach Sawsan",
                  "Relax deeply with Tibetan singing bowl sound healing near Tyler, Texas. Private sessions $130, home visits $150, group sound baths $100/person. Call +1 (719) 225-6176.",
                  body, schema)


def page_coaching():
    items = [("Home", "/"), ("Life Coaching", "/coaching/")]
    hero = page_hero(items, "For the mind", "Life coaching to change from within.", ABOUT_TEXT,
                     f'<div class="btns"><a class="btn btn-seal" href="{BOOK_CO}">{ICON["calendar"]}Book online</a><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">{ICON["whatsapp"]}Ask on WhatsApp</a></div>',
                     f'<div class="frame tall rv d1">{img("sawsan-chair", "Coach Sawsan seated in an armchair", sizes="(max-width: 880px) 90vw, 460px", eager=True, pos="50% 0%")}</div>')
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
      <h2>You need to be heard, seen and understood.</h2>
      <p class="lede">This is the foundation for any relationship dynamic, and that includes the work we will do together.</p>
      <p>Coaching goes beyond surface-level solutions. We uncover and address the underlying issues behind the symptoms and problems you face, so the change you make lasts.</p>
      <p>Every session is tailored to you, drawing on breakthrough coaching, neuro-linguistic programming, hypnotherapy, positive psychology and psychoneuroimmunology.</p>
    </div>
    <aside class="price rv d1">
      {label("Life Coach / Breakthrough Session")}
      <div class="amount">$200<small>per session</small></div>
      <p style="color:var(--on-dark-2);margin:0">Online, one-on-one, from anywhere in the world.</p>
      <ul><li>Uncover the root of what holds you back</li><li>Personal tools you can use every day</li><li>Guidance to sustain the change</li></ul>
      <div class="btns"><a class="btn btn-seal" href="{BOOK_CO}">Book a session</a><a class="btn btn-line" href="{TEL}">Call first</a></div>
    </aside>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="head rv">{kicker("The journey")}<h2>From surface to breakthrough.</h2></div>
    <ol class="journey">{jhtml}</ol>
  </div>
</section>
<section class="sec bg-paper2">
  <div class="wrap">
    <div class="head rv">{kicker("Specialties")}<h2>The tools behind the work.</h2></div>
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
        "Breakthrough coaching.", "Discovering the core of your challenges. Real change often requires more than surface-level solutions.",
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
        "Neuro-Linguistic Programming.", "NLP is a tool that helps you shift negative thought patterns and process loops. It focuses specifically on our language.",
        """<div class="prose">
<p class="lede">Through this reprogramming, we build awareness and tools for shifting how you talk about yourself and, consequently, your behaviors.</p>
<p>This method can bust through tough mental barriers and give you more control over your thoughts and emotions, instead of letting them run you down.</p>
<h2>NLP in your sessions</h2>
<p>NLP is one of the approaches I draw on during one-on-one coaching. I am certified as both an <strong>NLP Practitioner</strong> and an <strong>NLP Coach</strong> by the Robert Simic Coaching Institute.</p>
</div>"""),
    "hypnotherapy": ("Hypnotherapy Sessions | Coach Sawsan, Life Coach in Texas",
        "Hypnotherapy with Coach Sawsan as part of a personal coaching plan. A gentle, focused approach for those who feel ready.",
        "Hypnotherapy.", "Hypnosis isn’t for everyone, but for those who feel ready, it can be a powerful component of an effective plan for change.",
        """<div class="prose">
<p class="lede">Research has shown its effectiveness in positively progressing a variety of psychological and medical conditions, including physical pain relief.</p>
<h2>Hypnotherapy in your sessions</h2>
<p>Hypnotherapy is one of the approaches I may draw on during coaching, only when you feel ready for it. I am a certified <strong>Hypnotist</strong> through the Robert Simic Coaching Institute.</p>
</div>"""),
    "positive-psychology": ("Positive Psychology Coaching | Coach Sawsan",
        "Move out of fix-it mode with positive psychology coaching. Focus on your strengths and build the life you want with certified life coach Coach Sawsan.",
        "Positive psychology.", "It’s easy to get caught up in fix-it mode: what is wrong and how we are failing.",
        """<div class="prose">
<p class="lede">This default mode of thinking keeps us in negative patterns, because what we focus on creates our reality.</p>
<h2>Positive psychology in your sessions</h2>
<p>Positive psychology shifts your attention toward what is working: your strengths, your values and the life you want to build. It is one of the approaches I draw on during one-on-one coaching.</p>
</div>"""),
    "psychoneuroimmunology-pni": ("Psychoneuroimmunology (PNI) Coaching | Coach Sawsan",
        "Explore how your mind influences your physical health and wellness with psychoneuroimmunology (PNI) coaching from Coach Sawsan.",
        "Psychoneuroimmunology.", "If part of what’s making you feel out of control and stuck is physical pain or dysfunction, we can explore psychoneuroimmunology (PNI) together.",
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
                     f'<div class="btns"><a class="btn btn-seal" href="{BOOK_CO}">{ICON["calendar"]}Book a session · $200</a><a class="btn btn-line" href="{TEL}">{ICON["phone"]}Call</a></div>',
                     f'<div class="frame rv d1">{img(s["img"], s["alt"], sizes="(max-width: 880px) 90vw, 460px", eager=True)}</div>')
    body = f'''{hero}
<section class="sec bg-white"><div class="wrap narrow rv">{prose}
<div class="btns" style="margin-top:40px"><a class="btn btn-seal" href="{BOOK_CO}">{ICON["calendar"]}Book online coaching</a><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">{ICON["whatsapp"]}Ask a question</a></div></div></section>
<section class="sec bg-paper2"><div class="wrap"><div class="head rv">{kicker("Related")}<h2>Explore other approaches.</h2></div>{specialty_rows(exclude=slug)}</div></section>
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
    hero = page_hero(items, "About", "Hello, I’m Sawsan.", ABOUT_TEXT,
                     f'<div class="btns"><a class="btn btn-seal" href="/booking/">{ICON["calendar"]}Book a session</a><a class="btn btn-line" href="#credentials">My credentials</a></div>',
                     f'<div class="frame tall rv d1">{img("sawsan-portrait-red", "Portrait of Coach Sawsan", sizes="(max-width: 880px) 90vw, 440px", eager=True, pos="50% 0%")}</div>')
    body = f'''{hero}
<section class="sec bg-white">
  <div class="wrap split split-wide">
    <div class="rv">
      {kicker("My story")}
      <h2>From corporate leadership to helping people change from within.</h2>
      <p class="lede" style="color:var(--ink)">Before becoming a certified life coach, I spent ten years at Johnson &amp; Johnson MENA, where I received the J&amp;J Leadership Award.</p>
      <p>Today I am a certified Life Coach, NLP Coach, NLP Practitioner and Hypnotist through the Robert Simic Coaching Institute, and I have completed continuing medical education at Harvard Medical School in coaching, cognitive behavioral therapy and psychiatry.</p>
      <p>I work with clients online around the world, and offer Tibetan singing bowl sound healing in person near Tyler, Texas. From Texas, serving the world.</p>
    </div>
    <div class="note rv d1" id="jj" style="text-align:center;padding:40px 32px">
      {img("logo-jj", "Johnson & Johnson logo", sizes="96px", cls="")}
      <p style="font:500 24px/1.4 var(--display);letter-spacing:-.01em;margin:22px 0 14px">“Ten years at Johnson &amp; Johnson MENA. Received the J&amp;J Leadership Award for her excellent work.”</p>
    </div>
  </div>
</section>
<section class="sec" id="credentials">
  <div class="wrap">
    <div class="head rv">{kicker("Credentials")}<h2>Certifications &amp; continuing education.</h2><p class="lede">Eleven professional certificates. Select one to see it full size.</p></div>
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


SUM_ICON = {
    "service": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="3"/></svg>',
    "price": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M20 12.5 12.5 20a1.5 1.5 0 0 1-2.1 0L4 13.6V4h9.6l6.4 6.4a1.5 1.5 0 0 1 0 2.1z"/><circle cx="8.5" cy="8.5" r="1.3"/></svg>',
    "where": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M12 21s-6.5-5.7-6.5-11a6.5 6.5 0 0 1 13 0c0 5.3-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>',
    "when": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
}
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M14.5 6 8.5 12l6 6"/></svg>'


def svc(value, name, price, meta):
    return f'<label class="svc"><input type="radio" name="service" value="{value}"><span class="svc-name">{e(name)}</span><span class="svc-price">{e(price)}</span><span class="svc-meta">{e(meta)}</span></label>'


def booking_form():
    summary = "".join(
        f'<li data-sum="{k}" data-empty="{e(empty)}">{SUM_ICON[k]}<span>{e(empty)}</span></li>'
        for k, empty in [("service", "Choose a session"), ("price", "Price"), ("where", "Location"), ("when", "Date and time")])
    times = "".join(
        f'<button type="button" class="chip time-chip" data-time="{k}" aria-pressed="false"><b>{n}</b><span>{h}</span></button>'
        for k, n, h in [("morning", "Morning", "9am – 12pm"), ("afternoon", "Afternoon", "12 – 4pm"), ("evening", "Evening", "4 – 7pm")])
    prefs = "".join(
        f'<button type="button" class="chip" data-contact="{c}" aria-pressed="{"true" if c == "Call" else "false"}">{ICON[i]}{c}</button>'
        for c, i in [("Call", "phone"), ("Text", "phone"), ("WhatsApp", "whatsapp"), ("Email", "mail")])
    return f"""<form class="booker rv" data-booker action="{FORM_ACTION}" method="POST" novalidate>
  <aside class="bk-side">
    <div class="bk-who">
      <div class="bk-avatar"><img class="face" src="/assets/img/sawsan-avatar-200.webp" width="200" height="200" alt="Sawsan Isbaitah"><img class="mini-seal" src="/assets/img/seal-220.webp" width="220" height="216" alt="" aria-hidden="true"></div>
      <div><strong>Sawsan Isbaitah</strong><span>Life coach &amp; sound healer</span></div>
    </div>
    <p class="bk-intro">Choose a session and a time that suits you. I’ll confirm with you personally, usually by phone or WhatsApp.</p>
    <ul class="bk-sum" aria-live="polite">{summary}</ul>
    <p class="bk-side-foot">Prefer to talk? <a href="{TEL}">{PHONE}</a></p>
  </aside>
  <div class="bk-main">
    <div class="bk-progress">
      <button type="button" class="bk-back" aria-label="Back" disabled>{BACK}</button>
      <div class="bk-bars" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
      <span class="bk-count">Step 1 of 4</span>
    </div>

    <fieldset class="bk-step on">
      <legend>What would you like to book?</legend>
      <p class="bk-hint">Tap a session to continue.</p>
      <p class="bk-group-title">Sound healing · near Tyler, Texas</p>
      <div class="svc-list">
        {svc("private", "Private Session", "$130", "1 hour · One-on-one, shaped around what you need that day")}
        {svc("home", "Home Visit Session", "$150", "I bring the bowls to you, so you can relax at home")}
        {svc("group", "Group Sound Bath", "$100 / person", "1 hour · Up to 3 people")}
        {svc("events", "Events & Workplaces", "Inquire", "Retreats, teams and celebrations")}
      </div>
      <p class="bk-group-title">Life coaching · online, worldwide</p>
      <div class="svc-list">
        {svc("coaching", "Life Coach / Breakthrough Session", "$200", "One-on-one, by video call, from anywhere")}
      </div>
    </fieldset>

    <fieldset class="bk-step">
      <legend>When works for you?</legend>
      <p class="bk-hint">Pick a preferred day and time of day. Sawsan will confirm the exact time with you.</p>
      <div class="dates-wrap"><div class="dates" role="group" aria-label="Preferred date"></div></div>
      <p class="bk-group-title">Time of day</p>
      <div class="times" role="group" aria-label="Preferred time of day">{times}</div>
      <p class="tz-note" data-when="coaching" hidden>{SUM_ICON["where"]}<span>Times are in your time zone (<b data-tz></b>). Sawsan is in Mountain Time (US) and will match your schedule.</span></p>
      <div data-when="group" hidden>
        <p class="bk-group-title">How many people?</p>
        <div class="stepper"><button type="button" data-step="-1" aria-label="Fewer people">−</button><output aria-live="polite">1 person</output><button type="button" data-step="1" aria-label="More people">+</button></div>
      </div>
    </fieldset>

    <fieldset class="bk-step">
      <legend>Your details</legend>
      <p class="bk-hint">So Sawsan can confirm your booking.</p>
      <div class="fields">
        <div class="field"><label for="bk-name">Full name</label><input id="bk-name" name="name" autocomplete="name" required placeholder="Your name"><span class="err">Please add your name.</span></div>
        <div class="field"><label for="bk-email">Email</label><input id="bk-email" name="email" type="email" autocomplete="email" inputmode="email" required placeholder="you@example.com"><span class="err">Please add a valid email.</span></div>
        <div class="field"><label for="bk-phone">Phone</label><input id="bk-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required placeholder="+1 (000) 000-0000"><span class="err">Please add a phone number.</span></div>
        <div class="field"><span class="lbl">Best way to reach you</span><div class="contact-pref" role="group" aria-label="Best way to reach you">{prefs}</div></div>
        <div class="field full" data-when="home" hidden><label for="bk-address">Your address <small>(near Tyler, Texas)</small></label><input id="bk-address" name="address" autocomplete="street-address" required placeholder="Street, city"><span class="err">Please add the address for the home visit.</span></div>
        <div class="field" data-when="events" hidden><label for="bk-org">Organization or event <small>(optional)</small></label><input id="bk-org" name="org" autocomplete="organization" placeholder="Company, retreat, celebration"></div>
        <div class="field" data-when="events" hidden><label for="bk-guests">Approx. guests <small>(optional)</small></label><input id="bk-guests" name="guests" inputmode="numeric" placeholder="e.g. 12"></div>
        <div class="field full"><label for="bk-notes">Anything that will help Sawsan prepare? <small>(optional)</small></label><textarea id="bk-notes" name="notes" placeholder="What’s on your mind, or what you’d like from the session"></textarea></div>
      </div>
      <div class="hp" aria-hidden="true"><label>Leave empty <input name="_honey" tabindex="-1" autocomplete="off"></label></div>
    </fieldset>

    <fieldset class="bk-step">
      <legend>Review and send</legend>
      <p class="bk-hint">Check your request. You can edit anything before sending.</p>
      <ul class="review"></ul>
      <p class="bk-fine">This is a booking request, not a payment. Sawsan will confirm your time with you personally.</p>
    </fieldset>

    <div class="bk-done" role="status">
      <div class="bk-check">{CHECK}</div>
      <h3>Thank you.</h3>
      <p></p>
      <div class="btns"><a class="btn btn-seal" data-wa href="{WA}" target="_blank" rel="noopener">{ICON["whatsapp"]}Message on WhatsApp</a><a class="btn btn-line" data-mail href="mailto:{EMAIL}" hidden>{ICON["mail"]}Send by email</a><a class="btn btn-line" href="/">Back to home</a></div>
    </div>

    <div class="bk-actions">
      <span class="bk-help">Questions? <a href="{TEL}">Call</a> or <a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></span>
      <div class="btns">
        <button type="button" class="btn btn-seal" data-next disabled>Continue</button>
        <button type="submit" class="btn btn-seal" data-send hidden><span class="spin" aria-hidden="true"></span><span class="lbl-ico">{CHECK}</span>Send request</button>
      </div>
    </div>
  </div>
  <noscript><p style="padding:20px">To book, call <a href="{TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></noscript>
</form>"""


def page_booking():
    items = [("Home", "/"), ("Book a session", "/booking/")]
    body = f"""<section class="page-hero solo" style="padding-bottom:clamp(36px,5vw,64px)">
  <div class="wrap rv">{crumbs_html(items)}<h1>Book a session.</h1><p class="lede" style="margin-bottom:0">Four quick steps, about a minute. Sound healing near Tyler, Texas, or life coaching online from anywhere.</p></div>
</section>
<section class="sec" id="book" style="padding-top:0">
  <div class="wrap">{booking_form()}</div>
</section>
<section class="sec on-dark" id="contact">
  <div class="wrap">
    <div class="head rv"><h2>Rather talk first?</h2><p class="lede">Call, text or send a message. From Texas, serving the world.</p></div>
    <div class="contacts">
      <a class="contact rv" href="{TEL}">{ICON["phone"]}<small>Call or text</small><strong>{PHONE}</strong></a>
      <a class="contact rv d1" href="{WA}" target="_blank" rel="noopener">{ICON["whatsapp"]}<small>WhatsApp</small><strong>Message me</strong></a>
      <a class="contact rv d2" href="mailto:{EMAIL}">{ICON["mail"]}<small>Email</small><strong>{EMAIL}</strong></a>
      <a class="contact rv d3" href="{SOCIAL["Instagram"]}" target="_blank" rel="noopener">{ICON["Instagram"]}<small>Instagram</small><strong>@coachsawsan</strong></a>
    </div>
  </div>
</section>"""
    return layout("/booking/", "Book a Session | Coach Sawsan",
                  "Book sound healing near Tyler, Texas or online life coaching with Coach Sawsan in four quick steps. Private sessions $130, home visits $150, group sound baths $100/person, coaching $200.",
                  body, [crumbs_ld(items)], scripts=f'<script src="/assets/js/booking.js?v={ASSET_V}" defer></script>\n', body_class="has-booker")


SPEC_DETAIL = {
    "break-through": ("Find the root cause", "Breakthrough coaching goes beyond surface-level solutions to uncover the limiting beliefs, unresolved emotions and past experiences behind the challenges you face, so the change you make lasts.",
                      ["Uncovering root causes", "Gaining deep insights", "Facilitating profound change"]),
    "neuro-linguistic-programming-nlp": ("Change the way you speak to yourself", "NLP helps you shift negative thought patterns and process loops. It focuses on language: how you talk about yourself shapes how you behave. It can bust through tough mental barriers and give you more control over your thoughts and emotions.",
                      ["Certified NLP Practitioner", "Certified NLP Coach", "Robert Simic Coaching Institute"]),
    "hypnotherapy": ("A focused path to change, when you feel ready", "Hypnosis isn’t for everyone, but for those who feel ready, it can be a powerful part of an effective plan. Research has shown its effectiveness for a variety of psychological and medical conditions, including physical pain relief.",
                      ["Only when you feel ready", "Certified Hypnotist", "Part of your coaching plan"]),
    "positive-psychology": ("Focus on what is working", "It’s easy to get caught up in fix-it mode: what is wrong and how we are failing. That default way of thinking keeps us in negative patterns, because what we focus on creates our reality.",
                      ["Strengths, not just problems", "Values and purpose", "A healthier default mindset"]),
    "psychoneuroimmunology-pni": ("Your mind and body are connected", "If physical pain or dysfunction is part of what makes you feel stuck, we can explore PNI together: the links between your nervous system, immune system and other internal functions, and how your mind can influence your health.",
                      ["Mind and body together", "Pain and wellbeing", "Whole-person coaching"]),
    "sound-healing": ("Rest deeply in sound", "Tibetan singing bowls guide you into a calm, meditative state. You simply lie down, close your eyes and listen. The vibrations may influence brain waves, circulation and the nervous system, supporting relaxation and stress reduction.",
                      ["In person near Tyler, Texas", "Private, home visit and group", "From $100"]),
}


def page_specialities():
    items = [("Home", "/"), ("Specialities", "/specialities/")]
    rows = ""
    for i, s in enumerate(SPECIALTIES):
        title, text, points = SPEC_DETAIL[s["slug"]]
        pts = "".join(f"<li>{e(p)}</li>" for p in points)
        where = "Sound healing · near Tyler, Texas" if s["slug"] == "sound-healing" else "Life coaching · online, worldwide"
        book = (f'<a class="btn btn-seal" href="{BOOK_SH}">{ICON["calendar"]}Book sound healing</a>' if s["slug"] == "sound-healing"
               else f'<a class="btn btn-seal" href="{BOOK_CO}">{ICON["calendar"]}Book a session</a>')
        rows += f'''<article class="spec{' flip' if i % 2 else ''}" id="{s["slug"]}">
  <div class="spec-media rv">{img(s["img"], s["alt"], sizes="(max-width: 880px) 92vw, 560px")}<span class="spec-num">{i + 1:02d}</span></div>
  <div class="spec-body rv d1">
    <p class="label">{where}</p>
    <h2>{e(s["name"])}</h2>
    <p class="spec-title">{e(title)}</p>
    <p class="muted">{e(text)}</p>
    <ul class="spec-points">{pts}</ul>
    <div class="btns">{book}<a class="btn btn-line" href="/{s["slug"]}/">Learn more</a></div>
  </div>
</article>'''
    tiles = "".join(f'<a class="sp-tile" href="#{s["slug"]}">{img(s["img"], s["alt"], sizes="200px")}<span><b>{i + 1:02d}</b>{e("PNI" if s["slug"] == "psychoneuroimmunology-pni" else s["name"].replace(" (NLP)", ""))}</span></a>' for i, s in enumerate(SPECIALTIES))
    body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="rv">{crumbs_html(items)}<h1>Specialities.</h1>
    <p class="lede">Six approaches, one goal: to help you release what holds you back and build the life you’ve always wanted. Every session is shaped around you, and often combines more than one.</p>
    <div class="btns"><a class="btn btn-seal" href="/booking/#book">{ICON["calendar"]}Book a session</a><a class="btn btn-line" href="#break-through">Explore all six</a></div></div>
    <nav class="sp-tiles rv d1" aria-label="Specialities">{tiles}</nav>
  </div>
</section>
<section class="sec bg-white" style="padding-top:clamp(56px,7vw,96px)"><div class="wrap">{rows}</div></section>
{cta()}'''
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Coach Sawsan specialities",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["name"], "url": SITE + f"/{s['slug']}/"} for i, s in enumerate(SPECIALTIES)]}
    return layout("/specialities/", "Specialities | Coaching, NLP, Hypnotherapy & Sound Healing | Coach Sawsan",
                  "Coach Sawsan’s specialities: breakthrough coaching, NLP, hypnotherapy, positive psychology, psychoneuroimmunology (PNI) and Tibetan singing bowl sound healing near Tyler, Texas.",
                  body, [crumbs_ld(items), ld], og="/assets/img/breakthrough-coaching-1400.webp")


QUOTES = [
    {"kind": "quote", "img": 2, "text": "To handle yourself, use your head; to handle others, use your heart.", "tag": "Relationships"},
    {"kind": "quote", "img": 7, "text": "What would you do if you weren’t afraid?", "tag": "Courage"},
    {"kind": "quote", "img": 5, "text": "Every action taken for your business will lead you to your success.", "tag": "Action"},
    {"kind": "list", "img": 1, "title": "Success starts with", "items": ["Consistency", "Perseverance", "Faith"], "tag": "Success"},
    {"kind": "pairs", "img": 6, "title": "Reset your mindset", "pairs": [("I give up", "I can try again"), ("I am not ___ enough", "I am complete as I am"), ("I can’t do this", "I can learn"), ("I might fail", "I can learn from my mistakes and come out stronger")], "tag": "Mindset"},
    {"kind": "list", "img": 3, "title": "Examples of trust and commitment", "items": ["Responding to emotional bids", "Transparency", "Communicating “I am here for you”", "Follow through", "Saying “you can depend on me, no matter what”"], "tag": "Trust"},
    {"kind": "pyramid", "img": 4, "title": "Hierarchy of needs", "items": ["Self-fulfillment needs", "Self-esteem needs", "Belongingness & love needs", "Safety needs", "Physiological needs"], "tag": "Needs"},
]


def page_quotes():
    items = [("Home", "/"), ("Quotes", "/quotes/")]
    cards = ""
    for i, q in enumerate(QUOTES):
        orig = f'<button type="button" class="q-orig" data-full="/assets/img/quote-{q["img"]}-642.webp" data-alt="{e(q.get("text") or q["title"])}" aria-label="See the original post">{img(f"quote-{q["img"]}", q.get("text") or q["title"], sizes="64px")}<span>Original post</span></button>'
        if q["kind"] == "quote":
            inner = f'<blockquote>{e(q["text"])}</blockquote>'
        elif q["kind"] == "list":
            inner = f'<h3>{e(q["title"])}</h3><ul class="q-list">' + "".join(f"<li>{e(x)}</li>" for x in q["items"]) + "</ul>"
        elif q["kind"] == "pairs":
            inner = (f'<h3>{e(q["title"])}</h3><div class="q-pairs"><span class="q-head">Instead of…</span><span class="q-head">Think…</span>'
                     + "".join(f'<span class="q-from">{e(a)}</span><span class="q-to">{e(b)}</span>' for a, b in q["pairs"]) + "</div>")
        else:
            n = len(q["items"])
            inner = f'<h3>{e(q["title"])}</h3><ol class="q-pyr">' + "".join(f'<li style="--w:{40 + 60 * k / (n - 1):.0f}%">{e(x)}</li>' for k, x in enumerate(q["items"])) + "</ol>"
        cls = "q-card" + (" q-big" if q["kind"] == "quote" else "") + (" q-dark" if i in (1, 4) else "")
        cards += f'<figure class="{cls} rv{" d1" if i % 2 else ""}"><p class="label">{e(q["tag"])}</p>{inner}<figcaption>Coach Sawsan{orig}</figcaption></figure>'
    body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="rv">{crumbs_html(items)}<h1>Quotes.</h1>
    <p class="lede">Short reminders from Coach Sawsan to carry with you: on courage, success, trust and the way you speak to yourself.</p>
    <div class="btns"><a class="btn btn-seal" href="#all-quotes">Read the quotes</a><a class="btn btn-line" href="{SOCIAL["Instagram"]}" target="_blank" rel="noopener">{ICON["Instagram"]}Follow on Instagram</a></div></div>
    <div class="q-stack rv d1" aria-hidden="true">{img("quote-2", "", sizes="260px", cls="s1")}{img("quote-7", "", sizes="260px", cls="s2")}{img("quote-5", "", sizes="260px", cls="s3")}{img("quote-6", "", sizes="260px", cls="s4")}</div>
  </div>
</section>
<section class="sec-sm bg-white">
  <div class="wrap">
    <figure class="motto rv"><blockquote>To change your life, luck, or destiny, you must first change from within. No magic can do that, only your own efforts.</blockquote><figcaption>Coach Sawsan</figcaption></figure>
  </div>
</section>
<section class="sec" id="all-quotes">
  <div class="wrap"><div class="q-grid">{cards}</div>
  <p class="muted rv" style="margin-top:44px;text-align:center">New reminders are shared on <a href="{SOCIAL["Instagram"]}" target="_blank" rel="noopener">Instagram</a>, <a href="{SOCIAL["TikTok"]}" target="_blank" rel="noopener">TikTok</a> and <a href="{SOCIAL["Facebook"]}" target="_blank" rel="noopener">Facebook</a>.</p></div>
</section>
{cta()}
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Original post"><button type="button" aria-label="Close">×</button><img alt=""><p></p></div>'''
    return layout("/quotes/", "Quotes & Daily Inspiration | Coach Sawsan",
                  "Inspirational quotes and reminders from Coach Sawsan on courage, success, trust, mindset and the hierarchy of needs.",
                  body, [crumbs_ld(items)], og="/assets/img/quote-2-642.webp")


def page_404():
    body = f'''<section class="nf"><div class="wrap narrow rv">{seal("cta-seal")}<h1 style="font-size:clamp(44px,6vw,80px)">This page took another path.</h1><p class="lede" style="margin:0 auto 34px">The page you’re looking for has moved or no longer exists.</p><div class="btns" style="justify-content:center"><a class="btn btn-seal" href="/">Back home</a><a class="btn btn-line" href="/booking/">Book a session</a></div></div></section>'''
    return layout("/404", "Page not found | Coach Sawsan", "This page could not be found.", body)


# ---------------------------------------------------------------- write
def write(rel, text):
    p = PUB / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def main():
    pages = {"index.html": page_home(), "sound-healing/index.html": page_sound(), "coaching/index.html": page_coaching(),
             "about/index.html": page_about(), "booking/index.html": page_booking(), "specialities/index.html": page_specialities(), "quotes/index.html": page_quotes(), "404.html": page_404()}
    for slug in SPEC:
        pages[f"{slug}/index.html"] = page_spec(slug)
    for rel, t in pages.items():
        write(rel, t)
    urls = ["/", "/coaching/", "/sound-healing/", "/specialities/", "/quotes/", "/about/", "/booking/"] + [f"/{s}/" for s in SPEC]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Bingbot", "Applebot"]
    write("robots.txt", "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE}/sitemap.xml\n")
    llms = (f"# Coach Sawsan\n\n> Coach Sawsan (Sawsan Isbaitah) is a certified life coach and sound healing practitioner near Tyler, Texas, USA. Life coaching online worldwide; Tibetan singing bowl sound healing in person near Tyler, Texas. Motto: \"Life is 10% what you take, 90% how you take it.\" Phone: {PHONE}. Email: {EMAIL}.\n\n## Sound Healing (near Tyler, Texas)\n"
            + "".join(f"- {n}: {p}{(' ' + u) if u else ''}. {(m + '. ') if m else ''}{d}\n" for n, p, u, m, d in SH_OFFERS)
            + "- What to bring: comfortable clothes and an open mind. Mats, blankets and pillows are provided.\n\n## Life Coaching (online, worldwide)\n- Life Coach / Breakthrough Session: $200, online.\n- Approaches: breakthrough coaching, NLP, hypnotherapy, positive psychology, psychoneuroimmunology (PNI).\n\n## Credentials\n"
            + "- Robert Simic Coaching Institute: Certified Life Coach, NLP Coach, NLP Practitioner, Hypnotist, RSCI Coach, Time Paradigm Techniques Practitioner, Personal Breakthrough Experience.\n- Harvard Medical School continuing education: Coaching in Leadership and Healthcare; Cognitive Behavioral Therapy: Clinical State of the Art; Update on Neurology and Psychiatry of Women; Sex, Sexuality, and Gender: The Transition to Adulthood.\n- Ten years at Johnson & Johnson MENA; J&J Leadership Award.\n\n## Pages\n"
            + "".join(f"- {SITE}{u}\n" for u in urls) + f"\n## Contact\n- Phone / WhatsApp: {PHONE}\n- Email: {EMAIL}\n- Booking: {SITE}/booking/\n" + "".join(f"- {n}: {u}\n" for n, u in SOCIAL.items()))
    write("llms.txt", llms)
    print(f"Built {len(pages)} pages")


if __name__ == "__main__":
    main()
