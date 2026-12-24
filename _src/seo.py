# On-page SEO for every page: links inside the text, structured data, share tags and image file names.
# Runs inside build.py. page() calls seo() on each page and pics() on the finished HTML.
UPDATED='2026-12-24'
CONV,FORMS,TABS,GUIDE='volume-converter.html','volume-formulas.html','quick-tables.html','volume-calculator-guide.html'
SOIL,SLAB,POOL='blog-soil-for-raised-bed.html','blog-concrete-for-slab.html','blog-round-pool-gallons.html'
calc_url=lambda k:shape_url(k)
# page: [(text as it appears, with the part to link in brackets, target)]. The build stops if a text is no longer there
LINKS={
'index.html':[('boxes: [raised beds]',SOIL),('[another unit]',CONV),('applies the [right formula]',FORMS),('A [10 by 10 ft slab]',SLAB),('A [pool 12 ft across]',POOL),('[Split it into two boxes]',GUIDE+'#measuring-irregular-shapes'),('Find the [size closest to yours]',TABS),('then [divide it by the bag size]',SOIL),('[Divide by 1,728]',CONV),('[One cubic yard is 27 cubic feet]',CONV),('[Multiply the length, width and ceiling height]',calc_url('box')),('[middle section only]',calc_url('capsule')),('[measure how far the level rises]',GUIDE+'#measuring-irregular-shapes')],
FORMS:[('Rooms, [garden beds]',SOIL),('barrels, [round pools]',POOL),('[Piles of gravel or sand]',TABS+'#piles'),('[Tanks with rounded ends]',TABS+'#tanks'),('Attics, [ramps]',TABS+'#ramps')],
TABS:[('get the [number of bags]',SOIL),('[Half the depth]',calc_url('cylinder'))],
GUIDE:[('[concrete], mulch',SLAB),('gravel, and [soil]',SOIL),('aquariums, [pools]',POOL),('has its own [volume formula]',FORMS),('To go [from cubic feet to cubic yards]',CONV),('[buy the right amount of material]',TABS)],
SOIL:[('[Multiply the three numbers together]',calc_url('box')),('extra for [settling]','index.html#settling'),('what that means in [bags]','index.html#plan'),('a little over 1 [cubic yard]',CONV)],
SLAB:[('about 1.48 [cubic yards]',CONV),('as [separate boxes]',calc_url('box'))],
POOL:[('[Measure straight across the pool]',GUIDE+'#how-to-measure-radius-and-diameter'),('about 707 [cubic feet]',CONV)],
'about.html':[('filling a [garden bed]',SOIL),('pouring a [slab]',SLAB),('sizing a [tank]',calc_url('cylinder')),('packing a [box]',calc_url('box')),('standard [geometry formula]',FORMS)],
'author.html':[('[calculators like VolumeCalc]','index.html'),('[VolumeCalc] gives you the number','about.html')],
'terms.html':[('[VolumeCalc] is free for personal','about.html'),('[calculator] works from','index.html#calculator')],
'privacy.html':[],
calc_url('box'):[('then [divide by 1,728]',CONV)],
calc_url('cube'):[('use the [box calculator]',calc_url('box'))],
calc_url('cylinder'):[('[multiply by 7.48 for US gallons]',CONV)],
calc_url('sphere'):[('two-thirds of the [cylinder]',calc_url('cylinder')),('use the [hemisphere calculator]',calc_url('hemisphere'))],
calc_url('cone'):[('one-third of a [cylinder]',calc_url('cylinder')),('A [pyramid] is also',calc_url('pyramid'))],
calc_url('pyramid'):[('Imagine a [box]',calc_url('box'))],
calc_url('hemisphere'):[('the one for a [sphere]',calc_url('sphere')),('walls as a [cylinder]',calc_url('cylinder'))],
calc_url('capsule'):[('you add a [cylinder]',calc_url('cylinder')),('and a [sphere] together',calc_url('sphere'))],
calc_url('prism'):[('rooms below as a [box]',calc_url('box')),('A [pyramid] gets smaller',calc_url('pyramid'))],
calc_url('tube'):[('use the [cylinder calculator]',calc_url('cylinder'))]}
NOLINK=('a','button','label','summary','h1','h2','h3','h4','svg','nav','th','select')
def add_link(main,text,href):
    a,b,c=re.fullmatch(r'(.*)\[(.+)\](.*)',text).groups()
    parts=re.split(r'(<[^>]+>)',main); deep=0
    for i,p in enumerate(parts):
        if p.startswith('<'):
            m=re.match(r'</?(\w+)',p)
            if m and m[1] in NOLINK and not p.endswith('/>'): deep+=-1 if p[1]=='/' else 1
        elif not deep and a+b+c in p:
            parts[i]=p.replace(a+b+c,f'{a}<a href="{href}">{b}</a>{c}',1); return ''.join(parts)
    raise SystemExit(f'Link text not found: {text}')

# page: where each picture leads, in the order they appear (None leaves one alone).
# Every target also has a text link on the page, so keyboards and screen readers skip the picture link
IMG_LINKS={'index.html':[FORMS]+[calc_url(k) for k in ('box','cube','cylinder','sphere','cone','pyramid')]+[SLAB,calc_url('box'),POOL,GUIDE+'#measuring-irregular-shapes',SOIL,SLAB,POOL],
SOIL:[calc_url('box')],SLAB:[calc_url('box')],POOL:[calc_url('cylinder')],GUIDE:[FORMS],FORMS:['index.html#calculator'],TABS:['index.html#calculator'],CONV:[TABS],'about.html':['index.html'],'contact.html':['index.html#faq'],'author.html':['index.html',None],
**{calc_url(k):[h] for k,h in dict(box=SOIL,cube=FORMS+'#cube',cylinder=TABS+'#tanks',sphere=FORMS+'#sphere',cone=TABS+'#piles',pyramid=FORMS+'#pyramid',hemisphere=FORMS+'#hemisphere',capsule=TABS+'#tanks',prism=TABS+'#ramps',tube=TABS+'#pipes').items()}}
def link_images(fn,main):
    if fn not in IMG_LINKS: return main
    to=iter(IMG_LINKS[fn]); deep=0; parts=re.split(r'(<[^>]+>)',main)
    for i,p in enumerate(parts):
        if re.match(r'<a[\s>]',p): deep+=1
        elif p=='</a>': deep-=1
        elif p.startswith('<img') and not deep:
            h=next(to)
            if h: parts[i]=f'<a class="pic-link" href="{h}" tabindex="-1" aria-hidden="true">{p}</a>'
    if next(to,0)!=0: raise SystemExit(f'Too many picture links for {fn}')
    return ''.join(parts)

# "Guides and tools" on each calculator page
HELP={SOIL:('Soil for a raised bed','A full example, from the tape measure to the number of bags.'),SLAB:('Concrete for a slab','Cubic yards, bags and how much extra to order.'),POOL:('Gallons in a round pool','Work out the water, plus a quick shortcut and the fill time.'),
GUIDE:('How to calculate volume','Measuring tips, formulas and the mistakes to avoid.'),FORMS:('Volume formulas for 10 shapes','Every formula with a labeled diagram and an example.'),CONV:('Volume unit converter','Change cubic feet into liters, gallons, yards and more.'),TABS:('Quick volume tables','Common sizes, already worked out.'),
TABS+'#garden':('Garden bed soil table','Soil needed for common bed sizes and depths.'),TABS+'#cartons':('Box and carton sizes','The volume of common cartons in cubic feet and liters.'),TABS+'#tanks':('Round tank and barrel table','What each foot of height holds.'),TABS+'#piles':('Sand and gravel pile table','Rough amounts for common pile sizes.'),TABS+'#ramps':('Concrete ramp table','Concrete needed for simple wedge ramps.'),TABS+'#pipes':('Pipe water table','Water held in 100 ft of common pipe sizes.')}
HELP_FOR={'box':[SOIL,SLAB,TABS+'#cartons',GUIDE],'cube':[GUIDE,FORMS,CONV,TABS],'cylinder':[POOL,TABS+'#tanks',CONV,FORMS],'sphere':[FORMS,GUIDE,CONV,TABS],'cone':[TABS+'#piles',GUIDE,CONV,FORMS],'pyramid':[FORMS,GUIDE,CONV,TABS],'hemisphere':[FORMS,GUIDE,CONV,TABS],'capsule':[TABS+'#tanks',CONV,FORMS,GUIDE],'prism':[SLAB,TABS+'#ramps',GUIDE,FORMS],'tube':[TABS+'#pipes',CONV,FORMS,GUIDE]}
def help_links(k): return '<section class="block"><h2>Guides and tools</h2>'+defs([(f'<a href="{h}">{HELP[h][0]}</a>',HELP[h][1]) for h in HELP_FOR[k]])+'</section>'

# Short names used in the build, and the file names visitors and search engines see
PIC=dict(balls='sphere-balls',barrel='rain-barrel-cylinder',boxes='moving-boxes-cube',capsule='capsule-tank',dome='hemisphere-dome-and-bowl',garden='raised-garden-bed-soil',gravel='gravel-pile-cone',lshape='l-shaped-area',pipe='pipe-stack',pool='round-pool',prism='triangular-prism',slab='concrete-slab',tank='fish-tank',tent='pyramid-tent',hero='volume-calculator-shapes',h_about='stacked-shapes',h_contact='contact-envelope',h_convert='volume-converter-containers',h_formulas='volume-formulas-shapes',h_guide='measuring-volume-tools',h_tables='volume-cubes-steps')
def pics(t): return re.sub(r'images/(\w+)\.webp',lambda m:f'images/{PIC[m[1]]}.webp' if m[1] in PIC else m[0],t)

ORG={'@type':'Organization','@id':BASE+'#org','name':'VolumeCalc','url':BASE,'logo':BASE+'favicon.svg','sameAs':['https://github.com/aliyankhaliq32-web/Volume-Calculator-']}
SITE_IMAGES={}
plain=lambda h:html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',h))).strip()
def seo(fn,title,desc,main,kind):
    for text,href in LINKS.get(fn,[]): main=add_link(main,text,href)
    url=BASE+('' if fn=='index.html' else fn); t,d=html.unescape(title),html.unescape(desc)
    h1=plain(re.search(r'<h1.*?</h1>',main,re.S)[0]); post=kind=='post' or fn==GUIDE
    shown=list(dict.fromkeys(x for x in re.findall(r'<img[^>]*src="([^"]+)"[^>]*alt="[^"]+"',main)))
    SITE_IMAGES[fn]=[pics(x) for x in shown]
    own=shown[0] if kind in ('post','shape') and shown else None
    image,w,h=(BASE+pics(own),1000,800) if own else (BASE+'images/volume-calculator-share.jpg',1200,630)
    g=[]
    app=lambda name:{'@type':'WebApplication','name':name,'url':url,'description':d,'applicationCategory':'UtilitiesApplication','operatingSystem':'Any','browserRequirements':'Requires JavaScript','isAccessibleForFree':True,'offers':{'@type':'Offer','price':'0','priceCurrency':'USD'},'publisher':{'@id':ORG['@id']}}
    person={'@type':'Person','name':AUTHOR,'url':BASE+'author.html'}
    if fn=='index.html': g+=[ORG,{'@type':'WebSite','@id':BASE+'#site','name':'VolumeCalc','url':BASE,'inLanguage':'en','publisher':{'@id':ORG['@id']}},app('Volume Calculator')]
    elif kind=='shape' or fn==CONV: g+=[app(h1)]
    elif post:
        a={'@type':'BlogPosting' if kind=='post' else 'Article','headline':h1,'description':d,'image':image,'inLanguage':'en','mainEntityOfPage':url,'author':person,'publisher':{'@type':'Organization','name':'VolumeCalc','url':BASE}}
        m=re.search(r'<time datetime="([\d-]+)"',main)
        if m: a['datePublished']=m[1]
        g+=[a]
    else: g+=[{'@type':{'about.html':'AboutPage','contact.html':'ContactPage','author.html':'ProfilePage','blog.html':'CollectionPage'}.get(fn,'WebPage'),'name':h1 if fn!='blog.html' else 'VolumeCalc blog','url':url,'description':d,'inLanguage':'en',**({'mainEntity':person} if fn=='author.html' else {})}]
    m=re.search(r'<nav class="crumb".*?</nav>',main,re.S)
    if m:
        li=re.findall(r'<li[^>]*>(?:<a href="([^"]+)">)?(.*?)(?:</a>)?</li>',m[0])
        g+=[{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':plain(n),**({'item':BASE+('' if a=='index.html' else a)} if a else {})} for i,(a,n) in enumerate(li,1)]}]
    if fn in('index.html',GUIDE) or kind=='shape':
        qa=re.findall(r'<details(?![^>]*class="toc)[^>]*id="[^"]+"[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>',main,re.S)
        if qa: g+=[{'@type':'FAQPage','mainEntity':[{'@type':'Question','name':plain(q),'acceptedAnswer':{'@type':'Answer','text':plain(a)}} for q,a in qa]}]
    ld=json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    head=f'''<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="{w}">
<meta property="og:image:height" content="{h}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
'''
    if fn=='index.html': head='<meta name="google-site-verification" content="ZwWDeafyAcJpVW4PGAgf9U83nIs0XtJEHpuqiGxh3CQ">\n'+head # Google Search Console; keep this or the site loses its verification
    return link_images(fn,main),head
def sitemap(pages):
    esc=lambda u:u.replace('&','&amp;')
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+''.join(f'<url><loc>{BASE}{p}</loc><lastmod>{UPDATED}</lastmod>'+''.join(f'<image:image><image:loc>{esc(BASE+i)}</image:loc></image:image>' for i in SITE_IMAGES[p or "index.html"])+'</url>\n' for p in pages)+'</urlset>\n'
