# Building material calculators: one page each. Runs inside build.py after shapes.py.
# The inputs are written here; materials.js does the sums in the browser.
FT3=.3048**3; YD3=.9144**3; LBS=.45359237
UNITS=['ft','in','yd','m','cm']
def ds(show): return f' data-show="{show}"' if show else ''
def lenrow(k,label,val,unit,show=''):
    sel=''.join(f'<option{" selected" if u==unit else ""}>{u}</option>' for u in UNITS)
    return f'<div class="row"{ds(show)}><label for="f-{k}">{label}</label><div class="combo"><input id="f-{k}" data-len="{k}" type="number" inputmode="decimal" min="0" step="any" value="{val}" aria-describedby="message"><select id="u-{k}" aria-label="Unit for {label.lower()}">{sel}</select></div></div>'
def numrow(k,label,val,show=''):
    return f'<div class="row"{ds(show)}><label for="f-{k}">{label}</label><input id="f-{k}" data-count="1" type="number" inputmode="numeric" min="1" step="1" value="{val}" aria-describedby="message"></div>'
def selrow(k,label,opts,val,show=''):
    o=''.join(f'<option value="{v}"{" selected" if v==val else ""}>{t}</option>' for v,t in opts)
    return f'<div class="row"{ds(show)}><label for="f-{k}">{label}</label><select id="f-{k}">{o}</select></div>'
EXTRA=lambda val='10',label='Extra for waste':selrow('extra',label,[('0','None'),('5','5%'),('10','10%')],val)
# Drawings, made from the box and cylinder pictures used by the shape calculators
def box_svg(d): return SVGS['box'].replace('>height<',f'>{d}<')
CYL=SVGS['cylinder'].replace('M140 40h55','M85 40h110').replace('>radius<','>diameter<')
def drawing(groups,name): return f'<svg id="drawing" viewBox="-12 -4 310 172" role="img" aria-label="{name} with its measurements marked">'+''.join(f'<g data-v="{v}">{s}</g>' for v,s in groups)+'</svg>'
def mat_form(k,rows,groups,name,result):
    return f'''<form id="mat" data-calc="{k}" novalidate>
<div class="calc" id="calculator">
<div class="left"><section aria-labelledby="s1"><h2 class="step" id="s1"><b>1</b>Enter Measurements</h2>
<div class="measure">{drawing(groups,name)}<div>{''.join(rows)}<p class="hint">You can mix units, such as feet and inches.</p><p class="error" id="message" role="alert"></p></div></div></section></div>
<section class="right" id="result" aria-labelledby="s2"><h2 class="step" id="s2"><b>2</b>Result</h2>
<div class="answer-box">{ic(CUBE)}<div><h3 id="result-label">{result}</h3><p class="big" id="big" aria-live="polite"></p></div><button type="button" class="round-btn" id="copy" aria-label="Copy result" title="Copy result">{ic('M9 3h7l4 4v9a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM15 3v5h5M7 7H5a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2v-1')}</button></div>
<h3>Details</h3>
<table class="figures" aria-label="{result} in other units"><tbody id="table"></tbody></table>
<div class="actions"><button type="submit" class="btn main">{ic('M6 2h12a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2zM8 6h8v3H8zM8 13h.01M12 13h.01M16 13h.01M8 17h.01M12 17h.01M16 17h.01')}Calculate</button><button type="button" class="btn" id="reset-button">{ic('M20 12a8 8 0 1 1-2.500-5.800M20 2v5h-5')}Reset</button></div>
<p class="quiet" id="status" role="status"></p></section>
<div class="working"><h3>How we got there</h3><ol class="steps" id="steps"></ol></div>
</div></form>'''
bags80=lambda ft3:math.ceil(ft3/.6-1e-9)
dry=lambda m3,c,s,a:(m3*1.54*c/(c+s+a),m3*1.54*s/(c+s+a),m3*1.54*a/(c+s+a))
SLAB_PIC=('slab','Concrete slab inside a wooden frame, with a trowel and bags of cement')
MAT={}
MAT['concrete']=dict(file='concrete',name='Concrete',result='Concrete needed',pic=SLAB_PIC,
 desc='Free concrete volume calculator. Work out cubic yards, cubic meters and bags of premix for slabs, walls, footings, columns and post holes.',
 lead='Work out how much concrete to order for a slab, wall, footing, column or post hole.',
 rows=[selrow('shape','Shape',[('rect','Slab, wall or footing'),('round','Column or post hole')],'rect'),lenrow('length','Length',10,'ft','shape=rect'),lenrow('width','Width',10,'ft','shape=rect'),lenrow('diameter','Diameter',12,'in','shape=round'),lenrow('height','Height or depth',3,'ft','shape=round'),lenrow('depth','Thickness',4,'in','shape=rect'),numrow('count','How many',1),EXTRA()],
 groups=[('rect',box_svg('thickness')),('round',CYL)],
 formula='Volume = length × width × thickness',formula2='Round: volume = π × (diameter ÷ 2)² × depth',
 how='Concrete is sold by volume, so the job is to find the volume of the space you will fill. For a flat shape, multiply length by width by thickness. For a round column or hole, find the area of the circle and multiply by the depth. Then add 5 to 10% for spills, uneven ground and the concrete left in the mixer.',
 ex=f'A patio slab is 10 ft by 10 ft and 4 in thick. 4 inches is 0.333 ft, so the volume is 10 × 10 × 0.333 = 33.33 cubic feet, or {n(100/3/27)} cubic yards. With 10% extra that is {n(100/3*1.1/27)} cubic yards, or {bags80(100/3*1.1)} bags of 80 lb premix.',
 tab=(['Post hole (diameter × depth)','Cubic feet','80 lb bags'],[[f'{d} in × {h} ft',n(math.pi*(d/24)**2*h),str(bags80(math.pi*(d/24)**2*h))] for d,h in [(6,2),(8,2),(8,3),(10,3),(12,3),(12,4)]],'Concrete for one empty post hole, before the post goes in'),
 tips=[('Order a little extra','Running short halfway through a pour leaves a weak joint. Most people add 5 to 10%, and more if the ground is uneven.'),('Measure the real thickness','Check the depth in several places once the forms are in. A slab that is half an inch deeper than planned needs about 12% more concrete.'),('Take away what is in the hole','A post or pipe takes up space. For a post hole, work out the hole, then take away the part of the post below ground.')],
 faq=[('How many bags of concrete are in a cubic yard?','A cubic yard is 27 cubic feet. An 80 lb bag makes about 0.6 cubic feet, so you need about 45 bags. With 60 lb bags it is 60, and with 40 lb bags it is 90.'),('Should I use bags or ready-mix?','Bags are fine for small jobs such as posts, steps and small pads. For about 1 cubic yard or more, a ready-mix truck is usually easier and gives a more even result.'),('How much does a cubic yard of concrete weigh?','Normal concrete weighs about 4,000 lb per cubic yard, or about 2,400 kg per cubic meter. Check that your trailer or floor can take the load.')])
MAT['cement']=dict(file='cement',name='Cement',result='Cement needed',pic=SLAB_PIC,
 desc='Free cement calculator. Find the bags of cement, plus the sand and gravel, for a concrete mix such as M15 or M20, from the size of the job.',
 lead='Find the bags of cement, and the sand and gravel, for a mixed-on-site concrete job.',
 rows=[lenrow('length','Length',3,'m'),lenrow('width','Width',3,'m'),lenrow('depth','Thickness',10,'cm'),selrow('mix','Concrete mix',[('m10','M10 (1 : 3 : 6)'),('m15','M15 (1 : 2 : 4)'),('m20','M20 (1 : 1.5 : 3)'),('m25','M25 (1 : 1 : 2)')],'m20'),EXTRA('0')],
 groups=[('rect',box_svg('thickness'))],
 formula='Dry materials = concrete volume × 1.54',formula2='Cement = dry materials × cement part ÷ all parts',
 how='Wet concrete takes up less space than the loose cement, sand and gravel that go into it, because the small grains fill the gaps between the big ones. That is why the volume is multiplied by about 1.54. The mix ratio, such as 1 : 1.5 : 3, then splits that dry volume into cement, sand and gravel. Cement weighs about 1,440 kg per cubic meter, and a bag holds 50 kg.',
 ex=lambda:(lambda c,s,a:f'You need 1 m³ of M20 concrete. The dry materials are 1 × 1.54 = 1.54 m³, and the parts add up to 1 + 1.5 + 3 = 5.5. Cement is 1.54 × 1 ÷ 5.5 = {n(c,3)} m³, which is {n(c*1440,1)} kg, or about {n(c*1440/50,1)} bags of 50 kg. You also need {n(s,2)} m³ of sand and {n(a,2)} m³ of gravel.')(*dry(1,1,1.5,3)),
 tab=(['Mix','Cement bags (50 kg)','Sand','Gravel'],[[f'{nm} ({c} : {s} : {a})',n(dry(1,c,s,a)[0]*1440/50,1),n(dry(1,c,s,a)[1],2)+' m³',n(dry(1,c,s,a)[2],2)+' m³'] for nm,c,s,a in [('M10',1,3,6),('M15',1,2,4),('M20',1,1.5,3),('M25',1,1,2)]],'Materials for 1 cubic meter of concrete'),
 tips=[('These are nominal mixes','The ratios above are a common rule of thumb for small jobs. For structural work, follow the mix your engineer or local code gives.'),('Keep the cement dry','Cement that has taken on damp forms lumps and gets weaker. Store bags off the floor and use them while they are fresh.'),('Water is extra','The calculator covers the dry materials. Add water bit by bit, as too much makes the concrete weaker.')],
 faq=[('Why multiply by 1.54?','Loose materials have air between the grains. Once they are mixed with water, the small grains fill those gaps, so you need about 54% more dry material than the finished volume.'),('How many bags of cement are in 1 m³ of M20 concrete?',f'About {n(dry(1,1,1.5,3)[0]*1440/50,1)} bags of 50 kg, so buy 9. You also need about {n(dry(1,1,1.5,3)[1],2)} m³ of sand and {n(dry(1,1,1.5,3)[2],2)} m³ of gravel.'),('What does M20 mean?','M stands for mix, and 20 is the strength in newtons per square millimeter that the concrete should reach after 28 days.')])
MAT['sand']=dict(file='sand',name='Sand',result='Sand needed',pic=None,
 desc='Free sand calculator. Enter the area and depth to get cubic feet, cubic yards, cubic meters, tons and bags of sand for paving, play areas and fill.',
 lead='Find how much sand you need for a paver base, play area, bedding layer or fill.',
 rows=[lenrow('length','Length',10,'ft'),lenrow('width','Width',10,'ft'),lenrow('depth','Depth',2,'in'),selrow('density','Sand type',[('1600','Dry (1,600 kg/m³)'),('1900','Wet (1,900 kg/m³)')],'1600'),EXTRA('0')],
 groups=[('rect',box_svg('depth'))],
 formula='Volume = length × width × depth',formula2='Weight = volume × density',
 how='First find the volume of the layer: length times width times depth, all in the same unit. Sand is often sold by weight, so the calculator also multiplies the volume by how heavy sand is. Wet sand is heavier than dry sand, because water fills the gaps between the grains.',
 ex=f'A paver base is 10 ft by 10 ft and needs 2 in of sand. 2 inches is 0.167 ft, so the volume is 10 × 10 × 0.167 = 16.67 cubic feet, or {n(100/6/27)} cubic yards. Dry sand at 1,600 kg/m³ weighs about {n(100/6*FT3*1600,0)} kg, which is {n(100/6*FT3*1600/LBS/2000)} US tons.',
 tab=(['Depth over 100 sq ft','Cubic feet','Cubic yards','US tons (dry)'],[[f'{d} in',n(100*d/12),n(100*d/12/27),n(100*d/12*FT3*1600/LBS/2000)] for d in (1,2,3,4,6)],'Sand for every 100 square feet'),
 tips=[('Allow for packing down','Sand under pavers gets compacted and settles. Many suppliers suggest ordering about 10% more than the flat volume.'),('Ask how it is sold','Some yards sell by the cubic yard and others by the ton. The table under the result gives both.'),('Dry or damp?','A load of damp sand weighs more for the same volume. If you pay by weight, part of what you pay for is water.')],
 faq=[('How much does a cubic yard of sand weigh?','Dry sand weighs about 2,700 lb per cubic yard, or about 1.35 US tons. Wet sand can weigh 3,000 lb or more.'),('How many bags of sand make a cubic yard?','A 50 lb bag of dry sand is about half a cubic foot, so a cubic yard takes about 54 bags.'),('How deep should sand be under pavers?','A bedding layer of about 1 in is common, laid on top of a compacted gravel base. Follow the guide for your pavers.')])
MAT['gravel']=dict(file='gravel',name='Gravel',result='Gravel needed',pic=('gravel','Cone-shaped pile of gravel next to a full bucket'),
 desc='Free gravel calculator for driveways, paths and drainage. Enter length, width and depth to get cubic yards, cubic meters, tons and bags.',
 lead='Work out the gravel for a driveway, path, patio base or drainage trench.',
 rows=[lenrow('length','Length',20,'ft'),lenrow('width','Width',10,'ft'),lenrow('depth','Depth',4,'in'),selrow('density','Gravel type',[('1450','Light (1,450 kg/m³)'),('1660','Typical (1,660 kg/m³)'),('1850','Heavy or wet (1,850 kg/m³)')],'1660'),EXTRA('0')],
 groups=[('rect',box_svg('depth'))],
 formula='Volume = length × width × depth',formula2='Weight = volume × density',
 how='Multiply the length, width and depth of the area to get the volume. Because gravel is usually sold by the ton, the calculator also turns that volume into a weight. The weight of gravel changes with the stone and how wet it is, so check the figure with your supplier.',
 ex=f'A path is 20 ft long, 10 ft wide and needs 4 in of gravel. The volume is 20 × 10 × 0.333 = 66.67 cubic feet, or {n(200/3/27)} cubic yards. At about 1,660 kg/m³, that is {n(200/3*FT3*1660,0)} kg, or {n(200/3*FT3*1660/LBS/2000)} US tons.',
 tab=(['Depth over 100 sq ft','Cubic feet','Cubic yards','US tons (typical)'],[[f'{d} in',n(100*d/12),n(100*d/12/27),n(100*d/12*FT3*1660/LBS/2000)] for d in (2,3,4,6,8)],'Gravel for every 100 square feet'),
 tips=[('Pick the right depth','About 2 in is enough for a garden path. Driveways often need 4 to 6 in, or more on soft ground.'),('Gravel packs down','Crushed stone settles when it is rolled or driven on. Order a little more if you plan to compact it.'),('Measure odd shapes in parts','Split a curved or L-shaped area into rectangles, work each one out, then add them together.')],
 faq=[('How many tons of gravel are in a cubic yard?','About 1.4 US tons for typical gravel. Light gravel can be nearer 1.2 tons and wet or crushed stone up to 1.5 tons or more.'),('How much area does a ton of gravel cover?','At 2 in deep, a ton of typical gravel covers roughly 85 to 90 square feet. At 4 in deep it covers about half that.'),('Can I use this for crushed stone or pea gravel?','Yes. The volume is the same for any loose stone. Only the weight changes, so pick the closest gravel type.')])
MAT['soil']=dict(file='soil',name='Soil',result='Soil needed',pic=('garden','Wooden raised garden bed filled with soil and young plants'),
 desc='Free soil volume calculator for raised beds, gardens and lawns. Get cubic feet, cubic yards, liters and the number of bags of soil to buy.',
 lead='Find how much soil, compost or mulch you need for a raised bed, garden or lawn.',
 rows=[lenrow('length','Length',8,'ft'),lenrow('width','Width',4,'ft'),lenrow('depth','Depth',12,'in'),EXTRA('10','Extra for settling')],
 groups=[('rect',box_svg('depth'))],
 formula='Volume = length × width × depth',formula2='Bags = volume ÷ bag size',
 how='Multiply the length, width and depth of the bed to get the volume. Loose soil settles after watering, so it helps to add about 10% extra. The calculator then divides the result by common bag sizes, so you know how many bags to buy.',
 ex=f'A raised bed is 8 ft long, 4 ft wide and 12 in deep. The volume is 8 × 4 × 1 = 32 cubic feet. With 10% extra for settling, that is 35.2 cubic feet, or {math.ceil(35.2/2)} bags of 2 cubic feet.',
 tab=(['Bed size','6 in deep','12 in deep','2 cu ft bags (12 in)'],[[f'{a} × {b} ft',n(a*b*.5)+' ft³',n(a*b)+' ft³',str(math.ceil(a*b/2))] for a,b in [(3,6),(4,4),(4,8),(4,12),(5,10)]],'Soil for common raised beds, without extra for settling'),
 tips=[('Measure inside the boards','Wooden sides take up space. A bed built with 1.5 in boards is 3 in smaller inside in each direction.'),('Fill in layers','Many gardeners put cheaper soil or compost at the bottom and better mix on top. Work out each layer with its own depth.'),('Bulk can be cheaper','For more than about half a cubic yard, buying loose soil by the yard often costs less than bags.')],
 faq=[('How many bags of soil do I need for a 4 by 8 raised bed?','At 12 in deep, a 4 by 8 ft bed holds 32 cubic feet. That is 16 bags of 2 cubic feet, or about 18 with 10% extra for settling.'),('How many cubic feet are in a cubic yard of soil?','27. One cubic yard of soil fills about 13 to 14 bags of 2 cubic feet.'),('Does this work for mulch and compost?','Yes. The volume is the same for any loose material. Mulch is usually spread 2 to 3 in deep.')])
MAT['excavation']=dict(file='excavation',name='Excavation',result='Soil to dig out',pic=None,
 desc='Free excavation volume calculator. Find how much soil comes out of a hole, trench or basement, how much it swells, and how many truck loads to haul.',
 lead='Work out how much soil you will dig out, how much it swells, and how many truck loads it takes.',
 rows=[lenrow('length','Length',40,'ft'),lenrow('width','Width',2,'ft'),lenrow('depth','Depth',3,'ft'),selrow('soil','Soil type',[('sand','Sand or gravel (12%)'),('earth','Common earth (25%)'),('clay','Clay (35%)'),('rock','Broken rock (50%)')],'earth'),selrow('truck','Truck size',[('y5','5 cubic yards'),('y10','10 cubic yards'),('y14','14 cubic yards'),('m6','6 cubic meters'),('m10','10 cubic meters')],'y10')],
 groups=[('rect',box_svg('depth'))],
 formula='Volume in the ground = length × width × depth',formula2='Loose volume = volume × (1 + swell)',
 how='Soil packed in the ground takes up less space than the same soil once it is dug up, because air gets in between the lumps. This is called swell. The calculator finds the volume of the hole, adds the swell for your soil type, and divides by the truck size to count the loads.',
 ex=f'A trench is 40 ft long, 2 ft wide and 3 ft deep. The volume is 40 × 2 × 3 = 240 cubic feet, or {n(240/27)} cubic yards. Common earth swells about 25%, so {n(240/27*1.25)} cubic yards comes out. A 10-yard truck needs {math.ceil(240/27*1.25/10)} loads.',
 tab=(['Trench 100 ft long','In the ground','Loose (25% swell)'],[[f'{w} ft wide, {d} ft deep',n(100*w*d/27)+' yd³',n(100*w*d/27*1.25)+' yd³'] for w,d in [(1,2),(1.5,3),(2,3),(2,4),(3,4)]],'Soil from a trench, in cubic yards'),
 tips=[('Swell is an estimate','The real swell depends on how wet and packed the soil is. Ask the haulier what they see for soil like yours.'),('Sloped sides need more digging','Deep trenches often need sloped or stepped sides for safety, which takes out more soil than straight walls. Measure the width at the top and bottom and use the average.'),('Call before you dig','In many places you must have buried pipes and cables marked before digging. It is free and can stop a serious accident.')],
 faq=[('What is soil swell?','It is the extra space soil takes up once it is dug out. A cubic yard of packed earth can become about 1.25 cubic yards in a pile or truck.'),('How much does a dump truck hold?','Small trucks hold about 5 cubic yards and common tandem trucks about 10 to 14. The legal weight limit can mean fewer yards for heavy, wet soil.'),('Does the soil shrink back when I fill the hole?','When it is put back and packed down hard, it can end up smaller than it was. That is why fill is usually added in layers and compacted.')])
MAT['slab']=dict(file='slab',name='Slab',result='Concrete needed',pic=SLAB_PIC,
 desc='Free slab volume calculator. Enter the size and thickness of a square, rectangular or round concrete slab to get cubic yards and bags.',
 lead='Find the concrete for a patio, shed base, driveway or floor slab, square or round.',
 rows=[selrow('shape','Slab shape',[('rect','Square or rectangle'),('round','Round')],'rect'),lenrow('length','Length',12,'ft','shape=rect'),lenrow('width','Width',12,'ft','shape=rect'),lenrow('diameter','Diameter',10,'ft','shape=round'),lenrow('depth','Thickness',4,'in'),EXTRA()],
 groups=[('rect',box_svg('thickness')),('round',CYL.replace('>height<','>thickness<'))],
 formula='Volume = length × width × thickness',formula2='Round slab: volume = π × (diameter ÷ 2)² × thickness',
 how='A slab is a very flat box, so the volume is length times width times thickness. Keep all three in the same unit: a 4 in slab is 0.333 ft thick. For a round slab, multiply the area of the circle by the thickness. Add 5 to 10% for an uneven base.',
 ex=f'A shed base is 12 ft by 12 ft and 4 in thick. The volume is 12 × 12 × 0.333 = 48 cubic feet, or {n(48/27)} cubic yards. With 10% extra that is {n(48*1.1/27)} cubic yards, or {bags80(48*1.1)} bags of 80 lb premix.',
 tab=(['Slab size','4 in thick','6 in thick'],[[f'{a} × {b} ft',n(a*b/3/27)+' yd³',n(a*b/2/27)+' yd³'] for a,b in [(8,8),(10,10),(10,12),(12,12),(12,20),(20,20)]],'Concrete for common slabs, before extra for waste'),
 tips=[('Pick the thickness','About 4 in is usual for patios and paths. Driveways and garage floors are often 5 to 6 in, depending on the load and local rules.'),('Check the base','Low spots in the gravel base fill with concrete. Rake and compact the base level before you order.'),('Thick edges','Some slabs are thicker around the edge. Work out the edge as a separate long, narrow slab and add it on.')],
 faq=[('How many bags of concrete do I need for a 10 by 10 slab?',f'At 4 in thick, a 10 by 10 ft slab is 33.33 cubic feet. That is {bags80(100/3)} bags of 80 lb premix, or {bags80(100/3*1.1)} with 10% extra.'),('How thick should a concrete slab be?','Patios and paths are usually 4 in thick. Driveways and slabs under vehicles are often 5 to 6 in.'),('Is it cheaper to order ready-mix?','For slabs above about 1 cubic yard, ready-mix is usually cheaper and much less work than mixing 45 or more bags by hand.')])
MAT['footing']=dict(file='footing',name='Footing',result='Concrete needed',pic=SLAB_PIC,
 desc='Free footing volume calculator for pad, strip and round pier footings. Get the concrete in cubic yards, cubic meters and bags for all footings.',
 lead='Work out the concrete for pad footings, a strip footing or round piers.',
 rows=[selrow('shape','Footing type',[('rect','Pad footings'),('strip','Strip footing'),('round','Round piers')],'rect'),lenrow('length','Length',2,'ft','shape=rect|strip'),lenrow('width','Width',2,'ft','shape=rect|strip'),lenrow('diameter','Diameter',12,'in','shape=round'),lenrow('depth','Depth',12,'in'),numrow('count','How many footings',6,'shape=rect|round'),EXTRA()],
 groups=[('rect|strip',box_svg('depth')),('round',CYL.replace('>height<','>depth<'))],
 formula='Pads and strips: volume = length × width × depth',formula2='Round piers: volume = π × (diameter ÷ 2)² × depth',
 how='Each footing is a box or a cylinder. Find the volume of one, then multiply by how many there are. A strip footing runs under a wall, so use its full length. Add 5 to 10% extra, because trenches and holes are rarely dug exactly to size.',
 ex=f'A deck has 6 pad footings, each 2 ft by 2 ft and 12 in deep. One footing is 2 × 2 × 1 = 4 cubic feet, so all six are 24 cubic feet, or {n(24/27)} cubic yards. With 10% extra that is {n(24*1.1/27)} cubic yards, or {bags80(24*1.1)} bags of 80 lb premix.',
 tab=(['Square pad, 12 in deep','Cubic feet each','80 lb bags each'],[[f'{s} × {s}',n((s2)**2),str(bags80(s2**2))] for s,s2 in [('16 in',16/12),('18 in',1.5),('2 ft',2),('2.5 ft',2.5),('3 ft',3)]],'Concrete for one pad footing'),
 tips=[('Follow local rules','Footing size and depth depend on the load, the soil and how deep the ground freezes. Your building department can tell you the minimum.'),('Dig to firm ground','Footings must sit on undisturbed soil. If you dig deeper to reach it, measure the real depth before you order.'),('Do not forget the piers','If a column or pier sits on top of a pad, work it out with the round option and add it to the total.')],
 faq=[('How deep should footings be?','Below the frost line in cold areas, which can be anywhere from about 12 in to 4 ft or more. Check your local building code.'),('What is a strip footing?','A long, continuous footing under a wall. Work it out as one long box, using the full length around the building.'),('How many bags for a 2 by 2 ft footing?',f'At 12 in deep, a 2 by 2 ft pad is 4 cubic feet, which takes {bags80(4)} bags of 80 lb premix.')])
MAT_ORDER=['concrete','cement','sand','gravel','soil','excavation','slab','footing']
def murl(k): return MAT[k]['file']+'-volume-calculator.html'
MNAME={k:MAT[k]['name'] for k in MAT_ORDER}
for k in MAT_ORDER:
    s=MAT[k]; nm=s['name']; ex=s['ex']() if callable(s['ex']) else s['ex']
    artic=f'<article>{img(*s["pic"])}<div>' if s['pic'] else '<article class="no-pic"><div>'
    others=[o for o in MAT_ORDER if o!=k]
    page(murl(k),f'{nm} Volume Calculator: Cubic Yards, Bags &amp; Tons' if k not in ('cement','excavation') else ({'cement':'Cement Volume Calculator: Bags, Sand &amp; Gravel','excavation':'Excavation Volume Calculator: Soil, Swell &amp; Truck Loads'}[k]),s['desc'],f'''<header class="s-hero"><div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="index.html#construction">Construction</a></li><li aria-current="page">{nm}</li></ol></nav><div class="s-in"><div><h1>{nm} Volume Calculator</h1><p class="lede">{s['lead']}</p></div>{big_icon('cylinder' if k=='footing' else 'box')}</div></div></header>
<div class="wrap shape-page">
{mat_form(k,s['rows'],s['groups'],nm,s['result'])}
<noscript><p>The calculator needs JavaScript. The formula below still works by hand.</p></noscript>
<section class="block uses">{artic}<h2>How the {nm.lower()} calculator works</h2><p class="formula">{s['formula']}</p><p class="formula">{s['formula2']}</p><p>{s['how']}</p></div></article></section>
<section class="block"><h2>Worked example</h2><p class="lead">{ex}</p></section>
<section class="block"><h2>Quick table</h2><div class="half">{shape_table(*s['tab'])}</div></section>
<section class="block"><h2>Tips for an accurate answer</h2>{defs(s['tips'])}</section>
<section class="block faq"><h2>Common questions</h2>{''.join(f'<details id="q{x}"><summary>{a}</summary><p>{b}</p></details>' for x,(a,b) in enumerate(s['faq'],1))}</section>
<section class="block"><h2>Other construction calculators</h2><ul class="more-shapes">{''.join(f'<li><a href="{murl(o)}">{MNAME[o]} volume calculator</a></li>' for o in others)}<li><a href="{surl('box')}">Box volume calculator</a></li><li><a href="{SLAB}">Guide: concrete for a slab</a></li><li><a href="{CONV}">Volume unit converter</a></li></ul></section>
</div>''','<script src="materials.js" defer></script>\n','shape')
