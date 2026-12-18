"""Builds Kodi Husbands' portfolio site into /tmp/site."""
import html, json, pathlib

OUT = pathlib.Path(__file__).resolve().parent
ARTICLES = []
COVER_OVERRIDE = {"exploring-cuban-architecture": "RI0dkFV9KbHrjl34_N2X9A.jpg"}  # use Kodi's own 2024 photo
for _a in ARTICLES:
    _a["cover"] = COVER_OVERRIDE.get(_a["slug"], _a["cover"])
E = html.escape

SITE = {
    "name": "Kodi Husbands",
    "role": "Design Coordinator · BIM · Landscape & Architectural Design and Visualization",
    "location": "St. Philip, Barbados",
    "email": "kodiahusbands@gmail.com",
    "linkedin": "https://www.linkedin.com/in/kodi-husbands-26328a157/",
    "instagram": "https://www.instagram.com/the.chattel/",
    "medium": "https://medium.com/@TheChattelStudio",
    "article": "https://medium.com/@TheChattelStudio/exploring-cuban-architecture-3ccc64ef741a",
}

# Each project: slug, title, kicker, cover, meta rows, intro paragraphs, sections (heading, text, images)
PROJECTS = [
    {
        "slug": "private-residence",
        "title": "Private Residence",
        "kicker": "Residential design · Barbados · 2026",
        "cover": "res-day.jpg",
        "card": "res-day.jpg",
        "summary": "A two-storey family home taken from concept to a budget-led revision, Revit documentation and visualization.",
        "meta": [
            ("Type", "Single-family residence, independent commission"),
            ("Role", "Designer: concept, design revision, Revit documentation, visualization"),
            ("Status", "Design development"),
            ("Software", "Revit, D5 Render"),
        ],
        "intro": [
            "The brief was a calm, modern family home in Barbados, with generous indoor-outdoor living and a private outdoor terrace. The first concept was an L-shaped, two-storey scheme of about 1,700 sq ft, using coral stone, raw timber and white plaster, with the L shaping a private courtyard away from the 26 ft road reserve.",
            "When the client set a target budget of $250,000 BBD, I reworked the design around cost without losing the qualities the client liked. The revision caps the house at about 1,800 sq ft and simplifies the massing to a rectangle to cut structural corners. It replaces a concrete roof with a timber roof at a 14.43° pitch, and brings the main suite down to the ground floor for long-term accessibility. A spiral stair leads up to a roof terrace.",
        ],
        "sections": [
            {
                "heading": "The revised scheme",
                "text": "Open-plan living, dining and kitchen form a single social core that opens onto a covered patio through sliding doors, giving cross-ventilation. The hipped standing-seam roof wraps an open-air terrace above the living space.",
                "images": [
                    ("res-day.jpg", "Approach from the street", "wide"),
                    ("res-aerial.jpg", "Covered patio and roof terrace", ""),
                    ("res-living.jpg", "Living space under the exposed timber roof", ""),
                ],
            },
            {
                "heading": "From model to image",
                "text": "Each view starts as an untextured D5 Render scene that I use to check massing, light and sightlines before materials go on.",
                "images": [
                    ("res-clay-aerial.jpg", "Base scene: patio and roof terrace", ""),
                    ("res-clay-living.jpg", "Base scene: living space and spiral stair", ""),
                    ("res-stair.jpg", "Living space and spiral stair to the roof terrace", "wide"),
                ],
            },
            {
                "heading": "Documentation",
                "text": "I modelled the house in Revit and issued proposed floor plans with live room and area schedules, so each design change updated the floor areas the budget depends on. These plans show the two-storey stage that the budget review then reduced.",
                "images": [("res-plans.jpg", "Proposed floor plans at the June 2026 design stage, before the budget revision, with room schedule (Revit)", "wide plan")],
            },
            {
                "heading": "Early concept",
                "text": "The first concept, an L-shaped two-storey scheme, was explored through massing studies and hand-rendered plans before the budget-led revision.",
                "images": [
                    ("res-massing.jpg", "Massing study, first concept", "wide"),
                    ("res-concept-ground.jpg", "Concept ground floor plan", ""),
                    ("res-concept-upper.jpg", "Concept upper floor plan", ""),
                    ("res-roofdeck.jpg", "Roof terrace concept plan", "wide"),
                ],
            },
        ],
        "note": "Visualization: D5 Render base scenes. Some final images are AI-assisted.",
    },
    {
        "slug": "bridgetown-alley",
        "title": "Bridgetown Alley Regeneration",
        "kicker": "Urban design competition · Bridgetown · Talma Mill Studios",
        "cover": "alley-view.jpg",
        "card": "alley-view.jpg",
        "summary": "A tactical urbanism proposal to turn a pedestrian alley in a UNESCO World Heritage city into a cool, green open-air gallery.",
        "meta": [
            ("Type", "Urban design concept, competition entry"),
            ("Role", "Design assistant, visualizer"),
            ("Practice", "Talma Mill Studios"),
        ],
        "intro": [
            "The proposal revitalizes a pedestrian alley in Bridgetown, Barbados, part of a UNESCO World Heritage Site, to raise its environmental, cultural and economic value.",
            "Bioswales, aeroponic columns, green roofs and water recycling improve drainage and support planting. Brick paving with Amerindian-inspired motifs gives the alley an identity, while murals, sculpture and hanging art turn it into an open-air gallery. The scheme is meant as a prototype for regenerating other alleys in the city's central business district.",
        ],
        "sections": [
            {
                "heading": "Design",
                "text": "The entry portals carry green roofs and aeroponic planting, and a feature mural wall, sculptural seating and string lighting line the route.",
                "images": [
                    ("alley-axo.jpg", "Axonometric of the alley route", ""),
                    ("alley-map.jpg", "Site location in Bridgetown", ""),
                    ("alley-elev.jpg", "Annotated elevation: entry portal, mural wall and art installations", "wide"),
                    ("alley-hero.jpg", "Sequence of views along the alley", "wide"),
                ],
            }
        ],
    },
    {
        "slug": "joes-river",
        "title": "Joe's River Amenity & Trail System",
        "kicker": "Landscape concept · St. Joseph, Barbados · Talma Mill Studios",
        "cover": "joes-hero.jpg",
        "card": "joes-hero.jpg",
        "summary": "A trail network and public amenities that open a coastal river site to visitors while protecting its landscape and history.",
        "meta": [
            ("Type", "Landscape and public amenity concept"),
            ("Role", "Visualizer"),
            ("Practice", "Talma Mill Studios"),
        ],
        "intro": [
            "A hierarchy of accessible walkways, soft hiking trails and minimal-impact paths connects the Tea Cup viewing platform, picnic areas and river access points.",
            "Natural stone seating, a breadfruit roasting pit, a petroglyph memorial wall and interpretive signage are set into the landscape. Native coastal planting such as seagrape and aloe restores the site, and boulders, gabion baskets and timber were chosen for durability.",
        ],
        "sections": [
            {
                "heading": "Trail network",
                "text": "",
                "images": [("joes-plan.jpg", "Trail hierarchy and amenity plan", "wide")],
            }
        ],
    },
    {
        "slug": "backyard-renovation",
        "title": "Contemporary Backyard Renovation",
        "kicker": "Residential landscape · Barbados · Talma Mill Studios",
        "cover": "yard-hero.jpg",
        "card": "yard-hero.jpg",
        "summary": "A pool, two timber decks and a studio guest house fitted into a small backyard on a tight budget.",
        "meta": [
            ("Type", "Residential and landscape design"),
            ("Role", "Design assistant, technical drafter, visualizer"),
            ("Practice", "Talma Mill Studios"),
        ],
        "intro": [
            "The client had limited space and budget but wanted a functional, inviting retreat. The proposal adds a small studio guest house, a pool and two timber decks.",
            "The upper deck extends from the main house for direct pool access. A lower, more private deck leads to the studio, which works as a guest room or home office. The layout keeps the yard open and visually connected, using cost-effective materials.",
        ],
        "sections": [
            {
                "heading": "Plan and process",
                "text": "",
                "images": [
                    ("yard-plan.jpg", "Rendered site plan", ""),
                    ("yard-sketch.jpg", "Line studies of the decks and studio", ""),
                    ("yard-studio.jpg", "Studio guest house", "wide"),
                    ("yard-studio-front.jpg", "Studio front with planting", "wide"),
                ],
            }
        ],
    },
    {
        "slug": "beachside-entertainment",
        "title": "Beachside Entertainment Space",
        "kicker": "Hospitality landscape · Unbuilt concept · Talma Mill Studios",
        "cover": "beach-hero.jpg",
        "card": "beach-hero.jpg",
        "summary": "Visualization of a rustic beachfront venue of cabanas, a boat-shaped bar and timber walkways.",
        "meta": [
            ("Type", "Hospitality and landscape concept"),
            ("Role", "Design assistant, visualizer (design by Alyssa-Amor Gibbons)"),
            ("Practice", "Talma Mill Studios"),
        ],
        "intro": [
            "Tipi-shaped cabanas sit among the trees, linked by a timber deck walkway to a boat-shaped bar and up a stairway to the hotel. I produced the visualization of the scheme, balancing organic forms with the coastal setting.",
        ],
        "sections": [],
    },
    {
        "slug": "vernacular-house",
        "title": "Barbadian Vernacular House",
        "kicker": "Personal project · Ongoing",
        "cover": "vern-sketch1.jpg",
        "card": "vern-sketch1.jpg",
        "summary": "Reinterpreting the chattel house tradition of elevated timber, verandas, jalousies and pitched roofs for a contemporary, climate-responsive home.",
        "meta": [
            ("Type", "Residential concept"),
            ("Role", "Designer"),
            ("Status", "Concept: sketches and massing"),
        ],
        "intro": [
            "This project reinterprets Barbadian vernacular architecture with a contemporary approach. It keeps elevated timber construction, wide verandas, jalousie windows and pitched roofs for climate response, and tests less conventional building techniques for sustainability and adaptability.",
            "The next stages are construction detailing, material experiments and interior layouts.",
        ],
        "sections": [
            {
                "heading": "Sketches and massing",
                "text": "",
                "images": [
                    ("vern-sketch2.jpg", "Section and roof studies", ""),
                    ("vern-mass.jpg", "Massing model", ""),
                ],
            }
        ],
    },
    {
        "slug": "duplex",
        "title": "Single-Family Duplex",
        "kicker": "Personal project · 2022",
        "cover": "duplex-hero.jpg",
        "card": "duplex-street.jpg",
        "summary": "Compact family duplexes in timber and natural stone, built around adaptable outdoor space.",
        "meta": [
            ("Type", "Residential design"),
            ("Role", "Designer and visualizer"),
        ],
        "intro": [
            "The aim was a home for an average family that uses natural materials such as wood and stone. Each unit takes up a small footprint and opens onto an outdoor space that residents can adapt to their needs.",
        ],
        "sections": [
            {
                "heading": "Views",
                "text": "",
                "images": [
                    ("duplex-sunset.jpg", "Street at sunset", "wide"),
                    ("duplex-street.jpg", "Street view", ""),
                    ("duplex-patio.jpg", "Rear terrace", ""),
                    ("duplex-lounge.jpg", "Backyard lounge", "wide"),
                ],
            }
        ],
    },
    {
        "slug": "glass-house",
        "title": "The Glass House",
        "kicker": "Visualization study · 2022",
        "cover": "glass-hero.jpg",
        "card": "glass-pool.jpg",
        "summary": "A lighting and landscape study recreating Philip Johnson's Glass House as closely as possible.",
        "meta": [
            ("Type", "Visualization study of Philip Johnson's Glass House (1949)"),
            ("Role", "Modelling and visualization"),
        ],
        "intro": [
            "I chose the Glass House for its landscape and its simple, carefully considered use of space. The study recreates the structure as faithfully as possible and focuses on low sun, foliage and reflections.",
        ],
        "sections": [
            {"heading": "Views", "text": "", "images": [("glass-pool.jpg", "Pool and lawn at dusk", "wide"), ("glass-interior.jpg", "Living area looking out to the autumn landscape", "wide")]},
        ],
    },
]


CSS = r"""
:root{--bg:#f7f5f0;--ink:#1d1f1e;--muted:#6b6f6c;--line:#dcd8cf;--teal:#1f6f6b;--teal-soft:#e3eeec;
--serif:'Crimson Pro',Georgia,serif;--sans:'Inter',system-ui,sans-serif;--max:1240px}
*{box-sizing:border-box;margin:0;padding:0}
/* crosshair cursor */
html,body,a,button,.card,.gallery figure,.lb{cursor:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='32' height='32' viewBox='0 0 32 32'><g stroke='%23000' stroke-opacity='.55' stroke-width='4' stroke-linecap='square'><path d='M16 3v8M16 21v8M3 16h8M21 16h8'/></g><g stroke='%23fff' stroke-width='2' stroke-linecap='square'><path d='M16 3v8M16 21v8M3 16h8M21 16h8'/></g><circle cx='16' cy='16' r='1.5' fill='%23fff' stroke='%23000' stroke-opacity='.55'/></svg>") 16 16,crosshair}

html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--ink);font-family:var(--serif);font-size:20px;line-height:1.55;-webkit-font-smoothing:antialiased}
img{display:block;width:100%;height:auto}
a{color:inherit}
.wrap{max-width:var(--max);margin:0 auto;padding:0 32px}
.label{font-family:var(--sans);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
.rule{height:1px;background:var(--teal);width:56px;margin:18px 0 22px}
/* nav */
nav{position:fixed;inset:0 0 auto 0;z-index:20;transition:background .3s,border-color .3s;border-bottom:1px solid transparent}
nav .wrap{display:flex;justify-content:space-between;align-items:center;height:64px}
nav .brand{font-size:22px;text-decoration:none;letter-spacing:.01em}
nav ul{display:flex;gap:28px;list-style:none}
nav ul a{font-family:var(--sans);font-size:12px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none}
nav.solid{background:rgba(247,245,240,.94);backdrop-filter:blur(8px);border-color:var(--line)}
nav.onhero:not(.solid){color:#fff}
/* hero */
.hero{position:relative;height:100vh;min-height:560px;color:#fff;overflow:hidden}
.hero img{position:absolute;inset:0;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25) 0%,rgba(0,0,0,0) 35%,rgba(0,0,0,.55) 100%)}
.hero .wrap{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:9vh}
.hero h1{font-weight:400;font-size:clamp(48px,8vw,104px);line-height:.95;letter-spacing:-.01em}
.hero p{font-family:var(--sans);font-size:13px;letter-spacing:.16em;text-transform:uppercase;margin-top:22px;opacity:.9}
.hero .credit{position:absolute;right:32px;bottom:24px;z-index:2;font-family:var(--sans);font-size:11px;opacity:.75}
/* sections */
section{padding:120px 0}
.intro{display:grid;grid-template-columns:1fr 1.6fr;gap:80px}
.intro h2,.sec-head h2{font-weight:400;font-size:clamp(34px,4vw,48px);line-height:1.1}
.intro p+p{margin-top:1em}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:32px;margin-top:48px;padding-top:32px;border-top:1px solid var(--line)}
.facts b{display:block;font-weight:400;font-size:19px}
.facts span{font-size:16px;color:var(--muted)}
.sec-head{display:flex;justify-content:space-between;align-items:end;margin-bottom:48px;gap:24px}
/* work grid */
.grid{display:grid;grid-template-columns:repeat(12,1fr);gap:56px 32px}
.card{text-decoration:none;grid-column:span 6}
.card.feature{grid-column:span 12}
.card .ph{overflow:hidden;aspect-ratio:3/2;background:#e8e5de}
.card.feature .ph{aspect-ratio:21/9}
.card img{height:100%;object-fit:cover;transition:transform .8s cubic-bezier(.2,.7,.2,1)}
.card:hover img{transform:scale(1.035)}
.card h3{font-weight:400;font-size:30px;margin-top:18px;line-height:1.15}
.card .label{margin-top:8px}
.card p{font-size:18px;color:var(--muted);margin-top:8px;max-width:56ch}
.card.feature .txt{display:grid;grid-template-columns:1fr 1fr;gap:32px;align-items:start}
/* experience */
.exp{background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.jobs{display:grid;gap:0}
.job{display:grid;grid-template-columns:220px 1fr;gap:40px;padding:36px 0;border-top:1px solid var(--line)}
.job:first-child{border-top:0;padding-top:0}
.job h3{font-weight:400;font-size:26px;line-height:1.2}
.job ul{margin-top:12px;padding-left:1.1em}
.job li{margin:.3em 0;font-size:18px}
.skills{display:grid;grid-template-columns:repeat(4,1fr);gap:32px;margin-top:64px;padding-top:40px;border-top:1px solid var(--line)}
.skills h4{font-family:var(--sans);font-weight:500;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--teal);margin-bottom:10px}
.skills p{font-size:17px}
/* research */
.research{display:grid;grid-template-columns:1.2fr 1fr;gap:64px;align-items:center}
.research a.btn,.btn{display:inline-block;margin-top:24px;font-family:var(--sans);font-size:12px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;border:1px solid var(--teal);color:var(--teal);padding:13px 22px;transition:background .2s,color .2s}
.btn:hover,.research a.btn:hover{background:var(--teal);color:#fff}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}.btns .btn{margin-top:0}
.btn.ghost{border-color:transparent;padding-left:4px}.btn.ghost span{display:inline-block;transition:transform .2s}.btn.ghost:hover{background:none;color:var(--teal)}.btn.ghost:hover span{transform:translateX(5px)}
/* contact */
.contact{background:#18302e;color:#eef3f2}
.contact h2{font-weight:400;font-size:clamp(40px,6vw,76px);line-height:1}
.contact .rule{background:#8fc2bc}
.contact .links{display:grid;grid-template-columns:repeat(3,auto);justify-content:start;gap:16px 48px;margin-top:48px}
.contact .label{color:#9fb7b4}
.contact a{text-decoration:none;font-size:20px;border-bottom:1px solid rgba(255,255,255,.25)}
footer{background:#18302e;color:#9fb7b4;font-family:var(--sans);font-size:12px;padding:0 0 40px}
/* project page */
.p-hero{position:relative;height:82vh;min-height:480px;color:#fff;overflow:hidden}
.p-hero img{position:absolute;inset:0;height:100%;object-fit:cover}
.p-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.3),rgba(0,0,0,0) 30%,rgba(0,0,0,.5))}
.p-hero .wrap{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:7vh}
.p-hero h1{font-weight:400;font-size:clamp(40px,6vw,80px);line-height:1}
.p-hero .label{color:#fff;opacity:.85;margin-top:18px}
.p-intro{display:grid;grid-template-columns:1fr 1.7fr;gap:80px;padding:100px 0 40px}
.meta dt{font-family:var(--sans);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--teal);margin-top:20px}
.meta dt:first-child{margin-top:0}
.meta dd{font-size:18px;margin-top:4px}
.p-intro .body p{font-size:22px}
.p-intro .body p+p{margin-top:1em}
.block{padding:60px 0}
.block h2{font-weight:400;font-size:34px}
.block>.wrap>p{max-width:62ch;margin-top:4px;color:#3a3d3b}
.gallery{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:36px}
.gallery figure.wide{grid-column:1/-1}
.gallery figure{cursor:zoom-in}
.gallery figure.plan{background:#fff;padding:24px;border:1px solid var(--line)}
figcaption{font-family:var(--sans);font-size:12px;color:var(--muted);margin-top:10px;letter-spacing:.02em}
.note{font-family:var(--sans);font-size:12px;color:var(--muted);padding:12px 0 0}
.next{display:flex;justify-content:space-between;align-items:center;padding:56px 0;border-top:1px solid var(--line);margin-top:60px}
.next a{text-decoration:none;font-size:28px}
.next a span{display:block}
/* article */
.p-hero.art::after{background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,.35) 40%,rgba(0,0,0,.75))}
.prose{max-width:760px;padding-top:80px;padding-bottom:20px}
.prose h3,.prose h4{font-weight:500;font-size:28px;line-height:1.2;margin:1.6em 0 .5em}
.prose p,.prose li{font-size:21px;margin:.8em 0}
.prose ul,.prose ol{padding-left:1.2em}
.prose a{color:var(--teal)}
.prose figure{margin:2em 0}
.prose figcaption a{color:var(--muted)}
.prose blockquote{border-left:2px solid var(--teal);padding-left:20px;font-style:italic}
.prose .orig{font-family:var(--sans);font-size:13px;color:var(--muted);border-top:1px solid var(--line);padding-top:20px;margin-top:48px}
/* lightbox */
.lb{position:fixed;inset:0;background:rgba(15,20,19,.94);display:none;align-items:center;justify-content:center;z-index:50;cursor:zoom-out;padding:32px}
.lb.on{display:flex}
.lb img{max-width:100%;max-height:100%;width:auto;object-fit:contain}
.reveal{opacity:0;transform:translateY(18px);transition:opacity .9s ease,transform .9s ease}
.reveal.in{opacity:1;transform:none}
@media (max-width:860px){
 body{font-size:18px}.wrap{padding:0 20px}section{padding:80px 0}
 nav ul{gap:16px}nav ul li.hide-sm{display:none}
 .intro,.research,.p-intro,.card.feature .txt{grid-template-columns:1fr;gap:28px}
 .facts,.skills{grid-template-columns:1fr 1fr}
 .grid{gap:44px}.card{grid-column:span 12}
 .card.feature .ph{aspect-ratio:3/2}
 .job{grid-template-columns:1fr;gap:6px}
 .gallery{grid-template-columns:1fr}
 .contact .links{grid-template-columns:1fr 1fr}
}
@media print{nav,.lb{display:none}.reveal{opacity:1;transform:none}}
"""

JS = r"""
const nav=document.querySelector('nav');
const solid=()=>nav.classList.toggle('solid',scrollY>window.innerHeight*0.6||!nav.classList.contains('onhero'));
addEventListener('scroll',solid,{passive:true});solid();
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
const lb=document.querySelector('.lb');
if(lb){const li=lb.querySelector('img');
document.querySelectorAll('.gallery figure').forEach(f=>f.addEventListener('click',()=>{li.src=f.querySelector('img').src;li.alt=f.querySelector('img').alt;lb.classList.add('on')}));
lb.addEventListener('click',()=>lb.classList.remove('on'));
addEventListener('keydown',e=>{if(e.key==='Escape')lb.classList.remove('on')});}
"""


import hashlib
CSS_VER = hashlib.md5(CSS.encode()).hexdigest()[:8]


def head(title, desc, root, og_img):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="An architecture and landscape design portfolio website with a full-bleed hero render, a grid of project cards, project case-study pages with image galleries and drawings, an experience timeline and contact links. Serif type on warm off-white with a deep teal accent.">
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{root}img/{og_img}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Crimson+Pro:ital,wght@0,300;0,400;0,500;1,400&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}style.css?v={CSS_VER}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' fill='%231f6f6b'/><text x='16' y='22' font-family='Georgia' font-size='16' fill='white' text-anchor='middle'>KH</text></svg>">
</head><body>"""


def nav(root, onhero=True):
    return f"""<nav class="{'onhero' if onhero else ''}"><div class="wrap">
<a class="brand" href="{root}index.html">Kodi Husbands</a>
<ul><li><a href="{root}index.html#work">Work</a></li><li class="hide-sm"><a href="{root}index.html#experience">Experience</a></li>
<li class="hide-sm"><a href="{root}index.html#research">Research</a></li><li><a href="{root}index.html#contact">Contact</a></li></ul>
</div></nav>"""


def contact(root):
    s = SITE
    return f"""<section class="contact" id="contact"><div class="wrap">
<div class="label">Contact</div><div class="rule"></div>
<h2>Open to design, BIM coordination<br>and green building roles.</h2>
<div class="links">
<div><div class="label">Email</div><a href="mailto:{s['email']}">{s['email']}</a></div>
<div><div class="label">LinkedIn</div><a href="{s['linkedin']}" target="_blank" rel="noopener">Kodi Husbands</a></div>
<div><div class="label">Writing</div><a href="{s['medium']}" target="_blank" rel="noopener">The Chattel Studio</a></div>
<div><div class="label">Instagram</div><a href="{s['instagram']}" target="_blank" rel="noopener">@the.chattel</a></div>
<div><div class="label">Portfolio</div><a href="{root}Kodi-Husbands-Portfolio.pdf" download>Download PDF</a></div>
<div><div class="label">CV</div><a href="{root}Kodi-Husbands-CV.pdf" download>Download PDF</a></div>
</div></div></section>
<footer><div class="wrap">© 2026 Kodi Husbands · {s['location']}</div></footer>"""


def tail(lightbox=False):
    lb = '<div class="lb" role="dialog" aria-label="Image viewer"><img alt=""></div>' if lightbox else ""
    return f"{lb}<script>{JS}</script></body></html>"


def card(p, feature=False):
    cls = "card reveal feature" if feature else "card reveal"
    img = p["card"]
    txt = (f'<div class="txt"><div><h3>{E(p["title"])}</h3><div class="label">{E(p["kicker"])}</div></div><p>{E(p["summary"])}</p></div>'
           if feature else f'<h3>{E(p["title"])}</h3><div class="label">{E(p["kicker"])}</div><p>{E(p["summary"])}</p>')
    return f'<a class="{cls}" href="work/{p["slug"]}.html"><div class="ph"><img src="img/{img}" alt="{E(p["title"])}" loading="lazy"></div>{txt}</a>'


def index():
    s = SITE
    cards = card(PROJECTS[0], True) + "".join(card(p) for p in PROJECTS[1:])
    writing_cards = "".join(
        f'<a class="card reveal" href="writing/{a["slug"]}.html"><div class="ph"><img src="img/writing/{a["cover"]}" alt="" loading="lazy"></div>'
        f'<h3>{E(a["title"])}</h3><div class="label">{E(a["date"])}</div><p>{E(a["excerpt"])}…</p></a>' for a in ARTICLES)
    body = f"""{nav('')}
<header class="hero"><img src="img/glass-hero.jpg" alt="The Glass House at sunset">
<div class="wrap"><h1>Kodi<br>Husbands</h1><p>{E(s['role'])}</p></div>
<span class="credit">The Glass House, visualization study, 2022</span></header>

<section id="about"><div class="wrap intro reveal">
<div><div class="label">About</div><div class="rule"></div><h2>Design that holds up on site.</h2></div>
<div><p>I'm a designer from Barbados with a background in architecture, landscape design and construction. At Icon Construction I coordinate design information between consultants, project managers and site teams across ten or more luxury residential projects at a time. Before that I spent two years at Talma Mill Studios producing landscape plans, construction drawings and client visuals.</p>
<p>I care about sustainable, climate-responsive building and about Caribbean heritage. I trained in historic centre management at the Havana Master Plan Office, and I am completing my LEED accreditation.</p>
<div class="facts"><div><b>50+</b><span>projects worked on across design, landscape and construction</span></div><div><b>10+</b><span>residential projects coordinated at once</span></div><div><b>30+</b><span>client CGIs and presentations</span></div></div>
</div></div></section>

<section id="work" style="padding-top:0"><div class="wrap">
<div class="sec-head reveal"><div><div class="label">Selected work</div><div class="rule"></div><h2>Projects, 2022 to 2026</h2></div>
<a class="btn" href="Kodi-Husbands-Portfolio.pdf" download>Download portfolio (PDF)</a></div>
<div class="grid">{cards}</div></div></section>

<section class="exp" id="experience"><div class="wrap">
<div class="sec-head reveal"><div><div class="label">Experience</div><div class="rule"></div><h2>Where I've worked</h2></div>
<a class="btn" href="Kodi-Husbands-CV.pdf" download>Download CV (PDF)</a></div>
<div class="jobs reveal">
<div class="job"><div class="label">Apr 2025 to present</div><div><h3>Design Coordinator, Icon Construction Inc.</h3><ul>
<li>Coordinate drawings, specifications and revisions between consultants, project managers and site teams across 10+ concurrent luxury residential projects.</li>
<li>Conduct drone surveys and build photogrammetric models that support the quantity surveying team.</li>
<li>Catch discrepancies before site work by checking land surveys against consultants' plans with 3D scans and CAD overlays.</li>
<li>Built an automated drawing transmittal workflow and wrote the design team's structure and QA framework.</li></ul></div></div>
<div class="job"><div class="label">Feb 2023 to Apr 2025</div><div><h3>Landscape Architectural Technician, Talma Mill Studios</h3><ul>
<li>Produced 50+ landscape and hardscape plans with construction drawings, and 30+ CGIs for client pitches.</li>
<li>Processed topographical data to inform feasibility and design.</li></ul></div></div>
<div class="job"><div class="label">2022</div><div><h3>Architectural Technician (Intern), Vicki Telford Architects</h3><ul>
<li>Drafted 15+ residential and commercial plans, and supported surveys for the Harrison's Cave Eco-Adventure Park redevelopment.</li></ul></div></div>
</div>
<div class="skills reveal">
<div><h4>BIM and drafting</h4><p>Revit, AutoCAD, ArchiCAD, DataCAD, BIM 360</p></div>
<div><h4>Visualization</h4><p>D5 Render, Twinmotion, Enscape, Adobe Photoshop and InDesign</p></div>
<div><h4>Reality capture</h4><p>Drone surveying, photogrammetry, Matterport, Polycam</p></div>
<div><h4>Credentials</h4><p>Associate of Science in Architecture, Barbados Community College · BSc Management Studies, UWI · Historic Center Management, Havana, 2024 · LEED accreditation in progress</p></div>
</div></div></section>

<section id="research"><div class="wrap research reveal">
<figure><img src="img/havana.jpg" alt="Havana skyline at sunset" loading="lazy"><figcaption>Havana skyline at sunset. Photo: Kevin Wenning</figcaption></figure>
<div><div class="label">Research and writing</div><div class="rule"></div>
<h2 style="font-weight:400;font-size:38px;line-height:1.15">Exploring Cuban Architecture: A Journey Through Time</h2>
<p style="margin-top:16px">Written after my training at the Havana Master Plan Office, the article traces Cuban architecture from colonial influences to contemporary practice. It looks at how political and economic change shaped the city, and at emerging sustainable approaches. Through The Chattel I keep exploring Caribbean architectural heritage and how traditional principles apply today.</p>
<div class="btns"><a class="btn" href="{s['article']}" target="_blank" rel="noopener">Read the article</a>
<a class="btn ghost" href="{s['medium']}" target="_blank" rel="noopener">View more articles <span aria-hidden="true">&rarr;</span></a></div></div>
</div></section>
{contact('')}"""
    return head(f"{s['name']} · Portfolio", "Portfolio of Kodi Husbands, design coordinator, BIM, and landscape and architectural design and visualization, Barbados.", "", "glass-hero.jpg") + body + tail()


def project(i, p):
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    meta = "".join(f"<dt>{E(k)}</dt><dd>{E(v)}</dd>" for k, v in p["meta"])
    intro = "".join(f"<p>{E(t)}</p>" for t in p["intro"])
    blocks = ""
    for sec in p["sections"]:
        figs = "".join(
            f'<figure class="{c}"><img src="../img/{f}" alt="{E(cap)}" loading="lazy"><figcaption>{E(cap)}</figcaption></figure>'
            for f, cap, c in sec["images"])
        txt = f"<p>{E(sec['text'])}</p>" if sec["text"] else ""
        blocks += f'<div class="block reveal"><div class="wrap"><h2>{E(sec["heading"])}</h2>{txt}<div class="gallery">{figs}</div></div></div>'
    note = f'<div class="wrap note">{E(p["note"])}</div>' if p.get("note") else ""
    body = f"""{nav('../')}
<header class="p-hero"><img src="../img/{p['cover']}" alt="{E(p['title'])}">
<div class="wrap"><h1>{E(p['title'])}</h1><div class="label">{E(p['kicker'])}</div></div></header>
<div class="wrap p-intro reveal"><dl class="meta">{meta}</dl><div class="body">{intro}</div></div>
{blocks}{note}
<div class="wrap"><div class="next"><a href="../index.html#work"><span class="label">Back</span>All work</a>
<a href="{nxt['slug']}.html" style="text-align:right"><span class="label">Next project</span>{E(nxt['title'])}</a></div></div>
{contact('../')}"""
    return head(f"{p['title']} · Kodi Husbands", p["summary"], "../", p["cover"]) + body + tail(True)


def article(i, a):
    nxt = ARTICLES[(i + 1) % len(ARTICLES)]
    tags = " · ".join(E(t) for t in a["tags"])
    body = f"""{nav('../')}
<header class="p-hero art"><img src="../img/writing/{a['cover']}" alt="">
<div class="wrap"><h1>{E(a['title'])}</h1><div class="label">By Kodi Husbands · {E(a['date'])}</div></div></header>
<article class="wrap prose reveal">{a['html']}
<p class="orig">First published on <a href="{a['url']}" target="_blank" rel="noopener">Medium</a>. Topics: {tags}.</p></article>
<div class="wrap"><div class="next"><a href="../index.html#writing"><span class="label">Back</span>All writing</a>
<a href="{nxt['slug']}.html" style="text-align:right"><span class="label">Next article</span>{E(nxt['title'])}</a></div></div>
{contact('../')}"""
    h = head(f"{a['title']} · Kodi Husbands", a["excerpt"], "../", "writing/" + a["cover"])
    h = h.replace("</head>", f'<link rel="canonical" href="{a["url"]}"></head>')
    return h + body + tail()


def main():
    (OUT / "work").mkdir(parents=True, exist_ok=True)
    (OUT / "style.css").write_text(CSS)
    (OUT / "index.html").write_text(index())
    for i, p in enumerate(PROJECTS):
        (OUT / "work" / f"{p['slug']}.html").write_text(project(i, p))

    (OUT / ".nojekyll").write_text("")
    (OUT / "README.md").write_text("# Kodi Husbands · Portfolio\n\nStatic site served by GitHub Pages. Edit `build.py` and run `python3 build.py` to regenerate the pages, then `python3 print.py` to regenerate the portfolio and CV PDFs.\n")
    missing = [f for p in PROJECTS for f in [p["cover"], p["card"]] + [x[0] for s in p["sections"] for x in s["images"]]
               if not (OUT / "img" / f).exists()]
    print("missing:", missing)


if __name__ == "__main__":
    main()
