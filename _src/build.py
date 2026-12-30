import os, re, random, html, datetime, shutil
import glob, importlib.util, sys, json
SRC = os.path.dirname(os.path.abspath(__file__))
def _load_articles():
    out = []
    for fn in sorted(glob.glob(os.path.join(SRC, "articles_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(fn)[:-3], fn)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for k, v in vars(m).items():
            if k.startswith("ARTICLES") and isinstance(v, list): out += v
    return out

OUT = os.environ.get("EVOKE_OUT") or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(SRC, "site"))
SITE_URL = "https://evokess2026.github.io"
CAL_URL = "https://cal.com/weikko-lund-hxrmgu/30min"
ARTS = sorted(_load_articles(), key=lambda a: a["date"], reverse=True)
ORG = "Evoke Strategic Solutions"

def fdate(d):
    return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")

def words(a):
    return len(re.sub(r"<[^>]+>", " ", a["body"]).split())

def mins(a):
    return max(3, round(words(a) / 230))

def esc(s):
    return html.escape(s, quote=True)

# ---------- generated pictures ----------
def lattice(w=720, h=520, seed=7, cols=13, rows=9):
    r = random.Random(seed)
    gx, gy = w / (cols + 1), h / (rows + 1)
    pts = {}
    for i in range(cols):
        for j in range(rows):
            pts[(i, j)] = ((i + 1) * gx + r.uniform(-gx * .28, gx * .28),
                           (j + 1) * gy + r.uniform(-gy * .28, gy * .28))
    lines = []
    for (i, j), (x, y) in pts.items():
        for di, dj in ((1, 0), (0, 1), (1, 1)):
            k = (i + di, j + dj)
            if k in pts and r.random() < (.75 if (di, dj) != (1, 1) else .25):
                x2, y2 = pts[k]
                lines.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    # governed path
    path, i, j = [], 0, r.randint(2, rows - 3)
    while i < cols:
        path.append(pts[(i, j)])
        i += 1
        j = min(rows - 1, max(0, j + r.choice((-1, 0, 0, 1))))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in path)
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.6 + r.random()*1.6:.1f}"/>' for x, y in pts.values())
    rings = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9"/>' for x, y in path[::3])
    pdots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4"/>' for x, y in path)
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="A lattice of connected nodes with one highlighted path running through it" preserveAspectRatio="xMidYMid slice">'
            f'<g stroke="#5b6670" stroke-width="1" opacity=".55">{"".join(lines)}</g>'
            f'<g fill="#c3cbd2">{dots}</g>'
            f'<path d="{d}" fill="none" stroke="#e8251a" stroke-width="2.5"/>'
            f'<g fill="#e8251a">{pdots}</g>'
            f'<g fill="none" stroke="#ffffff" stroke-width="1.2" opacity=".8">{rings}</g></svg>')

def motif(seed):
    r = random.Random(seed)
    bars = ""
    for k in range(12):
        hgt = r.randint(10, 60)
        col = "#e8251a" if k == r.randint(0, 11) else "currentColor"
        bars += f'<rect x="{k*10+2}" y="{70-hgt}" width="6" height="{hgt}" fill="{col}"/>'
    return f'<svg viewBox="0 0 124 72" aria-hidden="true" class="motif">{bars}</svg>'

LOGO = ('<svg viewBox="0 0 64 64" aria-hidden="true" class="mark"><rect width="64" height="64" rx="12" fill="currentColor"/>'
        '<rect x="15" y="16" width="30" height="6" rx="1" fill="var(--bgx)"/><rect x="15" y="29" width="21" height="6" rx="1" fill="var(--bgx)"/>'
        '<rect x="15" y="42" width="30" height="6" rx="1" fill="var(--bgx)"/><circle cx="46" cy="32" r="4.5" fill="#e8251a"/></svg>')

# ---------- shared page shell ----------
def page(title, search, body, depth=0, active="", desc="", ogtype="website", counter=False):
    p = "../" * depth
    ctr = VISIT_COUNTER if counter else ""
    nav = [("services.html", "Services", "services"), ("publications.html", "Publications", "pubs"), ("working-papers.html", "Working papers", "wp"), ("news.html", "News", "news"), ("videos.html", "Videos", "videos"), ("speaking.html", "Speaking Requests", "speaking"),
           ("about.html", "About", "about"), ("index.html#contact", "Contact", "contact")]
    navh = "".join(f'<a href="{p}{h}"{" aria-current=page" if k==active else ""}>{t}</a>' for h, t, k in nav)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="claude:search" content="{esc(search)}">
<meta name="description" content="{esc(desc or search[:300])}">
<link rel="icon" href="{p}favicon.ico" sizes="any">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="Evoke Strategic Solutions publications" href="{p}feed.xml">
<meta property="og:site_name" content="Evoke Strategic Solutions">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc or search[:200])}">
<meta property="og:type" content="{ogtype}">
<meta property="og:image" content="{SITE_URL}/assets/social-card.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#16191c">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700&family=Inter:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
<div class="wrap bar">
<a class="brand" href="{p}index.html">{LOGO}<span><b>Evoke</b> Strategic Solutions</span></a>
<nav aria-label="Main">{navh}</nav>
</div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
<div class="wrap fgrid">
<div><a class="brand" href="{p}index.html">{LOGO}<span><b>Evoke</b> Strategic Solutions</span></a>
<p>Independent research and advisory on the governance of advanced AI.</p><p><a class="fli" href="https://www.linkedin.com/in/robertwlund" target="_blank" rel="noopener" aria-label="Robert W. Lund on LinkedIn"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.42v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.07 2.07 0 1 1 0-4.13 2.07 2.07 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg><span>Robert W. Lund on LinkedIn</span></a></p></div>
<div><h4>Explore</h4><a href="{p}services.html">Services</a><a href="{p}publications.html">Publications</a><a href="{p}working-papers.html">Working papers</a><a href="{p}news.html">News</a><a href="{p}videos.html">Videos</a><a href="{p}speaking.html">Speaking Requests</a><a href="{p}index.html#research">Research areas</a><a href="{p}about.html">About</a><a href="{CAL_URL}" target="_blank" rel="noopener">Book a briefing</a></div>
<div><h4>Latest</h4>{"".join(f'<a href="{p}articles/{a["slug"]}.html">{esc(a["title"].split(":")[0])}</a>' for a in ARTS[:3])}</div>
</div>
<div class="wrap legal">© {datetime.date(2026,12,17).year} {ORG}. Publications are for general information and are not legal advice.{ctr}</div>
</footer>
<script src="{p}assets/site.js"></script>
</body>
</html>
"""

VISIT_COUNTER = """<span class="visits" id="visits" hidden><span id="visits-n"></span> visits</span>
<script>(function(){var k='evokess2026_github_io_home_visits',b='https://countapi.mileshilliard.com/api/v1/',s;try{s=sessionStorage.getItem('ev_v');sessionStorage.setItem('ev_v','1')}catch(e){}
fetch(b+(s?'get/':'hit/')+k).then(function(r){return r.json()}).then(function(d){var n=parseInt(d.value,10);if(!isNaN(n)&&n>0){document.getElementById('visits-n').textContent=n.toLocaleString('en-US');document.getElementById('visits').hidden=false}}).catch(function(){})})();</script>"""

KIT_FORM_ID = "10351959"
def subscribe(p=""):
    return f"""<section class="sub"><div class="wrap subgrid">
<div><h2>Get new Evoke research by email</h2><p>One or two articles a week on AI governance, regulation and standards. No spam; unsubscribe anytime.</p></div>
<form class="subform" action="https://app.kit.com/forms/{KIT_FORM_ID}/subscriptions" method="post" target="_blank" rel="noopener">
<label class="sr" for="sub-email">Email address</label>
<input id="sub-email" type="email" name="email_address" placeholder="Your work email" autocomplete="email" required>
<button class="btnx" type="submit">Subscribe</button>
<p class="subnote">Or follow via <a href="{p}feed.xml">RSS</a>.</p>
</form>
</div></section>"""

# ---------- home ----------
def home():
    lead, rest = ARTS[0], ARTS[1:5]
    areas = [
        ("Standards and frameworks", "NIST's SI RMF 2.0, the Cyber AI Profile, SP 800-53 overlays and ISO/IEC 42001: what changes, and how to map existing programs to them.", "NIST & standards"),
        ("Agentic AI governance", "Identity, delegated authority, oversight and evidence for AI systems that take actions on behalf of people and organizations.", "Agentic AI"),
        ("AI security", "Agent hijacking, model supply chain and the controls that bound the impact of failures that cannot yet be prevented.", "Security"),
        ("Regulation and policy", "The EU AI Act, U.S. state laws and federal preemption, translated into one operating model for multinational compliance.", "Regulation"),
        ("Evaluation and assurance", "How to test AI systems credibly, and how to tell when a benchmark or vendor claim is measuring the wrong thing.", "Evaluation"),
        ("Strategy and operating models", "Practical governance for organizations of every size, from risk scoring and tiering to programs that fit the team you have.", "Strategy"),
        ("AI engineering governance", "Controls built into the AI lifecycle itself (design, data, build, evaluation, release and change), so compliance evidence is produced by the work.", "Engineering"),
    ]
    counts = {t: sum(1 for a in ARTS if a["topic"] == t) for _, _, t in areas}
    area_html = "".join(
        f'<a class="area" href="publications.html#{slugify(t)}"><h3>{n}</h3><p>{d}</p><span>{counts[t]} publication{"s" if counts[t]!=1 else ""} →</span></a>'
        for n, d, t in areas)
    rest_html = "".join(
        f'<li><a href="articles/{a["slug"]}.html"><span class="meta">{a["topic"]} · {fdate(a["date"])}</span><b>{esc(a["title"])}</b></a></li>'
        for a in rest)
    body = f"""
<style>
.hero{{background:#16191c;color:#fff}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center;padding-block:clamp(40px,7vw,96px)}}
.hero h1{{font:700 clamp(36px,5.2vw,58px)/1.04 var(--disp);margin:0 0 20px;letter-spacing:-.02em}}
.hero p.lede{{font-size:clamp(17px,1.5vw,19px);color:#c3cbd2;max-width:34em;margin:0 0 28px}}
.hero .pic{{aspect-ratio:72/52;width:100%;background:#1d2125;border-radius:4px;overflow:hidden}}
.hero .pic svg{{width:100%;height:100%;display:block}}
.btns{{display:flex;flex-wrap:wrap;gap:12px}}
.btn{{display:inline-flex;align-items:center;min-height:46px;padding:0 20px;border-radius:3px;font:600 15px var(--disp);text-decoration:none;background:#e8251a;color:#fff}}
.btn.ghost{{background:transparent;color:#fff;box-shadow:inset 0 0 0 1.5px #5b6670}}
.btn:hover{{filter:brightness(1.08)}}
.strip{{border-top:1px solid #2a3036}}
.strip .wrap{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;padding-block:22px;color:#c3cbd2;font-size:14px}}
.strip b{{display:block;color:#fff;font:600 16px var(--disp)}}
@media(max-width:820px){{.hero .wrap{{grid-template-columns:minmax(0,1fr)}}.strip .wrap{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="hero">
<div class="wrap">
<div>
<h1>Independent research for the governance of advanced AI.</h1>
<p class="lede">{ORG} helps leaders turn fast-moving standards, regulation and evidence into governance programs that hold up, for the systems they run today and the agents they will deploy next.</p>
<div class="btns"><a class="btn" href="publications.html">Read our publications</a><a class="btn ghost" href="{CAL_URL}" target="_blank" rel="noopener">Book a briefing</a></div>
</div>
<div class="pic">{lattice()}</div>
</div>
<div class="strip"><div class="wrap">
<div><b>Evidence first</b>Every publication cites primary sources: statutes, standards and government research.</div>
<div><b>Built for decisions</b>Analysis ends in actions an executive committee can assign.</div>
<div><b>Independent</b>No product to sell. Our view is shaped by the evidence alone.</div>
</div></div>
</section>

<style>
.latest{{padding-block:clamp(48px,7vw,88px)}}
.lgrid{{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(24px,4vw,56px)}}
.leadcard{{display:block;text-decoration:none;color:inherit;background:var(--panel);padding:clamp(24px,3vw,40px);border-radius:4px}}
.leadcard .motif{{display:block;width:124px;height:72px;color:var(--ink);margin-bottom:20px}}
.leadcard h3{{font:700 clamp(26px,2.8vw,36px)/1.1 var(--disp);margin:8px 0 14px;letter-spacing:-.01em}}
.leadcard p{{margin:0 0 18px;color:var(--soft)}}
.leadcard:hover h3{{text-decoration:underline;text-decoration-color:#e8251a;text-underline-offset:4px}}
.rlist{{list-style:none;margin:0;padding:0}}
.rlist li{{border-top:1px solid var(--line)}}
.rlist li:last-child{{border-bottom:1px solid var(--line)}}
.rlist a{{display:block;padding:18px 0;text-decoration:none;color:inherit}}
.rlist b{{display:block;font:600 18px/1.3 var(--disp);margin-top:4px}}
.rlist a:hover b{{color:var(--accent)}}
@media(max-width:820px){{.lgrid{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="latest">
<div class="wrap">
<div class="shead"><h2>Latest research</h2><a href="publications.html">All {len(ARTS)} publications →</a></div>
<div class="lgrid">
<a class="leadcard" href="articles/{lead['slug']}.html">{motif(1)}
<span class="meta">{lead['topic']} · {fdate(lead['date'])} · {mins(lead)} min read</span>
<h3>{esc(lead['title'])}</h3><p>{esc(lead['dek'])}</p><span class="more">Read the analysis →</span></a>
<ul class="rlist">{rest_html}</ul>
</div>
</div>
</section>

{subscribe()}
<style>
.research{{background:var(--panel);padding-block:clamp(48px,7vw,88px)}}
.areas{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:0 40px}}
.area{{display:block;text-decoration:none;color:inherit;border-top:2px solid var(--ink);padding:20px 0 28px}}
.area h3{{font:700 22px/1.2 var(--disp);margin:0 0 8px}}
.area p{{margin:0 0 12px;color:var(--soft)}}
.area span{{font:600 14px var(--disp);color:var(--accent)}}
.area:hover h3{{color:var(--accent)}}
</style>
<section class="research" id="research">
<div class="wrap">
<div class="shead"><h2>Research areas</h2></div>
<div class="areas">{area_html}</div>
</div>
</section>

<style>
.svteaser{{padding-block:clamp(48px,7vw,88px);background:var(--panel)}}
.svlist{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:24px;margin-bottom:28px}}
.svlist a{{display:block;border-top:2px solid var(--ink);padding-top:16px;color:inherit;text-decoration:none}}
.svlist b{{display:block;font:700 20px/1.2 var(--disp);margin-bottom:6px}}
.svlist span{{color:var(--soft)}}
.svlist a:hover b{{color:var(--accent)}}
</style>
<section class="svteaser" id="services">
<div class="wrap">
<div class="shead"><h2>Services</h2></div>
<div class="svlist">
<a href="services.html#briefings-and-advice"><b>Briefings and advice</b><span>Board and executive briefings, workshops and on-call advisory.</span></a>
<a href="services.html#assessments-and-reviews"><b>Assessments and reviews</b><span>Readiness assessments against NIST, ISO/IEC 42001 and the EU AI Act, plus AI vendor reviews.</span></a>
<a href="services.html#programs-and-ongoing-support"><b>Programs and ongoing support</b><span>Governance program builds, advisory retainers and fractional AI governance leadership.</span></a>
</div>
<a class="btnx" href="services.html">Explore our services</a>
</div>
</section>

<style>
.approach{{padding-block:clamp(48px,7vw,88px)}}
.agrid{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr);gap:clamp(24px,5vw,72px)}}
.agrid h2{{font:700 clamp(30px,3.6vw,44px)/1.08 var(--disp);margin:0;letter-spacing:-.01em}}
.steps{{display:grid;gap:0}}
.steps div{{display:grid;grid-template-columns:120px minmax(0,1fr);gap:20px;border-top:1px solid var(--line);padding:20px 0}}
.steps b{{font:600 17px var(--disp)}}
.steps p{{margin:0;color:var(--soft)}}
@media(max-width:820px){{.agrid{{grid-template-columns:minmax(0,1fr)}}.steps div{{grid-template-columns:minmax(0,1fr);gap:4px}}}}
</style>
<section class="approach" id="approach">
<div class="wrap agrid">
<h2>From signal to operating model.</h2>
<div class="steps">
<div><b>Track</b><p>We follow standards bodies, regulators, legislatures and government research labs, reading the primary documents rather than the headlines.</p></div>
<div><b>Interpret</b><p>We separate what has changed from what has merely been renamed, and identify where obligations from different regimes overlap or conflict.</p></div>
<div><b>Translate</b><p>We turn findings into controls, decision rights and board questions that fit the programs organizations already run.</p></div>
<div><b>Brief</b><p>We deliver the analysis as publications, executive briefings and working sessions with governance, legal, security and product teams.</p></div>
</div>
</div>
</section>

<style>
.contact{{background:#16191c;color:#fff;padding-block:clamp(48px,7vw,88px)}}
.cgrid{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,5vw,72px);align-items:start}}
.contact h2{{font:700 clamp(30px,3.6vw,44px)/1.08 var(--disp);margin:0 0 16px}}
.contact p{{color:#c3cbd2;margin:0 0 16px}}
.cform{{display:grid;gap:14px}}
.cform label{{display:grid;gap:6px;font:500 14px var(--disp);color:#c3cbd2}}
.cform input,.cform textarea,.cform select{{font:16px var(--body);padding:12px 14px;border-radius:3px;border:1px solid #3a424a;background:#1d2125;color:#fff;min-height:46px}}
.cform input:focus,.cform textarea:focus,.cform select:focus{{outline:2px solid #e8251a;outline-offset:1px}}
.cform button{{justify-self:start;border:0;cursor:pointer}}
.note{{font-size:13px;color:#8c969f}}
#sent{{color:#fff;font-weight:600}}
@media(max-width:820px){{.cgrid{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="contact" id="contact">
<div class="wrap cgrid">
<div>
<h2>Book a briefing.</h2>
<p>We brief boards, executive committees and governance teams on the developments covered in our publications, tailored to your sector and regulatory exposure.</p>
</div>
<div class="book">
<p class="bk1">30-minute video briefing</p>
<p>Pick a time that suits you. We'll cover the developments most relevant to your sector, from NIST frameworks and the EU AI Act to state law and agentic AI.</p>
<a class="btn" href="{CAL_URL}" target="_blank" rel="noopener">Book a briefing</a>
<p class="note">Opens our scheduling page on Cal.com in a new tab.</p>
</div>
</div>
</section>
"""
    return page(f"{ORG} | AI governance research",
                f"Home page of {ORG}, an AI governance research and advisory organization. Visitors read the latest research on NIST frameworks, AI agents, AI security, regulation and evaluation, browse research areas and request a briefing. Dark hero with a network-lattice illustration and a red accent.",
                body, 0, "", counter=True)

def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

# ---------- publications ----------
def pubs():
    topics = sorted({a["topic"] for a in ARTS})
    chips = '<button type="button" class="chip" aria-pressed="true" data-t="all">All</button>' + "".join(
        f'<button type="button" class="chip" aria-pressed="false" data-t="{slugify(t)}">{t}</button>' for t in topics)
    rows = "".join(f"""<li class="pub" data-t="{slugify(a['topic'])}" data-s="{esc((a['title']+' '+a['dek']+' '+a['topic']).lower())}">
<a href="articles/{a['slug']}.html">
<div class="pdate"><b>{datetime.date.fromisoformat(a['date']).strftime('%b %-d')}</b>{a['date'][:4]}</div>
<div><span class="meta">{a['topic']} · {mins(a)} min read</span><h2>{esc(a['title'])}</h2><p>{esc(a['dek'])}</p></div>
{motif(i+1)}
</a></li>""" for i, a in enumerate(ARTS))
    body = f"""
<style>
.phead{{background:#16191c;color:#fff;padding-block:clamp(40px,6vw,72px) 32px}}
.phead h1{{font:700 clamp(36px,5vw,56px)/1.04 var(--disp);margin:0 0 14px;letter-spacing:-.02em}}
.phead p{{color:#c3cbd2;max-width:40em;margin:0 0 28px;font-size:18px}}
.tools{{display:flex;flex-wrap:wrap;gap:10px;align-items:center}}
.chip{{min-height:44px;padding:0 16px;border-radius:999px;border:1.5px solid #3a424a;background:transparent;color:#fff;font:500 15px var(--disp);cursor:pointer}}
.chip[aria-pressed=true]{{background:#e8251a;border-color:#e8251a}}
.chip:focus-visible,.search:focus-visible{{outline:2px solid #fff;outline-offset:2px}}
.search{{flex:1 1 220px;min-height:44px;padding:0 14px;border-radius:3px;border:1.5px solid #3a424a;background:#1d2125;color:#fff;font:16px var(--body)}}
.plist{{list-style:none;margin:0;padding:0}}
.pub a{{display:grid;grid-template-columns:90px minmax(0,1fr) 124px;gap:clamp(16px,3vw,40px);padding:28px 0;border-bottom:1px solid var(--line);text-decoration:none;color:inherit;align-items:start}}
.pdate{{font-size:14px;color:var(--soft)}}
.pdate b{{display:block;font:700 22px var(--disp);color:var(--ink)}}
.pub h2{{font:700 clamp(20px,2.2vw,26px)/1.2 var(--disp);margin:6px 0 8px}}
.pub p{{margin:0;color:var(--soft);max-width:62ch}}
.pub .motif{{width:124px;height:72px;color:var(--ink);opacity:.85}}
.pub a:hover h2{{color:var(--accent)}}
.empty{{padding:40px 0;color:var(--soft)}}
.count{{font:500 14px var(--disp);color:var(--soft);padding-top:24px}}
@media(max-width:720px){{.pub a{{grid-template-columns:minmax(0,1fr)}}.pdate{{display:flex;gap:6px;align-items:baseline}}.pdate b{{font-size:16px}}.pub .motif{{display:none}}}}
</style>
<section class="phead">
<div class="wrap">
<h1>Publications</h1>
<p>Analysis of the standards, regulation and research shaping AI governance, written for leaders who must act on it.</p>
<div class="tools" role="group" aria-label="Filter publications">{chips}
<input class="search" id="q" type="search" placeholder="Search publications" aria-label="Search publications"></div>
</div>
</section>
<section class="wrap">
<p class="count" id="count" aria-live="polite">{len(ARTS)} publications</p>
<ul class="plist" id="plist">{rows}</ul>
<p class="empty" id="empty" hidden>No publications match. Try another topic or search term.</p>
</section>
{subscribe()}
"""
    return page(f"Publications | {ORG}",
                f"Publications library of {ORG}: AI governance articles on NIST SI RMF 2.0, governing AI agents, agent hijacking, the NIST AI security stack, state AI laws and preemption, evaluation integrity and the EU AI Act Digital Omnibus. Readers filter by topic, search, and open each article.",
                body, 0, "pubs")

# ---------- article ----------
def article(a):
    i = ARTS.index(a)
    nxt = ARTS[(i + 1) % len(ARTS)]
    prv = ARTS[i - 1]
    tk = "".join(f"<li>{esc(t)}</li>" for t in a["takeaways"])
    refs = "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in a["refs"])
    related = "".join(f'<a class="rel" href="{x["slug"]}.html"><span class="meta">{x["topic"]}</span><b>{esc(x["title"])}</b></a>' for x in (prv, nxt))
    body = f"""
<article>
<header class="ahead">
<div class="wrap narrow">
<a class="back" href="../publications.html">← All publications</a>
<span class="meta">{a['topic']} · {fdate(a['date'])} · {mins(a)} min read</span>
<h1>{esc(a['title'])}</h1>
<p class="dek">{esc(a['dek'])}</p>
<p class="by">{ORG} Research</p>
</div>
</header>
<div class="wrap narrow">
<aside class="keys"><h2>Key takeaways</h2><ul>{tk}</ul></aside>
<div class="prose">{a['body']}</div>
<p class="cta">Want to discuss what this means for your organization? <a href="{CAL_URL}" target="_blank" rel="noopener">Book a 30-minute briefing</a>.</p>
<p class="share"><a class="btnx" href="https://www.linkedin.com/sharing/share-offsite/?url={SITE_URL}/articles/{a['slug']}.html">Share on LinkedIn</a> <a class="btnx ghost" href="../feed.xml">Follow via RSS</a></p>
<section class="refs"><h2>Sources</h2><ol>{refs}</ol>
<p class="disc">This publication reflects developments as of {fdate(a['date'])}. It is general information, not legal advice.</p></section>
</div>
</article>
{subscribe("../")}
<section class="related"><div class="wrap narrow"><h2>Continue reading</h2><div class="rgrid">{related}</div></div></section>
"""
    return page(f"{a['title'].split(':')[0]} | {ORG}",
                f"Research article by {ORG}: {a['title']}. {a['dek']} Includes key takeaways, analysis and linked sources.",
                body, 1, "pubs", a["dek"], "article")

CSS = """:root{color-scheme:light dark;--bg:light-dark(#ffffff,#16191c);--bgx:light-dark(#ffffff,#16191c);--ink:light-dark(#0e1012,#eef1f3);--soft:light-dark(#4a535b,#a9b2ba);--panel:light-dark(#e6eaed,#1f2428);--line:light-dark(#cdd4da,#323a41);--accent:light-dark(#c8180e,#ff4a3d);--disp:"Inter Tight",Inter,system-ui,sans-serif;--body:Inter,system-ui,sans-serif;--serif:"Source Serif 4",Georgia,serif}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 var(--body);overflow-x:clip}
a{color:var(--accent)}
.wrap{max-width:1240px;margin-inline:auto;padding-inline:clamp(16px,4vw,40px)}
.narrow{max-width:820px}
.meta{font:500 13.5px var(--disp);color:var(--soft)}
.hero .meta,.phead .meta{color:#a9b2ba}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;z-index:9;background:#fff;color:#000;padding:8px 12px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.top{position:sticky;top:0;z-index:5;background:#16191c;color:#fff;border-bottom:1px solid #2a3036;--bgx:#16191c}
.bar{display:flex;align-items:center;justify-content:space-between;gap:20px;min-height:64px;flex-wrap:wrap}
.brand{display:inline-flex;align-items:center;gap:10px;color:inherit;text-decoration:none;font:500 17px var(--disp)}
.brand b{font-weight:700}.mark{width:30px;height:30px;color:#fff}
.top nav{display:flex;gap:4px;flex-wrap:wrap}
.top nav a{color:#c3cbd2;text-decoration:none;font:500 15px var(--disp);padding:10px 12px;border-radius:3px}
.top nav a:hover,.top nav a[aria-current]{color:#fff;background:#252a2f}
@media(max-width:640px){.top{position:static}.bar{padding-block:10px}.top nav a{padding:8px 10px;font-size:14px}}
.shead{display:flex;justify-content:space-between;align-items:baseline;gap:16px;flex-wrap:wrap;margin-bottom:28px}
.shead h2{font:700 clamp(28px,3.2vw,40px)/1.1 var(--disp);margin:0;letter-spacing:-.01em}
.shead a,.more{font:600 15px var(--disp);color:var(--accent);text-decoration:none}
.foot{background:#0e1012;color:#a9b2ba;padding-block:48px 24px;--bgx:#0e1012}
.foot .fli{display:inline-flex;align-items:center;gap:8px;min-height:44px;color:#c3cbd2;text-decoration:none}.foot .fli:hover{color:#fff}.foot .fli svg{margin-right:8px;flex:none}
.foot .brand{color:#fff}
.fgrid{display:grid;grid-template-columns:minmax(0,1.4fr) repeat(2,minmax(0,1fr));gap:32px}
.foot h4{font:600 14px var(--disp);color:#fff;margin:4px 0 12px}
.foot a:not(.brand){display:block;color:#a9b2ba;text-decoration:none;padding:4px 0;font-size:15px}
.foot a:hover{color:#fff}
.legal{border-top:1px solid #2a3036;margin-top:32px;padding-top:20px;font-size:13px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
.visits{margin-left:auto;font-variant-numeric:tabular-nums;opacity:.75;white-space:nowrap}
@media(max-width:720px){.fgrid{grid-template-columns:minmax(0,1fr)}}
.ahead{background:#16191c;color:#fff;padding-block:clamp(32px,5vw,64px)}
.back{display:inline-block;color:#c3cbd2;text-decoration:none;font:500 14px var(--disp);margin-bottom:24px}
.back:hover{color:#fff}
.ahead .meta{display:block;color:#a9b2ba}
.ahead h1{font:700 clamp(32px,4.4vw,50px)/1.06 var(--disp);margin:12px 0 18px;letter-spacing:-.02em}
.dek{font-size:clamp(17px,1.6vw,20px);color:#c3cbd2;margin:0 0 20px}
.by{font:600 14px var(--disp);color:#fff;margin:0;padding-left:12px;border-left:3px solid #e8251a}
.keys{background:var(--panel);padding:24px 28px;margin:40px 0 8px;border-radius:4px}
.keys h2{font:700 18px var(--disp);margin:0 0 10px}
.keys ul{margin:0;padding-left:20px}.keys li{margin:8px 0}
.prose{font:18px/1.7 var(--serif)}
.prose h2{font:700 clamp(24px,2.6vw,30px)/1.2 var(--disp);margin:48px 0 12px;letter-spacing:-.01em}
.prose h3{font:600 20px/1.3 var(--disp);margin:32px 0 8px}
.prose p,.prose li{max-width:68ch}
.prose li{margin:8px 0}
.prose table{width:100%;border-collapse:collapse;font:15px/1.5 var(--body);margin:24px 0}
.prose th{text-align:left;font:600 14px var(--disp);border-bottom:2px solid var(--ink);padding:10px 12px 10px 0}
.prose td{border-bottom:1px solid var(--line);padding:12px 12px 12px 0;vertical-align:top}
.tiers{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:2px;margin:24px 0;font:15px/1.5 var(--body)}
.tiers.three{grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr))}.tiers.four{grid-template-columns:repeat(auto-fit,minmax(min(100%,170px),1fr))}
.tiers div{background:var(--panel);padding:18px 20px}
.tiers b{display:block;font:700 16px var(--disp);margin-bottom:6px}
.tiers div:first-child b{color:var(--accent)}
.refs{border-top:2px solid var(--ink);margin-top:56px;padding-top:20px}
.refs h2{font:700 20px var(--disp);margin:0 0 8px}
.refs li{margin:8px 0;font-size:15px}
.upd{background:var(--panel);border-left:3px solid #e8251a;padding:14px 18px;font:15px/1.55 var(--body)}
.share{margin:16px 0 0}
.cta{margin:40px 0 0;padding:16px 20px;background:var(--panel);border-left:3px solid #e8251a;font:16px/1.5 var(--body)}
.book{background:#1d2125;border-radius:4px;padding:clamp(20px,3vw,32px)}
.book .bk1{font:700 20px var(--disp);color:#fff;margin:0 0 8px}
.book .note{margin-top:12px}
.disc{font-size:13.5px;color:var(--soft)}
.related{background:var(--panel);padding-block:48px;margin-top:56px}
.related h2{font:700 22px var(--disp);margin:0 0 16px}
.rgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:24px}
.rel{display:block;text-decoration:none;color:inherit;border-top:2px solid var(--ink);padding-top:14px}
.rel b{display:block;font:600 18px/1.3 var(--disp);margin-top:4px}
.rel:hover b{color:var(--accent)}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;font-weight:600;white-space:normal}.stack td:empty{display:none}}
.btnx{display:inline-flex;align-items:center;min-height:46px;padding:0 20px;margin:4px 8px 4px 0;border-radius:3px;font:600 15px var(--disp);text-decoration:none;background:#e8251a;color:#fff}.btnx.ghost{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--line)}.ahead .btnx.ghost{color:#fff;box-shadow:inset 0 0 0 1.5px #5b6670}
.sub{background:#16191c;color:#fff;padding-block:clamp(40px,6vw,64px)}
.subgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,4vw,56px);align-items:center}
.sub h2{font:700 clamp(24px,2.8vw,32px)/1.15 var(--disp);margin:0 0 8px}
.sub p{color:#c3cbd2;margin:0}
.subform{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.subform input{flex:1 1 220px;min-height:46px;padding:0 14px;border-radius:3px;border:1.5px solid #3a424a;background:#1d2125;color:#fff;font:16px var(--body)}
.subform input:focus{outline:2px solid #e8251a;outline-offset:1px}
.subform .btnx{margin:0;border:0;cursor:pointer}
.subnote{flex-basis:100%;font-size:13.5px}.subnote a{color:#fff}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
@media(max-width:820px){.subgrid{grid-template-columns:minmax(0,1fr)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""

JS = """{
for(const t of document.querySelectorAll('table.stack')){const h=[...t.rows[0].cells].map(c=>c.textContent);for(const r of [...t.rows].slice(1))[...r.cells].forEach((c,i)=>c.dataset.l=h[i]||'')}
const list=document.getElementById('plist');
if(list){
  const chips=[...document.querySelectorAll('.chip')],q=document.getElementById('q'),cnt=document.getElementById('count'),empty=document.getElementById('empty');
  let topic='all';
  const run=()=>{const s=q.value.trim().toLowerCase();let n=0;for(const li of list.children){const ok=(topic==='all'||li.dataset.t===topic)&&(!s||li.dataset.s.includes(s));li.hidden=!ok;if(ok)n++}cnt.textContent=n+(n===1?' publication':' publications');empty.hidden=n>0};
  const set=t=>{topic=chips.some(c=>c.dataset.t===t)?t:'all';chips.forEach(c=>c.setAttribute('aria-pressed',c.dataset.t===topic));run()};
  chips.forEach(c=>c.addEventListener('click',()=>{set(c.dataset.t);history.replaceState(null,'',c.dataset.t==='all'?location.pathname:'#'+c.dataset.t)}));
  q.addEventListener('input',run);
  addEventListener('hashchange',()=>set(location.hash.slice(1)));
  set(location.hash.slice(1));
}
const f=document.getElementById('cform');
if(f)f.addEventListener('submit',e=>{e.preventDefault();const s=document.getElementById('sent');s.hidden=false;s.textContent='Thank you. This preview cannot send messages yet; connect a form service to receive requests.';});
}
"""


# ---------- news ----------
def news():
    import json
    items = json.load(open(os.path.join(SRC, "news.json")))
    items.sort(key=lambda x: x["date"], reverse=True)
    days, out = {}, ""
    for it in items: days.setdefault(it["date"], []).append(it)
    for d in sorted(days, reverse=True):
        rows = "".join(f"""<li><span class="meta">{esc(it['topic'])} · {esc(it['source'])}</span>
<h3><a href="{esc(it['url'])}">{esc(it['title'])}</a></h3><p>{esc(it['summary'])}</p></li>""" for it in days[d])
        out += f'<section class="nday"><h2>{fdate(d)}</h2><ul class="nlist">{rows}</ul></section>'
    body = f"""
<style>
.nhead{{background:#16191c;color:#fff;padding-block:clamp(40px,6vw,72px) 36px}}
.nhead h1{{font:700 clamp(36px,5vw,56px)/1.04 var(--disp);margin:0 0 14px;letter-spacing:-.02em}}
.nhead p{{color:#c3cbd2;max-width:42em;margin:0;font-size:18px}}
.nday{{display:grid;grid-template-columns:200px minmax(0,1fr);gap:clamp(16px,3vw,40px);border-bottom:1px solid var(--line);padding:28px 0}}
.nday h2{{font:700 18px var(--disp);margin:4px 0 0}}
.nlist{{list-style:none;margin:0;padding:0;display:grid;gap:22px}}
.nlist h3{{font:700 clamp(18px,2vw,22px)/1.25 var(--disp);margin:4px 0 6px}}
.nlist h3 a{{color:var(--ink);text-decoration:none}}.nlist h3 a:hover{{color:var(--accent)}}
.nlist p{{margin:0;color:var(--soft);max-width:68ch}}
.nnote{{font-size:13.5px;color:var(--soft);padding-top:24px}}
@media(max-width:720px){{.nday{{grid-template-columns:minmax(0,1fr);gap:8px}}}}
</style>
<section class="nhead"><div class="wrap">
<h1>AI governance news</h1>
<p>Two or three developments a day from regulators, standards bodies and expert analysis across the web, each summarized in a sentence. Links open the original source.</p>
</div></section>
<section class="wrap"><p class="nnote">Headlines and summaries are written by Evoke Strategic Solutions; each link opens the original source.</p>{out}</section>
{subscribe()}
"""
    return page(f"AI governance news | {ORG}",
                f"Daily AI governance news digest from {ORG}: two or three links a day to regulatory, standards and policy developments, each with a one-sentence summary, grouped by date.",
                body, 0, "news")

# ---------- about ----------
SERVICES = [
    ("Briefings and advice", "Fast, senior input for leaders who need to understand what has changed and what to do about it.", [
        ("Introductory briefing", "A complimentary 30-minute video call on the AI governance developments most relevant to your sector and regulatory exposure.",
         ["The two or three developments that matter most to you", "Questions to take back to your team", "A view on whether further support would help"], "Any leader starting to scope AI governance"),
        ("Board and executive briefings", "A tailored session of 60 to 90 minutes for a board, committee or executive team, with a short pre-read prepared for your organization.",
         ["Pre-read on obligations and risks in your sector", "Questions directors should ask management", "Written summary of decisions and follow-ups"], "Boards, audit and risk committees, executive teams"),
        ("Working sessions and workshops", "Half-day or full-day sessions that move a team from discussion to decisions, such as AI risk tiering, EU AI Act scoping or an agentic AI incident tabletop.",
         ["Facilitated session designed around your systems", "Draft decisions, owners and next steps", "Materials your team can reuse"], "Governance, legal, security and product teams"),
        ("On-call advisory", "Focused advice on a specific question, such as how a new rule applies to a planned deployment or how to answer a regulator or customer.",
         ["Direct access to a senior advisor", "A clear written answer with sources", "Flexible, as-needed scheduling"], "Teams with a pressing question and a deadline"),
    ]),
    ("Assessments and reviews", "Independent, evidence-based views of where you stand and what to fix first.", [
        ("AI governance readiness assessment", "A three to four week review of your AI policies, inventory, risk processes and controls against the NIST AI RMF, ISO/IEC 42001, the EU AI Act and applicable U.S. state laws.",
         ["Gap analysis mapped to each framework", "Prioritized 12-month roadmap", "Board-ready summary of findings"], "Organizations preparing for regulation, audit or certification"),
        ("AI vendor and system review", "Due diligence on an AI vendor, platform or internal AI system before you buy, renew or release it.",
         ["Review of data use, security, evaluation evidence and contract terms", "Risk rating with conditions for approval", "Questions and clauses to put to the vendor"], "Procurement, security and business owners"),
    ]),
    ("Programs and ongoing support", "Hands-on help to build governance that works in practice and keeps pace with change.", [
        ("Governance program build", "An eight to twelve week engagement to stand up a working AI governance program sized to your organization.",
         ["AI policy and acceptable use standards", "AI inventory and risk tiering method", "Decision rights, review process and escalation paths", "Implementation roadmap with owners"], "Organizations moving from ad hoc practice to a formal program"),
        ("Advisory retainer", "Ongoing senior counsel each month, with regular regulatory updates and support for key decisions as they arise.",
         ["Monthly briefing on developments that affect you", "Review of high-risk use cases and policies", "Board and committee preparation"], "Teams that want an experienced advisor on call"),
        ("Fractional AI governance lead", "Part-time leadership of your AI governance program while you build internal capability or recruit a permanent lead.",
         ["Ownership of the governance agenda and roadmap", "Chairing or supporting the AI review committee", "Coaching and handover to your permanent team"], "Organizations without a dedicated AI governance leader"),
    ]),
]

def services():
    groups = ""
    for gi, (gname, gdesc, items) in enumerate(SERVICES):
        cards = ""
        for name, desc, gets, best in items:
            li = "".join(f"<li>{esc(g)}</li>" for g in gets)
            cards += f'<article class="svc"><h3>{esc(name)}</h3><p>{esc(desc)}</p><h4>What you get</h4><ul>{li}</ul><p class="best"><b>Best for:</b> {esc(best)}</p></article>'
        groups += f'<section class="blk{" alt" if gi % 2 else ""}" id="{slugify(gname)}"><div class="wrap"><div class="ghead"><h2>{esc(gname)}</h2><p>{esc(gdesc)}</p></div><div class="svcs">{cards}</div></div></section>'
    body = f"""
<style>
.ahero{{background:#16191c;color:#fff}}
.ahero .wrap{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center;padding-block:clamp(40px,6vw,80px)}}
.ahero h1{{font:700 clamp(34px,4.8vw,54px)/1.05 var(--disp);margin:0 0 18px;letter-spacing:-.02em}}
.ahero p{{color:#c3cbd2;font-size:clamp(17px,1.5vw,19px);margin:0 0 14px;max-width:36em}}
.ahero .pic{{aspect-ratio:72/52;background:#1d2125;border-radius:4px;overflow:hidden}}
.ahero .pic svg{{width:100%;height:100%;display:block}}
.ahero .btnx{{margin-top:8px}}
.blk{{padding-block:clamp(48px,7vw,88px)}}
.blk.alt{{background:var(--panel)}}
.ghead{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:clamp(16px,5vw,72px);align-items:end;margin-bottom:32px}}
.ghead h2{{font:700 clamp(28px,3.4vw,42px)/1.08 var(--disp);margin:0;letter-spacing:-.01em}}
.ghead p{{margin:0;color:var(--soft);font-size:18px;max-width:34em}}
.svcs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:clamp(20px,3vw,32px)}}
.svc{{border-top:2px solid var(--ink);padding-top:20px;display:flex;flex-direction:column}}
.svc h3{{font:700 22px/1.2 var(--disp);margin:0 0 10px}}
.svc p{{margin:0 0 14px;color:var(--soft)}}
.svc h4{{font:600 13px var(--disp);letter-spacing:.06em;text-transform:uppercase;margin:4px 0 8px;color:var(--ink)}}
.svc ul{{margin:0 0 16px;padding-left:20px;color:var(--soft)}}
.svc li{{margin:4px 0}}
.svc li::marker{{color:var(--accent)}}
.svc .best{{margin-top:auto;font-size:15px}}
.svc .best b{{color:var(--ink)}}
.how{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr));gap:24px;counter-reset:s}}
.how div{{border-top:1px solid var(--line);padding-top:16px}}
.how b{{display:block;font:600 18px var(--disp);margin-bottom:6px}}
.how b::before{{counter-increment:s;content:counter(s,decimal-leading-zero);color:var(--accent);margin-right:10px}}
.how p{{margin:0;color:var(--soft)}}
.scta{{background:#16191c;color:#fff;padding-block:clamp(48px,7vw,88px)}}
.scta h2{{font:700 clamp(28px,3.4vw,42px)/1.08 var(--disp);margin:0 0 14px}}
.scta p{{color:#c3cbd2;margin:0 0 22px;max-width:38em}}
@media(max-width:820px){{.ahero .wrap,.ghead{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="ahero"><div class="wrap">
<div><h1>Services</h1>
<p>We help boards, executives and governance teams turn fast-moving AI standards and regulation into decisions, controls and programs that hold up.</p>
<p>Every engagement is grounded in the same primary-source research behind our publications, and scoped to your sector, your systems and the team you have.</p>
<a class="btnx" href="{CAL_URL}" target="_blank" rel="noopener">Book an introductory briefing</a></div>
<div class="pic">{lattice(seed=23)}</div>
</div></section>
{groups}
<section class="blk"><div class="wrap">
<div class="ghead"><h2>How an engagement works</h2><p>Clear scope, fixed fees and deliverables your team can use the day we hand them over.</p></div>
<div class="how">
<div><b>Introductory briefing</b><p>A short call to understand your AI use, obligations and priorities.</p></div>
<div><b>Scope and proposal</b><p>A written proposal with objectives, deliverables, timeline and a fixed fee, so there are no surprises.</p></div>
<div><b>Delivery</b><p>Working sessions with your team, drafts for review and regular check-ins until the work is done.</p></div>
<div><b>Follow-through</b><p>A handover of everything we produce, and optional ongoing support as rules and systems change.</p></div>
</div>
</div></section>
<section class="scta"><div class="wrap">
<h2>Not sure where to start?</h2>
<p>Book a 30-minute introductory briefing. We will cover the developments that matter most for your organization and suggest the right next step, whether or not that involves working with us.</p>
<a class="btnx" href="{CAL_URL}" target="_blank" rel="noopener">Book a briefing</a>
</div></section>
"""
    return page(f"Services | {ORG}",
                f"Services offered by {ORG}: board and executive AI governance briefings, workshops, on-call advisory, AI governance readiness assessments, AI vendor and system reviews, governance program builds, advisory retainers and fractional AI governance leadership.",
                body, 0, "services", desc="AI governance briefings, assessments, vendor reviews, program builds and ongoing advisory for boards and governance teams.")

def about():
    principles = [
        ("Primary sources", "We read the statute, the standard and the government research paper, not only commentary about them, and we link every source so readers can check our work."),
        ("Independence", "We do not sell software or certifications. Our conclusions are shaped by the evidence, not by a product roadmap."),
        ("Even-handedness", "Where a development is contested, we set out the strongest arguments on each side before saying what it means for the organizations we serve."),
        ("Actionability", "Every publication ends in decisions an executive team can assign, with owners and timelines rather than abstractions."),
        ("Corrections", "When we get something wrong, or a draft we analyzed changes, we update the publication and say what changed."),
    ]
    serve = [
        ("Boards and executive committees", "Briefings on where AI governance obligations are heading and which questions to ask management."),
        ("Governance, risk and compliance teams", "Mapping between frameworks and regulations, and operating models that satisfy several at once."),
        ("Security and technology leaders", "Controls for agentic systems, AI supply chains and the evaluation of AI products before purchase."),
        ("Research and policy organizations", "Independent analysis of standards and regulatory developments for programs with a public-interest mission."),
    ]
    ph = "".join(f'<div><b>{t}</b><p>{d}</p></div>' for t, d in principles)
    sv = "".join(f'<div><b>{t}</b><p>{d}</p></div>' for t, d in serve)
    body = f"""
<style>
.ahero{{background:#16191c;color:#fff}}
.ahero .wrap{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center;padding-block:clamp(40px,6vw,80px)}}
.ahero h1{{font:700 clamp(34px,4.8vw,54px)/1.05 var(--disp);margin:0 0 18px;letter-spacing:-.02em}}
.ahero p{{color:#c3cbd2;font-size:clamp(17px,1.5vw,19px);margin:0 0 14px;max-width:36em}}
.ahero .pic{{aspect-ratio:72/52;background:#1d2125;border-radius:4px;overflow:hidden}}
.ahero .pic svg{{width:100%;height:100%;display:block}}
.blk{{padding-block:clamp(48px,7vw,88px)}}
.blk.alt{{background:var(--panel)}}
.two{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:clamp(24px,5vw,72px)}}
.two h2{{font:700 clamp(28px,3.4vw,42px)/1.08 var(--disp);margin:0;letter-spacing:-.01em}}
.rows div{{display:grid;grid-template-columns:minmax(0,220px) minmax(0,1fr);gap:20px;border-top:1px solid var(--line);padding:20px 0}}
.rows b{{font:600 17px/1.3 var(--disp)}}
.rows p{{margin:0;color:var(--soft)}}
.mission{{font:600 clamp(22px,2.6vw,30px)/1.3 var(--disp);max-width:30em;margin:0;letter-spacing:-.01em}}
.mission em{{font-style:normal;color:var(--accent)}}
.founder p{{margin:0 0 16px;color:var(--soft);font-size:18px;max-width:38em}}
.founder b{{color:var(--ink)}}
@media(max-width:820px){{.ahero .wrap,.two{{grid-template-columns:minmax(0,1fr)}}.rows div{{grid-template-columns:minmax(0,1fr);gap:4px}}}}
</style>
<section class="ahero"><div class="wrap">
<div><h1>About Evoke Strategic Solutions</h1>
<p>We are a research and advisory organization focused on one question: how should institutions govern AI systems that are becoming more capable, more autonomous and more consequential every year?</p>
<p>We track the standards, regulation and technical research that shape the answer, and turn it into guidance leaders can act on.</p></div>
<div class="pic">{lattice(seed=11)}</div>
</div></section>

<section class="blk"><div class="wrap">
<p class="mission">Our mission is to help organizations adopt advanced AI with <em>governance that holds up</em>: to auditors, to regulators, to the public and to the evidence.</p>
</div></section>

<section class="blk alt"><div class="wrap two">
<h2>Our founder</h2>
<div class="founder">
<p><b>Robert W. Lund, MBA, CBIP</b> founded Evoke Strategic Solutions to bring practical, evidence-based AI governance to organizations of every size.</p>
<p>His AI governance work began in early 2023, months after generative AI reached the mainstream and before ISO/IEC 42001 or the EU AI Act had been finalized. That year, as part of Gartner's consulting practice, he developed generative AI governance approaches and AI readiness assessments for client organizations, including rapid-deployment governance taskforces, AI inventories, use case intake processes and cross-functional oversight committees.</p>
<p>His background spans life sciences and healthcare, where he has worked on AI in regulatory affairs, compliance, quality and drug discovery.</p>
<p><a href="https://www.linkedin.com/in/robertwlund" target="_blank" rel="noopener">Connect on LinkedIn</a> &middot; <a href="speaking.html">Speaking Requests</a> &middot; <a href="articles/ai-governance-2023-to-now.html">Read: what we knew about AI governance in 2023, and what changed</a></p>
</div>
</div></section>

<section class="blk"><div class="wrap two">
<h2>Who we serve</h2>
<div class="rows">{sv}</div>
</div></section>

<section class="blk alt"><div class="wrap two">
<h2>Our editorial standards</h2>
<div class="rows">{ph}</div>
</div></section>

<section class="blk"><div class="wrap two">
<h2>Start with our research.</h2>
<div><p style="margin:0 0 20px;color:var(--soft);max-width:36em">Our publications cover NIST's frameworks, the governance of AI agents, AI security, U.S. and EU regulation, and evaluation integrity.</p>
<a class="btnx" href="publications.html">Browse publications</a> <a class="btnx ghost" href="{CAL_URL}" target="_blank" rel="noopener">Book a briefing</a></div>
</div></section>
"""
    return page(f"About | {ORG}",
                f"About page for {ORG}: its mission in AI governance research, who it serves, and its editorial standards on primary sources, independence, even-handedness, actionability and corrections.",
                body, 0, "about")

WP_URL = "https://zenodo.org/communities/raigwp/"
WP_SUBMIT = "https://zenodo.org/uploads/new?community=raigwp"

def workingpapers():
    body = f"""
<style>
.ahero{{background:#16191c;color:#fff}}
.ahero .wrap{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center;padding-block:clamp(40px,6vw,80px)}}
.ahero .kick{{font:600 13px var(--disp);letter-spacing:.08em;text-transform:uppercase;color:#ff6a5f;margin:0 0 12px}}
.ahero h1{{font:700 clamp(32px,4.6vw,52px)/1.06 var(--disp);margin:0 0 18px;letter-spacing:-.02em}}
.ahero p{{color:#c3cbd2;font-size:clamp(17px,1.5vw,19px);margin:0 0 14px;max-width:36em}}
.ahero .pic{{aspect-ratio:72/52;background:#1d2125;border-radius:4px;overflow:hidden}}
.ahero .pic svg{{width:100%;height:100%;display:block}}
.wplogo{{justify-self:center;width:min(100%,360px)}}
.wplogo img{{width:100%;height:auto;display:block;border-radius:6px;box-shadow:0 0 0 1px #2a2f34}}
.btnrow{{display:flex;flex-wrap:wrap;gap:12px;margin-top:10px}}
.btnghost{{display:inline-flex;align-items:center;min-height:44px;padding:0 20px;border:1px solid #c3cbd2;color:#fff;text-decoration:none;font:600 15px var(--disp);border-radius:3px}}
.btnghost:hover{{border-color:#fff}}
.blk{{padding-block:clamp(48px,7vw,88px)}}
.blk.alt{{background:var(--panel)}}
.ghead{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:clamp(16px,5vw,72px);align-items:end;margin-bottom:32px}}
.ghead h2{{font:700 clamp(28px,3.4vw,42px)/1.08 var(--disp);margin:0;letter-spacing:-.01em}}
.ghead p{{margin:0;color:var(--soft);font-size:18px;max-width:34em}}
.cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:clamp(20px,3vw,32px)}}
.cards div{{border-top:2px solid var(--ink);padding-top:18px}}
.cards b{{display:block;font:700 20px/1.2 var(--disp);margin-bottom:8px}}
.cards p{{margin:0;color:var(--soft)}}
.how{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr));gap:24px;counter-reset:s}}
.how div{{border-top:1px solid var(--line);padding-top:16px}}
.how b{{display:block;font:600 18px var(--disp);margin-bottom:6px}}
.how b::before{{counter-increment:s;content:counter(s,decimal-leading-zero);color:var(--accent);margin-right:10px}}
.how p{{margin:0;color:var(--soft)}}
.pol{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));gap:20px 40px;margin:0;padding:0;list-style:none}}
.pol li{{border-top:1px solid var(--line);padding-top:14px;color:var(--soft)}}
.pol li b{{color:var(--ink)}}
.wcta{{background:#16191c;color:#fff;padding-block:clamp(48px,7vw,88px)}}
.wcta h2{{font:700 clamp(28px,3.4vw,42px)/1.08 var(--disp);margin:0 0 14px}}
.wcta p{{color:#c3cbd2;margin:0 0 22px;max-width:40em}}
.note{{font-size:15px;color:var(--soft);margin-top:24px}}
.plist{{list-style:none;margin:0;padding:0;display:grid;gap:18px}}
.plist li{{border-top:2px solid var(--ink);padding-top:14px}}
.plist a{{font:700 20px/1.3 var(--disp);color:var(--ink);text-decoration:none}}.plist a:hover{{color:var(--accent)}}
.plist p{{margin:6px 0 0;color:var(--soft);font-size:15px}}
@media(max-width:820px){{.ahero .wrap,.ghead{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="ahero"><div class="wrap">
<div><p class="kick">Call for papers</p>
<h1>Responsible AI Governance Working Papers</h1>
<p>A free, open series on how AI systems are governed and what works in practice. We invite researchers and practitioners to share early research, case reports, audits, replications and null results.</p>
<p>Every paper gets a permanent DOI on Zenodo, is free to read, and costs nothing to submit.</p>
<div class="btnrow"><a class="btnx" href="{WP_SUBMIT}" target="_blank" rel="noopener">Submit a working paper</a><a class="btnghost" href="{WP_URL}" target="_blank" rel="noopener">Browse the series</a></div></div>
<div class="wplogo"><img src="assets/brand/raigwp-logo-square.svg" width="600" height="600" alt="Responsible AI Governance Working Papers logo"></div>
</div></section>

<section class="blk" id="papers" hidden><div class="wrap">
<div class="ghead"><h2>Published papers</h2><p>The latest papers in the series, each with a permanent DOI on Zenodo.</p></div>
<ol class="plist" id="plist"></ol>
<p class="note"><a href="{WP_URL}" target="_blank" rel="noopener">See all papers on Zenodo</a></p>
</div></section>
<script>
(function(){{
  fetch('https://zenodo.org/api/records?communities=raigwp&size=10&sort=newest',{{headers:{{'Accept':'application/json'}}}})
  .then(function(r){{return r.ok?r.json():null;}}).then(function(d){{
    if(!d||!d.hits||!d.hits.hits||!d.hits.hits.length) return;
    var ol=document.getElementById('plist');
    d.hits.hits.forEach(function(h){{
      var m=h.metadata||{{}}; var li=document.createElement('li');
      var a=document.createElement('a'); a.href=(h.links&&h.links.self_html)||('https://zenodo.org/records/'+h.id); a.textContent=m.title||'Untitled'; a.target='_blank'; a.rel='noopener';
      var meta=document.createElement('p'); var who=(m.creators||[]).map(function(c){{return c.name;}}).join('; ');
      meta.textContent=[who, m.publication_date, h.doi?('DOI '+h.doi):''].filter(Boolean).join(' \u00b7 ');
      li.appendChild(a); li.appendChild(meta); ol.appendChild(li);
    }});
    document.getElementById('papers').hidden=false;
  }}).catch(function(){{}});
}})();
</script>

<section class="blk"><div class="wrap">
<div class="ghead"><h2>What we publish</h2><p>Research on AI risk management, auditing, accountability, fairness, safety, regulation, procurement and oversight. The aim is to give people who build, oversee and regulate AI better evidence to work from.</p></div>
<div class="cards">
<div><b>Early research</b><p>Work in progress that is ready for discussion, with a clear question, method and sources.</p></div>
<div><b>Case reports</b><p>How an organization governed a real AI system: what was tried, what worked and what did not.</p></div>
<div><b>Audits and evaluations</b><p>Independent reviews of AI systems, controls or governance programs, with methods described.</p></div>
<div><b>Replications and null results</b><p>Attempts to repeat earlier findings, and results that did not pan out. Both are welcome.</p></div>
</div>
<p class="note">Marketing material, and opinion without evidence or a clear argument, are out of scope.</p>
</div></section>

<section class="blk alt"><div class="wrap">
<div class="ghead"><h2>How to submit</h2><p>Submissions go through Zenodo, the open research repository run by CERN. You will need a free Zenodo account.</p></div>
<div class="how">
<div><b>Prepare your paper</b><p>A PDF with title, authors, abstract, sources, and disclosures of funding, employment, any stake in the systems studied, and AI use beyond basic language editing.</p></div>
<div><b>Upload to the series</b><p>Use the submit button, which opens a new Zenodo upload already linked to the series. Add the details and choose a CC BY license.</p></div>
<div><b>Editor check</b><p>An editor reviews scope, clarity, sources, disclosures and basic soundness, and aims to reply within 14 days. This is not peer review.</p></div>
<div><b>Publication</b><p>Accepted papers appear in the series with a DOI, labeled Editor checked, or Peer reviewed if you requested two independent reviews.</p></div>
</div>
</div></section>

<section class="blk"><div class="wrap">
<div class="ghead"><h2>Author policies</h2><p>A short summary. The full curation policy on Zenodo is the authoritative version.</p></div>
<ul class="pol">
<li><b>Peer review.</b> Optional. Authors may ask for two independent reviews, and papers are labeled accordingly.</li>
<li><b>Copyright.</b> Authors keep their copyright and publish under a CC BY license.</li>
<li><b>Journals.</b> You may submit the paper to a journal later. Check that journal's policy on working papers first.</li>
<li><b>AI use.</b> Disclose AI use beyond basic language editing. AI tools cannot be authors, and you are responsible for everything you submit. People write all peer reviews and make all decisions.</li>
<li><b>Conflicts.</b> Disclose funding, employment and any stake in the systems you study. Editors do not approve their own papers.</li>
<li><b>Corrections.</b> Fix errors by posting a new version that explains the change. Earlier versions stay available.</li>
</ul>
<p class="note"><a href="https://zenodo.org/communities/raigwp/curation-policy" target="_blank" rel="noopener">Read the full curation policy on Zenodo</a></p>
</div></section>

<section class="wcta"><div class="wrap">
<h2>Share your evidence</h2>
<p>If you have studied how AI is governed in practice, in a company, an agency or a lab, others can learn from it. Submissions are free, open and permanent.</p>
<div class="btnrow"><a class="btnx" href="{WP_SUBMIT}" target="_blank" rel="noopener">Submit a working paper</a><a class="btnghost" href="{WP_URL}" target="_blank" rel="noopener">Browse the series</a></div>
</div></section>
"""
    return page(f"Working papers | {ORG}",
                "Call for papers: Responsible AI Governance Working Papers, a free, open series on Zenodo for early research, case reports, audits, replications and null results on AI governance. How to submit, scope and author policies.",
                body, 0, "wp", desc="Submit to Responsible AI Governance Working Papers, a free, open series on Zenodo for research on how AI is governed in practice.")

VIDEOS = [
    {"file": "evoke-short-colorado-ai-law", "title": "Colorado's AI decision law starts January 1", "date": "2026-12-26", "length": "51 seconds",
     "desc": "What Colorado's automated decision-making law requires from January 1, 2027: what is in scope, the material-influence presumption, deployer deadlines, vendor documentation and enforcement.",
     "article": ("colorado-admt-act-compliance", "Colorado's ADMT Act goes live: a two-week compliance guide"),
     "script": ["Colorado's AI decision law starts January 1. Does your AI score, rank or recommend people?",
                "It covers consequential decisions in hiring, lending, housing, insurance, education, health care and public benefits. If AI shapes these decisions, it is likely in scope.",
                "The surprise in the final rules: a human making the final call is not enough. Tools that rank, score or recommend are presumed to materially influence the decision. Document why a tool is out of scope.",
                "Deployers owe consumers four things. Notice before use. A written explanation within 30 days of an adverse decision. Answers to information requests within 15 days. And, where commercially reasonable, meaningful human review within 45 days.",
                "Vendors owe you documentation: intended uses, known risks, limitations and training data categories. Renegotiate contracts, do not just reuse them.",
                "Enforcement is by the Attorney General only, with a 60-day cure period until 2030. That is no reason to wait.",
                "Is every scoring tool you use documented? The full compliance guide is at evokess2026.github.io. General information, not legal advice."]},
]

def videos():
    cards = ""
    for v in VIDEOS:
        slug, atitle = v["article"]
        script = "".join(f"<p>{esc(x)}</p>" for x in v["script"])
        cards += f"""<article class="vcard"><div class="vplayer"><video controls playsinline preload="metadata" poster="media/{v['file']}.jpg" width="1080" height="1920"><source src="media/{v['file']}.mp4" type="video/mp4"><source src="media/{v['file']}.webm" type="video/webm">Your browser cannot play this video. <a href="media/{v['file']}.mp4">Download it</a>.</video></div>
<div class="vtext"><p class="vmeta">{fdate(v['date'])} &middot; {v['length']}</p><h2>{esc(v['title'])}</h2><p>{esc(v['desc'])}</p>
<p><a href="articles/{slug}.html">Read the full article: {esc(atitle)}</a></p>
<details><summary>Transcript</summary>{script}</details></div></article>"""
    body = f"""
<style>
.vhead{{background:#16191c;color:#fff;padding-block:clamp(40px,6vw,72px)}}
.vhead h1{{font:700 clamp(34px,4.8vw,54px)/1.05 var(--disp);margin:0 0 14px;letter-spacing:-.02em}}
.vhead p{{color:#c3cbd2;font-size:clamp(17px,1.5vw,19px);margin:0;max-width:40em}}
.vlist{{padding-block:clamp(40px,6vw,80px)}}
.vcard{{display:grid;grid-template-columns:minmax(0,360px) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start;border-top:2px solid var(--ink);padding-top:28px}}
.vplayer video{{width:100%;height:auto;display:block;border-radius:8px;background:#16191c}}
.vmeta{{font:600 13px var(--disp);letter-spacing:.06em;text-transform:uppercase;color:var(--soft);margin:0 0 8px}}
.vtext h2{{font:700 clamp(26px,3vw,36px)/1.1 var(--disp);margin:0 0 12px}}
.vtext p{{color:var(--soft);max-width:36em}}
.vtext details{{margin-top:18px;border-top:1px solid var(--line);padding-top:14px}}
.vtext summary{{cursor:pointer;font:600 16px var(--disp);color:var(--ink);min-height:44px;display:flex;align-items:center}}
.vtext details p{{margin:8px 0}}
@media(max-width:820px){{.vcard{{grid-template-columns:minmax(0,1fr)}}.vplayer{{max-width:360px}}}}
</style>
<section class="vhead"><div class="wrap"><h1>Videos</h1>
<p>AI governance in 60 seconds: short videos on the ideas in our research, each linked to the full article.</p></div></section>
<section class="vlist"><div class="wrap">{cards}</div></section>
"""
    return page(f"Videos | {ORG}", f"Short videos from {ORG} on AI governance, each linked to the full research article, with transcripts.", body, 0, "videos",
                desc="AI governance in 60 seconds: short videos from Evoke Strategic Solutions.")

SPEAK_EMAIL = "weikko.lund@evokess.com"
SPEAK_TOPICS = ["AI governance foundations for leaders", "What boards should ask about AI",
    "Governing AI agents and agentic systems", "AI risk triage and scoring", "U.S. state AI laws and the Colorado ADMT Act",
    "The EU AI Act for global organizations", "Evaluating AI vendors and platforms", "AI in life sciences and healthcare",
    "AI governance since 2023: lessons and what comes next"]
SPEAK_FMTS = ["Conference keynote", "Conference session or breakout", "Panel", "Workshop", "Executive roundtable", "Webinar or virtual event",
    "Internal leadership or board session", "Podcast or interview", "Dinner or reception talk", "Other"]

def speaking():
    tops = "".join(f"<li>{esc(t)}</li>" for t in SPEAK_TOPICS)
    topopts = "".join(f'<option>{esc(t)}</option>' for t in SPEAK_TOPICS) + '<option>Other (describe below)</option>'
    fmtopts = "".join(f'<option>{esc(t)}</option>' for t in SPEAK_FMTS)
    body = f"""
<style>
.ahero{{background:#16191c;color:#fff}}
.ahero .wrap{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center;padding-block:clamp(40px,6vw,80px)}}
.ahero h1{{font:700 clamp(34px,4.8vw,54px)/1.05 var(--disp);margin:0 0 18px;letter-spacing:-.02em}}
.ahero p{{color:#c3cbd2;font-size:clamp(17px,1.5vw,19px);margin:0 0 14px;max-width:36em}}
.ahero .pic{{aspect-ratio:72/52;background:#1d2125;border-radius:4px;overflow:hidden}}
.ahero .pic svg{{width:100%;height:100%;display:block}}
.blk{{padding-block:clamp(48px,7vw,88px)}}.blk.alt{{background:var(--panel)}}
.ghead{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:clamp(16px,5vw,72px);align-items:end;margin-bottom:28px}}
.ghead h2{{font:700 clamp(28px,3.4vw,42px)/1.08 var(--disp);margin:0;letter-spacing:-.01em}}
.ghead p{{margin:0;color:var(--soft);font-size:18px;max-width:34em}}
.topics{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:12px;margin:0;padding:0;list-style:none}}
.topics li{{border-top:2px solid var(--ink);padding:14px 0 4px;font:600 18px/1.3 var(--disp)}}
.terms{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,240px),1fr));gap:20px}}
.terms div{{border-top:1px solid var(--line);padding-top:14px}}
.terms b{{display:block;font:700 18px var(--disp);margin-bottom:6px}}
.terms p{{margin:0;color:var(--soft)}}
.sform{{display:grid;gap:28px;max-width:860px}}
.sform fieldset{{border:0;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 20px}}
.sform legend{{font:700 20px var(--disp);margin-bottom:12px;padding:0;grid-column:1/-1}}
.sform label{{display:flex;flex-direction:column;gap:6px;font:600 15px var(--disp);color:var(--ink)}}
.sform label.full{{grid-column:1/-1}}
.sform input,.sform select,.sform textarea{{font:400 16px var(--body);padding:12px 14px;min-height:46px;border:1px solid #9aa4ad;border-radius:6px;background:#fff;color:var(--ink);width:100%;box-sizing:border-box}}
.sform textarea{{min-height:110px;resize:vertical}}
.sform input:focus,.sform select:focus,.sform textarea:focus{{outline:3px solid #f3a29c;border-color:var(--accent)}}
.sform .hint{{font:400 13px var(--body);color:var(--soft)}}
.sform .req{{color:var(--accent)}}
.formmsg{{margin:0;padding:14px 16px;border-radius:6px;font-size:16px;display:none}}
.formmsg.err{{display:block;background:#fde4e2;color:#8a130c}}
.formmsg.ok{{display:block;background:#e3f1e6;color:#1e5b2c}}
.sform button{{justify-self:start;min-height:48px;border:0;cursor:pointer}}
@media(max-width:820px){{.ahero .wrap,.ghead{{grid-template-columns:minmax(0,1fr)}}.sform fieldset{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="ahero"><div class="wrap">
<div><h1>Speaking Requests</h1>
<p>Robert W. Lund speaks to boards, executive teams, industry associations and conferences on how organizations can govern AI that is becoming more capable and more autonomous every year.</p>
<p>Sessions are practical and current, drawn from the same primary-source research behind our publications, and tailored to the audience and sector.</p>
<div class="btnrow" style="display:flex;flex-wrap:wrap;gap:12px;align-items:center"><a class="btnx" href="#request">Speaking request</a><a href="https://www.linkedin.com/in/robertwlund" target="_blank" rel="noopener" style="color:#fff;min-height:44px;display:inline-flex;align-items:center">View Robert's LinkedIn profile</a></div></div>
<div class="pic">{lattice(seed=63)}</div>
</div></section>

<section class="blk"><div class="wrap">
<div class="ghead"><h2>Popular topics</h2><p>Each topic can be delivered as a keynote, a session, a panel contribution, a workshop or a board briefing.</p></div>
<ul class="topics">{tops}</ul>
</div></section>

<section class="blk alt"><div class="wrap">
<div class="ghead"><h2>Before you request</h2><p>A few details help us respond quickly.</p></div>
<div class="terms">
<div><b>Three weeks' notice</b><p>Please submit requests at least three weeks before the event, so the session can be tailored to your audience.</p></div>
<div><b>Travel and accommodation</b><p>For in-person events that require travel, we ask hosts to cover travel and lodging.</p></div>
<div><b>Fees</b><p>Fees depend on the format, audience and preparation involved. Tell us your budget in the form, and we will confirm terms with you.</p></div>
<div><b>Virtual events</b><p>Virtual sessions are welcome. We will arrange a short technical check with your team before the event.</p></div>
</div>
</div></section>

<section class="blk" id="request"><div class="wrap">
<div class="ghead"><h2>Speaking request</h2><p>Complete the form below. Submitting opens a pre-filled email to our team, which you can review before sending. We aim to reply within three business days.</p></div>
<form class="sform" id="speakform" novalidate>
<fieldset><legend>Your details</legend>
<label><span>Name <span class="req">*</span></span><input name="Name" autocomplete="name" required></label>
<label><span>Organization <span class="req">*</span></span><input name="Organization" autocomplete="organization" required></label>
<label><span>Email <span class="req">*</span></span><input name="Email" type="email" autocomplete="email" required></label>
<label>Phone<input name="Phone" type="tel" autocomplete="tel"></label>
</fieldset>
<fieldset><legend>The event</legend>
<label class="full"><span>Event name <span class="req">*</span></span><input name="Event name" required></label>
<label><span>Event date <span class="req">*</span></span><input name="Event date" type="date" id="evdate" required><span class="hint">At least three weeks from today.</span></label>
<label><span>Format <span class="req">*</span></span><select name="Format" required><option value="">Choose a format</option>{fmtopts}</select></label>
<label><span>In person or virtual <span class="req">*</span></span><select name="In person or virtual" id="mode" required><option value="">Choose one</option><option>In person</option><option>Virtual</option><option>Hybrid</option></select></label>
<label>Session length<select name="Session length"><option value="">Choose a length</option><option>Under 30 minutes</option><option>30 to 45 minutes</option><option>60 minutes</option><option>Half day</option><option>Full day</option></select></label>
<label class="full">Location (venue, city, state or country)<input name="Location" placeholder="For virtual events, the platform"></label>
<label>Audience size<select name="Audience size"><option value="">Choose a size</option><option>Under 25</option><option>25 to 100</option><option>100 to 500</option><option>Over 500</option></select></label>
<label>Who is in the audience<input name="Audience" placeholder="For example: board members, CISOs, compliance leaders"></label>
</fieldset>
<fieldset><legend>Topic</legend>
<label class="full"><span>Topic <span class="req">*</span></span><select name="Topic" required><option value="">Choose a topic</option>{topopts}</select></label>
<label class="full">What would you like the audience to take away?<textarea name="Goals and topic details"></textarea></label>
</fieldset>
<fieldset><legend>Logistics and budget</legend>
<label>Travel covered by host<select name="Travel covered"><option value="">Choose one</option><option>Yes, fully</option><option>Partly</option><option>No</option><option>Not applicable (virtual or local)</option></select></label>
<label>Lodging covered by host<select name="Lodging covered"><option value="">Choose one</option><option>Yes</option><option>No</option><option>Not applicable</option></select></label>
<label>Speaker fee or honorarium<select name="Speaker fee budget"><option value="">Choose one</option><option>Fee budget available</option><option>Honorarium only</option><option>No budget (nonprofit, academic or community event)</option><option>Not sure yet</option></select></label>
<label>Budget amount (optional)<input name="Budget amount"></label>
<label class="full">Accommodations or accessibility needs<textarea name="Accommodations and accessibility" placeholder="For example: AV setup, recording, accessibility requirements, dietary needs for a meal event"></textarea></label>
<label class="full">Anything else we should know<textarea name="Other notes"></textarea></label>
</fieldset>
<p class="formmsg" id="formmsg" role="status" aria-live="polite"></p>
<button class="btnx" type="submit">Send speaking request</button>
</form>
</div></section>
<script>
(function(){{
  var f=document.getElementById('speakform'), d=document.getElementById('evdate'), m=document.getElementById('formmsg');
  var min=new Date(); min.setDate(min.getDate()+21);
  var iso=min.toISOString().slice(0,10); d.min=iso;
  f.addEventListener('submit',function(e){{
    e.preventDefault(); m.className='formmsg'; m.textContent='';
    var missing=[]; Array.prototype.forEach.call(f.querySelectorAll('[required]'),function(el){{ if(!el.value.trim()) missing.push(el.name); }});
    if(missing.length){{ m.className='formmsg err'; m.textContent='Please complete: '+missing.join(', ')+'.'; return; }}
    var em=f.querySelector('[name=Email]'); if(!em.checkValidity()){{ m.className='formmsg err'; m.textContent='Please enter a valid email address.'; return; }}
    if(d.value < iso){{ m.className='formmsg err'; m.textContent='We ask for at least three weeks\\' notice. Please choose a date on or after '+iso+', or email us directly about shorter timelines.'; return; }}
    var lines=[]; Array.prototype.forEach.call(f.elements,function(el){{ if(el.name && el.value.trim()) lines.push(el.name+': '+el.value.trim()); }});
    var subj='Speaking request: '+f.querySelector('[name="Event name"]').value.trim()+' ('+d.value+')';
    window.location.href='mailto:{SPEAK_EMAIL}?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(lines.join('\\n'));
    m.className='formmsg ok'; m.textContent='Your email app should open with the request filled in. If it does not, email {SPEAK_EMAIL} with these details.';
  }});
}})();
</script>
"""
    return page(f"Speaking Requests | {ORG}", f"Request Robert W. Lund of {ORG} as a speaker on AI governance for boards, executive teams, conferences and associations. Topics, terms and request form.",
                body, 0, "speaking", desc="Book an AI governance speaker for your board, conference or leadership team.")

def notfound():
    body = """
<section class="ahead" style="min-height:60vh;display:grid;align-items:center"><div class="wrap narrow">
<span class="meta">Error 404</span>
<h1>This page could not be found.</h1>
<p class="dek">It may have moved, or the link may be mistyped. Our full research library is one click away.</p>
<p><a class="btnx" href="/publications.html">Browse publications</a> <a class="btnx ghost" href="/index.html">Go to the home page</a></p>
</div></section>"""
    return page(f"Page not found | {ORG}", f"Page-not-found screen for {ORG} with links to publications and the home page.", body, 0, "")

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#16191c"/><rect x="15" y="16" width="30" height="6" rx="1" fill="#fff"/><rect x="15" y="29" width="21" height="6" rx="1" fill="#fff"/><rect x="15" y="42" width="30" height="6" rx="1" fill="#fff"/><circle cx="46" cy="32" r="4.5" fill="#e8251a"/></svg>"""

def feed():
    from email.utils import format_datetime
    items = ""
    for a in ARTS[:30]:
        d = datetime.datetime.fromisoformat(a["date"] + "T12:00:00+00:00")
        u = f"{SITE_URL}/articles/{a['slug']}.html"
        items += f"<item><title>{esc(a['title'])}</title><link>{u}</link><guid isPermaLink=\"true\">{u}</guid><pubDate>{format_datetime(d)}</pubDate><category>{esc(a['topic'])}</category><description>{esc(a['dek'])}</description><content:encoded><![CDATA[{abs_links(a['body'])}<p>Originally published by Evoke Strategic Solutions at <a href=\"{u}\">{u}</a>.</p>]]></content:encoded></item>\n"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:atom="http://www.w3.org/2005/Atom"><channel>
<atom:link href="{SITE_URL}/feed.xml" rel="self" type="application/rss+xml"/>
<title>Evoke Strategic Solutions: Publications</title>
<link>{SITE_URL}/publications.html</link>
<description>Independent research on the governance of advanced AI.</description>
<language>en-us</language>
{items}</channel></rss>
"""

def abs_links(h):
    h = re.sub(r'href="(?!https?:|#|mailto:)([^"]+)"', lambda m: f'href="{SITE_URL}/articles/{m.group(1)}"', h)
    return h.replace("]]>", "]]&gt;")

def seo(rel, html, art=None):
    url = SITE_URL + "/" + ("" if rel == "index.html" else rel)
    extra = f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n'
    if art:
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": art["title"][:110],
              "description": art["dek"], "datePublished": art["date"], "dateModified": art["date"],
              "image": SITE_URL + "/assets/social-card.png", "mainEntityOfPage": url,
              "articleSection": art["topic"],
              "author": {"@type": "Organization", "name": "Evoke Strategic Solutions", "url": SITE_URL},
              "publisher": {"@type": "Organization", "name": "Evoke Strategic Solutions",
                            "logo": {"@type": "ImageObject", "url": SITE_URL + "/assets/brand/evoke-symbol-512.png"}}}
        extra += f'<meta property="article:published_time" content="{art["date"]}">\n<script type="application/ld+json">{json.dumps(ld)}</script>\n'
    elif rel == "index.html":
        ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Evoke Strategic Solutions", "url": SITE_URL,
              "logo": SITE_URL + "/assets/brand/evoke-symbol-512.png",
              "sameAs": ["https://www.linkedin.com/in/robertwlund"]}
        extra += f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'
    return html.replace("</head>", extra + "</head>", 1)

def sitemap(rels):
    today = datetime.date.today().isoformat()
    rows = ""
    for rel, lm in rels:
        u = SITE_URL + "/" + ("" if rel == "index.html" else rel)
        rows += f"<url><loc>{u}</loc><lastmod>{lm or today}</lastmod></url>\n"
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'

def main():
    os.makedirs(OUT + "/articles", exist_ok=True); os.makedirs(OUT + "/assets", exist_ok=True)
    open(OUT + "/assets/site.css", "w").write(CSS)
    open(OUT + "/assets/site.js", "w").write(JS)
    latest = max(a["date"] for a in ARTS)
    rels = []
    for rel, fn in (("index.html", home), ("publications.html", pubs), ("news.html", news), ("about.html", about), ("services.html", services), ("working-papers.html", workingpapers), ("videos.html", videos), ("speaking.html", speaking)):
        open(OUT + "/" + rel, "w").write(seo(rel, fn()))
        rels.append((rel, latest if rel in ("index.html", "publications.html") else None))
    open(OUT + "/feed.xml", "w").write(feed())
    open(OUT + "/404.html", "w").write(notfound())
    open(OUT + "/assets/favicon.svg", "w").write(FAVICON)
    open(OUT + "/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    shutil.copy(os.path.join(SRC, "social-card.png"), OUT + "/assets/social-card.png")
    shutil.copy(os.path.join(SRC, "apple-touch-icon.png"), OUT + "/assets/apple-touch-icon.png")
    shutil.copy(os.path.join(SRC, "favicon.ico"), OUT + "/favicon.ico")
    os.makedirs(OUT + "/media", exist_ok=True)
    for f in os.listdir(os.path.join(SRC, "media")):
        shutil.copy(os.path.join(SRC, "media", f), OUT + "/media/" + f)
    bdir = os.path.join(SRC, "brand")
    os.makedirs(OUT + "/assets/brand", exist_ok=True)
    for f in os.listdir(bdir):
        shutil.copy(os.path.join(bdir, f), OUT + "/assets/brand/" + f)
    for a in ARTS:
        rel = f"articles/{a['slug']}.html"
        open(f"{OUT}/{rel}", "w").write(seo(rel, article(a), a))
        rels.append((rel, a["date"]))
    open(OUT + "/sitemap.xml", "w").write(sitemap(rels))
    for a in ARTS:
        print(a["date"], words(a), "words", a["slug"])

main()
