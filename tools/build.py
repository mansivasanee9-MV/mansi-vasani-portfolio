#!/usr/bin/env python3
"""Generates index.html, projects/*.html, sitemap and robots.txt."""
import json
from urllib.parse import quote
from html import escape
from pathlib import Path

from content import ALSO, AVAILABILITY, CATEGORIES, EXPERIENCE, ME, PROJECTS, SHOW_PLACEHOLDERS, SITE_URL, SKILLS, STRIP, FILTERS, PENDING, APPS

ROOT = Path(__file__).resolve().parent.parent
e = lambda t: escape(t, quote=True)
CAT = dict(CATEGORIES)

ICONS = {
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M4 7l8 6 8-6"/>',
    "phone": '<path d="M5 3h4l2 5-2.500 1.500a11 11 0 006 6L16 13l5 2v4a2 2 0 01-2 2A16 16 0 013 5a2 2 0 012-2z"/>',
    "chat": '<path d="M21 11.500a8.500 8.500 0 01-12.500 7.500L3 21l2-5.500A8.500 8.500 0 1121 11.500z"/>',
    "linkedin": '<path d="M5 10v10M5 5v.010M11 20V10M11 14a4 4 0 018 0v6"/>',
    "behance": '<path d="M3 5h5a3.500 3.500 0 010 7H3zM3 12h6a3.500 3.500 0 010 7H3zM14 15h7a3.500 3.800 0 10-1 2.800M15 7h5"/>',
    "pin": '<path d="M12 21s7-6 7-11.500a7 7 0 00-14 0C5 15 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>',
    "download": '<path d="M12 4v11M7 11l5 5 5-5M5 20h14"/>',
    "figma": '<path d="M9 3h3v6H9a3 3 0 010-6zM12 3h3a3 3 0 010 6h-3zM9 9h3v6H9a3 3 0 010-6zM9 15h3v3a3 3 0 11-3-3z"/><circle cx="15" cy="12" r="3"/>',
    "wire": '<rect x="3" y="3" width="7" height="6" rx="1"/><rect x="14" y="15" width="7" height="6" rx="1"/><path d="M6.5 9v9H14"/>',
    "devices": '<rect x="2" y="4" width="15" height="11" rx="1.5"/><path d="M6 20h6"/><rect x="15" y="9" width="7" height="12" rx="1.5"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M8 16v-5M13 16V7M18 16v-8"/>',
    "bag": '<path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 016 0v2"/>',
    "page": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h5"/><rect x="8" y="15" width="6" height="3" rx="1"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M4 18l6-5 4 3 3-3 4 4"/>',
}
ext = 'target="_blank" rel="noopener noreferrer"'
EXT_ICON = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>'


def head(title, desc, rel, path, image, ld=None):
    seo = ""
    if SITE_URL:
        seo = (f'<link rel="canonical" href="{SITE_URL}/{path}">\n<meta property="og:url" content="{SITE_URL}/{path}">\n'
               f'<meta property="og:image" content="{SITE_URL}/{image}">\n<meta name="twitter:card" content="summary_large_image">')
    ld_tag = f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
{seo}
<link rel="icon" href="{rel}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Instrument+Serif:ital@1&family=Figtree:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{rel}css/style.css">
<script>try{{var t=localStorage.getItem("mv-theme");if(t&&!document.documentElement.dataset.theme)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{ld_tag}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
'''


def nav(rel):
    home = "" if not rel else rel + "index.html"
    links = "".join(f'<a href="{home}#{i}" data-nav="{i}">{n}</a>' for i, n in
                    [("home", "Home"), ("about", "About"), ("skills", "Skills"), ("experience", "Experience"), ("work", "Work"), ("contact", "Contact")])
    return f'''<header class="top"><div class="wrap bar">
<a class="logo" href="{home}#home" aria-label="Mansi Vasani, home"><span class="mark" aria-hidden="true"><i></i><i></i><i></i></span>Mansi Vasani</a>
<nav id="menu" aria-label="Main">{links}</nav>
<div class="tools">
<button class="round" id="theme" type="button" aria-label="Switch colour theme"><svg class="ico" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 010 16z" fill="currentColor"/></svg></button>
<button class="round burger" id="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
</div></div></header>
'''


def footer(rel):
    return f'''<footer class="foot"><div class="wrap">
<p>© <span id="year">2026</span> Mansi Vasani</p>
<p class="foot-links"><a href="{ME["linkedin"]}" {ext}>LinkedIn</a><a href="{ME["behance"]}" {ext}>Behance</a><a href="{ME["figma"]}" {ext}>Figma</a><a href="#main">Back to top</a></p>
</div></footer>
<script src="{rel}js/main.js"></script>
</body>
</html>
'''


def mockup(p, rel, sizes, lazy=True, alt=None):
    """The project's mockup image, shown whole at its own 4:3 shape."""
    base = f'{rel}assets/mockups/{p["slug"]}'
    load = ' loading="lazy"' if lazy else ""
    return (f'<img class="mockup" src="{base}.webp" srcset="{base}-760.webp 760w, {base}.webp 1448w" sizes="{sizes}" '
            f'alt="{e(alt or p["name"] + " website shown on a desktop monitor and a phone")}" width="1448" height="1086"{load}>')


def card(p):
    keys = " ".join([p["cat"]] + p.get("types", ["website"]))
    return f'''<article class="card" data-cat="{keys}">
<a class="shot" href="projects/{p["slug"]}.html" aria-label="Read the {e(p["name"])} case study">{mockup(p, "", "(max-width: 700px) 100vw, (max-width: 1080px) 50vw, 440px")}</a>
<div class="meta"><h3><a href="projects/{p["slug"]}.html">{e(p["name"])}</a></h3><span class="tag">{e(p["kind"])}</span></div>
<p>{e(p["summary"])}</p>
<div class="actions"><a class="link" href="{p["url"]}" {ext}>Live site {EXT_ICON}</a></div>
</article>'''


def app_card(p):
    link = f'href="{e(p["figma"])}" {ext}'
    return f'''<article class="card" data-cat="{p["cat"]}">
<a class="shot" {link} aria-label="View the {e(p["name"])} design in Figma">{mockup(p, "", "(max-width: 700px) 100vw, (max-width: 1080px) 50vw, 440px", alt=p["alt"])}</a>
<div class="meta"><h3><a {link}>{e(p["name"])}</a></h3><span class="tag">{e(p["kind"])}</span></div>
<p>{e(p["summary"])}</p>
<div class="actions"><a class="link" {link}>View in Figma {EXT_ICON}</a></div>
</article>'''


def in_filter(p, key):
    return key == p["cat"] or key in p.get("types", [] if "figma" in p else ["website"])


def chips():
    out = ""
    for key, label in FILTERS:
        n = len(PROJECTS + APPS) if key == "all" else sum(in_filter(p, key) for p in PROJECTS + APPS)
        count = f" <small>{n}</small>" if n else ""
        out += f'<button type="button" class="chip" data-filter="{key}" aria-pressed="{"true" if key == "all" else "false"}">{e(label)}{count}</button>'
    return out


def pending():
    out = ""
    for key, d in PENDING.items():
        if not any(in_filter(p, key) for p in PROJECTS + APPS):
            out += f'<div class="pending" data-for="{key}" hidden><h3>{e(d["title"])}</h3><p>{e(d["text"])}</p></div>'
    return out


def icon(k):
    return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>'


def contact():
    tel = ME["phone"].replace(" ", "")
    wa = f'https://wa.me/{tel.lstrip("+")}?text={quote(ME["whatsapp_text"])}'
    arrow = '<svg class="ico go" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    rows = ""
    for key, label, value, href, attrs in [
        ("mail", "Email", ME["email"], "mailto:" + ME["email"], f'data-fallback="{ME["email"]}"'),
        ("phone", "Phone", ME["phone"], "tel:" + tel, f'data-fallback="{ME["phone"]}"'),
        ("chat", "WhatsApp", "Chat with me", wa, ext),
        ("linkedin", "LinkedIn", "Mansi Vasani", ME["linkedin"], ext),
        ("behance", "Behance", "mansivasani1", ME["behance"], ext),
        ("pin", "Location", ME["city"], "https://www.google.com/maps/search/?api=1&query=" + quote(ME["city"]), ext)]:
        rows += f'<li><a class="row" href="{e(href)}" {attrs}><span class="badge">{icon(key)}</span><span class="txt"><small>{label}</small><b>{e(value)}</b></span>{arrow}</a></li>'
    avail = f'<div class="avail"><i aria-hidden="true"></i><p><b>{e(AVAILABILITY[0])}</b><span>{e(AVAILABILITY[1])}</span></p></div>' if AVAILABILITY else ""
    return f'''<div class="panel reveal">
<div class="panel-copy">
<p class="kicker">Contact</p>
<h2>Let's work <em>together.</em></h2>
<p class="intro">Have a website, app or store that needs design? Get in touch, or download my resume to see my experience and skills.</p>
{avail}
<div class="btns"><a class="btn solid" href="assets/Mansi-Vasani-Resume.pdf" download="Mansi-Vasani-Resume.pdf" data-resume>{icon("download")}Download Resume (PDF)</a><a class="btn soft" href="mailto:{ME["email"]}?subject=Hello%20Mansi" data-fallback="{ME["email"]}">Say hello</a></div>
<p class="note" data-note role="status"></p>
</div>
<ul class="rows">{rows}</ul>
</div>
<p class="note center" id="contact-note" role="status"></p>'''


def index():
    ld = {"@context": "https://schema.org", "@type": "Person", "name": ME["name"], "jobTitle": ME["title"],
          "email": "mailto:" + ME["email"], "address": {"@type": "PostalAddress", "addressLocality": "Ahmedabad", "addressCountry": "IN"},
          "sameAs": [ME["linkedin"], ME["behance"]], "knowsAbout": [s[0] for s in SKILLS]}
    filters = chips()
    skills = "".join(f'<li class="skill"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg><div><h3>{e(n)}</h3><p>{e(d)}</p></div></li>' for n, d, i in SKILLS)
    jobs = "".join(f'''<li class="job"><p class="when">{e(j["dates"])}</p><div><h3>{e(j["role"])}</h3><p class="co">{e(j["company"])}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in j["points"])}</ul></div></li>''' for j in EXPERIENCE)
    marquee = "".join(f"<span>{e(s)}</span>" for s in STRIP * 2)
    body = f'''<main id="main">
<section class="hero" id="home"><div class="wrap hero-grid">
<div class="hero-copy">
<h1><span class="line"><span>Mansi</span></span><span class="line"><span>Vasani</span></span></h1>
<p class="role">{e(ME["title"])} <span>2+ years of experience</span></p>
<p class="lead">{e(ME["intro"])}</p>
<div class="btns"><a class="btn solid" href="#work">View My Work</a><a class="btn" href="assets/Mansi-Vasani-Resume.pdf" download="Mansi-Vasani-Resume.pdf" data-resume>Download Resume</a></div>
<p class="note" data-note role="status"></p>
</div>
<figure class="portrait">
<div class="arch"><img src="assets/img/mansi-portrait.webp" alt="Mansi Vasani smiling with her arms folded" width="740" height="940" fetchpriority="high"><div class="slats" aria-hidden="true">{"<i></i>"*7}</div></div>
<figcaption class="cursor" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 2l18 9-8 2-3 8z"/></svg><span>Mansi</span></figcaption>
</figure>
</div>
<div class="marquee" aria-hidden="true"><div>{marquee}{marquee}</div></div>
</section>

<section class="sec" id="about"><div class="wrap about">
<div class="reveal">
<h2>Designing meaningful digital experiences.</h2>
<p class="big">I'm a UI/UX Designer with 2+ years of experience in designing websites, mobile applications, SaaS dashboards, and e-commerce platforms.</p>
<p>I combine creativity, usability, and user-centered design principles to create intuitive, visually engaging, and functional digital experiences.</p>
<ol class="steps">
<li><b>Research &amp; Discovery</b><span>The goal, the audience and the content.</span></li>
<li><b>Wireframing</b><span>Structure and flow before colour.</span></li>
<li><b>UI Design &amp; Prototyping</b><span>High-fidelity screens that can be clicked through.</span></li>
<li><b>Testing &amp; Refinement</b><span>Feedback, responsive states and developer hand-off.</span></li>
</ol>
<dl class="facts"><div><dt>Education</dt><dd>B.Sc. in Information Technology, Saurashtra University, Rajkot (2019–2022)</dd></div><div><dt>Location</dt><dd>{e(ME["city"])}</dd></div><div><dt>Hobbies</dt><dd>Design, Travelling, and Exploring New Places</dd></div></dl>
</div></div></section>

<section class="sec band" id="skills"><div class="wrap">
<div class="head reveal"><h2>My Design Skills &amp; Expertise</h2><p>Combining creativity, design tools, and user-centered strategies to build seamless digital experiences.</p></div>
<ul class="skills">{skills}<li class="skill also"><div><h3>Additional Skills</h3><p class="pills">{"".join(f"<span>{e(a)}</span>" for a in ALSO)}</p></div></li></ul>
</div></section>

<section class="sec" id="experience"><div class="wrap">
<div class="head reveal"><h2>Professional Experience</h2><p>2+ years of creating intuitive and impactful digital experiences.</p></div>
<ol class="timeline">{jobs}</ol>
</div></section>

<section class="sec band" id="work"><div class="wrap wide">
<div class="head reveal"><h2>Featured Projects</h2><p>Explore my design projects across websites, mobile apps, e-commerce and SaaS platforms.</p></div>
<div class="filters" role="group" aria-label="Filter projects by category">{filters}</div>
<p class="sr" id="count" aria-live="polite"></p>
<div class="grid">{"".join(card(p) for p in PROJECTS)}{"".join(app_card(p) for p in APPS)}</div>
{pending()}
<div class="more"><p>Explore More of My Design Work</p><div class="btns"><a class="btn solid" href="{ME["figma"]}" {ext}>View Figma Prototype</a><a class="btn" href="{ME["behance"]}" {ext}>View Behance Portfolio</a></div></div>
</div></section>

<section class="sec contact" id="contact"><div class="wrap">
{contact()}
</div>
</section>
</main>
'''
    desc = "Portfolio of Mansi Vasani, a UI/UX Designer in Ahmedabad with 2+ years of experience in web, mobile app, SaaS dashboard and Shopify design."
    return head("Mansi Vasani | UI/UX Designer in Ahmedabad", desc, "", "", "assets/img/share.png", ld) + nav("") + body + footer("")


def case(i, p):
    prev, nxt = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    todo = ""
    if SHOW_PLACEHOLDERS:
        todo = '''<section class="block"><h2>My contribution</h2><div class="todo-grid">
<div class="todo"><h3>My role</h3><p>[Add your role, the team and which screens you designed]</p></div>
<div class="todo"><h3>Process and tools</h3><p>[Add your wireframes, iterations, timeline and tools]</p></div>
<div class="todo"><h3>Outcome</h3><p>[Add a real result or client feedback]</p></div></div></section>'''
    body = f'''<main id="main" class="case">
<div class="wrap">
<a class="back" href="../index.html#work">Back to all work</a>
<header class="case-head"><h1>{e(p["name"])}</h1><p class="lead">{e(p["summary"])}</p>
<div class="btns"><a class="btn solid" href="{p["url"]}" {ext}>Visit live site {EXT_ICON}</a><a class="btn" href="../index.html#contact">Discuss a similar project</a></div>
<dl class="facts row"><div><dt>Category</dt><dd>{e(CAT[p["cat"]])}</dd></div><div><dt>Type</dt><dd>{e(p["kind"])}</dd></div><div><dt>Website</dt><dd><a href="{p["url"]}" {ext}>{e(p["url"].split("//")[1].strip("/"))}</a></dd></div></dl></header>
<figure class="case-img" style="--tone:{p["bg"]}">{mockup(p, "../", "(max-width: 960px) 100vw, 900px", lazy=False)}</figure>
<section class="block two"><h2>The design challenge</h2><p class="big">{e(p["challenge"])}</p></section>
<section class="block two"><h2>What the brand offers</h2><ul class="ticks">{"".join(f"<li>{e(x)}</li>" for x in p["offers"])}</ul></section>
<section class="block"><h2>Experience priorities</h2><div class="focus">{"".join(f"<div><h3>{e(t)}</h3><p>{e(d)}</p></div>" for t, d in p["focus"])}</div></section>
<section class="block two"><h2>Key areas of the experience</h2><p class="pills">{"".join(f"<span>{e(x)}</span>" for x in p["pages"])}</p></section>
{todo}
<nav class="pager" aria-label="More case studies"><a href="{prev["slug"]}.html"><small>Previous project</small><b>{e(prev["name"])}</b></a><a href="{nxt["slug"]}.html"><small>Next project</small><b>{e(nxt["name"])}</b></a></nav>
</div></main>
'''
    return head(f'{p["name"]} case study | Mansi Vasani', p["summary"], "../", f'projects/{p["slug"]}.html', "assets/img/share.png") + nav("../") + body + footer("../")


def main():
    (ROOT / "index.html").write_text(index())
    for i, p in enumerate(PROJECTS):
        (ROOT / f'projects/{p["slug"]}.html').write_text(case(i, p))
    robots = "User-agent: *\nAllow: /\n"
    if SITE_URL:
        urls = [""] + [f'projects/{p["slug"]}.html' for p in PROJECTS]
        (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                          + "".join(f"<url><loc>{SITE_URL}/{u}</loc></url>" for u in urls) + "</urlset>\n")
        robots += f"Sitemap: {SITE_URL}/sitemap.xml\n"
    (ROOT / "robots.txt").write_text(robots)
    print("Built", 1 + len(PROJECTS), "pages")


if __name__ == "__main__":
    main()
