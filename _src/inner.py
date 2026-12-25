# Layouts for every page except the homepage. Runs inside build.py, after shapes.py.
BADGE=f'<a class="by" href="author.html" aria-label="Written by {AUTHOR}, {AUTHOR_ROLE}"><img src="{AUTHOR_SMALL}" alt="" width="144" height="144"><span><b>{AUTHOR}</b><small>{AUTHOR_ROLE}</small></span></a>'
read=lambda f:open(os.path.join(HERE,'content',f+'.html')).read().strip()
LOCK='M7 11V8a5 5 0 0 1 10 0v3M5.500 11h13v9.500h-13z'; MAIL='M3 6h18v12.500H3zM3 6.500l9 7 9-7'; BUG='M12 8v5M12 16.500h.01M12 3l9.500 17h-19z'
COPY='M9 3h7l4 4v9a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM7 7H5a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2v-1'
SWAP='M4 8h15M15 4l4 4-4 4M20 16H5M9 12l-4 4 4 4'; FIND='M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.500 15.500L20 20'; UP='M12 20V5M6 11l6-6 6 6'
RULER='<div class="ruler" aria-hidden="true"></div>'
def crumb(*parts):
    return '<nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li>'+''.join(f'<li><a href="{h}">{t}</a></li>' if h else f'<li aria-current="page">{t}</li>' for t,h in parts)+'</ol></nav>'
ART_ALT=dict(h_guide='Ruler, tape measure, orange box, cylinder and ball for measuring volume',h_about='Stacked 3D shapes: ball, capsule, cube, cylinder, cone and pyramid',h_contact='Orange envelope with a speech bubble',h_convert='Glass box and measuring jug holding the same orange liquid',h_formulas='Ten 3D shapes on two shelves, including a cylinder, sphere, cone, pyramid and ring',h_tables='Orange and cream cubes stacked into rising steps')
def art_img(name,w,h): return f'<img class="hero-art" src="images/{name}.webp" alt="{ART_ALT[name]}" width="{w}" height="{h}" fetchpriority="high">'
def toc(items,label='On this page'): return f'<details class="toc" open><summary>{label}</summary><nav aria-label="{label}"><ol>'+''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in items)+'</ol></nav></details>'
def shape_links(keys=ORDER): return '<ul class="shape-links">'+''.join(f'<li><a href="{surl(k)}">{icon(k)}<span>{SNAME[k]}</span></a></li>' for k in keys)+'</ul>'
def split(body,tag):
    """Split HTML at <tag id=...> headings: returns (before, [(id, title, html)])."""
    bits=re.split(rf'<{tag} id="([^"]+)">(.*?)</{tag}>',body,flags=re.S)
    return bits[0].strip(),[(bits[i],bits[i+1],bits[i+2].strip()) for i in range(1,len(bits),3)]
def with_ids(body): return re.sub(r'<(h[23])>(.*?)</\1>',lambda m:f'<{m[1]} id="{slug(m[2])}">{m[2]}</{m[1]}>',body)
TOOLS_JS='<script src="pages.js" defer></script>\n'

# ---------- Guide ----------
intro,secs=split(art,'h2')
intro=re.sub(r'<h1>.*?</h1>','',intro).strip()
first,rest=intro.split('</p>',1)
CIRCLE='''<svg class="dgm" viewBox="-14 -6 314 176" role="img" aria-label="A circle with its diameter across the middle and its radius from the center"><circle class="s" cx="145" cy="85" r="74"/><path class="m" d="M71 85h148"/><path class="h" d="M145 85L197 33"/><circle class="dot" cx="145" cy="85" r="4"/><text x="145" y="106">diameter</text><text x="148" y="50">radius</text></svg>'''
ELL='''<svg class="dgm" viewBox="-14 -6 314 176" role="img" aria-label="An L-shaped area split into two boxes, A and B"><path class="s" d="M40 20h200v60H40z"/><path class="s alt" d="M40 80h80v70H40z"/><path class="h" d="M40 80h80"/><text x="140" y="56">A</text><text x="80" y="121">B</text><text x="206" y="126">A + B = total</text></svg>'''
MEASURE_ART={'how-to-measure-length-width-and-height':dgm('box'),'how-to-measure-radius-and-diameter':CIRCLE,'measuring-irregular-shapes':ELL}
RIGHT={'mixing-units':('10 ft × 8 ft × 4 in = 320','10 × 8 × 0.33 ft = about 26.7 ft³'),'using-diameter-instead-of-radius':('π × 12² × 4 = 1,810 ft³','π × 6² × 4 = 452 ft³'),
 'forgetting-depth-or-thickness':('10 ft × 8 ft of mulch','10 ft × 8 ft × 2 in of mulch'),'choosing-the-wrong-shape':('Round pot as a box: 8 ft³','Round pot as a cylinder: 6.28 ft³'),'confusing-area-with-volume':('80 square feet of soil','80 ft² × 0.5 ft = 40 ft³')}
KEY={'cube':'cube','rectangular-box-cuboid':'box','cylinder':'cylinder','sphere':'sphere','cone':'cone','pyramid':'pyramid'}
out=[]
for i,t,b in secs:
    if i.startswith('common-shapes'):
        pre,hs=split(b,'h3')
        b=pre+''.join(f'<section class="g-shape" aria-labelledby="{a}">{dgm(KEY[a])}<div><h3 id="{a}">{h}</h3>{c}<p><a class="go" href="{surl(KEY[a])}">{SNAME[KEY[a]]} volume calculator {ic(ARROW)}</a></p></div></section>' for a,h,c in hs)
        b+=f'<p>Need a different shape? The <a href="volume-formulas.html">volume formulas page</a> covers all ten.</p>'
    elif i.startswith('which-measurements'):
        pre,hs=split(b,'h3'); b=pre+''.join(f'<section class="g-measure" aria-labelledby="{a}"><div><h3 id="{a}">{h}</h3>{c}</div>{MEASURE_ART[a]}</section>' for a,h,c in hs)
    elif i.startswith('common-mistakes'):
        pre,hs=split(b,'h3'); b=pre+''.join(f'<section class="g-wrong" aria-labelledby="{a}"><div><h3 id="{a}">{h}</h3>{c}</div><dl><div class="no"><dt>Wrong</dt><dd>{RIGHT[a][0]}</dd></div><div class="yes"><dt>Right</dt><dd>{RIGHT[a][1]}</dd></div></dl></section>' for a,h,c in hs)
    elif i.startswith('frequently'):
        pre,hs=split(b,'h3'); b='<div class="faq">'+pre+''.join(f'<details id="{a}"><summary>{h}</summary>{c}</details>' for a,h,c in hs)+'</div>'
    out.append(f'<section class="g-sec" aria-labelledby="{i}"><h2 id="{i}">{t}</h2>{b}</section>')
steps=[('Name the shape','Pick the simple shape that looks most like it.'),('Measure it','Take each side twice and write it down.'),('Use one unit','Turn inches into feet before you multiply.'),('Work it out','Use the formula, then add a little extra.')]
page('volume-calculator-guide.html','How to Calculate Volume: Formulas &amp; Measuring Guide','Learn how to measure and calculate volume by hand, with simple formulas, worked examples, unit conversions and common mistakes to avoid.',f'''<header class="g-hero"><div class="wrap">{crumb(('Guide',''))}
<div class="g-hero-in"><div><h1>Understanding Volume: How a Volume Calculator Can Help</h1><div class="lede">{first}</p></div>{BADGE}
<p class="acts"><a class="btn main" href="#common-shapes-and-their-volume-formulas">See the formulas</a><a class="btn" href="index.html#calculator">Open the calculator</a></p></div>{art_img('h_guide',814,873)}</div></div></header>
<div class="wrap"><ol class="g-steps">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in steps)}</ol>
<div class="g-body">{toc([(i,t) for i,t,b in secs])}<article class="prose">{rest.strip()}{''.join(out)}</article></div>
<section class="related"><h2>Calculators for each shape</h2>{shape_links()}</section></div>''',TOOLS_JS,'guide')

# ---------- About ----------
ab=read('about'); P=re.findall(r'<p>.*?</p>',ab,re.S)
feats=f'''<div class="a-feats">
<div class="f-shapes"><h3>Ten shapes</h3><p>From a simple box to a pipe wall.</p><div>{''.join(icon(k) for k in ORDER)}</div></div>
<div class="f-units"><h3>Eight units at once</h3><ul><li>ft³</li><li>yd³</li><li>in³</li><li>m³</li><li>cm³</li><li>liters</li><li>US gal</li><li>UK gal</li></ul></div>
<div class="f-mix"><h3>Mix your units</h3><p class="sum"><span>10 ft</span><i>×</i><span>10 ft</span><i>×</i><span>4 in</span></p><p>Type what the tape says. The conversion is done for you.</p></div>
<div class="f-bags"><h3>Bags and cost</h3><p>Add shapes together, then see how many bags to buy and what they come to.</p><p><a class="go" href="index.html#plan">Try the bag counter {ic(ARROW)}</a></p></div></div>'''
page('about.html','About VolumeCalc: A Free Volume Calculator','What VolumeCalc does, how the free volume calculator works out its results, and what to keep in mind when you use them for a project.',f'''<header class="a-hero"><div class="wrap">{crumb(('About',''))}<div class="a-hero-in"><h1><span class="small">About VolumeCalc</span> Less guessing.<br>Better measuring.</h1>{art_img('h_about',793,1017)}<div class="lede">{P[0]}</div></div></div></header>
<div class="wrap">
<section class="a-why"><h2>Why this calculator exists</h2><div><p class="big-p">Guessing how much material to buy wastes money. Too much sits in the garage. Too little means another trip to the store.</p><p>The math behind volume isn't hard, but it's easy to slip up when you're holding a tape measure and mixing feet with inches. VolumeCalc was made to take care of that part, and to explain the answer in plain words.</p></div></section></div>
<section class="a-mission"><div class="wrap"><h2>Our mission</h2><p>To help anyone measure a space, trust the number, and buy the right amount the first time.</p></div></section>
<div class="wrap">
<section class="a-acc"><div><h2>How results are worked out</h2>{P[1]}<h3>What to keep in mind</h3>{P[2]}</div>
<figure class="a-proof"><figcaption>What you see for a tank 3 ft wide and 6 ft tall</figcaption><ol><li><span>Formula</span>π × radius² × height</li><li><span>Radius</span>3 ÷ 2 = 1.5 ft</li><li><span>Volume</span>π × 1.5² × 6 = 42.41 ft³</li><li><span>Converted</span>1,200.96 L or 317.26 US gal</li></ol></figure></section>
{RULER}
<section class="a-features"><h2>What you can do with it</h2>{feats}</section>
<section class="a-promise"><h2>Our commitment to you</h2><ul><li>{ic(LOCK)}<div><h3>Your numbers stay with you</h3><p>What you type is worked out in your browser. It isn't sent to us or saved. <a href="privacy.html">Read the privacy page</a>.</p></div></li><li>{ic(CHECK)}<div><h3>Every answer is explained</h3><p>You always see the formula and the steps, so you never have to take a result on trust.</p></div></li><li>{ic(BUG)}<div><h3>Found a problem?</h3>{P[3]}</div></li></ul></section>
<section class="a-end"><h2>Ready to measure something?</h2><p><a class="btn main" href="index.html">Open the calculator</a><a class="btn" href="author.html">Meet the author</a></p></section></div>''',TOOLS_JS,'about')

# ---------- Contact ----------
cq=[('My answer looks wrong. What should I check?','Check the units first, then make sure you entered the radius and not the diameter. The steps under the result show every number that was used.'),('Can you add a new shape or unit?','Suggestions are welcome. Tell us what you are measuring and which unit your supplier uses, as that helps the most.'),('Can you work out a project for me?','We can\'t check individual projects. For important jobs, ask your supplier or builder to confirm the amount.'),('What happens when I press Send?','Your own email app opens with your message ready to send to '+MAILTO+'. Nothing is sent until you press Send there. If no email app opens, write to the same address yourself.')]
def fld(i,label,tag,extra=''): return f'<div class="cf"><label for="c-{i}">{label}</label>{tag}<p class="cf-err" id="c-{i}-err"></p></div>'
page('contact.html','Contact VolumeCalc: Questions and Feedback','Contact VolumeCalc to report a problem with the volume calculator, ask a question, or suggest a new shape, unit or feature.',f'''<div class="c-split"><div class="c-left"><div>{crumb(('Contact',''))}<h1>Contact</h1><p class="lede">Found a wrong answer, or is there a shape or unit you'd like added? Please get in touch.</p><p class="c-mail">{ic(NAV['Contact'])}<span><small>Email us</small>{MAILTO}</span></p>{art_img('h_contact',852,902)}
<h2>What to include</h2><ul class="ticks"><li>The shape you chose</li><li>The measurements and units you entered</li><li>The answer you got, and the answer you expected</li></ul></div></div>
<div class="c-right"><div><h2>Send a message</h2>
<form id="contact-form" data-to="{EMAIL}" novalidate>
<div class="cf-two">{fld('name','Name <small>(optional)</small>','<input id="c-name" name="name" autocomplete="name" maxlength="80">')}{fld('email','Email <small>(optional)</small>','<input id="c-email" name="email" type="email" autocomplete="email" maxlength="120" aria-describedby="c-email-err">')}</div>
{fld('subject','Subject','<input id="c-subject" name="subject" required maxlength="100" aria-describedby="c-subject-err">')}
{fld('message','Message','<textarea id="c-message" name="message" rows="6" required minlength="10" maxlength="3000" aria-describedby="c-message-err c-note"></textarea>')}
<p class="cf-note" id="c-note">Pressing the button opens your email app with this message ready to send to {MAILTO}. Nothing is sent until you press Send there.</p>
<button class="btn main" type="submit">Send by email {ic(ARROW)}</button></form>
<div class="c-state" id="contact-state" role="status" tabindex="-1" hidden></div>
<noscript><p>Email us at {MAILTO}</p></noscript></div></div></div>
<div class="wrap"><section class="c-info"><h2>Other ways to find us</h2><dl><div><dt>Email</dt><dd>{MAILTO}</dd></div><div><dt>Report a problem</dt><dd><a href="https://github.com/aliyankhaliq32-web/Volume-Calculator-/issues">See all reports on GitHub</a></dd></div><div><dt>Project</dt><dd><a href="https://github.com/aliyankhaliq32-web/Volume-Calculator-">VolumeCalc on GitHub</a></dd></div><div><dt>Author</dt><dd><a href="author.html">{AUTHOR}</a></dd></div></dl></section>
<section class="c-faq faq"><div><h2>Before you write</h2><p>Many questions are already answered in the <a href="index.html#faq">FAQ</a>. You can also read <a href="about.html">how VolumeCalc works</a>.</p></div><div>{''.join(f'<details id="cq{x}"><summary>{a}</summary><p>{b}</p></details>' for x,(a,b) in enumerate(cq,1))}</div></section></div>''',TOOLS_JS,'contact')

# ---------- Converter ----------
L3=FT3*1000
facts=[('Cubic feet','Liters',L3),('Liters','Cubic feet',1/L3),('Cubic feet','US gallons',FT3/GAL),('Cubic feet','Cubic yards',1/27),('Cubic yards','Cubic feet',27),('Cubic meters','Cubic feet',1/FT3),('Cubic meters','Liters',1000),('Cubic inches','Cubic feet',1/1728),('US gallons','Liters',GAL*1000),('UK gallons','Liters',4.54609),('UK gallons','US gallons',.00454609/GAL)]
sig=lambda x:f'{x:,.6g}' if x<1e5 else f'{x:,.0f}'
presets=[('ft3','l','Cubic feet to liters'),('ft3','usgal','Cubic feet to gallons'),('ft3','yd3','Cubic feet to yards'),('m3','ft3','Cubic meters to feet'),('in3','ft3','Cubic inches to feet'),('usgal','l','Gallons to liters')]
def rtable(cap,head,rows,cls=''): return f'<div class="rt {cls}" tabindex="0" role="region" aria-label="{cap}"><table><caption>{cap}</caption><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+str(r[0])+'</th>'+''.join(f'<td>{c}</td>' for c in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
page('volume-converter.html','Volume Converter: Cubic Feet, Liters &amp; Gallons','Free volume converter. Change cubic feet, yards, inches and meters into liters, US gallons and UK gallons, with a table of common conversions.',f'''<header class="v-hero"><div class="wrap">{crumb(('Volume converter',''))}<div class="v-head"><div><h1>Volume converter</h1><p class="lede">The same amount, in whichever unit you need.</p></div>{art_img('h_convert',881,717)}</div>
<div class="v-work" id="converter"><div class="v-in"><label for="amount">Amount</label><input id="amount" type="number" inputmode="decimal" min="0" step="any" value="1"><label for="from">From</label><select id="from"></select></div>
<button type="button" id="swap" class="v-swap" aria-label="Swap units" title="Swap units">{ic(SWAP)}</button>
<div class="v-out"><span class="v-label">Result</span><p id="converted" aria-live="polite"></p><label for="to">To</label><select id="to"></select><button type="button" class="btn" id="copy-conv">{ic(COPY)}Copy result</button></div>
<p class="v-line" id="conv-line"></p></div>
<div class="v-presets" role="group" aria-label="Common conversions">{''.join(f'<button type="button" data-conv="{a},{b}">{t}</button>' for a,b,t in presets)}</div><p class="sr" id="conv-status" role="status"></p></div></header>
<noscript><p class="wrap">The converter needs JavaScript. You can use the table below by hand.</p></noscript>
<div class="wrap"><section class="v-all"><h2>In every unit</h2><dl id="conv-all"></dl></section>
<section class="v-ref"><div><h2>Common conversions</h2><p>To convert by hand, find your unit on the left and multiply by the number on the right.</p><p>To go back the other way, divide by the same number.</p><p>Ordering by the yard? See <a href="blog-concrete-for-slab.html">how much concrete a slab needs</a>. Filling a pool? See <a href="blog-round-pool-gallons.html">how many gallons it holds</a>.</p></div>{rtable('Multiply by these numbers to convert',['From','To','Multiply by'],[[a,b,sig(c)] for a,b,c in facts])}</section>
{RULER}
<section class="v-why"><h2>Why the numbers look odd</h2><div class="v-cols"><div class="v-cube"><svg class="dgm" viewBox="0 0 220 200" role="img" aria-label="A cubic yard drawn as a cube three blocks wide, three high and three deep"><path class="s" d="M20 70h110v110H20zM20 70l55-45h110l-55 45zM130 70l55-45v110l-55 45z"/><path class="g" d="M56.700 70v110M93.300 70v110M20 106.700h110M20 143.300h110M56.700 70l55-45M93.300 70l55-45M38.300 55h110M56.700 40h110M148.300 55v110M166.700 40v110M130 106.700l55-45M130 143.300l55-45"/></svg></div>
<div><h3>A cubic yard is 27 cubic feet, not 3</h3><p>A yard is 3 feet long. A cubic yard is 3 feet long, 3 feet wide and 3 feet high, so it holds 3 × 3 × 3 = 27 blocks of one cubic foot.</p><h3>Cubic feet to inches works the same way</h3><p>There are 12 inches in a foot, and 12 × 12 × 12 = 1,728 cubic inches in a cubic foot.</p></div>
<div><h3>Liters and cubic meters</h3><p>These were designed to fit together. A cubic meter is exactly 1,000 liters, and a liter is exactly 1,000 cubic centimeters. You only need to move the decimal point.</p><h3>Two kinds of gallon</h3><p>A US gallon is about 3.785 liters and a UK gallon is about 4.546. Check which one your product label means, because the difference is about 20%.</p></div></div></section>
<section class="related"><h2>Single converters</h2><p>Need just one conversion? These pages go straight to it, with tables and tips.</p><ul class="more-shapes">{''.join(f'<li><a href="{h}">{n}</a></li>' for n,h in CONVS)}</ul></section>
<section class="related"><h2>Don't know the volume yet?</h2><p>Choose a shape and work it out from your measurements, or look up a common size in the <a href="quick-tables.html">quick volume tables</a>.</p>{shape_links()}</section></div>''','<script src="calculator.js" defer></script>\n'+TOOLS_JS,'converter')

# ---------- Formulas ----------
VARS={'box':['length: the longest side','width: the shorter side','height: from bottom to top'],'cube':['side: any edge, as they are all equal'],'cylinder':['radius: half the width of the circle','height: from base to top'],'sphere':['radius: from the center to the surface'],'cone':['radius: half the width of the base','height: straight up to the tip'],'pyramid':['base length and base width','height: straight up to the tip'],'hemisphere':['radius: half the width of the flat side'],'capsule':['radius: half the width','straight length: the part between the round ends'],'prism':['triangle base and triangle height','length: how far the triangle runs'],'tube':['outer radius: to the outside wall','inner radius: to the inside wall','length: from end to end']}
USE={'box':'Rooms, garden beds, cartons and fish tanks','cube':'Storage cubes and square planters','cylinder':'Tanks, barrels, round pools and post holes','sphere':'Balls, globes and round tanks','cone':'Piles of gravel or sand, and funnels','pyramid':'Pyramid tents and pointed roofs','hemisphere':'Domes and round bowls','capsule':'Tanks with rounded ends, and pills','prism':'Attics, ramps and wedges','tube':'Pipe walls, rings and hollow columns'}
def fcard(k): return f'''<article class="fc fc-{k}" id="{SP[k]['file']}"><div class="fc-art">{dgm(k)}</div><div class="fc-txt"><h2>{SNAME[k]}</h2><p class="fc-f">{SP[k]['formula'].replace('Volume = ','')}</p><ul>{''.join(f'<li>{v}</li>' for v in VARS[k])}</ul><h3>Example</h3><p>{SP[k]['ex']}</p><p class="fc-use"><b>Used for:</b> {USE[k]}</p><a class="go" href="{surl(k)}">{SNAME[k]} volume calculator {ic(ARROW)}</a></div></article>'''
def pair(a,b,num,txt): return f'<li><div>{icon(a)}<span>{num}</span>{icon(b)}</div><p>{txt}</p></li>'
page('volume-formulas.html','Volume Formulas for 10 Shapes, With Diagrams','Volume formulas for 10 shapes, from boxes and cylinders to cones and pipes. Each has a labeled diagram, a worked example and a calculator.',f'''<header class="m-hero"><div class="wrap">{crumb(('Volume formulas',''))}<h1>Volume formulas</h1><p class="lede">Ten shapes, ten formulas. Each one comes with a diagram, a real example and a calculator.</p>{art_img('h_formulas',1036,618)}</div></header>
<nav class="m-jump" aria-label="Jump to a shape"><div class="wrap"><ul>{''.join(f'<li><a href="#{SP[k]["file"]}">{icon(k)}<span>{SNAME[k]}</span></a></li>' for k in ORDER)}</ul></div></nav>
<div class="wrap"><section class="m-key"><h2>How to read them</h2><dl><div><dt>π</dt><dd>Pi, about 3.14. It appears in every round shape.</dd></div><div><dt>r²</dt><dd>Squared: the number times itself. 3² is 3 × 3 = 9.</dd></div><div><dt>r³</dt><dd>Cubed: used three times. 3³ is 3 × 3 × 3 = 27.</dd></div></dl></section>
<div class="m-grid">{''.join(fcard(k) for k in ORDER)}</div>
<section class="m-rel"><h2>How the shapes fit together</h2><p>You don't have to remember every formula. Many are a simple share of another one with the same width and height.</p><ul>{pair('cone','cylinder','1/3','A cone is one-third of its cylinder.')}{pair('pyramid','box','1/3','A pyramid is one-third of its box.')}{pair('sphere','cylinder','2/3','A sphere is two-thirds of the cylinder it just fits inside.')}{pair('hemisphere','sphere','1/2','A hemisphere is half of a sphere.')}</ul></section>
<p class="m-more">New to this? Start with the <a href="volume-calculator-guide.html">guide to volume</a>, or look up common sizes in the <a href="quick-tables.html">quick tables</a>.</p></div>''',TOOLS_JS,'formulas')

# ---------- Quick tables ----------
ft=lambda v:n(v)+' ft³'
T=[('garden','Garden beds','Garden','Soil or mulch needed, in cubic feet',['Bed size','3 in deep','6 in deep','12 in deep'],[[f'{a} × {b} ft']+[ft(a*b*d/12) for d in (3,6,12)] for a,b in [(2,4),(3,6),(4,4),(4,8),(4,12),(5,10),(10,10),(10,20)]],'Divide by your bag size to get the number of bags.','index.html#plan','Count bags'),
('concrete','Concrete slabs, 4 in thick','Concrete','Concrete for a slab 4 inches thick',['Slab size','Cubic feet','Cubic yards','Cubic yards with 10% extra'],[[f'{a} × {b} ft',n(a*b/3),n(a*b/81),n(a*b/81*1.1)] for a,b in [(4,4),(6,8),(8,10),(10,10),(12,12),(10,20),(20,20)]],'Ready-mix concrete is usually ordered in cubic yards.','blog-concrete-for-slab.html','Read the concrete guide'),
('concrete-6','Concrete slabs, 6 in thick','Concrete','Concrete for a slab 6 inches thick',['Slab size','Cubic feet','Cubic yards','Cubic yards with 10% extra'],[[f'{a} × {b} ft',n(a*b/2),n(a*b/54),n(a*b/54*1.1)] for a,b in [(4,4),(6,8),(8,10),(10,10),(12,12),(10,20),(20,20)]],'Check local rules before you choose a thickness.','box-volume-calculator.html','Work out another size'),
('ramps','Concrete ramps',"Concrete",SP['prism']['tab'][2],SP['prism']['tab'][0],SP['prism']['tab'][1],'For a simple wedge with a straight slope.',surl('prism'),'Triangular prism calculator'),
('pools','Round pools','Water','Water in a round pool, filled 4 feet deep',['Pool width','Cubic feet','US gallons','Liters'],[[f'{w} ft',n(v,0),n(gal(v),0),n(LIT(v),0)] for w in (8,10,12,15,18,21,24) for v in [cylv(w,4)]],'Half the depth means half the water.','blog-round-pool-gallons.html','Read the pool guide'),
('tanks','Round tanks and barrels','Water',SP['cylinder']['tab'][2],SP['cylinder']['tab'][0],SP['cylinder']['tab'][1],'Multiply by the height of the liquid in feet.',surl('cylinder'),'Cylinder calculator'),
('pipes','Pipes','Water',SP['tube']['tab'][2],SP['tube']['tab'][0],SP['tube']['tab'][1],'Pipe names often differ from the true inner width.',surl('tube'),'Pipe calculator'),
('cartons','Boxes and cartons','Boxes',SP['box']['tab'][2],SP['box']['tab'][0],SP['box']['tab'][1],'Sizes are measured on the inside.',surl('box'),'Box calculator'),
('piles','Sand and gravel piles','Garden',SP['cone']['tab'][2],SP['cone']['tab'][0],SP['cone']['tab'][1],'Real piles are uneven, so treat these as estimates.',surl('cone'),'Cone calculator'),
('units','Unit conversions','Units','Volume units at a glance',['Unit','Equals'],[['1 cubic foot','1,728 cubic inches'],['1 cubic foot','about 28.32 liters, or 7.48 US gallons'],['1 cubic yard','27 cubic feet, or about 0.76 cubic meters'],['1 cubic meter','1,000 liters, or about 35.31 cubic feet'],['1 liter','1,000 cubic centimeters'],['1 US gallon','231 cubic inches, or about 3.79 liters'],['1 UK gallon','about 4.55 liters, or 1.2 US gallons']],'For any other amount, use the converter.','volume-converter.html','Open the converter')]
groups=['Garden','Concrete','Water','Boxes','Units']
page('quick-tables.html','Quick Volume Tables: Soil, Concrete, Pools &amp; Units','Searchable volume tables for garden beds, concrete slabs, round pools, tanks, pipes and boxes, plus a unit conversion reference.',f'''<header class="t-hero"><div class="wrap">{crumb(('Quick tables',''))}<div class="t-hero-in"><div><h1>Quick volume tables</h1><p class="lede">Common sizes, already worked out. Find the one closest to yours.</p></div>{art_img('h_tables',678,864)}</div></div></header>
<div class="t-bar"><div class="wrap"><div class="t-find">{ic(FIND)}<input id="table-search" type="search" placeholder="Try 10 × 10, gallons or 4 in" aria-label="Search the tables" autocomplete="off"></div><div class="chips" role="group" aria-label="Show tables for"><button type="button" aria-pressed="true" data-group="">All</button>{''.join(f'<button type="button" aria-pressed="false" data-group="{g}">{g}</button>' for g in groups)}</div></div></div>
<div class="wrap"><p class="t-count" id="table-count" role="status"></p><div class="t-list">{''.join(f'<section class="t-item" id="{i}" data-group="{g}"><div class="t-side"><h2>{t}</h2><p>{note}</p><a class="go" href="{h}">{lt} {ic(ARROW)}</a></div>{rtable(cap,head,rows)}</section>' for i,t,g,cap,head,rows,note,h,lt in T)}</div>
<div class="empty" id="table-empty" hidden><h2>No matching sizes</h2><p>Try a shorter search, or work out your exact size with the <a href="index.html#calculator">calculator</a>.</p><button type="button" class="btn" id="table-clear">Clear search</button></div>
<p class="t-foot">These figures are rounded, so use the <a href="index.html#calculator">calculator</a> for your exact measurements. To see the working, read the <a href="volume-formulas.html">volume formulas</a> or <a href="volume-calculator-guide.html">how to calculate volume</a>.</p></div>''',TOOLS_JS,'tables')

# ---------- Blog ----------
CAT={'blog-soil-for-raised-bed.html':'Garden','blog-concrete-for-slab.html':'Building','blog-round-pool-gallons.html':'Water'}
words=lambda h:len(re.sub('<[^>]+>',' ',h).split())
mins=lambda h:f'{max(1,round(words(h)/200))} min read'
entries=[(fn,im,alt,ti,de,CAT[fn],mins(body)) for fn,im,alt,ti,de,shp,body in posts]+[('volume-calculator-guide.html','boxes','Stack of cardboard moving boxes in different sizes','Understanding Volume: How a Volume Calculator Can Help','The full guide: what volume is, how to measure, six formulas with examples, and the mistakes to avoid.','Basics',mins(art))]
def entry(e,lead=False):
    fn,im,alt,ti,de,cat,rd=e
    return f'<article class="b-row{" b-lead-copy" if lead else ""}" data-cat="{cat}"><a class="b-pic" href="{fn}" tabindex="-1" aria-hidden="true">{img(im,alt)}</a><div><p class="meta"><span>{cat}</span>{rd}</p><h3><a href="{fn}">{ti}</a></h3><p>{de}</p></div></article>'
e=entries[0]
page('blog.html','Blog: Volume Tips for Home Projects | VolumeCalc','Short, practical articles on working out soil, concrete, pool water and more for home projects, each with a worked example you can follow.',f'''<header class="b-hero"><div class="wrap">{crumb(('Blog',''))}<h1>Blog</h1><p class="lede">Short, practical answers for the jobs people measure most. Just need a number? Open the <a href="index.html">volume calculator</a> or the <a href="quick-tables.html">quick tables</a>.</p></div></header>
<div class="wrap"><section class="b-feat" id="featured" aria-label="Featured article"><a class="b-pic" href="{e[0]}" tabindex="-1" aria-hidden="true">{img(e[1],e[2]).replace(' loading="lazy"','')}</a><div><p class="meta"><span>{e[5]}</span>{e[6]}</p><h2><a href="{e[0]}">{e[3]}</a></h2><p>{e[4]}</p><a class="btn main" href="{e[0]}">Read the article</a></div></section>
<section class="b-all"><div class="b-tools"><h2>All articles</h2><div class="chips" role="group" aria-label="Filter by topic"><button type="button" aria-pressed="true" data-cat="">All</button>{''.join(f'<button type="button" aria-pressed="false" data-cat="{c}">{c}</button>' for c in dict.fromkeys(x[5] for x in entries))}</div><div class="t-find">{ic(FIND)}<input id="blog-search" type="search" placeholder="Search articles" aria-label="Search articles" autocomplete="off"></div></div>
<p class="sr" id="blog-count" role="status"></p><div class="b-list">{entry(e,True)}{''.join(entry(x) for x in entries[1:])}</div>
<div class="empty" id="blog-empty" hidden><h3>Nothing found</h3><p>Try another word or topic.</p><button type="button" class="btn" id="blog-clear">Show all articles</button></div></section></div>''',TOOLS_JS,'blog')
DIG={'blog-soil-for-raised-bed.html':[('Bed','8 × 4 ft, 10 in deep'),('Soil needed','29.3 ft³ with 10% extra'),('2 ft³ bags','15')],'blog-concrete-for-slab.html':[('Slab','12 × 10 ft, 4 in thick'),('Concrete','1.63 yd³ with 10% extra'),('80 lb bags','74')],'blog-round-pool-gallons.html':[('Pool','15 ft wide, 4 ft of water'),('Water','about 5,288 US gal'),('Shortcut','width² × depth × 5.9')]}
for fn,im,alt,ti,de,shp,body in posts:
    body=with_ids(body); _,hs=split(body,'h2')
    rel=[x for x in entries if x[0]!=fn]
    page(fn,ti+(' | VolumeCalc' if len(ti)<46 else ''),de,f'''<article><header class="p-hero"><div class="wrap"><div>{crumb(('Blog','blog.html'),(CAT[fn],''))}<h1>{ti}</h1><p class="meta"><span>{CAT[fn]}</span><time datetime="2026-12-19">December 19, 2026</time> · {mins(body)}</p>{BADGE}</div><div class="p-pic">{img(im,alt).replace(' loading="lazy"','')}</div></div></header>
<div class="wrap"><div class="p-body"><div class="prose">{body}</div>
<aside class="p-side"><section class="p-dig"><h2>The short answer</h2><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in DIG[fn])}</dl><a class="btn main" href="index.html?shape={shp}#calculator">Work out yours</a></section>{toc([(i,t) for i,t,b in hs],'In this article')}</aside></div></div></article>
<section class="p-rel"><div class="wrap"><h2>Read next</h2><ul>{''.join(f'<li><a href="{x[0]}"><span>{x[5]} · {x[6]}</span>{x[3]}</a></li>' for x in rel)}</ul></div></section>''',TOOLS_JS,'post')

# ---------- Author ----------
PERSON='M12 4a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM4.500 20.500c.5-4 3.500-6 7.500-6s7 2 7.500 6z'
AUTHOR_TAGS=[('M4.500 5h15v11h-15zM2 19.500h20M10 8.500l-2 2 2 2M14 8.500l2 2-2 2','Web Developer'),(NAV['Calculator'],'Math Tools Creator'),(CUBE,'Geometry &amp; Volume')]
au=read('author'); AP=re.findall(r'<p>.*?</p>',au,re.S)
page('author.html',f'Author: {AUTHOR} | VolumeCalc',f'{AUTHOR} is the author at VolumeCalc, a free volume calculator for everyday projects. See the articles on soil, concrete, pools and measuring.',f'''<header class="u-hero"><div class="wrap">{crumb(('Author',''))}<div class="u-card"><img class="u-art" src="images/hero.webp" {HERO_SET} sizes="21rem" alt="" width="2080" height="1560">
<div class="u-in"><img class="u-pic" src="{AUTHOR_PIC}" alt="Portrait of {AUTHOR}" width="240" height="240"><div><p class="u-tag">{ic(PERSON)}About the author</p><h1>{AUTHOR}</h1><p class="u-role">Web Developer &amp; Math Tools Creator</p><div class="lede">{AP[0]}</div></div></div>
<ul class="u-pills">{''.join(f'<li>{ic(d)}{n}</li>' for d,n in AUTHOR_TAGS)}</ul><p class="u-note">{AUTHOR} is the pen name used on VolumeCalc, and the portrait is computer-generated.</p></div></div></header>
<div class="wrap u-body"><section><h2>Why this site exists</h2>{AP[1]}<h2>Get in touch</h2>{AP[2]}<p>You can also email {MAILTO}.</p></section><section><h2>Articles</h2><ul class="u-list">{''.join(f'<li><a href="{x[0]}"><span>{x[5]} · {x[6]}</span>{x[3]}</a></li>' for x in entries)}</ul></section></div>''',TOOLS_JS,'author')

# ---------- Legal ----------
def legal(fn,title,desc,h1,updated,iso,lead,body,other):
    body=with_ids(body); pre,hs=split(body,'h2')
    page(fn,title,desc,f'''<div class="wrap l-page" id="top">{crumb((h1,''))}<header><h1>{h1}</h1><p class="l-date">Last updated: <time datetime="{iso}">{updated}</time></p></header><div class="l-body">{toc([(i,t) for i,t,b in hs])}<article class="prose"><div class="l-lead">{lead}</div>{pre}{''.join(f'<section aria-labelledby="{i}"><h2 id="{i}">{t}</h2>{b}</section>' for i,t,b in hs)}<p class="l-end"><a href="#top">{ic(UP)}Back to top</a><a href="{other[0]}">{other[1]} {ic(ARROW)}</a></p></article></div></div>''',TOOLS_JS,'legal')
pr=re.sub(r'<h1>.*?</h1>','',read('privacy')).strip(); p1,prest=pr.split('</p>',1)
legal('privacy.html','Privacy Policy | VolumeCalc','How VolumeCalc handles your information: your measurements stay in your browser, with no accounts, ads or tracking.','Privacy','December 20, 2026','2026-12-20',p1+'</p>',prest.strip(),('terms.html','Terms of Use'))
te=re.sub(r'<h1>.*?</h1>|<p class="quiet">.*?</p>','',read('terms')).strip(); t1,trest=te.split('</p>',1)
legal('terms.html','Terms of Use | VolumeCalc','The terms for using VolumeCalc: a free volume calculator, offered as it is, with results you should check before you buy.','Terms of Use','December 19, 2026','2026-12-19',t1+'</p>',trest.strip(),('privacy.html','Privacy'))
