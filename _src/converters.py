# Single-purpose converter pages, plus the tank capacity calculator. Runs inside build.py after inner.py.
# converters.js does the sums; the sizes below are in milliliters (volumes) or grams (weights).
U={'l':('Liters','L',1000,'v'),'ml':('Milliliters','mL',1,'v'),'cl':('Centiliters','cL',10,'v'),'dl':('Deciliters','dL',100,'v'),
'm3':('Cubic meters','m³',1e6,'v'),'cm3':('Cubic centimeters','cm³',1,'v'),'ft3':('Cubic feet','ft³',28316.846592,'v'),'in3':('Cubic inches','in³',16.387064,'v'),'yd3':('Cubic yards','yd³',764554.857984,'v'),
'usgal':('US gallons','US gal',3785.411784,'v'),'ukgal':('UK gallons','UK gal',4546.09,'v'),'usqt':('US quarts','US qt',946.352946,'v'),
'usfloz':('US fluid ounces','US fl oz',29.5735295625,'v'),'ukfloz':('UK fluid ounces','UK fl oz',28.4130625,'v'),
'uscup':('US cups','US cup',236.5882365,'v'),'mcup':('Metric cups','metric cup',250,'v'),'ukcup':('UK cups','UK cup',284.130625,'v'),
'ustbsp':('US tablespoons','US tbsp',14.78676478125,'v'),'mtbsp':('Metric tablespoons','metric tbsp',15,'v'),'autbsp':('Australian tablespoons','AU tbsp',20,'v'),
'ustsp':('US teaspoons','US tsp',4.92892159375,'v'),'mtsp':('Metric teaspoons','metric tsp',5,'v'),
'kg':('Kilograms','kg',1000,'m'),'g':('Grams','g',1,'m'),'t':('Metric tonnes','t',1e6,'m'),'lb':('Pounds','lb',453.59237,'m'),'oz':('Ounces','oz',28.349523125,'m')}
LIQUIDS=[('1','Water'),('1.03','Milk'),('0.92','Cooking oil'),('1.42','Honey'),('1.025','Seawater'),('0.74','Petrol (gasoline)'),('0.84','Diesel'),('0.79','Alcohol (ethanol)')]
CUP=236.5882365
INGR=[(120,'All-purpose flour'),(198,'Granulated sugar'),(213,'Brown sugar, packed'),(113,'Powdered sugar'),(227,'Butter'),(237,'Water'),(244,'Milk'),(218,'Cooking oil'),(336,'Honey'),(185,'White rice, uncooked'),(89,'Rolled oats'),(84,'Cocoa powder')]
def cv(x,a,b,rho=1):
    base=x*U[a][2]
    if U[a][3]!=U[b][3]: base=base*rho if U[a][3]=='v' else base/rho
    return base/U[b][2]
sg=lambda x:f'{x:,.6g}' if abs(x)<1e6 else f'{x:,.0f}'
CV={}
CV['liters-to-kg']=dict(name='Liters to KG',h1='Liters to KG Converter',sub='volume to weight',units=['l','ml','usgal','ukgal','kg','g','lb','oz'],pair=('l','kg'),subs=LIQUIDS,
 title='Liters to KG Converter: Volume to Weight for Any Liquid',desc='Free liters to kg converter. Turn liters, milliliters or gallons into kilograms, grams or pounds for water, milk, oil, honey, petrol and more.',
 lead='Change liters into kilograms for water, milk, oil, petrol and other liquids.',
 presets=[('l','kg','Liters to kg'),('kg','l','Kg to liters'),('usgal','lb','Gallons to pounds'),('ml','g','mL to grams')],
 how='Liters measure space and kilograms measure weight, so you need to know how heavy the liquid is. That is its density. One liter of water weighs 1 kg. Oil is lighter and honey is heavier.',formula='Kilograms = liters × density (kg per liter)',
 tab=('Liters of water, milk and oil in kilograms',['Liters','Water','Milk','Cooking oil'],[[f'{x} L',sg(x)+' kg',sg(x*1.03)+' kg',sg(x*.92)+' kg'] for x in (1,2,5,10,20,50,100)]),
 tips=[('Density changes with temperature','Warm liquids expand and weigh a little less per liter. The figures here are for room temperature.'),('Check the product','Oils, syrups and fuels vary by brand and grade. If the label gives a weight per liter, use that.'),('Going the other way','To change kilograms into liters, divide by the density instead of multiplying.')],
 faq=[('Is 1 liter equal to 1 kg?','Only for water, and only roughly. For other liquids it depends on the density: a liter of cooking oil weighs about 0.92 kg and a liter of honey about 1.42 kg.'),('How many kg is 1 liter of petrol?','About 0.74 kg. Petrol is lighter than water, so 10 liters weigh about 7.4 kg.'),('How do I convert kg to liters?','Divide by the density. For milk at about 1.03 kg per liter, 5 kg is 5 ÷ 1.03 = 4.85 liters.')])
CV['liters-to-gallons']=dict(name='Liters to Gallons',h1='Liters to Gallons Converter',sub='US and UK gallons',units=['l','ml','usgal','ukgal','usqt','m3'],pair=('l','usgal'),
 title='Liters to Gallons Converter: US and UK Gallons',desc='Free liters to gallons converter. Change liters into US or UK gallons and back, with a quick table and the exact conversion factors.',
 lead='Change liters into US or UK gallons, or gallons back into liters.',
 presets=[('l','usgal','Liters to US gallons'),('l','ukgal','Liters to UK gallons'),('usgal','l','US gallons to liters'),('ukgal','l','UK gallons to liters')],
 how='A US gallon is exactly 3.785411784 liters and a UK (imperial) gallon is exactly 4.54609 liters. To change liters into gallons, divide by the size of the gallon you need.',formula='US gallons = liters ÷ 3.78541',
 tab=('Liters in US and UK gallons',['Liters','US gallons','UK gallons'],[[f'{x} L',sg(cv(x,'l','usgal')),sg(cv(x,'l','ukgal'))] for x in (1,5,10,20,50,100,1000)]),
 tips=[('Which gallon?','The US gallon is used in the United States. The UK gallon is larger and still appears on older British and some Canadian labels.'),('About 20% apart','A UK gallon holds about 1.2 US gallons. Using the wrong one makes the answer about 20% off.'),('Quick check','Four liters is a little more than one US gallon. That helps you spot a mistake.')],
 faq=[('How many liters are in a gallon?','About 3.785 liters in a US gallon and 4.546 liters in a UK gallon.'),('How many gallons is 20 liters?',f'About {sg(cv(20,"l","usgal"))} US gallons, or {sg(cv(20,"l","ukgal"))} UK gallons.'),('Is a gallon bigger than a liter?','Yes. A US gallon is almost four liters.')])
CV['liters-to-cubic-meters']=dict(name='Liters to Cubic Meters',h1='Liters to Cubic Meters Converter',sub='L to m³',units=['l','ml','m3','cm3','usgal','ft3'],pair=('l','m3'),
 title='Liters to Cubic Meters Converter (L to m³)',desc='Free liters to cubic meters converter. Change liters into m³ and back, with a simple table for tanks, water use and shipping.',
 lead='Change liters into cubic meters for tanks, water bills and building materials.',
 presets=[('l','m3','Liters to m³'),('m3','l','m³ to liters'),('ml','cm3','mL to cm³'),('m3','usgal','m³ to US gallons')],
 how='A cubic meter is a cube 1 meter on each side, and it holds exactly 1,000 liters. To change liters into cubic meters, divide by 1,000. That is the same as moving the decimal point three places to the left.',formula='Cubic meters = liters ÷ 1,000',
 tab=('Liters in cubic meters',['Liters','Cubic meters'],[[f'{x:,} L',sg(x/1000)+' m³'] for x in (1,10,100,500,1000,5000,10000)]),
 tips=[('Water bills','Many water companies bill in cubic meters. One cubic meter is 1,000 liters, which is about 6 or 7 full bathtubs.'),('Milliliters and cm³','A milliliter is exactly one cubic centimeter. The two names mean the same amount.'),('Big tanks','A 5,000 liter water tank holds 5 cubic meters.')],
 faq=[('How many liters are in a cubic meter?','Exactly 1,000.'),('How do I change m³ into liters?','Multiply by 1,000. For example, 2.5 m³ is 2,500 liters.'),('How much does a cubic meter of water weigh?','About 1,000 kg, or 1 metric tonne.')])
CV['liters-to-cubic-feet']=dict(name='Liters to Cubic Feet',h1='Liters to Cubic Feet Converter',sub='L to ft³',units=['l','ft3','in3','yd3','m3','usgal'],pair=('l','ft3'),
 title='Liters to Cubic Feet Converter (L to ft³)',desc='Free liters to cubic feet converter. Change liters into cubic feet, inches or yards and back, with a table for bags, tanks and fridges.',
 lead='Change liters into cubic feet for soil bags, fridges, tanks and storage.',
 presets=[('l','ft3','Liters to ft³'),('ft3','l','ft³ to liters'),('l','in3','Liters to in³'),('l','yd3','Liters to yd³')],
 how='One cubic foot is about 28.317 liters. To change liters into cubic feet, divide by 28.317. To go the other way, multiply.',formula='Cubic feet = liters ÷ 28.3168',
 tab=('Liters in cubic feet',['Liters','Cubic feet'],[[f'{x:,} L',sg(cv(x,'l','ft3'))+' ft³'] for x in (10,25,50,100,250,500,1000)]),
 tips=[('Soil and compost bags','A 50 liter bag is about 1.77 cubic feet, so it is a little smaller than a 2 cubic foot bag.'),('Fridges and freezers','European fridges list liters and US ones list cubic feet. A 300 liter fridge is about 10.6 cubic feet.'),('Cubic yards','For larger amounts, a cubic yard is 27 cubic feet, or about 765 liters.')],
 faq=[('How many liters are in a cubic foot?','About 28.32 liters.'),('How many cubic feet is 100 liters?',f'About {sg(cv(100,"l","ft3"))} cubic feet.'),('How many cubic feet are in a cubic meter?','About 35.31.')])
CV['liters-to-ml']=dict(name='Liters to mL',h1='Liters to Milliliters Converter',sub='L to mL',units=['l','ml','cl','dl','cm3','usfloz'],pair=('l','ml'),
 title='Liters to Milliliters Converter (L to mL)',desc='Free liters to milliliters converter. Change L to mL, cL and dL and back, with a table for drinks, medicine and cooking.',
 lead='Change liters into milliliters for drinks, recipes and medicine.',
 presets=[('l','ml','Liters to mL'),('ml','l','mL to liters'),('l','cl','Liters to cL'),('ml','usfloz','mL to fl oz')],
 how='"Milli" means one thousandth, so there are exactly 1,000 milliliters in a liter. To change liters into milliliters, multiply by 1,000.',formula='Milliliters = liters × 1,000',
 tab=('Liters in milliliters',['Liters','Milliliters'],[[f'{x} L',f'{x*1000:,.0f} mL'] for x in (.1,.25,.33,.5,.75,1,1.5,2)]),
 tips=[('Drink sizes','A can is often 330 mL, a small bottle 500 mL and a large bottle 1.5 or 2 liters.'),('cL and dL','A centiliter is 10 mL and a deciliter is 100 mL. Both appear on European drinks and recipes.'),('Medicine','Always use the spoon or syringe that comes with a medicine. A kitchen spoon is not an exact measure.')],
 faq=[('How many mL are in a liter?','Exactly 1,000.'),('How many liters is 500 mL?','Half a liter, or 0.5 L.'),('Is 1 mL the same as 1 cm³?','Yes. A milliliter and a cubic centimeter are the same amount.')])
CV['liters-to-fluid-ounces']=dict(name='Liters to Fluid Ounces',h1='Liters to Fluid Ounces Converter',sub='L to fl oz',units=['l','ml','usfloz','ukfloz','uscup','usgal'],pair=('l','usfloz'),
 title='Liters to Fluid Ounces Converter: US and UK fl oz',desc='Free liters to fluid ounces converter. Change liters or mL into US or UK fluid ounces and back, with a table for bottles and drinks.',
 lead='Change liters or milliliters into US or UK fluid ounces.',
 presets=[('l','usfloz','Liters to US fl oz'),('usfloz','ml','US fl oz to mL'),('l','ukfloz','Liters to UK fl oz'),('ml','usfloz','mL to US fl oz')],
 how='A US fluid ounce is about 29.574 mL and a UK fluid ounce is about 28.413 mL. To change liters into fluid ounces, change them into milliliters first, then divide by the size of the ounce.',formula='US fl oz = liters × 1,000 ÷ 29.5735',
 tab=('Liters in fluid ounces',['Liters','US fl oz','UK fl oz'],[[f'{x} L',sg(cv(x,'l','usfloz')),sg(cv(x,'l','ukfloz'))] for x in (.25,.33,.5,.75,1,1.5,2)]),
 tips=[('Fluid ounces are not weight','A fluid ounce measures volume. An ounce on a kitchen scale measures weight, and they are only close for water.'),('US or UK?','The two ounces are about 4% apart. US recipes and labels use the US ounce.'),('Bottle sizes','A 16.9 fl oz bottle holds 500 mL, and a 33.8 fl oz bottle holds 1 liter.')],
 faq=[('How many fluid ounces are in a liter?','About 33.81 US fluid ounces, or 35.2 UK fluid ounces.'),('How many mL is 8 fl oz?','About 237 mL in US fluid ounces.'),('Is a fluid ounce the same as an ounce?','No. A fluid ounce is a volume and an ounce is a weight. Eight fluid ounces of honey weigh much more than eight ounces.')])
CV['liters-to-cups']=dict(name='Liters to Cups',h1='Liters to Cups Converter',sub='US, metric and UK cups',units=['l','ml','uscup','mcup','ukcup','usfloz'],pair=('l','uscup'),
 title='Liters to Cups Converter: US, Metric and UK Cups',desc='Free liters to cups converter. Change liters or mL into US, metric or UK cups and back, with a handy table for cooking and baking.',
 lead='Change liters and milliliters into cups for cooking and baking.',
 presets=[('l','uscup','Liters to US cups'),('uscup','ml','US cups to mL'),('l','mcup','Liters to metric cups'),('ml','uscup','mL to US cups')],
 how='Cups come in different sizes. A US cup is about 236.6 mL, a metric cup (used in Australia, Canada and New Zealand) is 250 mL, and an old UK cup is about 284 mL. Divide the milliliters by the size of your cup.',formula='US cups = liters × 1,000 ÷ 236.59',
 tab=('Liters in cups',['Liters','US cups','Metric cups'],[[f'{x} L',sg(cv(x,'l','uscup')),sg(cv(x,'l','mcup'))] for x in (.25,.5,.75,1,1.5,2)]),
 tips=[('Check where the recipe is from','US recipes use the US cup. Recipes from Australia or New Zealand usually mean the 250 mL metric cup.'),('Liquids only','For flour, sugar and other dry foods, cups are less exact. Use the cups to grams converter for those.'),('Level it off','Fill the cup to the line for liquids, or level a dry cup with a knife.')],
 faq=[('How many cups are in a liter?','About 4.23 US cups, or exactly 4 metric cups.'),('How many mL is 1 cup?','About 237 mL for a US cup and 250 mL for a metric cup.'),('How many cups is 500 mL?','About 2.11 US cups, or 2 metric cups.')])
CV['ml-to-tablespoons']=dict(name='mL to Tablespoons',h1='mL to Tablespoons Converter',sub='mL to tbsp',units=['ml','l','ustbsp','mtbsp','autbsp','ustsp','mtsp','usfloz'],pair=('ml','ustbsp'),
 title='mL to Tablespoons Converter (mL to tbsp)',desc='Free mL to tablespoons converter. Change milliliters into US, metric or Australian tablespoons and teaspoons, and back again.',
 lead='Change milliliters into tablespoons and teaspoons for recipes.',
 presets=[('ml','ustbsp','mL to US tbsp'),('ustbsp','ml','US tbsp to mL'),('ml','ustsp','mL to US tsp'),('ml','mtbsp','mL to metric tbsp')],
 how='A US tablespoon is about 14.79 mL and a metric tablespoon is 15 mL. In Australia a tablespoon is 20 mL. There are 3 teaspoons in a tablespoon, so a teaspoon is about 5 mL.',formula='US tablespoons = mL ÷ 14.787',
 tab=('Milliliters in spoons',['Milliliters','US tbsp','US tsp'],[[f'{x} mL',sg(cv(x,'ml','ustbsp')),sg(cv(x,'ml','ustsp'))] for x in (5,10,15,30,50,100,250)]),
 tips=[('Australian recipes','An Australian tablespoon is 20 mL, a third bigger than most others. Check where the recipe comes from.'),('Use measuring spoons','Spoons you eat with vary a lot in size. A set of measuring spoons gives the right amount.'),('Small amounts matter','For baking powder, salt and spices, a small error changes the taste. Level the spoon off.')],
 faq=[('How many mL is a tablespoon?','About 15 mL. A US tablespoon is 14.79 mL, a metric one is 15 mL and an Australian one is 20 mL.'),('How many tablespoons are in 100 mL?',f'About {sg(cv(100,"ml","ustbsp"))} US tablespoons.'),('How many teaspoons are in a tablespoon?','Three.')])
CV['cups-to-grams']=dict(name='Cups to Grams',h1='Cups to Grams Converter',sub='cooking measurements',units=['uscup','mcup','ustbsp','ustsp','ml','g','kg','oz','lb'],pair=('uscup','g'),subs=[(f'{g/CUP:.8f}',nm) for g,nm in INGR],
 title='Cups to Grams Converter for Flour, Sugar, Butter and More',desc='Free cups to grams converter for baking. Change cups, tablespoons and teaspoons into grams or ounces for flour, sugar, butter, rice and more.',
 lead='Change cups into grams for flour, sugar, butter and other common ingredients.',
 presets=[('uscup','g','Cups to grams'),('g','uscup','Grams to cups'),('ustbsp','g','Tbsp to grams'),('uscup','oz','Cups to ounces')],
 how='A cup measures space, but a gram measures weight. A cup of flour weighs much less than a cup of sugar, so the answer depends on the ingredient. The converter uses an average weight for one US cup of each ingredient.',formula='Grams = cups × grams in one cup of that ingredient',
 tab=('Grams in one US cup',['Ingredient','1 cup','½ cup','¼ cup'],[[nm,f'{g:.0f} g',f'{g/2:.0f} g',f'{g/4:.0f} g'] for g,nm in INGR]),
 tips=[('How you fill the cup matters','Scooping flour straight from the bag packs it down and can add 20% or more. Spoon it into the cup and level it off.'),('A scale is best','For baking, weighing is more exact than cups. Once you know the grams, you can skip the cups.'),('These are averages','Brands and how finely a food is ground change the weight. Treat the answer as a close guide.')],
 faq=[('How many grams is 1 cup of flour?','About 120 g of all-purpose flour, spooned and leveled.'),('How many grams is 1 cup of sugar?','About 198 g of granulated sugar, and about 213 g of packed brown sugar.'),('How many grams is 1 cup of butter?','About 227 g, which is two US sticks.')])
CV_ORDER=['liters-to-kg','liters-to-gallons','liters-to-cubic-meters','liters-to-cubic-feet','liters-to-ml','liters-to-fluid-ounces','liters-to-cups','ml-to-tablespoons','cups-to-grams']
TANK='tank-capacity-calculator.html'
def curl_(k): return k+'-converter.html'
ALLC=CONVS
def conv_more(skip): return '<section class="related"><h2>Other converters</h2><ul class="more-shapes">'+''.join(f'<li><a href="{h}">{t}</a></li>' for t,h in ALLC if h!=skip)+'<li><a href="volume-converter.html">All volume units</a></li></ul></section>'
for k in CV_ORDER:
    c=CV[k]; a,b=c['pair']; fn=curl_(k)
    data=json.dumps([[u,*U[u]] for u in c['units']],ensure_ascii=False).replace('"','&quot;')
    opts=lambda sel:''.join(f'<option value="{u}"{" selected" if u==sel else ""}>{U[u][0]}</option>' for u in c['units'])
    subs=''
    if c.get('subs'): subs=f'<label for="substance">{"Ingredient" if k=="cups-to-grams" else "Liquid"}</label><select id="substance">'+''.join(f'<option value="{v}">{t}</option>' for v,t in c['subs'])+'</select>'
    tcap,thead,trows=c['tab']
    page(fn,c['title'],c['desc'],f'''<header class="v-hero"><div class="wrap">{crumb(('Volume converter','volume-converter.html'),(c['name'],''))}<div class="v-head"><div><h1>{c['h1']}</h1><p class="lede">{c['lead']}</p></div>{art_img('h_convert',881,717)}</div>
<div class="v-work" id="converter" data-units="{data}"><div class="v-in"><label for="amount">Amount</label><input id="amount" type="number" inputmode="decimal" min="0" step="any" value="1"><label for="from">From</label><select id="from">{opts(a)}</select>{subs}</div>
<button type="button" id="swap" class="v-swap" aria-label="Swap units" title="Swap units">{ic(SWAP)}</button>
<div class="v-out"><span class="v-label">Result</span><p id="converted" aria-live="polite"></p><label for="to">To</label><select id="to">{opts(b)}</select><button type="button" class="btn" id="copy-conv">{ic(COPY)}Copy result</button></div>
<p class="v-line" id="conv-line"></p></div>
<div class="v-presets" role="group" aria-label="Common conversions">{''.join(f'<button type="button" data-conv="{x},{y}">{t}</button>' for x,y,t in c['presets'])}</div><p class="sr" id="conv-status" role="status"></p></div></header>
<noscript><p class="wrap">The converter needs JavaScript. You can use the table below by hand.</p></noscript>
<div class="wrap shape-page"><section class="v-all"><h2>In every unit</h2><dl id="conv-all"></dl></section>
<section class="block"><h2>How to convert {c['sub']}</h2><p class="formula">{c['formula']}</p><p>{c['how']}</p></section>
<section class="block"><h2>Conversion table</h2>{rtable(tcap,thead,trows)}</section>
<section class="block"><h2>Tips</h2>{defs(c['tips'])}</section>
<section class="block faq"><h2>Common questions</h2>{''.join(f'<details id="q{x}"><summary>{q}</summary><p>{ans}</p></details>' for x,(q,ans) in enumerate(c['faq'],1))}</section>
{conv_more(fn)}</div>''','<script src="converters.js" defer></script>\n','shape')

# Tank capacity: uses the materials calculator, with three tank shapes
tank_rows=[selrow('shape','Tank shape',[('rect','Rectangular'),('round','Round, standing up'),('horiz','Round, lying down')],'rect'),lenrow('length','Length',120,'cm','shape=rect'),lenrow('width','Width',60,'cm','shape=rect'),lenrow('depth','Height',80,'cm','shape=rect'),lenrow('diameter','Diameter',100,'cm','shape=round|horiz'),lenrow('height','Height',150,'cm','shape=round'),lenrow('tlen','Length',200,'cm','shape=horiz'),selrow('fill','Filled to',[('100','Full'),('90','90% of the height'),('75','75% of the height'),('50','Half the height')],'100')]
cyl_down='<path class="s" d="M70 35h140a18 50 0 0 1 0 100H70"/><ellipse class="s" cx="70" cy="85" rx="18" ry="50"/><path class="m" d="M70 35v100M70 150h140"/><text x="140" y="164">length</text><text x="22" y="88">diameter</text>'
tank_groups=[('rect',box_svg('height')),('round',CYL),('horiz',cyl_down)]
hc=lambda D,L,f:(lambda r,h:(r*r*math.acos((r-h)/r)-(r-h)*math.sqrt(2*r*h-h*h))*L)(D/2,D*f)
page(TANK,'Tank Capacity Calculator: Dimensions to Liters &amp; Gallons','Free tank capacity calculator. Enter the size of a rectangular or round water tank to get its capacity in liters, US gallons, UK gallons and m³.',f'''<header class="s-hero"><div class="wrap">{crumb(('Volume converter','volume-converter.html'),('Tank capacity',''))}<div class="s-in"><div><h1>Tank Capacity Calculator</h1><p class="lede">Turn the size of a water tank, fish tank or fuel tank into liters and gallons.</p></div>{big_icon('cylinder')}</div></div></header>
<div class="wrap shape-page">
{mat_form('tank',tank_rows,tank_groups,'Tank','Tank capacity')}
<noscript><p>The calculator needs JavaScript. The formulas below still work by hand.</p></noscript>
<section class="block"><h2>How to work out tank capacity</h2><p class="formula">Rectangular: length × width × height</p><p class="formula">Round, standing up: π × (diameter ÷ 2)² × height</p><p class="formula">Round, lying down: π × (diameter ÷ 2)² × length</p><p>Measure the inside of the tank, then find its volume. In centimeters, divide the result by 1,000 to get liters. For a part-full tank, a tank standing up holds the same share as its depth: half the height means half the water. A tank lying on its side does not work that way, so the calculator works out the curved shape of the water for you.</p></section>
<section class="block"><h2>Worked example</h2><p class="lead">A fish tank is 120 cm long, 60 cm wide and 80 cm high. The volume is 120 × 60 × 80 = 576,000 cm³. Dividing by 1,000 gives 576 liters, or about {sg(576/3.785411784)} US gallons.</p></section>
<section class="block"><h2>Quick table</h2>{rtable('Capacity of round tanks standing up, in liters',['Diameter × height','Liters','US gallons'],[[f'{d} × {h} cm',f'{math.pi*(d/2)**2*h/1000:,.0f}',f'{math.pi*(d/2)**2*h/1000/3.785411784:,.0f}'] for d,h in [(60,90),(80,120),(100,150),(120,180),(150,200),(200,250)]])}</section>
<section class="block"><h2>Tips for an accurate answer</h2>{defs([('Measure inside the walls','Thick plastic or concrete walls take up space. The outside size gives a bigger number than the tank can hold.'),('Allow for the fittings','Water usually stops below the top, at the overflow or inlet. Measure the height up to that point for the usable capacity.'),('Fish tanks hold less','Gravel, rocks and decorations take up room, so the real amount of water is often 10 to 20% less.')])}</section>
<section class="block faq"><h2>Common questions</h2>{''.join(f'<details id="q{x}"><summary>{q}</summary><p>{ans}</p></details>' for x,(q,ans) in enumerate([('How do I work out how many liters a tank holds?','Measure the inside in centimeters, multiply length, width and height, then divide by 1,000. For a round tank, use π × radius × radius × height.'),('How many liters is a 1,000 gallon tank?','About 3,785 liters if it is US gallons, or 4,546 liters for UK gallons.'),('How do I find the water in a half-full tank lying down?',f'Choose Round, lying down and set Filled to Half the height. Because the tank is round, half the height is exactly half the water, but 75% of the height is about {hc(1,1,.75)/(math.pi/4)*100:.0f}% of the water.')],1))}</section>
{conv_more(TANK)}
</div>''','<script src="materials.js" defer></script>\n','shape')
