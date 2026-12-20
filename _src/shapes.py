# One page per shape. Runs inside build.py.
pi=math.pi
gal=lambda v:v*FT3/GAL
LIT=lambda v:v*FT3*1000
def q3(v): return n(v)
def shape_table(h,rows,cap): return table(h,[[r[0]]+[str(c) for c in r[1:]] for r in rows],cap)
SP={}
SP['box']=dict(file='box',name='Box',img='garden',alt='Wooden raised garden bed filled with soil and young plants',
 desc='Free box volume calculator. Enter length, width and height to get cubic feet, cubic meters, liters and gallons, with the steps shown.',
 lead='Find the volume of any box, room, tank or garden bed from its length, width and height.',
 formula='Volume = length × width × height',
 why='Picture the floor of the box covered in one layer of small cubes. Length times width tells you how many cubes are in that layer, and the height tells you how many layers fit. The order you multiply in makes no difference.',
 ex=f'A storage unit is 10 ft long, 10 ft wide and 8 ft high. Multiply the three sides: 10 × 10 × 8 = 800 cubic feet. That is about {n(800/27,1)} cubic yards.',tryit=dict(length='10',width='10',height='8'),
 tab=(['Box size (inches)','Cubic feet','Liters'],[[f'{a} × {b} × {c}',n(a*b*c/1728),n(LIT(a*b*c/1728),0)] for a,b,c in [(12,12,12),(16,12,12),(18,18,16),(18,18,24),(24,18,24)]],'Volume of common carton sizes'),
 tips=[('Inside or outside?','Measure inside the walls to see what the box holds. Measure outside, at the widest points, to see if it will fit somewhere.'),('Rounded corners','A box with rounded corners holds a little less than the result. For storage bins, the maker often prints the true capacity on the base.'),('Shipping cost','Carriers may charge by size as well as weight. They work out a "dimensional weight" from the outside measurements, so a big, light box can cost more than you expect.')],
 faq=[('How do I find the volume of a box in cubic feet from inches?','Multiply length, width and height in inches, then divide by 1,728. You can also leave the units set to inches and read the cubic feet from the list of results.'),('Is a cuboid the same as a box?','Yes. Cuboid, rectangular prism and box are three names for the same shape.'),('How do I find the height if I know the volume?','Divide the volume by the length, then by the width. A box of 24 cubic feet that is 4 ft long and 3 ft wide is 2 ft high.')])
SP['cube']=dict(file='cube',name='Cube',img='boxes',alt='Stack of cardboard moving boxes in different sizes',
 desc='Free cube volume calculator. Enter one side to get the volume in cubic feet, cubic inches, cubic meters, liters and gallons, with steps.',
 lead='Every side of a cube is the same, so you only need one measurement.',
 formula='Volume = side × side × side',
 why='This is where the word "cubed" comes from. Multiplying a number by itself three times, such as 4 × 4 × 4, gives the volume of a cube with sides that long.',
 ex='A square planter measures 2.5 ft along every side. Its volume is 2.5 × 2.5 × 2.5 = 15.625 cubic feet.',tryit=dict(side='2.5'),
 tab=(['Side','Cubic feet','Liters','US gallons'],[[f'{s} ft',n(s**3,3),n(LIT(s**3),1),n(gal(s**3),1)] for s in (.5,1,1.5,2,3,4)],'Cube volume by side length'),
 tips=[('Small changes add up','Double the side and the volume becomes eight times bigger. A 4 ft cube holds as much as eight 2 ft cubes.'),('Check that it is really a cube','Measure all three directions. If one is different, even by an inch, use the box calculator for a closer answer.'),('Allow for the walls','A wooden cube with 1 in walls is 2 in smaller on the inside in every direction. That matters most for small boxes.')],
 faq=[('How do I find the side if I know the volume?','Take the cube root. The cube root of 27 is 3, so a cube of 27 cubic feet has 3 ft sides.'),('What is the volume of a 1 foot cube?','Exactly 1 cubic foot. That is 1,728 cubic inches, or about 28.3 liters.'),('What is the difference between a cube and a box?','A cube is a box with equal length, width and height. Every cube is a box, but most boxes are not cubes.')])
cylv=lambda d,h:pi*(d/2)**2*h
SP['cylinder']=dict(file='cylinder',name='Cylinder',img='barrel',alt='Orange rain barrel with a tap, standing beside a bucket of water',
 desc='Free cylinder volume calculator. Enter radius or diameter and height to get cubic feet, liters and gallons, with the formula and steps.',
 lead='Work out how much a tank, barrel, pot or post hole holds from its width and height.',
 formula='Volume = π × radius² × height',
 why='A cylinder is a circle stretched upwards. First find the area of the round base, which is π times the radius times the radius. Then multiply by the height.',
 ex=f'A water tank is 3 ft across and 6 ft tall. The radius is half of 3, so 1.5 ft. The volume is π × 1.5 × 1.5 × 6 = {n(cylv(3,6))} cubic feet, or about {n(gal(cylv(3,6)),0)} US gallons.',tryit=dict(r='1.5',height='6'),
 tab=(['Width across','Cubic feet','US gallons','Liters'],[[f'{d} ft',n(cylv(d,1)),n(gal(cylv(d,1)),1),n(LIT(cylv(d,1)),0)] for d in (1,2,3,4,5,6)],'What a cylinder holds for each foot of height'),
 tips=[('Radius or diameter?','It is easier to measure straight across. Set "I measured the" to Diameter and type that number in.'),('Tank on its side','The formula still works for a full tank lying down, using its length as the height. It does not work for a part-full one, because the water is no longer a cylinder.'),('Tapered pots','If the top is wider than the bottom, measure the width halfway up. This gives a good estimate for most buckets and plant pots.')],
 faq=[('How many gallons are in a cylinder?','Find the volume in cubic feet and multiply by 7.48 for US gallons. The calculator lists both US and UK gallons for you.'),('What happens if I double the width?','The volume becomes four times bigger, because the radius is multiplied by itself. Doubling the height only doubles it.'),('How much concrete does a round post hole need?',f'Use the hole as the cylinder. A hole 10 in across and 3 ft deep is about {n(cylv(10/12,3))} cubic feet, before you take away the space the post fills.')])
sph=lambda d:pi*d**3/6
SP['sphere']=dict(file='sphere',name='Sphere',img='balls',alt='Basketball surrounded by smaller balls of different sizes',
 desc='Free sphere volume calculator. Enter the radius or diameter of any ball or globe to get cubic inches, cubic feet, liters and gallons.',
 lead='Get the volume of a ball, globe or round tank from a single measurement.',
 formula='Volume = 4/3 × π × radius³',
 why='A sphere fills exactly two-thirds of the cylinder it would fit snugly inside. That is where the 4/3 in the formula comes from.',
 ex=f'A basketball is about 9.4 in across, so its radius is 4.7 in. The volume is 4/3 × π × 4.7 × 4.7 × 4.7 = {n(sph(9.4))} cubic inches.',tryit=dict(r='4.7in'),
 tab=(['Width across','Cubic inches','Liters'],[[f'{d} in',n(sph(d)),n(LIT(sph(d)/1728))] for d in (2,4,6,8,10,12)],'Sphere volume by diameter'),
 tips=[('Measuring a ball','You cannot push a tape through the middle. Stand the ball between two books, and measure the gap between them to get the diameter.'),('Use a string','Wrap a string around the widest part, then divide its length by 3.14. This gives you the diameter.'),('Measure with care','The radius is multiplied three times, so errors grow. Being 5% out on the radius makes the volume about 16% wrong.')],
 faq=[('How do I find the volume of a sphere from its diameter?','Halve the diameter to get the radius, then use the formula. Or choose Diameter in the calculator and it will do this step for you.'),('What is the volume of half a sphere?','Divide the result by two, or use the hemisphere calculator.'),('Does this give the surface area too?','No. Surface area covers the outside of the ball and uses a different formula: 4 × π × radius².')])
con=lambda d,h:pi*(d/2)**2*h/3
SP['cone']=dict(file='cone',name='Cone',img='gravel',alt='Cone-shaped pile of gravel next to a full bucket',
 desc='Free cone volume calculator. Enter the radius or diameter and the height to find the volume of piles, funnels and cones, with steps.',
 lead='Estimate a pile of gravel, a funnel or an ice cream cone from its width and height.',
 formula='Volume = 1/3 × π × radius² × height',
 why='A cone holds exactly one-third of a cylinder with the same base and height. You could fill the cone three times and pour it into the cylinder, and it would just reach the top.',
 ex=f'A gravel pile is 12 ft across and 4 ft high. The radius is 6 ft, so the volume is 1/3 × π × 6 × 6 × 4 = {n(con(12,4))} cubic feet. That is about {n(con(12,4)/27)} cubic yards.',tryit=dict(r='6',height='4'),
 tab=(['Pile width and height','Cubic feet','Cubic yards'],[[f'{d} ft wide, {h} ft high',n(con(d,h),1),n(con(d,h)/27)] for d,h in [(6,2),(8,3),(10,3),(12,4),(16,5)]],'Rough volume of sand or gravel piles'),
 tips=[('Use the straight height','Measure from the ground up to the tip, not along the sloping side. The slope is always longer.'),('Getting the height of a pile','Hold a long board level from the top of the pile, then measure from the board down to the ground.'),('Real piles are not perfect','Loose piles are often rounded at the top and uneven at the edge. Treat the answer as a good estimate, not an exact amount.')],
 faq=[('How do I find the height from the sloping side?','Multiply the slope by itself, take away the radius multiplied by itself, then find the square root. A slope of 5 and a radius of 3 give a height of 4.'),('What if the top of the cone is cut off?','Work out the full cone, then take away the small cone that is missing from the top. Buckets and lampshades have this shape.'),('Why is it one-third?','It is true for every shape that rises to a point. A pyramid is also one-third of the box it would fit inside.')])
pyr=lambda a,b,h:a*b*h/3
SP['pyramid']=dict(file='pyramid',name='Pyramid',img='tent',alt='Orange pyramid tent with its door open, near small trees',
 desc='Free pyramid volume calculator. Enter base length, base width and height to get the volume in cubic feet, meters and liters, with steps.',
 lead='Find the space inside a pyramid, tent or pointed roof with a square or rectangular base.',
 formula='Volume = 1/3 × base length × base width × height',
 why='Imagine a box built around the pyramid, with the same base and the same height. The pyramid fills exactly one-third of that box.',
 ex=f'A garden shelter has a 10 by 8 ft base and rises to a point 6 ft up. The space inside is 1/3 × 10 × 8 × 6 = {n(pyr(10,8,6))} cubic feet.',tryit=dict(length='10',width='8',height='6'),
 tab=(['Square base and height','Cubic feet','Cubic meters'],[[f'{a} × {a} ft, {h} ft high',n(pyr(a,a,h)),n(pyr(a,a,h)*FT3)] for a,h in [(3,3),(5,4),(7,5),(10,6),(12,9)]],'Volume of square pyramids'),
 tips=[('Find the true height','Height goes straight up from the middle of the base to the tip. In a tent, measure the center pole.'),('Only know the slope?','Multiply the slope by itself, take away half the base multiplied by itself, then find the square root. A slope of 5 and a base of 6 give a height of 4.'),('Roof on a building','If the roof sits on walls, work out the walls as a box and the roof as a pyramid, then add the two.')],
 faq=[('How big is the Great Pyramid of Giza?',f'When it was built, it was roughly 230 m along each side and 147 m high. That works out at about {n(230*230*147/3/1e6,1)} million cubic meters.'),('Does it work for a triangular base?','Not directly. Find the area of the triangle first, multiply it by the height, then divide by three.'),('Does the tip have to be in the middle?','No. The volume is the same wherever the tip is, as long as the straight-up height does not change.')])
hem=lambda d:pi*d**3/12
SP['hemisphere']=dict(file='hemisphere',name='Hemisphere',img='dome',alt='Orange dome beside a round bowl of soup',
 desc='Free hemisphere volume calculator. Enter the radius or diameter of a dome or bowl to get its volume in liters, gallons and cubic feet.',
 lead='Work out what a round bowl holds, or how much space is under a dome.',
 formula='Volume = 2/3 × π × radius³',
 why='A hemisphere is half a ball, so the formula is half of the one for a sphere. You only need the width of the flat, round side.',
 ex=f'A mixing bowl is 10 in across the top and shaped like half a ball. The radius is 5 in, so it holds 2/3 × π × 5 × 5 × 5 = {n(hem(10))} cubic inches. That is about {n(LIT(hem(10)/1728))} liters.',tryit=dict(r='5in'),
 tab=(['Bowl width','Cubic inches','Liters','US quarts'],[[f'{d} in',n(hem(d),0),n(LIT(hem(d)/1728)),n(hem(d)/57.75)] for d in (6,8,10,12,14)],'What a half-ball bowl holds, filled to the rim'),
 tips=[('Is it really half a ball?','Measure the depth. In a true hemisphere, the depth is half the width. If your bowl is shallower, it holds less than the result.'),('Measure inside the rim','Thick ceramic bowls can be much smaller inside than they look. Measure from inner edge to inner edge.'),('Leave some room','The result is for a bowl filled right to the top. For mixing or serving, plan to use about two-thirds of it.')],
 faq=[('How do I find the volume of a dome?','If the dome is a half ball, measure straight across the floor and choose Diameter. For a dome that sits on walls, add the walls as a cylinder.'),('What is the difference between a sphere and a hemisphere?','A hemisphere is exactly half of a sphere, cut through the middle. It has half the volume.'),('How do I check a bowl without measuring?','Fill it with water using a measuring jug and count the liters or cups. This also works for bowls that are not a perfect half ball.')])
cap=lambda d,L:pi*(d/2)**2*L+pi*d**3/6
SP['capsule']=dict(file='capsule',name='Capsule',img='capsule',alt='White tank with rounded ends, resting on two supports',
 desc='Free capsule volume calculator for tanks with round ends. Enter the radius and straight length to get gallons, liters and cubic feet.',
 lead='Find the volume of a tank, pill or any tube with two half-ball ends.',
 formula='Volume = π × radius² × straight length + 4/3 × π × radius³',
 why='A capsule is a cylinder with half a ball on each end. The two halves make one whole sphere, so you add a cylinder and a sphere together.',
 ex=f'A tank is 2 ft across and 8 ft long from end to end. Each round end is 1 ft deep, so the straight part is 6 ft. The cylinder is {n(pi*6)} cubic feet and the two ends add {n(4/3*pi)}. The total is {n(cap(2,6))} cubic feet, or about {n(gal(cap(2,6)),0)} US gallons.',tryit=dict(r='1',straight='6'),
 tab=(['Width and full length','Cubic feet','US gallons'],[[f'{d} ft wide, {L} ft long',n(cap(d,L-d)),n(gal(cap(d,L-d)),0)] for d,L in [(2,6),(2,8),(3,8),(3,12),(4,16)]],'Full capacity of tanks with half-ball ends'),
 tips=[('Find the straight length','Measure the whole tank from tip to tip, then take away the full width. What is left is the straight part.'),('Look at the ends','Many tanks have flatter ends than a true half ball. If yours does, the real volume is a little smaller than the result.'),('Full is not the same as usable','Some tanks must never be filled to the top. Propane tanks, for example, are normally filled to about 80% so the liquid has room to expand. Always follow the plate on the tank.')],
 faq=[('What is the straight length of a capsule?','It is the middle section between the two rounded ends. It does not include the ends themselves.'),('What if the straight length is zero?','Then you have a sphere. Use the sphere calculator, because this one needs a length above zero.'),('Can I use this for a part-full tank?','No, it gives the full volume. For a part-full tank on its side, use the gauge or the chart from the tank maker.')])
SP['prism']=dict(file='triangular-prism',name='Triangular Prism',img='prism',alt='Orange triangular prism with its base and length marked, beside a smaller cream one',
 desc='Free triangular prism volume calculator. Enter base, height and length to find the volume of attics, ramps and wedges, with the steps.',
 lead='Work out the space in an attic, or the material in a ramp or wedge.',
 formula='Volume = 1/2 × triangle base × triangle height × length',
 why='Find the area of the triangle at one end, which is half of base times height. Then multiply it by the length, as if you were pulling that triangle along a line.',
 ex=f'An attic is 24 ft wide, 8 ft high in the middle and 30 ft long. The volume is 1/2 × 24 × 8 × 30 = {n(24*8*30/2)} cubic feet.',tryit=dict(base='24',tri='8',length='30'),
 tab=(['Ramp size','Cubic feet','Cubic yards'],[[f'{l} ft long, {h} in high, {w} ft wide',n(l*h/12*w/2),n(l*h/12*w/2/27)] for l,h,w in [(3,6,4),(4,6,4),(6,8,4),(8,10,5),(12,12,5)]],'Concrete needed for a simple wedge ramp'),
 tips=[('Two different heights','The triangle height goes from the base straight up to the point. Do not use the sloping side.'),('Measuring a ramp','Lay the ramp on its side in your mind. Its run is the triangle base, its rise is the triangle height, and its width is the prism length.'),('Roof on a house','Work out the rooms below as a box and the roof as a triangular prism. Add them for the full volume.')],
 faq=[('Does the triangle need a right angle?','No. The formula works for any triangle, as long as the height is measured straight up from the base.'),('What is the difference between a prism and a pyramid?','A prism keeps the same shape all the way along. A pyramid gets smaller until it reaches a point.'),('Can I use all of an attic for storage?','Usually not. The low edges are hard to reach, and the floor may not be built for heavy loads. Ask a professional if you are not sure.')])
tub=lambda D,d,L:pi*((D/2)**2-(d/2)**2)*L
SP['tube']=dict(file='pipe',name='Pipe',img='pipe',alt='Stack of orange and grey pipes with thick walls',
 desc='Free pipe volume calculator. Find the material in a tube or pipe wall from its outer and inner size, and see how much water pipes hold.',
 lead='Find the material in a pipe wall, or use the table to see how much water a pipe holds.',
 formula='Volume = π × (outer radius² − inner radius²) × length',
 why='Work out the pipe as if it were solid, then take away the empty space in the middle. What is left is the volume of the wall.',
 ex=f'A concrete pipe is 2 ft across on the outside, 1.5 ft across on the inside and 8 ft long. The radii are 1 ft and 0.75 ft. The wall contains π × (1 − 0.5625) × 8 = {n(tub(2,1.5,8))} cubic feet of concrete.',tryit=dict(R='1',r='0.75',height='8'),
 tab=(['Inner width','US gallons','Liters'],[[f'{l} in',n(gal(cylv(d/12,100))),n(LIT(cylv(d/12,100)),1)] for l,d in [('1/2',.5),('3/4',.75),('1',1),('2',2),('4',4),('6',6)]],'Water held in 100 ft of full pipe'),
 tips=[('Wall or water?','This calculator gives the material in the wall. To find what the pipe can carry, use the cylinder calculator with the inner radius.'),('Pipe names are not sizes','A "1 inch" pipe is often not exactly 1 in inside or outside. Measure it, or look up the real size for that type of pipe.'),('Only know the wall thickness?','Take the thickness away from the outer radius to get the inner radius. For diameters, take it away twice.')],
 faq=[('How do I find the weight of a pipe?','Multiply the volume of the wall by the density of the material. Make sure both use the same unit, such as cubic feet and pounds per cubic foot.'),('How much water is in a full pipe?','Multiply π by the inner radius twice, then by the length. The table above shows common sizes for 100 ft of pipe.'),('Why must the inner size be smaller?','The inner circle is the hole, so it has to fit inside the outer one. If the two sizes are equal, the wall has no thickness.')])
SNAME={k:v['name'] for k,v in SP.items()}
def surl(k): return SP[k]['file']+'-volume-calculator.html'
_i=home.index('<form id="calc"');_j=home.index('</form>',_i)+7
FORM=home[_i:_j]
ORDER=['box','cube','cylinder','sphere','cone','pyramid','hemisphere','capsule','prism','tube']
def shape_form(k):
    f=FORM.replace('<form id="calc"',f'<form id="calc" data-shape="{k}"')
    for a,b in [('<fieldset><legend class="step"><b>1</b>','<fieldset hidden><legend class="step"><b>1</b>'),('<b>2</b>Enter','<b>1</b>Enter'),('<b>3</b>Volume','<b>2</b>Volume'),('<button type="button" class="btn" id="add">Add to total</button>','')]:
        assert f.count(a)==1,a; f=f.replace(a,b)
    return f
SVGS=dict(re.findall(r"^  (\w+): \{ name:.*?svg: `(.*?)`",open('calculator.js').read(),re.S|re.M))
assert set(SVGS)==set(ORDER)
def dgm(k,cls=''): return f'<svg class="dgm {cls}" viewBox="-14 -6 314 176" role="img" aria-label="{SNAME[k]} with its measurements marked">{SVGS[k]}</svg>'
def icon(k): return f'<svg class="sicon" viewBox="30 0 220 160" aria-hidden="true">{SVGS[k]}</svg>'
def big_icon(k): return f'<svg class="s-art" viewBox="30 0 220 160" aria-hidden="true">{SVGS[k]}</svg>'
for k in ORDER:
    s=SP[k]; nm=s['name']; low=nm.lower(); i=ORDER.index(k)
    near=[ORDER[(i+d)%10] for d in (1,2,3,4,5,6,7,8,9)]
    page(surl(k),f'{nm} Volume Calculator: Formula &amp; Examples',s['desc'],f'''<header class="s-hero"><div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="volume-formulas.html">Shapes</a></li><li aria-current="page">{nm}</li></ol></nav><div class="s-in"><div><h1>{nm} Volume Calculator</h1><p class="lede">{s['lead']}</p></div>{big_icon(k)}</div></div></header>
<div class="wrap shape-page">
{shape_form(k)}
<noscript><p>The calculator needs JavaScript. The formula below still works by hand.</p></noscript>
<section class="block uses"><article>{img(s['img'],s['alt'])}<div><h2>{nm} volume formula</h2><p class="formula">{s['formula']}</p><p>{s['why']}</p></div></article></section>
<section class="block"><h2>Worked example</h2><p class="lead" style="margin-bottom:.5rem">{s['ex']}</p>{tr('Try this example',shape=k,**s['tryit'])}</section>
<section class="block"><h2>Quick size table</h2><div class="half">{shape_table(*s['tab'])}</div></section>
<section class="block"><h2>Tips for an accurate answer</h2>{defs(s['tips'])}</section>
<section class="block faq"><h2>Common questions</h2>{''.join(f'<details id="q{x}"><summary>{a}</summary><p>{b}</p></details>' for x,(a,b) in enumerate(s['faq'],1))}</section>
<section class="block"><h2>Other shapes</h2><ul class="more-shapes">{''.join(f'<li><a href="{surl(o)}">{SNAME[o]} volume calculator</a></li>' for o in near)}<li><a href="index.html">All shapes and the bag counter</a></li></ul></section>
</div>''','<script src="calculator.js" defer></script>\n','shape')
