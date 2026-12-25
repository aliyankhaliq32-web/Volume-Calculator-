# Builds every page. Run from the project folder: python3 _src/build.py
import re,json,html,os
HERE=os.path.dirname(os.path.abspath(__file__))
BASE='https://www.freevolumecalculator.com/'
def ic(d): return f'<svg class="line" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
BOLT='M13 2L4.5 13.5H11L10 22l8.5-11.5H12z'; LAYERS='M12 3l9 4.5-9 4.5-9-4.5zM3 12l9 4.5 9-4.5M3 16.5L12 21l9-4.5'; CHECK='M12 2.5a9.5 9.5 0 1 0 0 19 9.5 9.5 0 0 0 0-19zM8 12.3l2.8 2.8L16 9.7'
TARGET='M20.5 10.5A9 9 0 1 1 13.5 3.5M16.5 12A4.5 4.5 0 1 1 12 7.500M12 12l6-6M18 6l.3-3L21 .8M18 6l3-.3L23.2 3'; CUBE='M12 2l9 5v10l-9 5-9-5V7zM3 7l9 5 9-5M12 12v10'
ARROW='M4 12h16M14 6l6 6-6 6'
def shape_url(k): return {'prism':'triangular-prism','tube':'pipe'}.get(k,k)+'-volume-calculator.html'
# Footer, shared by every page
CHEV=ic('M9 5l7 7-7 7')
def foot_links(title,key,links): return f'<nav class="foot-col" aria-labelledby="foot-{key}"><h2 id="foot-{key}">{title}</h2><ul>'+''.join(f'<li><a href="{h}">{CHEV}<span>{n}</span></a></li>' for h,n in links)+'</ul></nav>'
def social(label,href,vb,d,extra=''): return f'<li><a href="{href}" target="_blank" rel="noopener" aria-label="{label} (opens in a new tab)" title="{label}"><svg viewBox="{vb}" aria-hidden="true"><path d="{d}"{extra}/></svg></a></li>'
SHARE='https%3A%2F%2Fwww.freevolumecalculator.com%2F'
SOCIAL=(social('Share on Facebook','https://www.facebook.com/sharer/sharer.php?u='+SHARE,'0 0 24 24','M14 8.500h3V4.500h-3c-2.800 0-4.500 1.700-4.500 4.500v2H7v4h2.500V22h4v-7h3l.7-4h-3.700V9.200c0-.4.2-.7.5-.7z')
+social('Share on X','https://twitter.com/intent/tweet?url='+SHARE+'&amp;text=Free%20volume%20calculator','0 0 24 24','M5 4l14 16M19 4L5 20',' fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round"')
+social('Share on LinkedIn','https://www.linkedin.com/sharing/share-offsite/?url='+SHARE,'0 0 24 24','M4 9h3.800v11H4zM5.900 3.500a2.100 2.100 0 1 1 0 4.200 2.100 2.100 0 0 1 0-4.200zM10.200 9h3.600v1.600c.6-1 1.800-1.900 3.500-1.900 3.200 0 3.900 2 3.900 4.900V20h-3.800v-5.700c0-1.400-.1-2.700-1.700-2.700s-1.800 1.300-1.800 2.600V20h-3.700z')
+social('VolumeCalc on GitHub','https://github.com/aliyankhaliq32-web/Volume-Calculator-','0 0 16 16','M8 0C3.580 0 0 3.580 0 8c0 3.540 2.290 6.530 5.470 7.590.4.070.550-.170.550-.380 0-.190-.010-.820-.010-1.490-2.010.370-2.530-.490-2.690-.940-.090-.230-.480-.940-.820-1.130-.280-.150-.680-.520-.010-.530.630-.010 1.080.580 1.230.820.720 1.210 1.870.870 2.330.660.070-.520.280-.870.510-1.070-1.780-.200-3.640-.890-3.640-3.950 0-.870.310-1.590.820-2.150-.080-.200-.360-1.020.080-2.120 0 0 .670-.210 2.200.820.640-.180 1.320-.270 2-.270.680 0 1.360.090 2 .270 1.530-1.040 2.200-.820 2.200-.820.440 1.100.160 1.920.080 2.120.510.560.820 1.270.820 2.150 0 3.070-1.870 3.750-3.650 3.950.290.250.540.730.540 1.480 0 1.070-.010 1.930-.010 2.200 0 .210.150.460.550.380A8.012 8.012 0 0 0 16 8c0-4.420-3.580-8-8-8z'))
# Public contact address, shown on the contact and author pages and in the footer
EMAIL='alexmorgan0060i@gmail.com'
MAILTO=f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
FOOT=f'''<footer class="site-foot">
<svg class="foot-wave" viewBox="0 0 1440 150" preserveAspectRatio="none" aria-hidden="true"><path class="w-soft" d="M0 70C180 10 360 8 560 52s420 66 600 22 220-58 280-60v136H0z"/><path class="w-base" d="M0 121C200 81 380 77 580 111C780 145 980 157 1170 119C1300 93 1380 79 1440 79V150H0z"/><path class="w-orange" d="M0 104c200-58 380-44 590-8s420 44 600-2 200-44 250-42v30c-60 0-140 14-270 40-190 38-390 26-590-8S200 84 0 124z"/></svg>
<div class="wrap foot-grid">
<div class="foot-col foot-brand">
<a class="logo" href="index.html" aria-label="VolumeCalc home"><svg viewBox="0 0 44 44" aria-hidden="true"><defs><linearGradient id="lg2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ee7a1f"/><stop offset="1" stop-color="#b84300"/></linearGradient></defs><rect width="44" height="44" rx="11" fill="url(#lg2)"/><path d="M22 10l10.500 6v12L22 34l-10.500-6V16zM11.500 16L22 22l10.500-6M22 22v12" fill="none" stroke="#fff" stroke-width="2.600" stroke-linejoin="round"/></svg><span><b>VOLUMECALC</b><small>Volume Calculator Online</small></span></a>
<p>A free and easy-to-use volume calculator. Calculate the volume of cubes, boxes, cylinders, spheres and more.</p>
<p class="foot-mail">{ic("M3 5.500h18v13H3zM3 6.500l9 7 9-7")}{MAILTO}</p>
<ul class="social">{SOCIAL}</ul>
</div>
{foot_links('Main Pages','pages',[('index.html','Home'),('index.html#calculator','Calculator'),('volume-calculator-guide.html','Guide'),('about.html','About Us'),('contact.html','Contact Us')])}
{foot_links('Popular Tools','tools',[(shape_url(k),n+' Volume Calculator') for k,n in [('box','Box'),('cylinder','Cylinder'),('sphere','Sphere'),('cone','Cone'),('tube','Tube / Pipe')]]+[('concrete-volume-calculator.html','Concrete Volume Calculator')])}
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
CUBE='M12 2.500l8.500 4.800v9.400L12 21.500l-8.500-4.800V7.300zM3.500 7.300L12 12l8.500-4.700M12 12v9.500'
# Tools menu: link, name, what it does, picture and its size. Pictures named h_ are cut-outs, so they are shown whole
TOOLS=[('index.html#plan','Shape total and bags','Add up shapes and count bags','slab',1000,800),('volume-converter.html','Unit converter','Feet, liters, gallons and more','h_convert',881,717),('volume-formulas.html','Volume formulas','One formula for each shape','h_formulas',1036,618),('quick-tables.html','Quick tables','Beds, slabs, pools and units','h_tables',678,864),('index.html#measure','How to measure','See where the tape goes','h_guide',814,873),('index.html#by-hand','Volume by hand','Follow the sum step by step','garden',1000,800),('index.html#faq','Common questions','Short answers to what people ask','h_about',793,1017)]
# Author, shown in the header, on articles and on the author page. To use a photo, put a square picture in images/ and change AUTHOR_PIC
AUTHOR,AUTHOR_ROLE,AUTHOR_PIC='Ethan Miller','Math Tools Creator','images/ethan-miller.webp'
AUTHOR_SMALL='images/ethan-miller-small.webp' # 144 px copy for the header and articles
HERO_SET='srcset="images/volume-calculator-shapes-1000.webp 1000w, images/hero.webp 2080w"' # phones get the small copy
# Menu icons
NAV={'Home':'M4 11l8-7 8 7M6 9.500V20h12V9.500M10 20v-5.500h4V20','Calculator':'M6 3h12v18H6zM9 7h6M9 11.500h.01M12 11.500h.01M15 11.500h.01M9 14.500h.01M12 14.500h.01M15 14.500h.01M9 17.500h.01M12 17.500h3','Blog':'M4 20h4L19.500 8.500l-4-4L4 16zM13 7l4 4','Tools':'M4 4h6.500v6.500H4zM13.500 4H20v6.500h-6.500zM4 13.500h6.500V20H4zM13.500 13.500H20V20h-6.500z','Guide':'M12 6.500C10 5 7 4.500 3.500 4.500v14c3.500 0 6.500.500 8.500 2 2-1.500 5-2 8.500-2v-14C17 4.500 14 5 12 6.500zM12 6.500v14','About':'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 11v5.500M12 7.500h.01','Contact':'M3 5.500h18v13H3zM3 6.500l9 7 9-7'}
SVGS=dict(re.findall(r"^  (\w+): \{ name:.*?svg: `(.*?)`",open('calculator.js').read(),re.S|re.M))
def shape_icon(k): return '<svg class="mi" viewBox="40 8 200 150" aria-hidden="true">'+''.join(re.findall(r'<(?:path|circle|ellipse|rect)[^>]*class="s[^"]*"[^>]*/>',SVGS[k]))+'</svg>'
PAGES_CSS='<link rel="stylesheet" href="pages.css">\n'
# Building material calculators (pages made in materials.py)
CONSTR=[(n,n.lower()+'-volume-calculator.html') for n in ('Concrete','Cement','Sand','Gravel','Soil','Excavation','Slab','Footing')]
CONVS=[(n+' Converter',f+'-converter.html') for n,f in (('Liters to KG','liters-to-kg'),('Liters to Gallons','liters-to-gallons'),('Liters to Cubic Meters','liters-to-cubic-meters'),('Liters to Cubic Feet','liters-to-cubic-feet'),('Liters to mL','liters-to-ml'),('Liters to Fluid Ounces','liters-to-fluid-ounces'),('Liters to Cups','liters-to-cups'),('mL to Tablespoons','ml-to-tablespoons'),('Cups to Grams','cups-to-grams'))]+[('Tank Capacity Calculator','tank-capacity-calculator.html')]
exec(open('_src/seo.py').read())

# Little drawings for the converter cards: a "from" picture, an arrow and a "to" picture
CART={
 'bottle':'<path class="f" d="M16 2h12v8l6 8v30H10V18l6-8z"/><path class="w" d="M10 30h24v18H10z"/>',
 'weight':'<path class="f" d="M12 14h20l8 34H4z"/><circle class="f" cx="22" cy="9" r="5"/>',
 'jug':'<path class="f" d="M8 12q0-8 8-8h10l4 8h4v36H8z"/><path class="f" d="M34 18h6v14h-6"/><path class="w" d="M8 28h26v20H8z"/>',
 'cube':'<path class="f" d="M4 18l18-10 18 10v22l-18 10-18-10z"/><path class="l" d="M4 18l18 10 18-10M22 28v22"/>',
 'beaker':'<path class="f" d="M8 4h28M12 4v38a6 6 0 0 0 6 6h8a6 6 0 0 0 6-6V4"/><path class="w" d="M12 26h20v16a6 6 0 0 1-6 6h-8a6 6 0 0 1-6-6z"/><path class="l" d="M12 14h6M12 20h4M12 32h6"/>',
 'glass':'<path class="f" d="M8 4h28l-4 44H12z"/><path class="w" d="M10 22h24l-2 26H12z"/>',
 'cup':'<path class="f" d="M6 14h28v24a10 10 0 0 1-10 10h-8A10 10 0 0 1 6 38z"/><path class="f" d="M34 20h4a6 6 0 0 1 0 12h-4"/><path class="l" d="M14 4q-3 4 0 7M22 4q-3 4 0 7"/>',
 'spoon':'<ellipse class="f" cx="22" cy="14" rx="10" ry="12"/><path class="f" d="M19 25h6l-1 25h-4z"/>',
 'scale':'<path class="f" d="M4 32h36v16H4z"/><path class="f" d="M8 26h28v6H8z"/><circle class="w" cx="22" cy="40" r="5"/><path class="f" d="M12 26q10-22 20 0"/>',
 'tank':'<path class="f" d="M6 10v32a16 6 0 0 0 32 0V10"/><ellipse class="f" cx="22" cy="10" rx="16" ry="6"/><path class="w" d="M6 26a16 6 0 0 0 32 0v16a16 6 0 0 1-32 0z"/>',
 'ruler':'<path class="f" d="M2 30l30-30 12 12-30 30z"/><path class="l" d="M10 22l4 4M16 16l3 3M22 10l4 4M28 4l3 3"/>',
}
CONV_CARDS={'liters-to-kg':('bottle','L','weight','kg','Volume of a liquid into its weight'),'liters-to-gallons':('bottle','L','jug','gal','US and UK gallons'),'liters-to-cubic-meters':('bottle','L','cube','m³','For tanks and water bills'),
 'liters-to-cubic-feet':('bottle','L','cube','ft³','For bags, fridges and storage'),'liters-to-ml':('bottle','L','beaker','mL','For drinks and medicine'),'liters-to-fluid-ounces':('bottle','L','glass','fl oz','US and UK fluid ounces'),
 'liters-to-cups':('bottle','L','cup','cups','US, metric and UK cups'),'ml-to-tablespoons':('beaker','mL','spoon','tbsp','Spoons for recipes'),'cups-to-grams':('cup','cups','scale','g','Flour, sugar, butter and more'),'tank-capacity':('ruler','size','tank','L','Tank size into liters and gallons')}
def conv_art(a,la,b,lb): return f'<svg class="conv-art" viewBox="0 0 160 78" aria-hidden="true"><g transform="translate(14 4)">{CART[a]}</g><text x="36" y="72">{la}</text><path class="arrow" d="M66 30h24M84 24l6 6-6 6"/><g transform="translate(102 4)">{CART[b]}</g><text x="124" y="72">{lb}</text></svg>'
def conv_cards(): return '<div class="conv-cards">'+''.join(f'<a href="{h}">{conv_art(*CONV_CARDS[h.replace("-converter.html","").replace("-calculator.html","")][:4])}<b>{n}</b><small>{CONV_CARDS[h.replace("-converter.html","").replace("-calculator.html","")][4]}</small></a>' for n,h in CONVS)+'</div>'
def page(fn,title,desc,main,script='',kind=''):
    main,seo_head=seo(fn,title,desc,main,kind)
    cur={'index.html':'Home','volume-calculator-guide.html':'Guide','about.html':'About','contact.html':'Contact','author.html':'Author'}.get(fn,'Blog' if fn.startswith('blog') else None)
    link=lambda h,n:f'<a href="{h}"{" aria-current=page" if n==cur else ""}>{ic(NAV[n])}{n}</a>'
    calcs=f'<a class="all" href="index.html#calculator">{ic(NAV["Calculator"])}Volume Calculator (all shapes)</a>'+''.join(f'<a href="{shape_url(k)}"{" aria-current=page" if fn==shape_url(k) else ""}>{shape_icon(k)}{n} Volume Calculator</a>' for k,n in [('box','Box'),('cube','Cube'),('cylinder','Cylinder'),('sphere','Sphere'),('cone','Cone'),('pyramid','Pyramid'),('hemisphere','Hemisphere'),('capsule','Capsule'),('prism','Triangular Prism'),('tube','Pipe')])
    calcs+='<p class="nav-group">Construction</p>'+''.join(f'<a href="{h}"{" aria-current=page" if fn==h else ""}>{ic(NAV["Tools"])}{n} Volume Calculator</a>' for n,h in CONSTR)
    calcs+='<p class="nav-group">Converters</p>'+''.join(f'<a href="{h}"{" aria-current=page" if fn==h else ""}>{ic(NAV["Tools"])}{n}</a>' for n,h in CONVS)
    nav1=link('index.html','Home')+f'<details class="tools wide"><summary>{ic(NAV["Calculator"])}Calculator {ic("M6 9l6 6 6-6")}</summary><div>{calcs}</div></details>'+link('blog.html','Blog')
    nav2=link('volume-calculator-guide.html','Guide')+link('about.html','About')+link('contact.html','Contact')
    tools='<div class="mega-grid">'+''.join(f'<a href="{h}"{" aria-current=page" if h==fn else ""}><img src="images/{i}.webp" alt="" width="{w}" height="{v}" loading="lazy"{" class=cut" if i[:2]=="h_" else ""}><span><b>{n}</b><small>{s}</small></span></a>' for h,n,s,i,w,v in TOOLS)+'</div><div class="mega-links"><b>Converters</b>'+''.join(f'<a href="{h}"{" aria-current=page" if h==fn else ""}>{n.replace(" Converter","")}</a>' for n,h in CONVS)+f'</div><p><a class="btn-go" href="index.html#calculator">{ic(CUBE)}Calculate a volume</a></p>'
    url=BASE+('' if fn=='index.html' else fn)
    open(fn,'w').write(pics(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{"article" if kind=="post" or fn==GUIDE else "website"}">
<meta property="og:site_name" content="VolumeCalc">
<meta property="og:url" content="{url}">
{seo_head}<link rel="icon" href="favicon.svg" type="image/svg+xml">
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
<nav aria-label="Main">{nav1}<details class="tools mega"><summary>{ic(NAV['Tools'])}Tools {ic('M6 9l6 6 6-6')}</summary><div>{tools}</div></details>{nav2}</nav>
<form class="search" id="site-search" role="search">{ic('M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.500 15.500L20 20')}<input id="search" type="search" placeholder="Search..." aria-label="Search this site" autocomplete="off"><ul id="search-results" hidden></ul></form>
</div>
<a class="who" href="author.html" aria-label="Author: {AUTHOR}, {AUTHOR_ROLE}"{" aria-current=page" if cur=="Author" else ""}><img src="{AUTHOR_SMALL}" alt="" width="144" height="144"><span><b>{AUTHOR}</b><small>{AUTHOR_ROLE}</small></span></a>
<button type="button" class="round find" aria-expanded="false" aria-controls="site-search" aria-label="Search this site">{ic('M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.500 15.500L20 20')}</button>
<button type="button" class="round theme" role="switch" aria-checked="false" aria-label="Dark mode"><span>{ic('M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2.500v2M12 19.500v2M2.500 12h2M19.500 12h2M5.300 5.300l1.400 1.400M17.300 17.300l1.400 1.400M5.300 18.700l1.400-1.400M17.300 6.700l1.400-1.400')}</span><span>{ic('M20 14.500A8 8 0 0 1 9.500 4a8 8 0 1 0 10.500 10.500z')}</span></button>
<button type="button" class="btn menu" aria-expanded="false" aria-controls="head-panel" aria-label="Menu">{ic('M4 7h16M4 12h16M4 17h16')}<span>Menu</span></button>
</div></header>
<main id="main"{f' class="inner {kind}"' if kind else ""}>
{main}
</main>
{FOOT}
</body>
</html>
'''))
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
exec(open('_src/scenes.py').read())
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
exec(open('_src/measure.py').read())
more=f'''<section class="block" id="how">
<h2>How to use the volume calculator</h2>
{USE}
</section>

<section class="block" id="measure">
<h2>How to measure properly</h2>
<p class="lead">The formula never gets it wrong, but a tape measure can. These habits prevent most bad answers.</p>
{MEASURE}
</section>

<section class="block" id="by-hand">
<h2>Working out volume by hand</h2>
{BYHAND}
</section>

<section class="block" id="tables">
<h2>Quick tables for common jobs</h2>
<p class="lead">In a hurry? Find the size closest to yours. These figures are rounded, so use the calculator for your exact measurements. Choose a row to see its real size next to a person 6 feet tall.</p>
{QUICK}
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
posts=[
('blog-soil-for-raised-bed.html','garden','Wooden raised garden bed filled with soil and young plants','How Much Soil Do You Need for a Raised Bed?','Work out how much soil a raised bed needs in cubic feet, how many bags to buy, and how to spend less on a deep bed.','box','''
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
<p>Check the bag label for the volume, not only the weight. Wet soil weighs more than dry soil, so two bags of the same weight can fill very different spaces.</p>
<p>For other sizes, see the <a href="quick-tables.html#garden">garden bed soil table</a>. If your planter is round, use the <a href="cylinder-volume-calculator.html">cylinder volume calculator</a> instead.</p>'''),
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
<p>If the slab has thicker edges or footings, treat them as separate boxes. Work out each one and add it to your total.</p>
<p>For other sizes, see the <a href="quick-tables.html#concrete">concrete slab table</a>. Adding a ramp? Use the <a href="triangular-prism-volume-calculator.html">triangular prism volume calculator</a>. For round post holes, use the <a href="cylinder-volume-calculator.html">cylinder volume calculator</a>.</p>'''),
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
<p>Use your gallon figure with the dosing chart on the product label, and always follow the label's safety directions. If the water level drops, work out the volume again, because a half-full pool needs half the dose.</p>
<p>For other sizes, see the <a href="quick-tables.html#pools">round pool gallons table</a>, or enter your own numbers in the <a href="cylinder-volume-calculator.html">cylinder volume calculator</a>.</p>''')]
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
<img src="images/hero.webp" {HERO_SET} sizes="15rem" alt="An orange cube and cone with a cream cylinder and pyramid on a round stand" width="2080" height="1560" loading="lazy">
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
{chr(10).join(f'<article>{img(n,a)}<h3>{t}</h3><p class="formula">{f}</p><p>{d}</p>{tr("Try this example",**k)}<p class="card-link"><a href="{shape_url(k["shape"])}">{t} volume calculator</a></p></article>' for n,a,t,f,d,k in cards)}
</div>
<h3 style="margin-top:3rem">Four more shapes</h3>
<div class="scroll"><table class="list"><thead><tr><th scope="col">Shape</th><th scope="col">Formula</th><th scope="col">Good for</th></tr></thead><tbody>
{''.join(f'<tr><th scope="row"><a href="{shape_url(k)}">{a}</a></th><td>{b}</td><td>{c}</td></tr>' for (a,b,c),k in zip(formulas,['hemisphere','capsule','prism','tube']))}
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

<section class="block" id="guides">
<h2>Guides for common projects</h2>
<p class="lead">Want the whole job explained? Each article works through a real example. For the basics, start with <a href="volume-calculator-guide.html">how to calculate volume</a>.</p>
<div class="shape-cards">
{''.join(f'<article>{img(o[1],o[2])}<h3><a href="{o[0]}">{o[3]}</a></h3><p>{o[4]}</p></article>' for o in posts)}
</div>
</section>

<section class="block" id="construction">
<h2>Construction calculators</h2>
<p>Work out materials for building and garden jobs, with bags, tons and truck loads as well as the volume.</p>
<ul class="more-shapes">{''.join(f'<li><a href="{h}">{n} volume calculator</a></li>' for n,h in CONSTR)}</ul>
</section>

<section class="block" id="converters">
<h2>Volume converters</h2>
<p>Quick converters for liters, gallons, cups, spoons and weights, plus a tank capacity calculator.</p>
{conv_cards()}
</section>

<section class="block" id="all-calculators">
<h2>All volume calculators and tools</h2>
<ul class="more-shapes">{''.join(f'<li><a href="{shape_url(k)}">{a} volume calculator</a></li>' for k,a in [('box','Box'),('cube','Cube'),('cylinder','Cylinder'),('sphere','Sphere'),('cone','Cone'),('pyramid','Pyramid'),('hemisphere','Hemisphere'),('capsule','Capsule'),('prism','Triangular prism'),('tube','Pipe')])}<li><a href="volume-converter.html">Volume unit converter</a></li>{''.join(f'<li><a href="{h}">{n}</a></li>' for n,h in CONVS)}{''.join(f'<li><a href="{h}">{n} volume calculator</a></li>' for n,h in CONSTR)}<li><a href="volume-formulas.html">Volume formulas with diagrams</a></li><li><a href="quick-tables.html">Quick volume tables</a></li><li><a href="blog.html">Volume tips and articles</a></li></ul>
</section>

<section class="block faq faq-home" id="faq">
<header><p class="faq-kick">Got questions?</p><h2>Frequently Asked <span>Questions</span></h2><p>Everything you need to know about the volume calculator, from units and shapes to ordering the right amount of material.</p></header>
{faq_groups()}
<p class="faq-more">Want more detail on measuring? Read the <a href="volume-calculator-guide.html">full guide to volume</a>.</p>
</section>
</div>'''
page('index.html','Volume Calculator: 10 Shapes, Steps &amp; Unit Converter','Free volume calculator for 10 shapes. Get cubic feet, cubic meters, liters and gallons with the steps shown, plus a bag counter and unit converter.',home,'<script src="calculator.js" defer></script>\n')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shapes.py')).read())
exec(open(os.path.join(HERE,'materials.py')).read())
exec(open(os.path.join(HERE,'inner.py')).read())
exec(open(os.path.join(HERE,'converters.py')).read())
sh=[('Cube','cube'),('Box','box'),('Cylinder','cylinder'),('Sphere','sphere'),('Cone','cone'),('Pyramid','pyramid'),('Hemisphere','hemisphere'),('Capsule','capsule'),('Triangular prism','prism'),('Tube or pipe','tube')]
idx=[[f'{a} volume calculator','Calculator',shape_url(b)] for a,b in sh]
idx+=[[a,'Home page','index.html#'+b] for a,b in [('Add up several shapes','plan'),('How many bags? Soil, gravel and concrete','plan'),('Unit converter: feet, yards, meters, liters, gallons','converter'),('Volume formulas','formulas'),('How to use the calculator','how'),('How to measure properly','measure'),('Working out volume by hand','by-hand'),('Garden bed soil table','tables'),('Concrete slab table','tables'),('Round pool gallons table','tables'),('Unit conversion table','tables'),('Volume, area, capacity and weight','differences'),('Why materials settle','settling')]]
idx+=[[html.unescape(q),'FAQ',f'index.html#q{i}'] for i,(q,a) in enumerate(faq,1)]
idx+=[[html.unescape(h),'Guide','volume-calculator-guide.html#'+i] for i,h in re.findall(r'<h[23] id="([^"]+)">(.*?)</h',art)]
idx+=[[q,SNAME[k]+' calculator',surl(k)+f'#q{i}'] for k in ORDER for i,(q,a) in enumerate(SP[k]['faq'],1)]
idx+=[[f'{MNAME[k]} volume calculator','Calculator',murl(k)] for k in MAT_ORDER]
idx+=[[q,MNAME[k]+' calculator',murl(k)+f'#q{i}'] for k in MAT_ORDER for i,(q,a) in enumerate(MAT[k]['faq'],1)]
idx+=[[n,'Converter',h] for n,h in CONVS]
idx+=[[q,CV[k]['name']+' converter',curl_(k)+f'#q{i}'] for k in CV_ORDER for i,(q,a) in enumerate(CV[k]['faq'],1)]
idx+=[[o[3],'Blog',o[0]] for o in posts]+[['Blog','Page','blog.html'],[f'Author: {AUTHOR}','Page','author.html']]
idx+=[['Volume converter','Page','volume-converter.html'],['Volume formulas for 10 shapes','Page','volume-formulas.html'],['Quick tables: soil, concrete, pools and units','Page','quick-tables.html'],['Terms of Use','Page','terms.html']]
idx+=[['About VolumeCalc','Page','about.html'],['Contact','Page','contact.html'],['Privacy','Page','privacy.html']]
import os
tpl=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'site.tpl.js')).read()
open('site.js','w').write(tpl.replace('__INDEX__',json.dumps(idx,ensure_ascii=False,indent=0).replace('[\n','[').replace('\n]',']').replace(',\n"',', "')))
open('sitemap.xml','w').write(sitemap(['',*[surl(k) for k in ORDER],*[murl(k) for k in MAT_ORDER],'volume-converter.html',*[h for n,h in CONVS],'volume-formulas.html','quick-tables.html','blog.html',*[o[0] for o in posts],'volume-calculator-guide.html','about.html','author.html','contact.html','privacy.html','terms.html']))
open('sitemap-pages.xml','w').write(open('sitemap.xml').read()) # same list under a second name, for Search Console
open('robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
