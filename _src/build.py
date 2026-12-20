# Builds every page. Run from the project folder: python3 _src/build.py
import re,json,html,os
HERE=os.path.dirname(os.path.abspath(__file__))
BASE='https://aliyankhaliq32-web.github.io/Volume-Calculator-/'
def ic(d): return f'<svg class="line" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
BOLT='M13 2L4.5 13.5H11L10 22l8.5-11.5H12z'; LAYERS='M12 3l9 4.5-9 4.5-9-4.5zM3 12l9 4.5 9-4.5M3 16.5L12 21l9-4.5'; CHECK='M12 2.5a9.5 9.5 0 1 0 0 19 9.5 9.5 0 0 0 0-19zM8 12.3l2.8 2.8L16 9.7'
TARGET='M20.5 10.5A9 9 0 1 1 13.5 3.5M16.5 12A4.5 4.5 0 1 1 12 7.500M12 12l6-6M18 6l.3-3L21 .8M18 6l3-.3L23.2 3'; CUBE='M12 2l9 5v10l-9 5-9-5V7zM3 7l9 5 9-5M12 12v10'
ARROW='M4 12h16M14 6l6 6-6 6'
def shape_url(k): return {'prism':'triangular-prism','tube':'pipe'}.get(k,k)+'-volume-calculator.html'
# Footer, shared by every page
CHEV=ic('M9 5l7 7-7 7')
def foot_links(title,key,links): return f'<nav class="foot-col" aria-labelledby="foot-{key}"><h2 id="foot-{key}">{title}</h2><ul>'+''.join(f'<li><a href="{h}">{CHEV}<span>{n}</span></a></li>' for h,n in links)+'</ul></nav>'
def social(label,href,vb,d,extra=''): return f'<li><a href="{href}" target="_blank" rel="noopener" aria-label="{label} (opens in a new tab)" title="{label}"><svg viewBox="{vb}" aria-hidden="true"><path d="{d}"{extra}/></svg></a></li>'
SHARE='https%3A%2F%2Faliyankhaliq32-web.github.io%2FVolume-Calculator-%2F'
SOCIAL=(social('Share on Facebook','https://www.facebook.com/sharer/sharer.php?u='+SHARE,'0 0 24 24','M14 8.500h3V4.500h-3c-2.800 0-4.500 1.700-4.500 4.500v2H7v4h2.500V22h4v-7h3l.7-4h-3.700V9.200c0-.4.2-.7.5-.7z')
+social('Share on X','https://twitter.com/intent/tweet?url='+SHARE+'&amp;text=Free%20volume%20calculator','0 0 24 24','M5 4l14 16M19 4L5 20',' fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round"')
+social('Share on LinkedIn','https://www.linkedin.com/sharing/share-offsite/?url='+SHARE,'0 0 24 24','M4 9h3.800v11H4zM5.900 3.500a2.100 2.100 0 1 1 0 4.200 2.100 2.100 0 0 1 0-4.200zM10.200 9h3.600v1.600c.6-1 1.800-1.900 3.500-1.900 3.200 0 3.900 2 3.900 4.900V20h-3.800v-5.700c0-1.400-.1-2.700-1.700-2.700s-1.800 1.300-1.800 2.600V20h-3.700z')
+social('VolumeCalc on GitHub','https://github.com/aliyankhaliq32-web/Volume-Calculator-','0 0 16 16','M8 0C3.580 0 0 3.580 0 8c0 3.540 2.290 6.530 5.470 7.590.4.070.550-.170.550-.380 0-.190-.010-.820-.010-1.490-2.010.370-2.530-.490-2.690-.940-.090-.230-.480-.940-.820-1.130-.280-.150-.680-.520-.010-.530.630-.010 1.080.580 1.230.820.720 1.210 1.870.870 2.330.660.070-.520.280-.870.510-1.070-1.780-.200-3.640-.890-3.640-3.950 0-.870.310-1.590.820-2.150-.080-.200-.360-1.020.080-2.120 0 0 .670-.210 2.200.820.640-.180 1.320-.270 2-.270.680 0 1.360.090 2 .270 1.530-1.040 2.200-.820 2.200-.820.440 1.100.160 1.920.080 2.120.510.560.820 1.270.820 2.150 0 3.070-1.870 3.750-3.650 3.950.290.250.540.730.540 1.480 0 1.070-.010 1.930-.010 2.200 0 .210.150.460.550.380A8.012 8.012 0 0 0 16 8c0-4.420-3.580-8-8-8z'))
FOOT=f'''<footer class="site-foot">
<svg class="foot-wave" viewBox="0 0 1440 150" preserveAspectRatio="none" aria-hidden="true"><path class="w-soft" d="M0 70C180 10 360 8 560 52s420 66 600 22 220-58 280-60v136H0z"/><path class="w-base" d="M0 121C200 81 380 77 580 111C780 145 980 157 1170 119C1300 93 1380 79 1440 79V150H0z"/><path class="w-orange" d="M0 104c200-58 380-44 590-8s420 44 600-2 200-44 250-42v30c-60 0-140 14-270 40-190 38-390 26-590-8S200 84 0 124z"/></svg>
<div class="wrap foot-grid">
<div class="foot-col foot-brand">
<a class="logo" href="index.html" aria-label="VolumeCalc home"><svg viewBox="0 0 44 44" aria-hidden="true"><defs><linearGradient id="lg2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ee7a1f"/><stop offset="1" stop-color="#b84300"/></linearGradient></defs><rect width="44" height="44" rx="11" fill="url(#lg2)"/><path d="M22 10l10.500 6v12L22 34l-10.500-6V16zM11.500 16L22 22l10.500-6M22 22v12" fill="none" stroke="#fff" stroke-width="2.600" stroke-linejoin="round"/></svg><span><b>VOLUMECALC</b><small>Volume Calculator Online</small></span></a>
<p>A free and easy-to-use volume calculator. Calculate the volume of cubes, boxes, cylinders, spheres and more.</p>
<ul class="social">{SOCIAL}</ul>
</div>
{foot_links('Main Pages','pages',[('index.html','Home'),('index.html#calculator','Calculator'),('volume-calculator-guide.html','Guide'),('about.html','About Us'),('contact.html','Contact Us')])}
{foot_links('Popular Tools','tools',[(shape_url(k),n+' Volume Calculator') for k,n in [('box','Box'),('cylinder','Cylinder'),('sphere','Sphere'),('cone','Cone'),('tube','Tube / Pipe')]])}
{foot_links('Legal','legal',[('privacy.html','Privacy Policy'),('terms.html','Terms of Use')])}
<section class="foot-col" aria-labelledby="foot-news"><h2 id="foot-news">Stay Updated</h2>
<p>Get volume calculation tips and updates in your inbox.</p>
<form class="signup" novalidate><input type="email" name="email" placeholder="Your email address" aria-label="Your email address" aria-describedby="signup-note" autocomplete="email" required><button type="submit" aria-label="Subscribe">{ic('M21 3L10 14M21 3l-7 18-4-7-7-4z')}</button></form>
<p class="signup-note" id="signup-note" role="status"></p></section>
</div>
<div class="wrap"><div class="foot-bar"><p>© 2026 VolumeCalc. All rights reserved.</p>
<ul>{''.join(f'<li>{ic(d)}{n}</li>' for d,n in [('M12 2.500a9.500 9.500 0 1 0 0 19 9.500 9.500 0 0 0 0-19zM2.500 12h19M12 2.500c3 2.600 4 6 4 9.500s-1 6.900-4 9.500c-3-2.600-4-6-4-9.500s1-6.900 4-9.500z','Free Online Tool'),(CHECK,'Accurate Results'),(BOLT,'Easy to Use')])}</ul></div></div>
</footer>'''
art=open(os.path.join(HERE,'content','guide.html')).read().strip()
slug=lambda s:re.sub('[^a-z0-9]+','-',html.unescape(s).lower()).strip('-')
art=re.sub(r'<(h[23])>(.*?)</\1>',lambda m:f'<{m[1]} id="{slug(m[2])}">{m[2]}</{m[1]}>',art)
PAGES_CSS='<link rel="stylesheet" href="pages.css">\n'
def page(fn,title,desc,main,script='',kind=''):
    cur={'index.html':'Home','volume-calculator-guide.html':'Guide','about.html':'About','contact.html':'Contact','author.html':'Author'}.get(fn,'Blog' if fn.startswith('blog') else None)
    link=lambda h,n:f'<a href="{h}"{" aria-current=page" if n==cur else ""}>{n}</a>'
    calcs='<a class="all" href="index.html#calculator">Volume Calculator (all shapes)</a>'+''.join(f'<a href="{shape_url(k)}"{" aria-current=page" if fn==shape_url(k) else ""}>{n} Volume Calculator</a>' for k,n in [('box','Box'),('cube','Cube'),('cylinder','Cylinder'),('sphere','Sphere'),('cone','Cone'),('pyramid','Pyramid'),('hemisphere','Hemisphere'),('capsule','Capsule'),('prism','Triangular Prism'),('tube','Pipe')])
    nav1=link('index.html','Home')+f'<details class="tools wide"><summary>Calculator {ic("M6 9l6 6 6-6")}</summary><div>{calcs}</div></details>'+link('blog.html','Blog')
    nav2=link('volume-calculator-guide.html','Guide')+link('about.html','About')+link('contact.html','Contact')+link('author.html','Author')
    tools=''.join(f'<a href="{h}"{" aria-current=page" if h==fn else ""}>{n}</a>' for h,n in [('index.html#plan','Shape total and bags'),('volume-converter.html','Unit converter'),('volume-formulas.html','Volume formulas'),('quick-tables.html','Quick tables'),('index.html#faq','Common questions')])
    url=BASE+('' if fn=='index.html' else fn)
    open(fn,'w').write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="VolumeCalc">
<meta property="og:url" content="{url}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/{"plus-jakarta-sans" if kind else "source-serif-4"}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
{PAGES_CSS if kind else ""}<script>document.documentElement.classList.add('js');try{{if(localStorage.getItem('theme')==='dark')document.documentElement.dataset.theme='dark'}}catch{{}}</script>
<script src="site.js" defer></script>
{script}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head"><div class="wrap">
<a class="logo" href="index.html" aria-label="VolumeCalc home"><svg viewBox="0 0 44 44" aria-hidden="true"><defs><linearGradient id="lg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ee7a1f"/><stop offset="1" stop-color="#b84300"/></linearGradient></defs><rect width="44" height="44" rx="11" fill="url(#lg1)"/><path d="M22 10l10.500 6v12L22 34l-10.500-6V16zM11.500 16L22 22l10.500-6M22 22v12" fill="none" stroke="#fff" stroke-width="2.600" stroke-linejoin="round"/></svg><span><b>VOLUMECALC</b><small>FREE CALCULATOR</small></span></a>
<div class="head-panel" id="head-panel">
<nav aria-label="Main">{nav1}<details class="tools"><summary>Tools {ic('M6 9l6 6 6-6')}</summary><div>{tools}</div></details>{nav2}</nav>
<form class="search" role="search">{ic('M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.500 15.500L20 20')}<input id="search" type="search" placeholder="Search..." aria-label="Search this site" autocomplete="off"><ul id="search-results" hidden></ul></form>
</div>
<button type="button" class="theme" role="switch" aria-checked="false" aria-label="Dark mode"><span>{ic('M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2.500v2M12 19.500v2M2.500 12h2M19.500 12h2M5.300 5.300l1.400 1.400M17.300 17.300l1.400 1.400M5.300 18.700l1.400-1.400M17.300 6.700l1.400-1.400')}</span><span>{ic('M20 14.500A8 8 0 0 1 9.500 4a8 8 0 1 0 10.500 10.500z')}</span></button>
<button type="button" class="btn menu" aria-expanded="false" aria-controls="head-panel">Menu</button>
</div></header>
<main id="main"{f' class="inner {kind}"' if kind else ""}>
{main}
</main>
{FOOT}
</body>
</html>
''')
def img(n,alt): return f'<img class="pic" src="images/{n}.webp" alt="{alt}" width="1000" height="800" loading="lazy">'
def tr(label,**k): return f"<button type=\"button\" class=\"linkish\" data-try='{json.dumps(k)}'>{label}</button>"
cards=[
('garden','Wooden raised garden bed filled with soil and young plants','Box','length × width × height','Most things you measure at home are boxes: raised beds, rooms, drawers. A bed 6 ft long, 3 ft wide and 1 ft deep takes 18 cubic feet of soil.',dict(shape='box',length='6',width='3',height='1')),
('boxes','Stack of cardboard moving boxes in different sizes','Cube','side × side × side','A cube is a box with equal sides, so you measure once. A moving box that is 1.5 ft on every side holds about 3.38 cubic feet.',dict(shape='cube',side='1.5')),
('barrel','Orange rain barrel with a tap, standing beside a bucket of water','Cylinder','π × radius² × height','Use this for barrels, pipes, post holes and pots. A straight-sided barrel with a 1.5 ft radius and 4 ft height holds about 28.27 cubic feet.',dict(shape='cylinder',r='1.5',height='4')),
('balls','Basketball surrounded by smaller balls of different sizes','Sphere','4/3 × π × radius³','Balls need only a radius. Doubling it makes the volume eight times bigger. A ball with a 6 in radius is about 904.78 cubic inches.',dict(shape='sphere',r='6in')),
('gravel','Cone-shaped pile of gravel next to a full bucket','Cone','1/3 × π × radius² × height','Loose sand and gravel settle into a cone. A pile with a 2 ft radius and 3 ft height is about 12.57 cubic feet.',dict(shape='cone',r='2',height='3')),
('tent','Orange pyramid tent with its door open, near small trees','Pyramid','1/3 × base length × base width × height','Pyramid tents and some roofs fit here. A tent with a 7 by 7 ft floor and a 5 ft peak has about 81.67 cubic feet inside.',dict(shape='pyramid',length='7',width='7',height='5'))]
formulas=[('Hemisphere','2/3 × π × radius³','Domes and bowls'),('Capsule','π × radius² × straight length + 4/3 × π × radius³','Propane tanks and pills'),('Triangular prism','1/2 × triangle base × triangle height × length','Attics and ramps'),('Tube or pipe','π × (outer radius² − inner radius²) × length','The material in a pipe wall')]
mist=[('Mixing units by accident','Depth is often in inches when everything else is in feet. Set the unit beside each number and the calculator converts it for you.'),('Using the diameter as the radius','This makes a cylinder four times too big. If you measured straight across, choose Diameter under "I measured the".'),('Forgetting the depth','Length times width only gives you the surface. You need a depth or thickness before you can order soil or concrete.'),('Ordering the exact amount','Some material spills and some settles. Add 5% or 10% extra for soil, gravel and concrete.')]
faq=[('Is the volume calculator accurate?','Yes, as long as your measurements are right and you pick the correct shape. It uses the full value of π and exact unit conversions, then rounds the result for display.'),
('Can I mix feet and inches?','Yes. Every measurement has its own unit, so you can enter 6 ft for the length and 4 in for the depth. The answer uses the unit of the first measurement.'),
('Can I type in a diameter instead of a radius?','Yes. Choose a round shape, then set "I measured the" to Diameter. The calculator halves it for you and shows that step.'),
('What is the difference between cubic feet and cubic yards?','One cubic yard is 27 cubic feet. Bags are usually sold in cubic feet, and bulk deliveries in cubic yards.'),
('How many liters are in a cubic meter?','Exactly 1,000. One cubic foot is about 28.3 liters.'),
('What is the difference between US and UK gallons?','A US gallon is about 3.785 liters, while a UK gallon is about 4.546 liters. Check which one your product uses.')]

import math
FT3=.3048**3; GAL=.003785411784
def n(x,d=2): return f'{x:,.{d}f}'.rstrip('0').rstrip('.') if d else f'{x:,.0f}'
def table(head,rows,cap): return '<div class="panel scroll"><table class="list"><caption>'+cap+'</caption><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join(f'<td>{c}</td>' for c in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
# One 4 x 1.5 x 2 ft tank, drawn once for each kind of measurement
def tank_art(kind):
    base='M50 150h144l38-26H88z'; front='M50 78h144v72H50z'; top='M50 78l38-26h144l-38 26z'; side='M194 78l38-26v72l-38 26z'
    glass=f'<path class="d-back" d="M88 52v72h144M88 124l-38 26"/>'; edge=f'<path class="d-edge" d="{front}{top}M194 150l38-26V52"/>'
    if kind=='area': return f'<path class="d-fill" d="{base}"/><path class="d-grid" d="M86 150l38-26M122 150l38-26M158 150l38-26M75.300 132.700h144"/>'+f'<path class="d-ghost" d="{front}{top}M194 150l38-26V52M88 52v72"/><path class="d-edge" d="{base}"/><text x="122" y="172">4 ft</text><text x="236" y="147">1.5 ft</text>'
    if kind=='volume': return f'<path class="d-fill" d="{front}"/><path class="d-light" d="{top}"/><path class="d-deep" d="{side}"/><path class="d-grid" d="M86 150V78l38-26M122 150V78l38-26M158 150V78l38-26M50 114h144l38-26M75.300 60.700h144v72"/>{edge}<text x="122" y="172">4 ft</text><text x="236" y="147">1.5 ft</text><text x="28" y="118">2 ft</text>'
    water='<path class="d-water" d="M50 88c12-5 24-5 36 0s24 5 36 0 24-5 36 0 24 5 36 0v62H50z"/><path class="d-water2" d="M194 88l38-26v62l-38 26z"/><path class="d-water3" d="M50 88l38-26h144l-38 26c-12 5-24 5-36 0s-24-5-36 0-24 5-36 0-24-5-36 0z"/>'
    if kind=='capacity': return glass+water+edge+'<path class="d-edge" d="M50 134.500h14M50 119h9M50 103.500h14M50 88h9"/><text x="122" y="172">full to the line</text>'
    return '<g transform="translate(0 -14)">'+glass+water+edge+'</g><path class="d-light" d="M36 136l20-13h182l-20 13z"/><path class="d-edge" d="M36 136l20-13h182l-20 13z"/><path class="d-scale" d="M44 138h166l12 46a5 5 0 0 1-5 6H37a5 5 0 0 1-5-6z"/><rect class="d-dial" x="86" y="148" width="82" height="30" rx="7"/><text class="d-read" x="127" y="169">340 kg</text>'
def four_ways():
    rows=[('area','Area','6 ft²','','The size of a flat surface, in square feet or square meters. You need it for flooring, tiles and turf.','The bottom of the tank shaded: 4 by 1.5 feet'),
    ('volume','Volume','12 ft³','× 2 ft tall','The space a solid thing fills, in cubic feet or cubic meters. You need it for soil, gravel and concrete.','The whole tank shaded and split into one-foot blocks'),
    ('capacity','Capacity','340 liters','× 28.3 liters','How much a container can hold, often in liters or gallons. It comes from the inside measurements.','The tank filled with water'),
    ('weight','Weight','340 kg','× 1 kg a liter','How heavy something is. Two things with the same volume can weigh very different amounts, so you need the density to go from one to the other.','The full tank standing on a scale that reads 340 kg')]
    return '<div class="ways"><p class="ways-top">Here is one fish tank, measured four ways. It is 4 ft long, 1.5 ft wide and 2 ft tall.</p><dl>'+''.join(f'<div><dt><svg viewBox="0 0 270 195" role="img" aria-label="{alt}">{tank_art(k)}</svg>{name}</dt>'+(f'<dd class="ways-step">{step}</dd>' if step else '')+f'<dd class="ways-num">{num}</dd><dd>{txt}</dd></div>' for k,name,num,step,txt,alt in rows)+'</dl><p class="ways-end">Water makes this easy to picture. One liter of water weighs about 1 kilogram, so a tank holding 340 liters carries about 340 kilograms of water. Check that a shelf, floor or balcony can take the load before you fill anything large.</p></div>'
FOUR_WAYS=four_ways()
# Soil grains in a raised bed. Each starts in its loose place and knows how far it moves as it settles
def settle_art():
    import random
    r=random.Random(7); g=''
    for row in range(7):
        for c in range(19 if row%2==0 else 18):
            x=73+c*23+(11.5 if row%2 else 0); y=239-row*18.8
            lx=x+r.uniform(-3,3); ly=239-row*23+(r.uniform(-2,2) if row else 0); s=r.choice([9,10,11])
            g+=f'<circle class="g{r.randrange(3)}" cx="{lx:.0f}" cy="{ly:.0f}" r="{s}" style="--x:{x-round(lx):.1f};--y:{y-round(ly):.1f}"/>'
    rain=''.join(f'<path d="M{x} {y}l-5 14"/>' for x,y in [(84,24),(128,44),(168,20),(392,22),(432,46),(478,26)])
    return f'''<svg viewBox="0 0 560 290" role="img" aria-label="A raised bed cut open to show the soil. After settling, the soil sits below the edge and below the level it was filled to"><g class="s-rain">{rain}</g>{g}<path class="s-wood" d="M36 104h24v150H36zM500 104h24v150h-24zM36 254h488v14H36z"/><path class="s-line" d="M62 78h436"/><g class="s-gap"><path d="M280 80v30M274 104l6 7 6-7"/></g><text x="280" y="66">where you filled it to</text></svg>'''
SETTLE=f'''<div class="settle"><figure>{settle_art()}<div class="settle-ctl"><label for="settle-time">Drag to see the soil settle</label><input type="range" id="settle-time" min="0" max="100" value="100" autocomplete="off"><div><span>Day 1</span><span>A few weeks later</span></div></div></figure>
<div class="settle-text"><h3>The air goes out</h3><p>A fresh load of soil is full of air. Rain, watering and footsteps push that air out, and the level drops over the next few weeks. Gravel does the same when people walk or drive on it.</p>
<h3>So fill it a little too high</h3><p>That's why a bed filled exactly to the top rarely stays that way. Order a little extra, fill slightly above the edge and keep some back for topping up. For driveways and foundations, ask your supplier whether their figures are for loose or compacted material.</p></div>
<div class="settle-wet"><svg viewBox="0 0 170 92" aria-hidden="true"><path class="w-warm" d="M16 34h138v36a14 14 0 0 1-14 14H30a14 14 0 0 1-14-14z"/><path class="w-cold" d="M16 50h138v20a14 14 0 0 1-14 14H30a14 14 0 0 1-14-14z"/><rect class="w-tank" x="16" y="14" width="138" height="70" rx="16"/><path class="w-tank" d="M70 14V6h30v8"/><path class="w-up" d="M85 64V41M78 48l7-8 7 8"/></svg><div><h3>Liquids go the other way</h3><p>Liquids change too. Most expand as they warm up, so leave some space at the top of a sealed tank.</p></div></div></div>'''
# Each block is the right amount, so the row shows how far out the mistake puts you
BLOCK='<path class="b-t" d="M4 14L20 5l16 9-16 9z"/><path class="b-l" d="M4 14l16 9v18L4 32z"/><path class="b-r" d="M36 14l-16 9v18l16-9z"/>'
def blocks(i):
    one=lambda x:f'<svg viewBox="0 0 40 46" aria-hidden="true">{x}</svg>'
    ghost='<path class="b-ghost" d="M4 14L20 5l16 9v18l-16 9-16-9zM4 14l16 9 16-9M20 23v18"/>'
    if i<2: return one(BLOCK)+one(BLOCK.replace('b-','x-'))*([12,4][i]-1)
    if i==2: return one(ghost+'<path class="b-t" d="M4 32l16-9 16 9-16 9z"/>')
    return one(ghost+'<path class="b-t" d="M4 17.500L20 8.500l16 9-16 9z"/><path class="b-l" d="M4 17.500l16 9V41L4 32z"/><path class="b-r" d="M36 17.500l-16 9V41l16-9z"/>')
OUT=[('12 times what you need','if you type 4 inches as 4 feet'),('4 times what you need','for a cylinder'),('No volume at all,','only a flat surface'),('5% to 10% short','once it spills and settles')]
def slips(): return f'<p class="slip-key"><svg viewBox="0 0 40 46" aria-hidden="true">{BLOCK}</svg>One block is the amount you really need. The rest shows what each mistake does to your order.</p><dl class="slips">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd><dd class="slip-out"><span class="slip-row">{blocks(i)}</span><b>{OUT[i][0]}</b> {OUT[i][1]}</dd></div>' for i,(a,b) in enumerate(mist))+'</dl>'
def defs(items): return '<dl class="mistakes">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in items)+'</dl>'
soil=table(['Bed size','3 in deep','6 in deep','12 in deep'],[[f'{a} × {b} ft']+[n(a*b*d/12)+' ft³' for d in (3,6,12)] for a,b in [(3,6),(4,4),(4,8),(5,10),(10,10)]],'Soil or mulch needed, in cubic feet')
conc=table(['Slab size','Cubic feet','Cubic yards','Cubic yards with 10% extra'],[[f'{a} × {b} ft',n(a*b/3),n(a*b/81),n(a*b/81*1.1)] for a,b in [(4,4),(6,8),(10,10),(12,12),(20,20)]],'Concrete for a slab 4 inches thick')
pool=table(['Pool width','Cubic feet','US gallons','Liters'],[[f'{w} ft',n(v,0),n(v*FT3/GAL,0),n(v*FT3*1000,0)] for w in (10,12,15,18,24) for v in [math.pi*(w/2)**2*4]],'Water in a round pool, filled 4 feet deep')
conv=table(['Unit','Equals'],[['1 cubic foot','1,728 cubic inches'],['1 cubic foot','about 28.32 liters, or 7.48 US gallons'],['1 cubic yard','27 cubic feet, or about 0.76 cubic meters'],['1 cubic meter','1,000 liters, or about 35.31 cubic feet'],['1 liter','1,000 cubic centimeters'],['1 US gallon','231 cubic inches, or about 3.79 liters'],['1 UK gallon','about 4.55 liters, or 1.2 US gallons']],'Volume units at a glance')
more=f'''<section class="block" id="how">
<h2>How to use the volume calculator</h2>
<ol class="lead how"><li><b>Choose a shape.</b> Pick the one closest to what you're measuring. If it's a mix of shapes, do one part at a time.</li>
<li><b>Enter your measurements.</b> Each box has its own unit, so you can type exactly what your tape measure says.</li>
<li><b>Add extra if you're buying material.</b> Choose 5% for a tidy, level space and 10% for rough or uneven ground.</li>
<li><b>Read your result.</b> The main answer uses your first unit. The list below it covers feet, yards, meters, liters and gallons.</li>
<li><b>Check the steps.</b> If the number looks wrong, the working shows which measurement to look at again.</li></ol>
</section>

<section class="block" id="measure">
<h2>How to measure properly</h2>
<p class="lead">The formula never gets it wrong, but a tape measure can. These habits prevent most bad answers.</p>
{defs([('Measure inside for capacity','To find what a tank, planter or box can hold, measure between the inner walls. Outside measurements include the thickness of the material.'),('Measure outside for space','To find out if a box will fit in a car or on a shelf, use its widest outside points, including handles and lids.'),('Find the true diameter','Move the tape across the circle until you get the largest number. That is the diameter, and half of it is the radius.'),('No way to reach across?','Wrap a tape around the outside and divide that length by 3.14. This gives you the diameter of a pipe, post or tree trunk.'),('Average an uneven depth','Measure the depth in four or five places, add the numbers together and divide by how many you took.'),('Measure height straight up','For a cone, pyramid or pile, height goes from the ground to the tip in a straight line. The sloping side is longer and gives too big an answer.')])}
</section>

<section class="block" id="by-hand">
<h2>Working out volume by hand</h2>
<div class="lead"><p>You can do this with a pen and any basic calculator. Say you're filling a round planter that is 20 inches across and 18 inches deep.</p>
<ol class="how"><li>Halve the width to get the radius: 20 ÷ 2 = 10 inches.</li><li>Multiply the radius by itself: 10 × 10 = 100.</li><li>Multiply by π: 100 × 3.14 = 314 square inches. That's the area of the base.</li><li>Multiply by the depth: 314 × 18 = 5,652 cubic inches.</li><li>Divide by 1,728 to get cubic feet: about 3.27.</li></ol>
<p>So two bags of 2 cubic feet will fill it, with a little left over. The calculator gives 5,654.87 cubic inches, because it uses a more exact value of π.</p></div>
{tr('Try this example',shape='cylinder',r='10in',height='18in')}
</section>

<section class="block" id="tables">
<h2>Quick tables for common jobs</h2>
<p class="lead">In a hurry? Find the size closest to yours. These figures are rounded, so use the calculator for your exact measurements.</p>
<div class="pair">
<div><h3>Garden beds</h3>{soil}<p class="quiet">Divide by your bag size to get the number of bags.</p></div>
<div><h3>Concrete slabs</h3>{conc}<p class="quiet">Ready-mix concrete is usually ordered in cubic yards.</p></div>
<div><h3>Round pools</h3>{pool}<p class="quiet">Half the depth means half the water.</p></div>
<div><h3>Unit conversions</h3>{conv}<p class="quiet">For any other amount, use the <a href="#converter">converter</a>.</p></div>
</div>
</section>

<section class="block" id="differences">
<h2>Volume, area, capacity and weight</h2>
<p class="lead">These words get mixed up all the time, and buying by the wrong one is an expensive mistake.</p>
{FOUR_WAYS}
</section>

<section class="block" id="settling">
<h2>Why materials settle</h2>
{SETTLE}
</section>

'''
faq+=[('How do I work out how many bags of soil I need?','Find the volume in cubic feet, then divide it by the bag size printed on the pack. Round up to a whole bag. The "How many bags?" tool does this for you and can add up the cost.'),
('How do I convert cubic inches to cubic feet?','Divide by 1,728, because a cubic foot is 12 × 12 × 12 inches. For example, 5,184 cubic inches is 3 cubic feet.'),
('How do I find the volume of a room?','Multiply the length, width and ceiling height. A 12 by 10 ft room with an 8 ft ceiling is 960 cubic feet. This number is useful when you choose a heater or air purifier.'),
('How can I measure an object with an odd shape?','If it is safe to get wet, put it in a container of water and measure how far the level rises. Multiply that rise by the inside length and width of the container.'),
('What does the straight length of a capsule mean?','It is the middle section only, without the two rounded ends. If you know the full length, take away the radius twice.'),
('Does the calculator save my numbers?','No. Everything happens in your browser, and the numbers are gone when you close or reload the page.')]
waves='''<svg class="waves" viewBox="0 0 1536 1056" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="w1" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#fff3ea"/><stop offset=".6" stop-color="#fdd3ae"/><stop offset="1" stop-color="#fb9a4b"/></linearGradient><linearGradient id="w2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fdc79b"/><stop offset="1" stop-color="#fff3ea"/></linearGradient></defs><path fill="#fef1e8" d="M0 120c70 10 110 90 92 180S40 400 0 440z"/><path fill="#feeadb" d="M520 470c220-40 250-370 420-372 170-2 190 30 330 40 120 8 200-40 266-118v560C1200 640 800 600 520 470z"/><path fill="url(#w1)" d="M640 450c190-20 240-200 390-230 190-38 360-20 506-200v640c-200-60-600-20-896-210z"/><path fill="url(#w2)" d="M0 870c90 20 110 100 190 130s150 40 200 56H0z"/><path fill="#feeadb" d="M1536 570c-90 40-100 170-90 260s40 150 90 170z"/></svg>'''
opt=''.join(f'<option value="{v}">{n}</option>' for v,n in [('0','None'),('5','5%'),('10','10%')])
home=f'''<div class="top">
{waves}
<div class="wrap">
<section class="hero">
<div class="hero-text">
<h1>Volume <span>Calculator<svg class="line" viewBox="0 0 190 14" preserveAspectRatio="none" aria-hidden="true"><path d="M2 12C60 2 130 1 188 7" stroke-width="3.500"/></svg></span></h1>
<p>Calculate the volume of cubes, boxes, cylinders, spheres and more in feet, inches, meters or centimeters.</p>
<ul><li>{ic(BOLT)}Fast &amp; Accurate</li><li>{ic(LAYERS)}Multiple Units</li><li>{ic(CHECK)}10 Shapes</li></ul>
</div>
<img src="images/hero.webp" alt="An orange cube and cone with a cream cylinder and pyramid on a round stand" width="2080" height="1560" fetchpriority="high">
</section>
<form id="calc" novalidate>
<div class="calc" id="calculator">
<div class="left">
<fieldset><legend class="step"><b>1</b>Choose a Shape</legend><div class="shapes" id="shapes"></div></fieldset>
<section aria-labelledby="s2">
<h2 class="step" id="s2"><b>2</b>Enter Measurements</h2>
<div class="measure">
<svg id="drawing" viewBox="-12 -4 310 172" role="img"></svg>
<div>
<div class="row" id="round-field"><label for="round">I measured the</label><select id="round"><option value="radius">Radius</option><option value="diameter">Diameter</option></select></div>
<div id="inputs"></div>
<div class="row"><label for="extra">Extra for waste</label><select id="extra">{opt}</select></div>
<p class="hint">Changing the first unit updates the rest. You can then mix units, such as feet and inches.</p>
<p class="error" id="message" role="alert"></p>
</div>
</div>
</section>
</div>
<section class="right" id="result" aria-labelledby="s3">
<h2 class="step" id="s3"><b>3</b>Volume Result</h2>
<div class="answer-box">{ic(CUBE)}<div><h3 id="result-label">Volume</h3><p class="big" id="big" aria-live="polite"></p></div>
<button type="button" class="round-btn" id="copy" aria-label="Copy result" title="Copy result">{ic('M9 3h7l4 4v9a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM15 3v5h5M7 7H5a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2v-1')}</button></div>
<h3>Other Units</h3>
<table class="figures" aria-label="Volume in other units"><tbody id="table"></tbody></table>
<div class="actions"><button type="submit" class="btn main">{ic('M6 2h12a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2zM8 6h8v3H8zM8 13h.01M12 13h.01M16 13h.01M8 17h.01M12 17h.01M16 17h.01')}Calculate Volume</button><button type="button" class="btn" id="reset-button">{ic('M20 12a8 8 0 1 1-2.500-5.800M20 2v5h-5')}Reset</button><button type="button" class="btn" id="add">Add to total</button></div>
<p class="quiet" id="status" role="status"></p>
</section>
<div class="working"><h3>How we got there</h3><ol class="steps" id="steps"></ol></div>
</div>
</form>
<noscript><p>The calculator needs JavaScript. The formulas below still work by hand.</p></noscript>
<ul class="benefits">
<li>{ic(TARGET)}<div><b>Accurate &amp; Reliable</b>Uses the full value of π and exact unit conversions.</div></li>
<li>{ic(LAYERS)}<div><b>Multiple Units</b>Feet, inches, meters, liters, gallons and more.</div></li>
<li>{ic(BOLT)}<div><b>Easy to Use</b>See every step, so you can check the answer yourself.</div></li>
</ul>
</div>
</div>
<div class="wrap">
<section class="block" id="plan">
<h2>Plan what to buy</h2>
<p class="lead">Add several shapes together, then see how many bags you need and what they'll cost.</p>
<div class="pair">
<section class="panel" aria-labelledby="sum-title"><h3 id="sum-title">Add up several shapes</h3>
<p class="quiet" id="empty">Press "Add to total" on a result and it will be listed here.</p>
<ul class="items" id="items"></ul>
<div id="total-area" hidden><h3 style="margin-top:1.25rem">Total</h3><table class="figures" aria-label="Total volume"><tbody id="total"></tbody></table><div class="actions"><button type="button" class="btn" id="clear">Clear all</button></div></div></section>
<section class="panel" aria-labelledby="bag-title"><h3 id="bag-title">How many bags?</h3>
<div class="fields"><div class="field"><label for="bag">Bag size</label><input id="bag" type="number" inputmode="decimal" min="0" step="any" value="2"></div>
<div class="field"><label for="bag-unit">Size is in</label><select id="bag-unit"><option value="ft3">Cubic feet</option><option value="l">Liters</option></select></div>
<div class="field"><label for="price">Price per bag</label><input id="price" type="number" inputmode="decimal" min="0" step="any" placeholder="Optional"></div></div>
<p class="answer" id="bags" aria-live="polite"></p><p class="quiet" id="bags-note"></p></section>
</div>
</section>

<section class="block" id="converter">
<h2>Volume converter</h2>
<p class="lead">Already know the volume? Switch it to another unit here.</p>
<div class="panel"><div class="fields"><div class="field"><label for="amount">Amount</label><input id="amount" type="number" inputmode="decimal" min="0" step="any" value="1"></div>
<div class="field"><label for="from">From</label><select id="from"></select></div><div class="field"><label for="to">To</label><select id="to"></select></div><button type="button" class="btn" id="swap">Swap units</button></div>
<p class="answer" id="converted" aria-live="polite"></p></div>
</section>

<section class="block">
<h2>What volume tells you</h2>
<p class="lead">Volume is the amount of space something fills, or the amount it can hold. Area covers a flat surface, and weight is how heavy a thing is. Volume adds the third direction: depth or height. That's the number you need when you're filling, pouring, packing or storing.</p>
<p class="lead" style="margin-bottom:0">A volume calculator saves you the multiplication. You choose the shape, enter what you measured, and it applies the right formula. The steps are always shown, so you can see where the answer came from.</p>
</section>

<section class="block" id="formulas">
<h2>Volume formulas, with real examples</h2>
<p class="lead">Nearly everything you'll measure is close to one of these six shapes. Choose "Try this example" to load the numbers into the calculator.</p>
<div class="shape-cards">
{chr(10).join(f'<article>{img(n,a)}<h3>{t}</h3><p class="formula">{f}</p><p>{d}</p>{tr("Try this example",**k)}</article>' for n,a,t,f,d,k in cards)}
</div>
<h3 style="margin-top:3rem">Four more shapes</h3>
<div class="scroll"><table class="list"><thead><tr><th scope="col">Shape</th><th scope="col">Formula</th><th scope="col">Good for</th></tr></thead><tbody>
{''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in formulas)}
</tbody></table></div>
</section>

<section class="block uses">
<h2>Using it for everyday projects</h2>
<p class="lead">Four common jobs, with the measurements you need for each.</p>
<article>{img('slab','Concrete slab inside a wooden frame, with a trowel and bags of cement')}<div><h3>Pouring a concrete slab</h3><p>Measure the length and width of the frame, then the thickness. A 10 by 10 ft slab that is 4 in thick needs about 33.33 cubic feet, or 1.23 cubic yards.</p><p>Add 10% extra. Running out halfway through a pour is much worse than having a little left over.</p>{tr('Try this example',shape='box',length='10',width='10',height='4in')}</div></article>
<article>{img('tank','Glass fish tank with orange fish, gravel and water plants')}<div><h3>Setting up a fish tank</h3><p>Measure the inside of the glass, and use the water level as the height. A tank 4 ft long, 1.5 ft wide and 2 ft deep holds about 89.77 US gallons.</p><p>Gravel, rocks and plants take up space too, so the real amount of water will be a bit lower. Keep that in mind when you dose treatments.</p>{tr('Try this example',shape='box',length='4',width='1.5',height='2')}</div></article>
<article>{img('pool','Round above-ground pool with a ladder and an orange swim ring')}<div><h3>Filling a round pool</h3><p>Measure straight across the pool and halve it to get the radius. Use the depth of the water, not the height of the wall. A pool 12 ft across with 4 ft of water holds about 3,384 US gallons.</p><p>If the floor slopes evenly, use the average of the shallow and deep ends.</p>{tr('Try this example',shape='cylinder',r='6',height='4')}</div></article>
<article>{img('lshape','L-shaped area made of orange and cream blocks, with arrows along the sides and a tape measure')}<div><h3>Measuring an L-shaped space</h3><p>Split it into two boxes. One part might be 8 by 4 ft and the other 4 by 4 ft. At 6 in deep, that's 16 plus 8, or 24 cubic feet.</p><p>Work out the first box and press "Add to total", then do the second. Be careful not to count the corner twice.</p>{tr('Start with the first box',shape='box',length='8',width='4',height='6in')}</div></article>
</section>

{more}<section class="block">
<h2>Mistakes worth avoiding</h2>
{slips()}
</section>

<section class="block faq" id="faq">
<h2>Common questions</h2>
{chr(10).join(f'<details id="q{i}"><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(faq,1))}
<p style="margin-top:1.5rem">Want more detail on measuring? Read the <a href="volume-calculator-guide.html">full guide to volume</a>.</p>
</section>
</div>'''
page('index.html','Volume Calculator: 10 Shapes, Steps &amp; Unit Converter','Free volume calculator for 10 shapes. Get cubic feet, cubic meters, liters and gallons with the steps shown, plus a bag counter and unit converter.',home,'<script src="calculator.js" defer></script>\n')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shapes.py')).read())
posts=[
('blog-soil-for-raised-bed.html','garden','Wooden raised garden bed filled with soil and young plants','How Much Soil Do You Need for a Raised Bed?','Work out how much soil a raised bed needs, how many bags to buy, and how to spend less on a deep bed.','box','''
<p>Soil bags look big in the store and small in the garden. A quick sum before you go will tell you how many to load into the car.</p>
<h2>Start with three measurements</h2>
<p>Measure the length and width inside the boards, then decide how deep the soil will be. Leave an inch or two free at the top, so water and mulch don't spill over the side.</p>
<p>Multiply the three numbers together. If your depth is in inches, divide it by 12 first to turn it into feet.</p>
<h2>An example</h2>
<p>Say your bed is 8 ft long and 4 ft wide, and you want 10 in of soil.</p>
<ul><li>10 ÷ 12 = 0.83 ft deep</li><li>8 × 4 × 0.83 = about 26.7 cubic feet</li><li>With 10% extra for settling: about 29.3 cubic feet</li></ul>
<p>Here is what that means in bags:</p>
<ul><li>1 cubic foot bags: 30</li><li>1.5 cubic foot bags: 20</li><li>2 cubic foot bags: 15</li></ul>
<h2>Bags or a bulk delivery?</h2>
<p>That same bed needs a little over 1 cubic yard. At around that size, ask a local supplier for a bulk price and compare it with the bags. Remember to include the delivery fee, and think about where the truck can tip the load.</p>
<h2>Filling a deep bed for less</h2>
<p>Many vegetables don't need rich soil all the way down. If your bed is deep, you can fill the bottom with logs, branches and leaves, then put good soil on top. The wood breaks down slowly, so the level will sink and need topping up each year.</p>
<h2>Before you buy</h2>
<p>Check the bag label for the volume, not only the weight. Wet soil weighs more than dry soil, so two bags of the same weight can fill very different spaces.</p>'''),
('blog-concrete-for-slab.html','slab','Concrete slab inside a wooden frame, with a trowel and bags of cement','How to Work Out Concrete for a Slab','Find out how much concrete your slab needs in cubic yards or bags, with a worked example and tips on ordering extra.','box','''
<p>Concrete doesn't wait. Once you start pouring, you want enough on site to finish, because fresh concrete doesn't bond well to a section that has already set.</p>
<h2>Measure the frame, not the plan</h2>
<p>Measure the length and width inside your wooden frame after it's fixed in place. Then check the depth in several spots, from the top of the frame down to the ground. Use the average, as the base is rarely level.</p>
<h2>An example</h2>
<p>Take a patio 12 ft long and 10 ft wide, poured 4 in thick.</p>
<ul><li>4 ÷ 12 = 0.333 ft thick</li><li>12 × 10 × 0.333 = about 40 cubic feet</li><li>40 ÷ 27 = about 1.48 cubic yards</li><li>With 10% extra: 44 cubic feet, or about 1.63 cubic yards</li></ul>
<h2>How many bags is that?</h2>
<p>An 80 lb bag of concrete mix usually makes about 0.6 cubic feet, and a 60 lb bag makes about 0.45. For 44 cubic feet, that's 74 large bags or 98 smaller ones. Yields vary, so check the number printed on your bag.</p>
<p>That is a lot of mixing by hand. For anything much bigger than a small pad, ask for a ready-mix price. Suppliers often have a minimum order or a fee for small loads.</p>
<h2>Thickness makes a big difference</h2>
<p>Going from 4 in to 6 in adds half as much concrete again. Four inches is common for patios and paths, while areas that carry vehicles are often thicker. Check your local building rules, or ask a builder, before you decide.</p>
<h2>Don't forget the edges</h2>
<p>If the slab has thicker edges or footings, treat them as separate boxes. Work out each one and add it to your total.</p>'''),
('blog-round-pool-gallons.html','pool','Round above-ground pool with a ladder and an orange swim ring','How Many Gallons Are in a Round Pool?','Work out how many gallons your round pool holds, use a quick shortcut, and estimate how long it will take to fill.','cylinder','''
<p>You need to know how much water your pool holds to add the right amount of chemicals. It also helps you guess how long the hose will be running.</p>
<h2>Two measurements are enough</h2>
<p>Measure straight across the pool from one inside wall to the other. Then measure the depth of the water itself. The wall is always higher than the water, so don't use its height.</p>
<h2>An example</h2>
<p>Your pool is 15 ft across and the water is 4 ft deep.</p>
<ul><li>Radius: 15 ÷ 2 = 7.5 ft</li><li>Volume: 3.1416 × 7.5 × 7.5 × 4 = about 707 cubic feet</li><li>Gallons: 707 × 7.48 = about 5,288 US gallons</li></ul>
<h2>The quick shortcut</h2>
<p>Multiply the width by itself, then by the depth, then by 5.9. For the same pool, that's 15 × 15 × 4 × 5.9 = 5,310 gallons. It's close enough for a quick check.</p>
<h2>If the floor slopes</h2>
<p>When the floor slopes evenly from one side to the other, add the shallowest and deepest water levels and divide by two. Use that average as your depth.</p>
<h2>How long will it take to fill?</h2>
<p>Time how long your hose takes to fill a 5-gallon bucket. If it takes 40 seconds, that's 7.5 gallons a minute. The pool above would take about 705 minutes, or nearly 12 hours.</p>
<h2>Adding chemicals</h2>
<p>Use your gallon figure with the dosing chart on the product label, and always follow the label's safety directions. If the water level drops, work out the volume again, because a half-full pool needs half the dose.</p>''')]
exec(open(os.path.join(HERE,'inner.py')).read())
sh=[('Cube','cube'),('Box','box'),('Cylinder','cylinder'),('Sphere','sphere'),('Cone','cone'),('Pyramid','pyramid'),('Hemisphere','hemisphere'),('Capsule','capsule'),('Triangular prism','prism'),('Tube or pipe','tube')]
idx=[[f'{a} volume calculator','Calculator',shape_url(b)] for a,b in sh]
idx+=[[a,'Home page','index.html#'+b] for a,b in [('Add up several shapes','plan'),('How many bags? Soil, gravel and concrete','plan'),('Unit converter: feet, yards, meters, liters, gallons','converter'),('Volume formulas','formulas'),('How to use the calculator','how'),('How to measure properly','measure'),('Working out volume by hand','by-hand'),('Garden bed soil table','tables'),('Concrete slab table','tables'),('Round pool gallons table','tables'),('Unit conversion table','tables'),('Volume, area, capacity and weight','differences'),('Why materials settle','settling')]]
idx+=[[html.unescape(q),'FAQ',f'index.html#q{i}'] for i,(q,a) in enumerate(faq,1)]
idx+=[[html.unescape(h),'Guide','volume-calculator-guide.html#'+i] for i,h in re.findall(r'<h[23] id="([^"]+)">(.*?)</h',art)]
idx+=[[q,SNAME[k]+' calculator',surl(k)+f'#q{i}'] for k in ORDER for i,(q,a) in enumerate(SP[k]['faq'],1)]
idx+=[[o[3],'Blog',o[0]] for o in posts]+[['Blog','Page','blog.html'],['Author: Aliyan Khaliq','Page','author.html']]
idx+=[['Volume converter','Page','volume-converter.html'],['Volume formulas for 10 shapes','Page','volume-formulas.html'],['Quick tables: soil, concrete, pools and units','Page','quick-tables.html'],['Terms of Use','Page','terms.html']]
idx+=[['About VolumeCalc','Page','about.html'],['Contact','Page','contact.html'],['Privacy','Page','privacy.html']]
import os
tpl=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'site.tpl.js')).read()
open('site.js','w').write(tpl.replace('__INDEX__',json.dumps(idx,ensure_ascii=False,indent=0).replace('[\n','[').replace('\n]',']').replace(',\n"',', "')))
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{p}</loc></url>\n' for p in ['',*[surl(k) for k in ORDER],'volume-converter.html','volume-formulas.html','quick-tables.html','blog.html',*[o[0] for o in posts],'volume-calculator-guide.html','about.html','author.html','contact.html','privacy.html','terms.html'])+'</urlset>\n')
