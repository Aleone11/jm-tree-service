"""Builds the service pages of the still-photo version (still/<service>/index.html)
and refreshes the menu on still/index.html.

Run from the repository root:  python3 tools/build_still_pages.py
The shared look (fonts, colours, header, footer, buttons) is copied from
still/index.html, so change it there first and run this again.
"""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent / "still"
home = (ROOT / "index.html").read_text()

PAGES = [
    ("tree-work", "Tree work"),
    ("land-clearing", "Land clearing"),
    ("excavation-hydroseeding", "Excavation"),
    ("storm-damage", "Storm 24/7"),
    ("ice-dams", "Ice dams"),
    ("property-maintenance", "Property care"),
]


def nav(prefix, est):
    links = "".join(f'<a href="{prefix}{slug}/index.html">{html.escape(label)}</a>' for slug, label in PAGES)
    return f'<nav aria-label="Main">{links}</nav>'


# 1. Home page menu and "learn more" links
home = re.sub(r'<nav aria-label="Main">.*?</nav>', nav("", "#estimate"), home, count=1)
for slug, label in [("tree-work", "Tree work"), ("property-maintenance", "Property maintenance")]:
    pat = f"<h3>{label}</h3>"
    if pat in home and f'href="{slug}/index.html" class="more"' not in home:
        i = home.index(pat)
        j = home.index("</div></article>", i)
        home = home[:j] + f'<a href="{slug}/index.html" class="more">More about {label.lower()}</a>' + home[j:]
if ".svc .more{" not in home:
    home = home.replace(".svc .note{", ".svc .more{display:inline-block;margin-top:16px;color:#8fdcb4;font-weight:600}.svc .more::after{content:' \\2192'}\n.svc .note{", 1)
for slug, anchor_text in [("ice-dams", "Sign up for seasonal roof clearing</a>"), ("storm-damage", '<a class="num" href="tel:+13159827117">315.982.7117</a>\n  </div>')]:
    if f'href="{slug}/index.html"' not in home and anchor_text in home:
        link = f'<p><a href="{slug}/index.html" style="font-weight:600">More about {"ice dam removal" if slug=="ice-dams" else "storm response"} &#8594;</a></p>'
        if slug == "ice-dams":
            home = home.replace('Sign up for seasonal roof clearing</a><a class="btn ghost" href="tel:+13159827117">Call now</a></div>',
                                'Sign up for seasonal roof clearing</a><a class="btn ghost" href="tel:+13159827117">Call now</a></div>\n    ' + link, 1)
        else:
            home = home.replace(anchor_text, '<a class="num" href="tel:+13159827117">315.982.7117</a>\n    ' + link.replace('style="font-weight:600"', 'style="font-weight:600;color:#8fdcb4"') + '\n  </div>', 1)
(ROOT / "index.html").write_text(home)


# 2. Shared pieces for the service pages
def between(text, start, end, include_end=True):
    i = text.index(start)
    j = text.index(end, i) + (len(end) if include_end else 0)
    return text[i:j]

head_css = between(home, '<link rel="preconnect"', "</style>")
header = between(home, "<style>\nheader{", "</div></header>")
hero_css = between(home, "<style>\n.hero{", "</style>")
ba_css = between(home, "<style>\n.ba{", "</style>")
footer = between(home, "<style>\nfooter{", "Free estimate</a></div>")

page_header = re.sub(r'<nav aria-label="Main">.*?</nav>', nav("../", "../index.html#estimate"), header, count=1)
page_header = page_header.replace('href="#top"', 'href="../index.html"').replace('src="img/', 'src="../img/')
page_footer = footer.replace('src="img/', 'src="../img/').replace('href="#estimate"', 'href="../index.html#estimate"')

PAGE_CSS = """<style>
.lead{font-size:19px;max-width:44em;color:var(--mute);margin:0}
.items{display:grid;grid-template-columns:repeat(var(--c,3),minmax(0,1fr));gap:20px;margin-top:32px}
.items div{min-height:100%}
.items div{position:relative;background:#12382a;color:#d9e2dc;border-radius:14px;padding:26px 24px 24px 24px;box-shadow:0 10px 24px #0002;transition:transform .25s,box-shadow .25s}
.items div::before,.items div::after{content:"";position:absolute;width:18px;height:18px;border:3px solid #c98a3b;transition:all .3s}
.items div::before{left:12px;top:12px;border-right:0;border-bottom:0}.items div::after{right:12px;bottom:12px;border-left:0;border-top:0}
.items div:hover{transform:translateY(-4px);box-shadow:0 16px 32px #0003}.items div:hover::before{left:8px;top:8px;width:26px;height:26px}.items div:hover::after{right:8px;bottom:8px;width:26px;height:26px}
.items h3{color:#e0b06a;margin:.25em 0 .35em}.items p{margin:0;color:#c6d3cb}
.items i{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:#c98a3b;color:#12382a;font:800 20px/1 Saira,sans-serif;font-style:normal;margin-left:14px}
.seasons{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:32px}
.seasons a{position:relative;min-height:340px;border-radius:16px;overflow:hidden;color:#fff;text-decoration:none;display:flex;flex-direction:column;justify-content:flex-end;padding:22px;box-shadow:0 12px 28px #0003;transition:transform .3s}
.seasons a img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .6s}
.seasons a::before{content:"";position:absolute;inset:0;background:linear-gradient(transparent 15%,#0b231af2 62%)}
.seasons a:hover{transform:translateY(-4px)}.seasons a:hover img{transform:scale(1.07)}
.seasons span,.seasons h3,.seasons p{position:relative}
.seasons span{align-self:flex-start;background:#c98a3b;color:#1c1306;font:800 15px/1 Saira,sans-serif;padding:7px 12px;border-radius:6px;outline:1.5px dashed #1c130680;outline-offset:-4px;transform:rotate(-3deg);margin-bottom:12px}
.seasons h3{color:#fff;font-size:24px}.seasons p{margin:0;color:#d9e2dc;font-size:15px}
@media(max-width:900px){.seasons{grid-template-columns:1fr 1fr}}@media(max-width:560px){.seasons{grid-template-columns:1fr}.seasons a{min-height:260px}}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px;margin-top:28px;counter-reset:s}
.steps div{counter-increment:s;padding-top:58px;position:relative}
.steps div::before{content:counter(s);position:absolute;top:0;left:0;width:44px;height:44px;border-radius:50%;background:var(--g);color:#fff;font:800 22px/44px Saira,sans-serif;text-align:center}
.steps h3{font-size:21px}.steps p{margin:0;color:var(--mute)}
.alt{background:light-dark(#ecebe4,#121a15)}
.photos{display:grid;grid-template-columns:repeat(var(--c,3),minmax(0,1fr));gap:20px;margin-top:32px}
@media(max-width:900px){.items,.photos{--c:2!important}}@media(max-width:560px){.items,.photos{--c:1!important}}
.callcard{background:var(--deep);color:#eef2ec;border-radius:14px;padding:clamp(24px,3vw,40px);display:grid;gap:16px;align-content:start}
.callcard h2{color:#fff;margin:0}.callcard .big{font:800 clamp(34px,4.5vw,52px)/1 Saira,sans-serif;color:#fff;text-decoration:none}
.callcard p{margin:0;color:#c6d3cb}
.photos figure{margin:0}.photos img,.photos video{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px;background:#000}
.photos figcaption{font-size:15px;color:var(--mute);margin-top:8px}
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center}
.split>.photos{grid-column:1/-1}
@media(max-width:860px){.split{grid-template-columns:1fr}}
.safety{background:#2a1d0c;color:#f6ead6;border-left:6px solid var(--amber);border-radius:8px;padding:20px 24px;margin-top:24px}
.safety h3{color:#f3c98a}.safety ul{margin:.4em 0 0;padding-left:20px}
.cta{background:var(--deep);color:#eef2ec;text-align:center}
.cta h2{color:#fff}.cta p{color:#c6d3cb;max-width:36em;margin:0 auto 22px}
.cta .row{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.crumb{font-size:15px;margin:0 0 6px}.crumb a{color:#8fdcb4}
</style>"""

SCRIPT = """<script>
{
const $=i=>document.getElementById(i);
const dark=()=>{const t=document.documentElement.dataset.theme;return t?t==='dark':matchMedia('(prefers-color-scheme: dark)').matches};
const setLogo=()=>{const l=$('logo');if(l)l.src=dark()?'../img/logo-light.png':'../img/logo.png'};
setLogo();matchMedia('(prefers-color-scheme: dark)').addEventListener('change',setLogo);
new MutationObserver(setLogo).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
const hd=document.querySelector('header');addEventListener('scroll',()=>hd.classList.toggle('small',scrollY>80),{passive:true});
const mb=$('mb');mb&&mb.addEventListener('click',()=>{const o=hd.classList.toggle('open');mb.setAttribute('aria-expanded',o)});
document.querySelectorAll('.ba input').forEach(r=>{const s=()=>r.parentElement.style.setProperty('--p',r.value+'%');r.addEventListener('input',s);s()});
$('yr')&&($('yr').textContent=new Date().getFullYear());
}
</script>"""


def items(rows):
    c = 3 if len(rows) % 3 == 0 else 4 if len(rows) % 4 == 0 else 2
    return f'<div class="items" style="--c:{c}">' + "".join(f"<div><i>{n}</i><h3>{t}</h3><p>{d}</p></div>" for n, (t, d) in enumerate(rows, 1)) + "</div>"


def steps(rows):
    return '<div class="steps">' + "".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in rows) + "</div>"


def photos(rows):
    out = []
    for src, cap in rows:
        if src.endswith(".mp4"):
            out.append(f'<figure><video src="../{src}" poster="../img/drop-poster.jpg" controls playsinline preload="none" aria-label="{cap}"></video><figcaption>{cap}</figcaption></figure>')
        else:
            out.append(f'<figure><img src="../img/{src}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>')
    c = 1 if len(out) == 1 else 3 if len(out) % 3 == 0 else 4 if len(out) % 4 == 0 else 2
    return f'<div class="photos" style="--c:{c}">' + "".join(out) + "</div>"


def slider(before, after, b_alt, a_alt, cap, sid):
    return (f'<figure style="margin:0"><div class="ba"><img src="../img/{before}" alt="Before: {b_alt}" loading="lazy">'
            f'<img class="after" src="../img/{after}" alt="After: {a_alt}" loading="lazy"><span class="bar"></span>'
            f'<b class="l">Before</b><b class="r">After</b><input type="range" id="{sid}" min="0" max="100" value="50" aria-label="Before and after slider, {cap}"></div>'
            f'<figcaption style="color:var(--mute);margin-top:10px">{cap}</figcaption></figure>')


def cta(title, text):
    return (f'<section class="band cta"><div class="wrap"><h2>{title}</h2><p>{text}</p><div class="row">'
            '<a class="btn go" href="../index.html#estimate">Get a free estimate</a>'
            '<a class="btn ghost" href="tel:+13159827117">Call 315.982.7117</a></div>'
            '<p style="margin-top:18px">Rome, NY and the surrounding area. Homes and businesses.</p></div></section>')


def hero(tag, title, intro, img, alt):
    tag_html = f'<span class="storm" style="pointer-events:none">{tag}</span>' if tag else ""
    return (f'<section class="hero" id="top"><div class="txt">'
            f'<p class="crumb"><a href="../index.html">Home</a> / {title}</p>{tag_html}'
            f'<h1>{title}<span>Rome, NY and the surrounding area</span></h1><p>{intro}</p>'
            '<div class="row"><a class="btn go" href="../index.html#estimate">Get a free estimate</a>'
            '<a class="btn ghost" href="tel:+13159827117">Call 315.982.7117</a></div></div>'
            f'<div class="vid"><img src="../img/{img}" alt="{alt}"></div></section>')


CONTENT = {
"tree-work": dict(
    title="Tree work", desc="Tree removal, technical removals over houses, trimming and pruning, stump grinding and land clearing in Rome, NY and the surrounding area.",
    search="Service page for tree removal, technical removals over houses, trimming, stump grinding and lot clearing, with job photos and a helmet-camera video.",
    hero=hero("", "Tree work", "High-risk, hazardous residential removals are what we do best. We climb it, rig it, cut it and clean it up, and if the ground needs work after, the same crew finishes the job.", "climb.jpg", "Looking down from high in a tree, with the climber's rope hardware and the tree's shadow on the lawn below"),
    body=f"""
<section class="band"><div class="wrap"><h2>What we do</h2><p class="lead">Residential and commercial tree work, done safely and cleaned up when we leave.</p>
{items([("Tree removal","Whole trees taken down, including large trees and trees in tight spots."),("Technical removals","Trees over houses, garages, fences and power lines, taken apart from the top and lowered piece by piece."),("Trimming and pruning","Dead, low or overhanging limbs removed to keep trees healthy and clear of your roof."),("Stump grinding","Stumps ground down so the spot can be seeded or planted."),("Hazardous trees","High-risk, leaning, cracked, dead or storm-damaged trees near homes, assessed and taken down safely."),("Land and lot clearing","Whole lots, lines and slopes cleared. <a href=\"../land-clearing/index.html\" style=\"color:#e0b06a\">See land clearing</a>")])}
</div></section>
<section class="band alt"><div class="wrap"><h2>How a technical removal works</h2><p class="lead">When a tree can't be dropped in one piece, it comes down in sections.</p>
{steps([("Look it over","We check the tree, what's under it and where each piece can land."),("Climb and rig","The climber ties in and sets ropes to control each cut."),("Piece it down","Sections are cut and lowered or dropped exactly where planned, clear of roofs, cars and fences."),("Clean up","Brush and wood are chipped or hauled, and the yard is raked clean.")])}
</div></section>
<section class="band"><div class="wrap split"><div><h2>Tight spaces, controlled drops</h2><p>Watch a pine top cut from the climber's helmet camera and dropped between the house and the truck.</p></div>
{photos([("drop.mp4","Helmet camera: a pine top dropped beside a house")])}</div>
{photos([("removal.jpg","Spruce removal in progress"),("cut.jpg","Cutting high in a spring pine"),("hug.jpg","Some of the trees we work on are big")])}
</div></section>
{cta("Have a tree that needs to come down?","Send us a few details and we'll come take a look.")}"""),

"ice-dams": dict(
    title="Ice dams and roof snow", desc="Ice dam removal by steam and roof snow clearing for homes and businesses in Rome, NY. Seasonal sign-up available.",
    search="Service page for ice dam steaming and roof snow clearing, explaining how ice dams cause leaks, with a before-and-after roof slider and winter job photos.",
    hero=hero("Booking now for winter", "Ice dams and roof snow", "We steam ice dams off with low-pressure steam that won't damage your shingles, and clear heavy snow off roofs before it turns into leaks.", "icedam.jpg", "Crew member steaming a large ice dam off a commercial roof, with the J&amp;M truck parked below"),
    body=f"""
<section class="band"><div class="wrap split"><div><h2>Why ice dams leak</h2>
<p>Heat escaping through the roof melts the snow on top. The water runs down to the cold edge of the roof, freezes again and builds a ridge of ice. More melt water gets trapped behind that ridge, backs up under the shingles and leaks into ceilings and walls.</p>
<p>Chipping or hammering at the ice can tear shingles and gutters. Steam melts it away instead.</p></div>
{photos([("blizzard.jpg","Steaming an ice dam off in a blizzard")])}</div></section>
<section class="band alt"><div class="wrap"><h2>What we do</h2>
{items([("Ice dam removal","Ice dams and icicles melted off with a commercial ice dam steamer."),("Roof snow clearing","Heavy snow cleared off roofs before the weight and the melt cause trouble."),("Homes and businesses","From a single-family home to a large commercial roof."),("Seasonal sign-up","Get on the list before the first big storm, so you're not waiting when the ice builds.")])}
</div></section>
<section class="band"><div class="wrap split">{slider("roof-before.jpg","roof-after.jpg","thick ice dam and icicles along a roof edge","roof edge cleared of most ice","Ice dam removal on a commercial building","ba1")}
<div><h2>Before and after</h2><p>Drag the slider to see the same roof before and after steaming.</p></div></div>
{photos([("roof-clear.jpg","Two feet of snow cleared from a roof"),("roof-strip.jpg","Roof cleared down to the shingles"),("onsite.jpg","On site for a commercial ice dam job")])}
</div></section>
{cta("Get on the winter list","Sign up for seasonal roof clearing, or call if the ice is already building.")}"""),

"land-clearing": dict(
    title="Land clearing", desc="Land and lot clearing in Rome, NY: overgrown lots, brush, slopes, view clearing and tree removal, finished with grading and hydroseeding.",
    search="Service page for land and lot clearing, explaining the clear, grade and seed process with a before-and-after lakefront slider and job photos.",
    hero=hero("", "Land clearing", "Overgrown lot, brush-choked slope or a view you can't see anymore? We clear it, haul it, grade it and finish it with a new lawn. One crew, start to finish.", "cleared.jpg", "Lakefront slope cleared of brush and undergrowth with the big trees kept"),
    body=f"""
<section class="band"><div class="wrap"><h2>What we clear</h2><p class="lead">Residential and commercial land, cleared the right way and left ready for whatever comes next.</p>
{items([("Lots and acreage","Overgrown land cleared for building, parking, gardens or a new lawn."),("Brush and undergrowth","Thick brush, saplings and invasive growth cut out and hauled away."),("View clearing","Lakefront and hillside views opened up while the trees worth keeping stay."),("Tree removal","Trees taken down as part of the clearing, including hazardous ones near the house."),("Stumps","Stumps ground down so the ground can be graded."),("The finish","Graded, topsoiled and hydroseeded, so the job ends with a lawn, not bare dirt.")])}
</div></section>
<section class="band alt"><div class="wrap"><h2>One crew, start to finish</h2><p class="lead">No hiring a tree company, then an excavator, then a landscaper. We do it all, so nothing falls through the cracks.</p>
{steps([("Clear","Brush, saplings and unwanted trees cut and hauled off."),("Remove","Hazardous trees taken down safely, stumps ground."),("Grade","The ground leveled and sloped so water runs where it should."),("Finish","Topsoil and hydroseed for a lawn that comes in thick.")])}
</div></section>
<section class="band"><div class="wrap split"><div><h2>Before and after</h2><p>A lakefront slope full of brush and leaf litter, cleared, graded and hydroseeded. Drag to compare.</p></div>
{slider("lawn-before.jpg","lawn-after.jpg","overgrown lakefront slope","cleared, graded and hydroseeded lakefront yard","Lakefront clearing, start to finish","ba3")}</div>
{photos([("cleared.jpg","Slope cleared, big trees kept"),("graded.jpg","Graded and ready for seed"),("hydroseed.jpg","Finished with hydroseed")])}
</div></section>
{cta("Land you want to use again?","Tell us what you've got and we'll come walk it with you.")}"""),

"excavation-hydroseeding": dict(
    title="Excavation and lawn restoration", desc="Excavation, drainage, grading, topsoil, hydroseeding and lawn restoration in Rome, NY and the surrounding area.",
    search="Service page for excavation, drainage, grading and hydroseeding, showing the dig-to-new-lawn process with a before-and-after yard slider and job photos.",
    hero=hero("", "Excavation and lawn restoration", "We dig it, drain it and grade it, then finish every job with topsoil and hydroseed. The lawn is the finishing touch, so your yard looks better than before we started.", "excavator.jpg", "Mini excavator digging a drainage trench beside a house while a crew member checks grade with a laser level"),
    body=f"""
<section class="band"><div class="wrap"><h2>What we do</h2>
{items([("Excavation","Digging for drains, trenches and site work with a mini excavator."),("Drainage","Drain lines and downspout piping set at the right slope to carry water away from your foundation."),("Grading","Yards leveled and sloped so water runs where it should."),("Topsoil","Fresh topsoil spread and graded for new lawn."),("Hydroseeding","Seed, mulch and fertilizer sprayed in one even layer, so new grass comes in thick and fast."),("Lawn restoration","Lawns brought back after drain work, construction or clearing.")])}
</div></section>
<section class="band alt"><div class="wrap"><h2>From trench to new lawn</h2>
{steps([("Dig","We excavate for the drain or regrade the area."),("Drain","Pipe is laid and checked for slope with a laser level."),("Grade and topsoil","The yard is backfilled, leveled and topped with fresh soil."),("Hydroseed","Seed, mulch and fertilizer go down together for an even new lawn.")])}
</div></section>
<section class="band"><div class="wrap split"><div><h2>Before and after</h2><p>An overgrown lakefront slope, cleared, graded and hydroseeded. Drag to compare.</p></div>
{slider("lawn-before.jpg","lawn-after.jpg","overgrown lakefront slope with bare trees and leaf litter","graded and hydroseeded lakefront yard","Lakefront clearing, grading and hydroseeding","ba2")}</div>
{photos([("trench.jpg","Drainage trench along a foundation"),("drain.jpg","Downspout piped into a new drain line"),("hydroseed.jpg","Fresh hydroseed on a lakefront yard"),("roadside.jpg","Roadside lawn repair with hydroseed")])}
</div></section>
{cta("Water where it shouldn't be?","Tell us what's going on and we'll come take a look.")}"""),

"property-maintenance": dict(
    title="Property maintenance", desc="Lawn mowing, hedge trimming, mulching, brush clearing, gutter and roof cleaning, and seasonal cleanups and snow services in Rome, NY.",
    search="Service page for year-round property maintenance: mowing, trimming, mulching, cleanups, gutter and roof cleaning, and winter snow services, organized by season.",
    hero=hero("", "Property maintenance", "One crew for the whole year: mowing and trimming in summer, cleanups in spring and fall, and snow and ice in winter.", "truck.jpg", "Black J&amp;M Tree Service &amp; Property Maintenance pickup truck"),
    body=f"""
<section class="band"><div class="wrap"><h2>What we do</h2>
{items([("Lawn mowing","Regular mowing to keep your yard sharp all season."),("Hedge and shrub trimming","Hedges and shrubs shaped and kept in check."),("Mulching","Fresh mulch for beds and around trees."),("Brush clearing","Overgrowth and brush cut back and hauled off."),("Gutter cleaning","Gutters cleared so water drains the way it should."),("House and roof cleaning","Exterior and roof cleaning to keep your property looking its best.")])}
</div></section>
<section class="band alt"><div class="wrap"><h2>Every season, one crew</h2>
<div class="seasons">
<a href="../index.html#estimate"><img src="../img/graded.jpg" alt="Freshly graded yard in spring" loading="lazy"><span>Spring</span><h3>Let us do the dirty work</h3><p>Spring cleanups, brush clearing, mulching, grading and hydroseeding.</p></a>
<a href="../index.html#estimate"><img src="../img/lakefront.jpg" alt="Lakefront yard in summer" loading="lazy"><span>Summer</span><h3>Keep it sharp</h3><p>Mowing, hedge and shrub trimming, pruning, gutter and house cleaning.</p></a>
<a href="../index.html#estimate"><img src="../img/roadside.jpg" alt="Roadside lawn repair" loading="lazy"><span>Fall</span><h3>Leaf it to us</h3><p>Fall cleanups, leaf removal and pruning before winter storms.</p></a>
<a href="../ice-dams/index.html"><img src="../img/blizzard.jpg" alt="Steaming an ice dam in a blizzard" loading="lazy"><span>Winter</span><h3>Snow and ice, handled</h3><p>Snow plowing, shoveling and salting, roof snow clearing and ice dam removal.</p></a>
</div>
<p style="margin-top:22px"><a href="../ice-dams/index.html" style="font-weight:600">More about ice dam removal &#8594;</a></p>
</div></section>
{cta("Want it handled all year?","Ask about seasonal service and we'll put together a plan for your property.")}"""),

"storm-damage": dict(
    title="Storm damage 24/7", desc="24/7 emergency storm damage response in Rome, NY: split trees, hanging limbs and trees on houses, cars and fences.",
    search="Emergency service page for storm-damaged trees, with a large call button, what to do while waiting, and storm photos.",
    hero=hero("24/7 emergency response", "Storm damage 24/7", "Split trunks, hanging limbs and trees on fences, cars or roofs don't wait for business hours. Call us anytime and we'll come make it safe, then clean it up.", "storm.jpg", "Storm-split tree with a broken limb hanging over a fence"),
    body=f"""
<section class="band"><div class="wrap split">
<div class="callcard"><h2>Call anytime, day or night</h2><a class="big" href="tel:+13159827117">315.982.7117</a><p>Tell us what fell, where it is and what it's on. We'll come make it safe, then clean it up.</p><div><a class="btn go" href="tel:+13159827117">Call now</a></div></div>
<div class="safety" style="margin-top:0"><h3>While you wait</h3><ul>
<li>Stay clear of hanging limbs and leaning trees. They can drop without warning.</li>
<li>If a tree is touching a power line, keep everyone away and call your utility company or 911 first.</li>
<li>Don't try to cut wood that's under tension or pinned. It can spring loose.</li>
<li>Take photos for your insurance company if it's safe to do so.</li></ul></div></div></section>
<section class="band alt"><div class="wrap"><h2>What we handle</h2>
{items([("Split and broken trees","Trees cracked or split by wind, ice or lightning."),("Hanging limbs","Broken limbs caught in the canopy, taken down safely."),("Trees on structures","Trees on houses, garages, fences and cars removed in sections."),("Cleanup","Wood and brush cleared so you can get back to normal.")])}
</div></section>
{cta("Storm damage right now?","Call 315.982.7117. We answer 24/7.")}"""),
}

for slug, label in PAGES:
    c = CONTENT[slug]
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['title']} | J&amp;M Tree Service</title>
<meta name="claude:search" content="{c['search']}">
<meta name="description" content="{c['desc']}">
{head_css}
</head>
<body>

{page_header.replace(f'href="../{slug}/index.html"', f'href="../{slug}/index.html" aria-current="page"', 1)}

{hero_css}
{ba_css}
{PAGE_CSS}
{c['hero']}
{c['body']}

{page_footer}

{SCRIPT}
</body>
</html>
"""
    d = ROOT / slug
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(doc)
    print("wrote", d / "index.html")
