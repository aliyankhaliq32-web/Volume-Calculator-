# Drawings for three homepage sections: measuring, working out by hand, and the quick tables
MEAS=[('Measure inside for capacity','To find what a tank, planter or box can hold, measure between the inner walls. Outside measurements include the thickness of the material.'),
('Measure outside for space','To find out if a box will fit in a car or on a shelf, use its widest outside points, including handles and lids.'),
('Find the true diameter','Move the tape across the circle until you get the largest number. That is the diameter, and half of it is the radius.'),
('No way to reach across?','Wrap a tape around the outside and divide that length by 3.14. This gives you the diameter of a pipe, post or tree trunk.'),
('Average an uneven depth','Measure the depth in four or five places, add the numbers together and divide by how many you took.'),
('Measure height straight up','For a cone, pyramid or pile, height goes from the ground to the tip in a straight line. The sloping side is longer and gives too big an answer.')]
# measure.js draws the scene and moves the tape. Without it, the list still reads on its own
MEASURE='<div class="bench"><div class="stage" id="stage"><svg viewBox="70 30 500 350" role="img" aria-label="" id="scene"></svg><div class="stage-read"><p><b id="read"></b><span id="read-of"></span></p><p id="verdict"></p></div><label for="tape">Drag to move the tape</label><input type="range" id="tape" min="0" max="100" value="100" autocomplete="off"><div class="stage-ends"><span id="end-a"></span><span id="end-b"></span></div></div><ol>'+''.join(f'<li{" class=on" if i==0 else ""}><h3><button type="button" aria-pressed="{"true" if i==0 else "false"}">{h}</button></h3><p>{t}</p></li>' for i,(h,t) in enumerate(MEAS))+'</ol></div>\n<script src="measure.js" defer></script>'

# Working out by hand: hand.js draws the planter for each line of the sum and rewrites the numbers when its size changes
HAND=[('Halve the width to get the radius:','20 ÷ 2 =','10 inches.'),('Multiply the radius by itself:','10 × 10 =','100.'),('Multiply by π:','100 × 3.14 =','314 square inches.'),('Multiply by the depth:','314 × 18 =','5,652 cubic inches.'),('Divide by 1,728 to get cubic feet:','5,652 ÷ 1,728 =','about 3.27.')]
BYHAND="""<p class="lead">You can do this with a pen and any basic calculator. Say you're filling a round planter that is <span id="hand-w">20</span> inches across and <span id="hand-d">18</span> inches deep.</p>
<div class="hand"><div class="hand-view"><svg id="hand-art" viewBox="0 0 620 480" role="img" aria-label="A round planter that changes with each step of the sum"></svg><p id="hand-note" aria-live="polite"></p></div>
<div class="hand-book"><ol>"""+''.join(f'<li{" class=on" if i==0 else ""}><button type="button" aria-pressed="{"true" if i==0 else "false"}">{t}</button><p><span>{s}</span> <b>{a}</b></p>{"<em>That&#39;s the area of the base.</em>" if i==2 else ""}</li>' for i,(t,s,a) in enumerate(HAND))+"""</ol><button type="button" class="hand-next" id="hand-next">Next step</button></div>
<div class="hand-size"><p><b>Try it with your own planter</b></p><div><label for="hand-width">Width <output id="hand-wo">20 in</output></label><input type="range" id="hand-width" min="8" max="30" step="2" value="20" autocomplete="off"></div><div><label for="hand-depth">Depth <output id="hand-do">18 in</output></label><input type="range" id="hand-depth" min="6" max="24" value="18" autocomplete="off"></div></div></div>
<div class="hand-end"><p id="hand-end">So two bags of 2 cubic feet will fill it, with a little left over. The calculator gives 5,654.87 cubic inches, because it uses a more exact value of π.</p>"""+tr('Try this example',shape='cylinder',r='10in',height='18in')+'</div>\n<script src="hand.js" defer></script>'

# Quick tables: tables.js draws a scene above each one and redraws it for the row you choose. All people are 6 ft tall
def jobs(kind,title,head,rows,first,note,k=None):
    go=tr('Open this size in the calculator',**k) if k else ''
    return f'<section class="q q-{kind}" data-kind="{kind}"><h3 id="q-{kind}">{title[0]}</h3><p class="q-sub">{title[1]}</p><div class="q-scene"><svg viewBox="0 0 560 290" aria-hidden="true"></svg><div class="q-read" aria-live="polite"><b></b><p></p></div>{go}</div><div class="q-scroll"><table aria-labelledby="q-{kind}"><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join(f'<tr data-v="{r[0]}"{" class=on" if i==first else ""}><th scope="row"><button type="button" aria-pressed="{"true" if i==first else "false"}">{r[1]}</button></th>'+''.join(f'<td>{c}</td>' for c in r[2:])+'</tr>' for i,r in enumerate(rows))+f'</tbody></table></div><p class="q-note">{note}</p></section>'
QUICK='<div class="quick">'+jobs('soil',('Garden beds','Soil or mulch needed, in cubic feet'),['Bed size']+[f'<button type="button" data-deep="{d}" aria-pressed="{"true" if d==6 else "false"}">{d} in deep</button>' for d in (3,6,12)],
 [[f'{a} {b}',f'{a} × {b} ft']+[n(a*b*d/12)+' ft³' for d in (3,6,12)] for a,b in [(3,6),(4,4),(4,8),(5,10),(10,10)]],2,'Divide by your bag size to get the number of bags.',dict(shape='box',length='8ft',width='4ft',height='6in'))+jobs(
 'slab',('Concrete slabs','Concrete for a slab 4 inches thick'),['Slab size','Cubic feet','Cubic yards','Cubic yards with 10% extra'],
 [[f'{a} {b}',f'{a} × {b} ft',n(a*b/3),n(a*b/81),n(a*b/81*1.1)] for a,b in [(4,4),(6,8),(10,10),(12,12),(20,20)]],3,'Ready-mix concrete is usually ordered in cubic yards.',dict(shape='box',length='12ft',width='12ft',height='4in'))+jobs(
 'pool',('Round pools','Water in a round pool, filled 4 feet deep'),['Pool width','Cubic feet','US gallons','Liters'],
 [[w,f'{w} ft',n(v,0),n(v*FT3/GAL,0),n(v*FT3*1000,0)] for w in (10,12,15,18,24) for v in [math.pi*(w/2)**2*4]],2,'Half the depth means half the water.',dict(shape='cylinder',r='7.5ft',height='4ft'))+jobs(
 'unit',('Unit conversions','Volume units at a glance'),['Unit','Equals'],
 [['ft','1 cubic foot','1,728 cubic inches'],['ft','1 cubic foot','about 28.32 liters, or 7.48 US gallons'],['yd','1 cubic yard','27 cubic feet, or about 0.76 cubic meters'],['m','1 cubic meter','1,000 liters, or about 35.31 cubic feet'],['l','1 liter','1,000 cubic centimeters'],['us','1 US gallon','231 cubic inches, or about 3.79 liters'],['uk','1 UK gallon','about 4.55 liters, or 1.2 US gallons']],3,'For any other amount, use the <a href="#converter">converter</a>.')+'</div>\n<script src="tables.js" defer></script>'

# How to use it: one tall calculator, cut level with the step that explains each part. The job is an 8 x 4 ft bed, 6 in deep
shp=dict(re.findall(r"^  (\w+): \{ name:.*?svg: `(.*?)`",open('calculator.js').read(),re.S|re.M))
v0=8*4*.5; v1=v0*1.1
parts=['<div class="use-shapes">'+''.join(f'<span{" class=on" if k=="box" else ""}><svg viewBox="30 0 220 160">{shp[k]}</svg>{nm}</span>' for k,nm in [('cube','Cube'),('box','Box'),('cylinder','Cylinder'),('cone','Cone')])+'</div>',
 ''.join(f'<div class="use-row"><span>{a}</span><span class="use-in"><b>{b}</b><i>{c}</i></span></div>' for a,b,c in [('Length','8','ft'),('Width','4','ft'),('Height or depth','6','in')]),
 '<div class="use-row"><span>Extra for waste</span><span class="use-in"><b>10%</b><svg viewBox="0 0 12 8"><path d="M1.5 1.5L6 6l4.5-4.5"/></svg></span></div>',
 f'<div class="use-answer"><span>Volume with 10% extra</span><b>{n(v1)} ft³</b></div><div class="use-list">'+''.join(f'<span>{a}<b>{n(v1*FT3/m)}</b></span>' for a,m in [('Cubic yards',.9144**3),('Cubic meters',1),('Liters',.001),('US gallons',GAL)])+'</div>',
 f'<div class="use-work"><span>Height or depth: 6 in = 0.5 ft</span><span>8 × 4 × 0.5 = {n(v0)} ft³</span><span>Add 10% extra: {n(v0)} × 1.1 = {n(v1)} ft³</span></div>']
USE='<p class="lead">Here is one job from start to finish: a garden bed 8 feet long, 4 feet wide and 6 inches deep.</p><ol class="use">'+''.join(f'<li><div class="use-calc" aria-hidden="true">{p}</div><div class="use-text"><h3>{h}</h3><p>{t}</p></div></li>' for p,(h,t) in zip(parts,[
('Choose a shape.',"Pick the one closest to what you're measuring. If it's a mix of shapes, do one part at a time."),
('Enter your measurements.','Each box has its own unit, so you can type exactly what your tape measure says.'),
("Add extra if you're buying material.",'Choose 5% for a tidy, level space and 10% for rough or uneven ground.'),
('Read your result.','The main answer uses your first unit. The list below it covers feet, yards, meters, liters and gallons.'),
('Check the steps.','If the number looks wrong, the working shows which measurement to look at again.')]))+'</ol>'+tr('Try this example',shape='box',length='8ft',width='4ft',height='6in',extra='10')
