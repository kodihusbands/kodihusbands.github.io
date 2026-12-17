"""Builds the downloadable PDFs (portfolio and CV) from the same data as the site.

Run: python3 print.py   (needs google-chrome; writes Kodi-Husbands-Portfolio.pdf and Kodi-Husbands-CV.pdf)
"""
import html, pathlib, subprocess, tempfile
from build import PROJECTS, SITE

ROOT = pathlib.Path(__file__).resolve().parent
IMG = (ROOT / "img").as_uri() + "/"
E = html.escape
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Crimson+Pro:ital,wght@0,300;0,400;0,500;1,400'
         '&family=Inter:wght@400;500&display=swap" rel="stylesheet">')

BASE = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Crimson Pro',Georgia,serif;color:#1d1f1e;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.label{font-family:Inter,sans-serif;font-size:7.5pt;letter-spacing:.16em;text-transform:uppercase;color:#6b6f6c}
.rule{height:1px;background:#1f6f6b;width:40px;margin:12px 0 16px}
a{color:inherit;text-decoration:none}
"""

PORTFOLIO_CSS = BASE + """
@page{size:297mm 210mm;margin:0}
.page{width:297mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;background:#f7f5f0}
.page:last-child{page-break-after:auto}
.folio{position:absolute;left:16mm;right:16mm;bottom:8mm;display:flex;justify-content:space-between}
.cover img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.cover .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.2),rgba(0,0,0,0) 40%,rgba(0,0,0,.6))}
.cover .t{position:absolute;left:18mm;bottom:20mm;color:#fff}
.cover h1{font-weight:400;font-size:64pt;line-height:.92}
.cover p{font-family:Inter,sans-serif;font-size:9pt;letter-spacing:.16em;text-transform:uppercase;margin-top:14px;opacity:.9}
.cover .yr{position:absolute;right:18mm;bottom:20mm;color:#fff;font-family:Inter,sans-serif;font-size:9pt;letter-spacing:.16em;text-transform:uppercase}
.about{display:grid;grid-template-columns:1fr 1.5fr;gap:18mm;padding:22mm 18mm}
.about h2{font-weight:400;font-size:30pt;line-height:1.08}
.about p{font-size:12.5pt;line-height:1.5}.about p+p{margin-top:.8em}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:8mm;margin-top:10mm;padding-top:6mm;border-top:1px solid #dcd8cf}
.facts b{display:block;font-weight:400;font-size:20pt;color:#1f6f6b}.facts span{font-size:10.5pt;color:#6b6f6c}
.toc{margin-top:10mm;columns:2;column-gap:10mm}
.toc div{display:flex;gap:4mm;font-size:12pt;padding:1.6mm 0;border-bottom:1px solid #dcd8cf;break-inside:avoid}
.toc span{font-family:Inter,sans-serif;font-size:8pt;color:#1f6f6b;padding-top:1mm;width:7mm}
.opener{display:grid;grid-template-columns:1fr 1.45fr}
.opener .txt{padding:20mm 14mm 20mm 18mm;display:flex;flex-direction:column}
.opener .num{font-family:Inter,sans-serif;font-size:8pt;color:#1f6f6b;letter-spacing:.16em}
.opener h2{font-weight:400;font-size:28pt;line-height:1.05;margin-top:6mm}
.opener .intro p{font-size:11pt;line-height:1.45}.opener .intro p+p{margin-top:.6em}
.opener dl{margin-top:auto;padding-top:6mm;display:grid;grid-template-columns:22mm 1fr;gap:1.6mm 4mm;border-top:1px solid #dcd8cf}
.opener dt{font-family:Inter,sans-serif;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:#1f6f6b;padding-top:.8mm}
.opener dd{font-size:10pt;line-height:1.3}
.opener .pic{height:210mm}.opener .pic img{width:100%;height:100%;object-fit:cover}
.opener .note{font-family:Inter,sans-serif;font-size:7pt;color:#6b6f6c;margin-top:4mm}
.imgs{position:absolute;left:16mm;right:16mm;top:16mm;bottom:22mm;display:grid;gap:8mm}
.imgs.two{grid-template-columns:1fr 1fr}
.imgs figure{display:flex;flex-direction:column;min-height:0}
.imgs .box{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}
.imgs .box.plan{background:#fff;border:1px solid #dcd8cf;padding:5mm}
.imgs img{max-width:100%;max-height:100%;object-fit:contain}
.imgs figcaption{font-family:Inter,sans-serif;font-size:7.5pt;color:#6b6f6c;margin-top:3mm}
.sechead{position:absolute;left:16mm;top:7mm;font-family:Inter,sans-serif;font-size:7.5pt;letter-spacing:.16em;text-transform:uppercase;color:#1f6f6b}
.rows{position:absolute;left:16mm;right:16mm;top:15mm;bottom:20mm;display:flex;flex-direction:column;justify-content:center;gap:5mm}
.rows .row{display:flex;justify-content:center;gap:5mm}
.rows figcaption{font-family:Inter,sans-serif;font-size:7pt;color:#6b6f6c;margin-top:1.5mm;height:4.5mm;overflow:hidden}
.back{background:#18302e;color:#eef3f2;padding:26mm 18mm}
.back h2{font-weight:400;font-size:40pt;line-height:1.02}
.back .rule{background:#8fc2bc}
.back .links{display:grid;grid-template-columns:repeat(2,auto);justify-content:start;gap:7mm 20mm;margin-top:16mm}
.back .label{color:#9fb7b4}.back .links a{font-size:15pt;border-bottom:1px solid rgba(255,255,255,.25)}
"""


def folio(left, right):
    return f'<div class="folio"><span class="label">{E(left)}</span><span class="label">{E(right)}</span></div>'


# Hand-tuned page layouts for the PDF: each page is a list of rows, each row a list of images.
PRINT_LAYOUT = {
    "private-residence": [
        [["res-aerial.jpg", "res-living.jpg"], ["res-clay-aerial.jpg", "res-clay-living.jpg"]],
        [["res-stair.jpg", "res-plans.jpg"]],
        [["res-massing.jpg", "res-concept-ground.jpg"], ["res-concept-upper.jpg", "res-roofdeck.jpg"]],
    ],
    "bridgetown-alley": [
        [["alley-axo.jpg", "alley-map.jpg"], ["alley-elev.jpg"], ["alley-hero.jpg"]],
    ],
}
PRINT_SKIP = {"yard-studio-front.jpg"}
PRINT_COVER = {"private-residence": "res-day.jpg"}


def rows_page(p, n, rows):
    from PIL import Image
    caps = {f: (c, "plan" in cls) for sec in p["sections"] for f, c, cls in sec["images"]}
    W, H, gap, caph = 265.0, 166.0, 5.0, 6.0  # mm
    nat = []
    for row in rows:
        ar = [Image.open(ROOT / "img" / f).size for f in row]
        ar = [w / h for w, h in ar]
        nat.append((W - gap * (len(row) - 1)) / sum(ar))
    avail = H - gap * (len(rows) - 1) - caph * len(rows)
    k = min(1.0, avail / sum(nat))
    html_rows = ""
    for row, h in zip(rows, nat):
        h *= k
        figs = ""
        for f in row:
            w, hh = Image.open(ROOT / "img" / f).size
            cap, plan = caps.get(f, ("", False))
            figs += (f'<figure style="width:{h * w / hh:.1f}mm"><img src="{IMG}{f}" style="width:100%;height:{h:.1f}mm;object-fit:cover" alt="">'
                     f'<figcaption>{E(cap)}</figcaption></figure>')
        html_rows += f'<div class="row">{figs}</div>'
    return (f'<div class="page"><div class="sechead">{E(p["title"])}</div><div class="rows">{html_rows}</div>'
            f'{folio(p["title"], f"{n:02d}")}</div>')


def image_pages(p, n):
    if p["slug"] in PRINT_LAYOUT:
        return [rows_page(p, n, rows) for rows in PRINT_LAYOUT[p["slug"]]]
    """Wide images get a page each; other images are paired two to a page."""
    pages, pending = [], []
    for sec in p["sections"]:
        for f, cap, cls in sec["images"]:
            if f in PRINT_SKIP:
                continue
            item = (f, cap, "plan" in cls, sec["heading"])
            if "wide" in cls:
                pages.append([item])
            else:
                pending.append(item)
                if len(pending) == 2:
                    pages.append(pending)
                    pending = []
    if pending:
        pages.append(pending)
    out = []
    for group in pages:
        figs = "".join(
            f'<figure><div class="box{" plan" if plan else ""}"><img src="{IMG}{f}" alt=""></div>'
            f'<figcaption>{E(cap)}</figcaption></figure>' for f, cap, plan, _ in group)
        out.append(f'<div class="page"><div class="sechead">{E(group[0][3])}</div>'
                   f'<div class="imgs{" two" if len(group) == 2 else ""}">{figs}</div>'
                   f'{folio(p["title"], f"{n:02d}")}</div>')
    return out


def portfolio():
    s = SITE
    toc = "".join(f'<div><span>{i:02d}</span>{E(p["title"])}</div>' for i, p in enumerate(PROJECTS, 1))
    pages = [f"""<div class="page cover"><img src="{IMG}glass-hero.jpg" alt=""><div class="shade"></div>
<div class="t"><h1>Kodi<br>Husbands</h1><p>{E(s['role'])}</p></div><div class="yr">Portfolio 2026</div></div>""",
             f"""<div class="page"><div class="about">
<div><div class="label">About</div><div class="rule"></div><h2>Design that holds up on site.</h2>
<div class="toc">{toc}</div></div>
<div><p>I'm a designer from Barbados with a background in architecture, landscape design and construction. At Icon Construction I coordinate design information between consultants, project managers and site teams across ten or more luxury residential projects at a time. Before that I spent two years at Talma Mill Studios producing landscape plans, construction drawings and client visuals.</p>
<p>I care about sustainable, climate-responsive building and about Caribbean heritage. I trained in historic centre management at the Havana Master Plan Office, and I am completing my LEED accreditation.</p>
<div class="facts"><div><b>50+</b><span>projects worked on across design, landscape and construction</span></div><div><b>10+</b><span>residential projects coordinated at once</span></div><div><b>30+</b><span>client CGIs and presentations</span></div></div>
</div></div>{folio(s['name'], 'kodihusbands.github.io')}</div>"""]
    for n, p in enumerate(PROJECTS, 1):
        meta = "".join(f"<dt>{E(k)}</dt><dd>{E(v)}</dd>" for k, v in p["meta"])
        intro = "".join(f"<p>{E(t)}</p>" for t in p["intro"])
        note = f'<div class="note">{E(p["note"])}</div>' if p.get("note") else ""
        pages.append(f"""<div class="page opener"><div class="txt"><div class="num">{n:02d}</div>
<h2>{E(p['title'])}</h2><div class="label" style="margin-top:3mm">{E(p['kicker'])}</div><div class="rule"></div>
<div class="intro">{intro}</div>{note}<dl>{meta}</dl></div>
<div class="pic"><img src="{IMG}{PRINT_COVER.get(p['slug'], p['cover'])}" alt=""></div></div>""")
        pages += image_pages(p, n)
    pages.append(f"""<div class="page back"><div class="label">Contact</div><div class="rule"></div>
<h2>Open to design, BIM coordination<br>and green building roles.</h2>
<div class="links">
<div><div class="label">Email</div><a href="mailto:{s['email']}">{s['email']}</a></div>
<div><div class="label">Website</div><a href="https://kodihusbands.github.io">kodihusbands.github.io</a></div>
<div><div class="label">LinkedIn</div><a href="{s['linkedin']}">Kodi Husbands</a></div>
<div><div class="label">Writing</div><a href="{s['medium']}">The Chattel Studio on Medium</a></div>
</div>{folio(s['location'], '© 2026 Kodi Husbands')}</div>""")
    return f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{PORTFOLIO_CSS}</style></head><body>{"".join(pages)}</body></html>'


CV_CSS = BASE + """
@page{size:A4;margin:11mm 15mm}
body{font-size:9.7pt;line-height:1.32}
h1{font-weight:400;font-size:28pt;line-height:1}
.role{font-family:Inter,sans-serif;font-size:7.8pt;letter-spacing:.14em;text-transform:uppercase;color:#1f6f6b;margin-top:5px}
.contact{font-family:Inter,sans-serif;font-size:8pt;color:#6b6f6c;margin-top:7px}
.contact a{color:#1f6f6b}
h2{font-family:Inter,sans-serif;font-weight:500;font-size:7.8pt;letter-spacing:.16em;text-transform:uppercase;color:#1f6f6b;
   margin:9px 0 4px;padding-top:6px;border-top:1px solid #dcd8cf}
.job{margin-top:4px}.job h3{font-weight:500;font-size:11pt}
.job .when{font-family:Inter,sans-serif;font-size:7.6pt;color:#6b6f6c;letter-spacing:.04em}
ul{padding-left:1.1em;margin-top:2px}li{margin:1px 0}
"""

CV_BODY = """
<h2>Profile</h2>
<p>Design Coordinator with a background in architectural and landscape design, BIM documentation and 3D visualization. I coordinate design information on the construction side at Icon Construction Inc., after two years producing landscape plans and client CGIs at Talma Mill Studios. I am pursuing LEED accreditation and bring a community-first, sustainability-led approach shaped by training at the Havana Master Plan Office.</p>
<h2>Experience</h2>
<div class="job"><h3>Design Coordinator, Icon Construction Inc., Barbados</h3><div class="when">April 2025 to present</div><ul>
<li>Coordinate drawings, specifications and revisions between consultants, project managers and site teams across 10+ concurrent luxury residential projects.</li>
<li>Conduct drone surveys and build photogrammetric models that support the quantity surveying team's estimates and valuations.</li>
<li>Catch discrepancies before site work: verify recorded land surveys against consultants' plans using 3D scans, and overlay certified land surveys on external CAD site plans to prevent boundary and building-line encroachment.</li>
<li>Flag unpriced scope in client markups before it reaches pricing and valuation.</li>
<li>Built an automated drawing transmittal workflow and authored the design team's structure and QA framework, with reusable templates (client design brief, phase gate sign-off).</li>
<li>Issue drawing sets of up to 36 sheets, manage finish and hardware schedules, and lead client walkthroughs and handovers, including an owner's manual now used as Icon's handover template.</li></ul></div>
<div class="job"><h3>Landscape Architectural Technician, Talma Mill Studios, Oistins, Barbados</h3><div class="when">February 2023 to April 2025</div><ul>
<li>Produced 50+ landscape and hardscape design plans with detailed construction drawings.</li>
<li>Developed 30+ high-quality CGIs and presentations used in client pitches.</li>
<li>Processed and analyzed topographical data to inform project feasibility and design.</li></ul></div>
<div class="job"><h3>Surveyor (Temporary), Ministry of Housing, Lands and Maintenance, Barbados</h3><div class="when">September to October 2022</div><ul>
<li>Conducted housing stock surveys across Barbados, contributing to national housing insights.</li></ul></div>
<div class="job"><h3>Architectural Technician (Intern), Vicki Telford Architects Inc., St. Michael, Barbados</h3><div class="when">April to August 2022</div><ul>
<li>Drafted 15+ plans for residential and commercial projects in DataCAD and ArchiCAD, and designed a standardized office template that improved drafting efficiency.</li>
<li>Supported on-site measurements and surveys, including the Harrison's Cave Eco-Adventure Park redevelopment.</li></ul></div>
<div class="job"><h3>General Assistant, Harmony Hall Ltd.</h3><div class="when">May 2019 to March 2020</div><ul>
<li>Managed storeroom inventory and kept the construction site organized; contributed to ceiling and flooring carpentry.</li></ul></div>
<h2>Education and certifications</h2><ul>
<li>LEED accreditation, in progress</li>
<li>Certificate in Historic Center Management, Havana Master Plan Office, Cuba, October 2024</li>
<li>RIBA CPD certificates in flat roofing and roofing risk management, 2024</li>
<li>BSc Management Studies (Special), University of the West Indies, Cave Hill, 2020 to 2023</li>
<li>Certificate in Project Management: Tools and Techniques, UWI Open Campus, 2020</li>
<li>Associate of Science, Architecture, Barbados Community College, 2017 to 2019</li></ul>
<h2>Skills</h2>
<p><b>BIM and drafting:</b> Revit, AutoCAD, ArchiCAD, DataCAD. <b>Visualization:</b> Twinmotion, Enscape, D5 Render, Adobe Suite. <b>Reality capture:</b> drone surveying, photogrammetry, Matterport, Polycam. <b>Automation and AI:</b> Claude (workflow automation, document drafting). <b>Office:</b> Microsoft and Google Office.</p>
<h2>Publication</h2>
<p>Author of <i>Exploring Cuban Architecture: A Journey Through Time</i> (Medium). References available on request.</p>
"""


def cv():
    s = SITE
    top = (f'<h1>{E(s["name"])}</h1><div class="role">Design Coordinator · BIM · Landscape and architectural design and visualization</div>'
           f'<div class="contact">{E(s["location"])} · <a href="mailto:{s["email"]}">{s["email"]}</a> · '
           f'<a href="https://kodihusbands.github.io">kodihusbands.github.io</a> · <a href="{s["linkedin"]}">LinkedIn</a></div>')
    return f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CV_CSS}</style></head><body>{top}{CV_BODY}</body></html>'


def render(html_text, out):
    with tempfile.TemporaryDirectory() as d:
        src = pathlib.Path(d) / "doc.html"
        src.write_text(html_text)
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        "--virtual-time-budget=15000", "--allow-file-access-from-files",
                        f"--print-to-pdf={out}", src.as_uri()], check=True, capture_output=True)
    print("wrote", out)


if __name__ == "__main__":
    render(portfolio(), ROOT / "Kodi-Husbands-Portfolio.pdf")
    render(cv(), ROOT / "Kodi-Husbands-CV.pdf")
