# Drawings for three homepage sections: measuring, working out by hand, and the quick tables
def tape(x1,y1,x2,y2):
    L=math.hypot(x2-x1,y2-y1); a=math.degrees(math.atan2(y2-y1,x2-x1)); k=max(2,round(L/9))
    ticks=''.join(f'M{L*i/k:.1f} -7v{8 if i%5==0 else 5}' for i in range(1,k))
    return f'<g transform="translate({x1} {y1}) rotate({a:.1f})"><rect class="t-band" y="-7" width="{L:.0f}" height="14" rx="1"/><path class="t-tick" d="{ticks}"/><path class="t-end" d="M0-11v22M{L:.0f}-11v22"/></g>'
def wrong(d): return f'<path class="t-bad" d="{d}"/>'
MEAS=[('Measure inside for capacity','To find what a tank, planter or box can hold, measure between the inner walls. Outside measurements include the thickness of the material.',
 '<path class="m-soft" d="M72 72h156v96H72z"/><path class="m-body" d="M48 60h24v108h156V60h24v132H48z"/>'+tape(72,116,228,116)+wrong('M48 36h204M48 28v16M252 28v16')),
('Measure outside for space','To find out if a box will fit in a car or on a shelf, use its widest outside points, including handles and lids.',
 '<path class="m-line" d="M76 112H52v36h24M224 112h24v36h-24"/><path class="m-body" d="M76 92h148v100H76z"/><path class="m-dark" d="M64 72h172v22H64z"/><path class="m-thin" d="M49 50v60M251 50v60"/>'+tape(49,40,251,40)+wrong('M76 168h148M76 160v16M224 160v16')),
('Find the true diameter','Move the tape across the circle until you get the largest number. That is the diameter, and half of it is the radius.',
 '<circle class="m-body" cx="150" cy="104" r="88"/><circle class="m-soft" cx="150" cy="104" r="76"/>'+wrong('M95 52h110M89 156h122')+tape(74,104,226,104)),
('No way to reach across?','Wrap a tape around the outside and divide that length by 3.14. This gives you the diameter of a pipe, post or tree trunk.',
 '<path class="m-body" d="M92 34v158h116V34z"/><ellipse class="m-soft" cx="150" cy="34" rx="58" ry="16"/><ellipse class="m-ring" cx="150" cy="34" rx="36" ry="9"/><ellipse class="m-ring" cx="150" cy="34" rx="15" ry="4"/><path class="t-band" d="M92 98q58 30 116 0v15q-58 30-116 0z"/><path class="t-band" d="M204 100l58 14v15l-58-14z"/><path class="t-tick" d="M104 103v6M116 107v8M128 110v6M140 112v6M152 113v8M164 112v6M176 110v6M188 106v8M214 102v6M226 105v8M238 108v6M250 111v6"/><path class="t-end" d="M262 109v25"/>'),
('Average an uneven depth','Measure the depth in four or five places, add the numbers together and divide by how many you took.',
 '<path class="m-body" d="M10 62h30c4 40 10 62 34 66s28 34 56 36 28-30 54-34 26 18 44 12 28-40 32-80h30v130H10z"/><path class="m-thin" d="M40 62h220"/>'+''.join(tape(x,62,x,y) for x,y in [(66,125),(108,157),(150,154),(192,129),(230,141)])),
('Measure height straight up','For a cone, pyramid or pile, height goes from the ground to the tip in a straight line. The sloping side is longer and gives too big an answer.',
 '<path class="m-body" d="M150 34l112 158H38z"/><path class="m-shade" d="M150 34l112 158H182z"/>'+wrong('M163 24l116 163M155 30l16-12M271 193l16-12')+tape(150,192,150,34))]
MEASURE='<p class="m-key"><span><svg viewBox="0 0 64 22" aria-hidden="true">'+tape(3,11,61,11)+'</svg>Put your tape here</span><span><svg viewBox="0 0 64 22" aria-hidden="true">'+wrong('M3 11h58M3 4v14M61 4v14')+'</svg>Not here</span></p><dl class="taped">'+''.join(f'<div><dt><span class="m-art"><svg viewBox="0 0 300 192" aria-hidden="true">{art}</svg></span>{h}</dt><dd>{t}</dd></div>' for h,t,art in MEAS)+'</dl>'

# Working out by hand: each step has its own picture, drawn at the same scale
ring='<circle class="h-line" cx="60" cy="45" r="38"/>'
cubes=''.join(f'<g transform="translate({i*30} 26) scale(.75)">{b}</g>' for i,b in enumerate([BLOCK]*3+['<path class="b-ghost" d="M4 14L20 5l16 9v18l-16 9-16-9zM4 14l16 9 16-9M20 23v18"/><path class="b-t" d="M4 27.100l16-9 16 9-16 9z"/><path class="b-l" d="M4 27.100l16 9V41L4 32z"/><path class="b-r" d="M36 27.100l-16 9V41l16-9z"/>']))
HAND=[('Halve the width to get the radius:','20 ÷ 2 =','10 inches.',ring+'<path class="h-dash" d="M22 45h38"/><path class="h-bold" d="M60 45h38"/><circle class="h-dot" cx="60" cy="45" r="4"/>'),
('Multiply the radius by itself:','10 × 10 =','100.',ring+'<path class="b-l" d="M60 7h38v38H60z"/><path class="h-bold" d="M60 45h38"/>'),
("Multiply by π:",'100 × 3.14 =',"314 square inches.",'<circle class="b-l" cx="60" cy="45" r="38"/>'+ring),
('Multiply by the depth:','314 × 18 =','5,652 cubic inches.','<path class="b-l" d="M22 13v64c0 5 17 9 38 9s38-4 38-9V13z"/><ellipse class="b-t" cx="60" cy="13" rx="38" ry="9"/>'),
('Divide by 1,728 to get cubic feet:','5,652 ÷ 1,728 =','about 3.27.',cubes)]
def bag(f,c):
    y=116-92*f
    return f'<clipPath id="{c}"><path d="M0 {y:.1f}h100V130H0z"/></clipPath><path class="g-bag" d="M16 14h68l-6 12c10 26 10 62 4 92H18c-6-30-6-66 4-92z"/><path class="g-soil" clip-path="url(#{c})" d="M16 14h68l-6 12c10 26 10 62 4 92H18c-6-30-6-66 4-92z"/><path class="g-edge" d="M16 14h68l-6 12c10 26 10 62 4 92H18c-6-30-6-66 4-92zM22 26h56"/><text x="50" y="84">2 ft³</text>'
BYHAND=f'''<div class="hand"><div class="hand-job"><p>You can do this with a pen and any basic calculator. Say you're filling a round planter that is 20 inches across and 18 inches deep.</p>
<svg viewBox="0 0 320 300" role="img" aria-label="A round planter, 20 inches across and 18 inches deep"><path class="b-l" d="M50 78v162c0 20 45 34 100 34s100-14 100-34V78z"/><path class="b-r" d="M190 109v161c36-5 60-16 60-30V78c0 14-24 26-60 31z"/><ellipse class="b-t" cx="150" cy="78" rx="100" ry="34"/><ellipse class="g-soil" cx="150" cy="81" rx="86" ry="26"/><path class="h-dim" d="M50 28h200M50 20v16M250 20v16M278 78v162M270 78h16M270 240h16"/><text x="150" y="18">20 in</text><text x="298" y="164" transform="rotate(90 298 160)">18 in</text></svg></div>
<ol>'''+''.join(f'<li><svg viewBox="0 0 120 90" aria-hidden="true">{art}</svg><p>{t} <span>{sum_}</span></p><b>{ans}</b>{"<em>That&#39;s the area of the base.</em>" if i==2 else ""}</li>' for i,(t,sum_,ans,art) in enumerate(HAND))+f'''</ol>
<div class="hand-end"><svg viewBox="0 0 210 126" aria-hidden="true">{bag(1,"bg1")}<g transform="translate(108)">{bag(.635,"bg2")}</g></svg><div><p>So two bags of 2 cubic feet will fill it, with a little left over. The calculator gives 5,654.87 cubic inches, because it uses a more exact value of π.</p>{tr('Try this example',shape='cylinder',r='10in',height='18in')}</div></div></div>'''

# Quick tables: every row has a drawing at the same scale as the others in its table
def plan(a,b,big,cls): k=44/big; return f'<svg viewBox="0 0 48 48" aria-hidden="true"><rect class="{cls}" x="{24-b*k/2:.1f}" y="{24-a*k/2:.1f}" width="{b*k:.1f}" height="{a*k:.1f}" rx="1.500"/></svg>'
def cube(m): return f'<svg viewBox="0 0 48 48" aria-hidden="true"><g transform="translate({24-20*m:.2f} {24-23*m:.2f}) scale({m:.3f})">{BLOCK}</g></svg>'
def deep(d): return f'<svg viewBox="0 0 48 34" aria-hidden="true"><path class="q-dirt" d="M6 {31-d*2.2:.1f}h36V31H6z"/><path class="q-box" d="M5 3v29h38V3"/></svg>'
def jobs(kind,title,cap,head,rows,note): return f'<section class="q q-{kind}"><h3>{title}</h3><div class="q-scroll"><table><caption>{cap}</caption><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row"><span>{r[0]}{r[1]}</span></th>'+''.join(f'<td>{c}</td>' for c in r[2:])+'</tr>' for r in rows)+f'</tbody></table></div><p>{note}</p></section>'
QUICK='<div class="quick">'+jobs('soil','Garden beds','Soil or mulch needed, in cubic feet',['Bed size']+[f'{deep(d)}{d} in deep' for d in (3,6,12)],
 [[plan(a,b,10,'q-dirt'),tr(f'{a} × {b} ft',shape='box',length=f'{b}ft',width=f'{a}ft',height='6in')]+[n(a*b*d/12)+' ft³' for d in (3,6,12)] for a,b in [(3,6),(4,4),(4,8),(5,10),(10,10)]],'Divide by your bag size to get the number of bags.')+jobs(
 'slab','Concrete slabs','Concrete for a slab 4 inches thick',['Slab size','Cubic feet','Cubic yards','Cubic yards with 10% extra'],
 [[plan(a,b,20,'q-stone'),tr(f'{a} × {b} ft',shape='box',length=f'{b}ft',width=f'{a}ft',height='4in'),n(a*b/3),n(a*b/81),n(a*b/81*1.1)] for a,b in [(4,4),(6,8),(10,10),(12,12),(20,20)]],'Ready-mix concrete is usually ordered in cubic yards.')+jobs(
 'pool','Round pools','Water in a round pool, filled 4 feet deep',['Pool width','Cubic feet','US gallons','Liters'],
 [[f'<svg viewBox="0 0 48 48" aria-hidden="true"><circle class="q-pool" cx="24" cy="24" r="{w*22/24:.1f}"/></svg>',tr(f'{w} ft',shape='cylinder',r=f'{n(w/2)}ft',height='4ft'),n(v,0),n(v*FT3/GAL,0),n(v*FT3*1000,0)] for w in (10,12,15,18,24) for v in [math.pi*(w/2)**2*4]],'Half the depth means half the water.')+jobs(
 'unit','Unit conversions','Volume units at a glance',['Unit','Equals'],
 [[cube(m),a,b] for m,a,b in [(.3048,'1 cubic foot','1,728 cubic inches'),(.3048,'1 cubic foot','about 28.32 liters, or 7.48 US gallons'),(.9144,'1 cubic yard','27 cubic feet, or about 0.76 cubic meters'),(1,'1 cubic meter','1,000 liters, or about 35.31 cubic feet'),(.1,'1 liter','1,000 cubic centimeters'),(.1558,'1 US gallon','231 cubic inches, or about 3.79 liters'),(.1657,'1 UK gallon','about 4.55 liters, or 1.2 US gallons')]],'For any other amount, use the <a href="#converter">converter</a>.')+'</div>'

# How to use it: one tall calculator, cut level with the step that explains each part. The job is an 8 x 4 ft bed, 6 in deep
shp=dict(re.findall(r"^  (\w+): \{ name:.*?svg: `(.*?)`",open('calculator.js').read(),re.S|re.M))
v0=8*4*.5; v1=v0*1.1
parts=['<div class="u-shapes">'+''.join(f'<span{" class=on" if k=="box" else ""}><svg viewBox="30 0 220 160">{shp[k]}</svg>{nm}</span>' for k,nm in [('cube','Cube'),('box','Box'),('cylinder','Cylinder'),('cone','Cone')])+'</div>',
 ''.join(f'<div class="u-row"><span>{a}</span><span class="u-in"><b>{b}</b><i>{c}</i></span></div>' for a,b,c in [('Length','8','ft'),('Width','4','ft'),('Height or depth','6','in')]),
 '<div class="u-row"><span>Extra for waste</span><span class="u-in"><b>10%</b><svg viewBox="0 0 12 8"><path d="M1.5 1.5L6 6l4.5-4.5"/></svg></span></div>',
 f'<div class="u-answer"><span>Volume with 10% extra</span><b>{n(v1)} ft³</b></div><div class="u-list">'+''.join(f'<span>{a}<b>{n(v1*FT3/m)}</b></span>' for a,m in [('Cubic yards',.9144**3),('Cubic meters',1),('Liters',.001),('US gallons',GAL)])+'</div>',
 f'<div class="u-work"><span>Height or depth: 6 in = 0.5 ft</span><span>8 × 4 × 0.5 = {n(v0)} ft³</span><span>Add 10% extra: {n(v0)} × 1.1 = {n(v1)} ft³</span></div>']
USE='<p class="lead">Here is one job from start to finish: a garden bed 8 feet long, 4 feet wide and 6 inches deep.</p><ol class="use">'+''.join(f'<li><div class="u-calc" aria-hidden="true">{p}</div><div class="u-text"><h3>{h}</h3><p>{t}</p></div></li>' for p,(h,t) in zip(parts,[
('Choose a shape.',"Pick the one closest to what you're measuring. If it's a mix of shapes, do one part at a time."),
('Enter your measurements.','Each box has its own unit, so you can type exactly what your tape measure says.'),
("Add extra if you're buying material.",'Choose 5% for a tidy, level space and 10% for rough or uneven ground.'),
('Read your result.','The main answer uses your first unit. The list below it covers feet, yards, meters, liters and gallons.'),
('Check the steps.','If the number looks wrong, the working shows which measurement to look at again.')]))+'</ol>'+tr('Try this example',shape='box',length='8ft',width='4ft',height='6in',extra='10')
