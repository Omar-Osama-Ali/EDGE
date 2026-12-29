#!/usr/bin/env python3
"""Builds the EDGE static site into dist/.  python3 build.py --url https://your-domain"""
import json,os,re,shutil,sys,html,urllib.parse
R=os.path.dirname(os.path.abspath(__file__));D=os.path.join(R,'dist')
S=json.load(open(f'{R}/data/store.json',encoding='utf-8'));P=json.load(open(f'{R}/data/products.json',encoding='utf-8'))
url=sys.argv[sys.argv.index('--url')+1] if '--url' in sys.argv else os.environ.get('SITE_URL') or os.environ.get('URL') or (('https://'+os.environ['VERCEL_PROJECT_PRODUCTION_URL']) if os.environ.get('VERCEL_PROJECT_PRODUCTION_URL') else '') or S['site_url']
BASE=url.rstrip('/')
PATH=urllib.parse.urlparse(BASE).path.rstrip('/')  # e.g. /EDGE on GitHub Pages project sites
if not BASE: print('WARNING: no site URL. Link previews will NOT work until you rebuild with --url')
e=lambda s:html.escape(str(s),quote=True)
STATUS={'available':'Available Now','reservation':'Available for Reservation','preorder':'Pre-Order','out':'Out of Stock','soon':'Coming Soon'}
STATUS_AR={'available':'متاح الآن','reservation':'متاح للحجز','preorder':'متاح بالطلب','out':'غير متاح','soon':'قريباً'}
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower().replace("'",'')).strip('-')
def wa(msg): return f"https://wa.me/{S['phone']}?text="+urllib.parse.quote(msg)
GEN="Hello EDGE, I would like to know more about your products and ordering process."
SHEIN="Hello EDGE, I would like to order a product from SHEIN. Here is the product link:"
def btn(label,href,cls='btn'): ext=' target="_blank" rel="noopener"' if href.startswith('http') else ''; return f'<a class="{cls}" href="{e(href)}"{ext}>{label}</a>'
def incat(p,c):
    if c=='Sportswear': return 'sportswear' in p['collections']
    if c=="Men's Essentials": return 'essentials' in p['collections']
    return p['category']==c
def card(p):
    u=f"/product/{p['slug']}/";q=f'data-id="{p["slug"]}"'
    return f'''<article class="card" {q}><div class="ph"><a href="{u}"><img src="/assets/img/{p['images'][0]}-t.webp" width="480" height="600" loading="lazy" decoding="async" alt="{e(p['name'])} – {e(p['brand'])}"></a><span class="badge s-{p['status']}">{STATUS[p['status']]}</span><button class="heart" data-wish="{p['slug']}" aria-pressed="false" aria-label="Save {e(p['name'])} to wishlist">♥</button></div>
<p class="br">{e(p['brand'])}</p><h3><a href="{u}">{e(p['name'])}</a></h3><p class="price">{p['price']:,} EGP</p><a class="ask" href="{e(wa(f"Hello EDGE, I'm interested in {p['name']}. Please confirm availability. {BASE}{u}"))}" target="_blank" rel="noopener">Ask on WhatsApp</a></article>'''
def grid(ps,extra='',h='h3'): return f'<div class="grid" {extra}>'+''.join(map(card,ps)).replace('<h3>',f'<{h} class="pn">').replace('</h3>',f'</{h}>')+'</div>'
def empty(msg): return f'<div class="empty"><p>{msg}</p>{btn("Request it from SHEIN",wa(SHEIN))}</div>'
def jl(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('<','\\u003c')+'</script>'
urls=[]
def page(path,title,desc,body,img=None,crumbs=None,extra='',noindex=False):
    full=f'{title} | EDGE Men\'s Wear';canon=BASE+path;image=BASE+(img or '/assets/og-home.jpg')
    cr=''
    if crumbs:
        items=[('Home','/')]+crumbs
        cr='<nav class="crumbs wrap" aria-label="Breadcrumb">'+' / '.join(f'<a href="{u}">{e(n)}</a>' if u!=path else f'<span>{e(n)}</span>' for n,u in items)+'</nav>'
        extra+=jl({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]})
    nav=''.join(f'<a href="{u}">{n}</a>' for n,u in [('Home','/'),('Shop','/shop/'),('Categories','/categories/'),('Brands','/brands/'),('About','/about/'),('Contact','/contact/')])
    social=''.join(btn(e(k),v,'') for k,v in S['social'].items())
    doc=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title><meta name="description" content="{e(desc)}">{'<meta name="robots" content="noindex">' if noindex else ''}<link rel="canonical" href="{e(canon)}">
<meta property="og:type" content="{'product' if path.startswith('/product/') else 'website'}"><meta property="og:site_name" content="EDGE Men's Wear"><meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(canon)}"><meta property="og:image" content="{e(image)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(full)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{e(image)}">
<meta name="theme-color" content="#0b0b0b"><link rel="icon" href="/assets/brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="/assets/brand/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="/assets/brand/favicon-180.png"><link rel="preload" href="/assets/fonts/jost-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/css/style.css">{extra}</head><body>
<a class="skip" href="#main">Skip to content</a>
<header id="hdr"><div class="wrap bar"><button id="menu" aria-label="Menu" aria-controls="nav" aria-expanded="false">☰</button><a class="logo" href="/" aria-label="EDGE home"><img src="/assets/brand/logo-header.svg" width="104" height="52" alt="Edge Men's Wear"></a><nav id="nav" aria-label="Main">{nav}<a href="/how-to-order/">How to Order</a></nav>
<div class="icons"><a href="/wishlist/" aria-label="Wishlist">♡<b data-wc></b></a><a href="/cart/">Bag<b data-cc></b></a><a class="wa" href="{e(wa(GEN))}" target="_blank" rel="noopener">WhatsApp</a></div>
<form class="hsearch" action="/search/" role="search"><input type="search" name="q" placeholder="Search jackets, shoes… / ابحث" aria-label="Search products"><button aria-label="Search">⌕</button></form></div></header>
<main id="main">{cr}{body}</main>
<footer><div class="wrap cols"><div><img src="/assets/brand/logo-primary.svg" width="140" height="97" loading="lazy" alt="Edge Men's Wear"><p>{S['tagline']}</p></div>
<div><h2>Explore</h2>{nav}<a href="/how-to-order/">How to Order</a></div>
<div><h2>Policies</h2><a href="/policies/#payment">Payment &amp; Deposit</a><a href="/policies/#delivery">Shipping &amp; Delivery</a></div>
<div><h2>Contact</h2>{btn('WhatsApp '+S['phone_display'],wa(GEN),'')}{btn('WhatsApp Catalog',S['catalog'],'')}{social}</div></div>
<p class="copy">© 2026 EDGE Men's Wear · Karim Attia<br><span class="credit">Created by <a href="https://omar-osama-ali.github.io/" target="_blank" rel="noopener noreferrer">Omar Osama</a></span></p></footer>
<button id="top" aria-label="Back to top" hidden>↑</button><div id="toast" role="status" aria-live="polite"></div><script src="/assets/js/data.js" defer></script><script src="/assets/js/app.js" defer></script></body></html>'''
    if PATH: doc=re.sub(r'((?:href|src|srcset|data-img|action)=")/(?!/)',lambda m:m[1]+PATH+'/',doc)
    if PATH: doc=re.sub(r'srcset="[^"]*"',lambda m:m[0].replace(', /assets/',', '+PATH+'/assets/'),doc)
    f=D+(path+'index.html' if path.endswith('/') else path);os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w',encoding='utf-8').write(doc)
    if not noindex: urls.append(canon)
HOW='''<div class="two"><div><h3>Choose from EDGE products</h3><ol><li>Browse the website.</li><li>Select a product.</li><li>Choose size and color.</li><li>Contact EDGE on WhatsApp.</li><li>Confirm availability and payment details.</li></ol></div>
<div><h3>Request a SHEIN product</h3><ol><li>Open SHEIN.</li><li>Choose any product.</li><li>Copy its link.</li><li>Send the link to EDGE on WhatsApp.</li><li>EDGE handles it in the next available order.</li></ol></div></div>'''
HOW_BTNS='<p class="row">'+btn('REQUEST A PRODUCT FROM SHEIN',wa(SHEIN))+btn('Open SHEIN Men',S['shein'],'btn alt')+'</p>'
SHIP='''<div class="three"><div><h3>Standard shipping</h3><p class="big">35–45 days</p><p>May be shorter or longer depending on customs.</p><p dir="rtl" lang="ar">الشحن العادي خلال ٣٥ لـ ٤٥ يوم حسب أوضاع الجمارك.</p></div><div><h3>Air shipping</h3><p class="big">10–15 days</p><p>Only during certain periods. Ask before ordering.</p><p dir="rtl" lang="ar">التوصيل الجوي في أوقات معينة فقط.</p></div><div><h3>Same day</h3><p class="big">Marked items only</p><p>Only products explicitly marked ready for immediate delivery.</p><p dir="rtl" lang="ar">فقط للقطع المكتوب إنها متاحة في نفس اليوم.</p></div></div><p class="note">Delivery across all Egyptian governorates. All delivery times are estimates, not guaranteed dates.</p>'''
PAY='''<p>We accept <b>InstaPay</b> and <b>Mobile Wallet</b>. Pay in full, or pay a <b>50% deposit</b> to reserve. Payment is arranged directly with EDGE on WhatsApp; this website takes no online payments.</p>
<div class="policy"><h3>Deposit policy</h3><p>The deposit is <b>non-refundable after the order has been placed</b>. If the order has not yet been placed, the deposit can be refunded.</p><p dir="rtl" lang="ar">العربون لا يُسترد بعد طلب الأوردر. لو الأوردر لسه ما اتطلبش، متاح الاسترداد.</p></div>'''
def sec(t,body,link=None,cls=''): return f'<section class="wrap {cls}"><div class="head"><h2>{t}</h2>{f"<a href={link!r}>View all</a>" if link else ""}</div>{body}</section>'
def cat_tiles():
    out=''
    for name,u,test in [('Winter Collection','/category/winter/',lambda p:'winter' in p['collections']),('Summer Collection','/category/summer/',lambda p:'summer' in p['collections'])]+[(c,f'/category/{slug(c)}/',lambda p,c=c:incat(p,c)) for c in S['categories']]:
        m=[p for p in P if test(p)]
        if not m: continue
        pic=f'<img src="/assets/img/{m[0]["images"][0]}-t.webp" width="480" height="600" loading="lazy" alt="">' if m else ''
        out+=f'<a class="tile" href="{u}">{pic}<span>{e(name)}<small>{len(m)} item{"s"*(len(m)!=1)}</small></span></a>'
    return f'<div class="tiles">{out}</div>'
brandcards='<div class="brands">'+''.join(f'<a href="/brand/{slug(b)}/"><strong>{b}</strong><small>{sum(p["brand"]==b for p in P)} items</small></a>' for b in S['brands'])+'</div>'
def build():
    shutil.rmtree(D,ignore_errors=True);shutil.copytree(f'{R}/assets',f'{D}/assets')
    by={p['slug']:p for p in P}
    idx=[dict(s=p['slug'],n=p['name'],a=p['name_ar'],b=p['brand'],c=p['category'],p=p['price'],z=p['sizes'],k=p['colors'],t=p['status'],d=p['date'],l=p['collections'],f=p['featured'],i=p['images'][0]) for p in P]
    os.makedirs(f'{D}/assets/js',exist_ok=True)
    open(f'{D}/assets/js/data.js','w',encoding='utf-8').write('window.EDGE='+json.dumps(dict(phone=S['phone'],base=BASE,path=PATH,status=STATUS,products=idx),ensure_ascii=False)+';')
    newest=sorted(P,key=lambda p:p['date'],reverse=True)
    h=by.get('run-print-sweatshirt') or P[0]
    ORG={"@context":"https://schema.org","@type":"ClothingStore","name":"EDGE Men's Wear","url":BASE+'/',"logo":BASE+'/assets/brand/favicon-180.png',"telephone":'+'+S['phone'],"areaServed":"EG"}
    feat=[p for p in P if p['featured']][:8]
    newest=[p for p in newest if p not in feat][:4]
    FAQ=[('How do I order?','Open a product, choose the options shown and tap Order via WhatsApp. EDGE confirms availability and payment with you there.'),
      ('How long does delivery take?','Standard shipping is about 35–45 days and customs can change this. Air shipping is about 10–15 days, only during selected periods. These are estimates.'),
      ('How do I pay?','By InstaPay or mobile wallet: in full, or with a 50% reservation deposit.'),
      ('Can I get my deposit back?','Yes, if your order has not yet been placed. After it is placed, the deposit is non-refundable.'),
      ('Can I order something that is not on this site?','Yes. Copy the product link from SHEIN and send it to EDGE on WhatsApp.')]
    faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
    page('/',"Men's Fashion in Egypt","Men's clothing, footwear and accessories with prices in EGP. Order on WhatsApp, delivery across Egypt.",
      f'''<section class="hero"><div class="wrap"><div><p class="eyebrow">EDGE Men's Wear</p><h1>Your Style,<br>Your Choice.</h1><p class="lead">Men's clothing, footwear and accessories, ordered for you and delivered across Egypt.</p><p class="row">{btn('Shop Now','/shop/')}{btn('Request a Product from SHEIN',wa(SHEIN),'btn alt')}</p></div><a class="heroimg" href="/product/{h['slug']}/"><img src="/assets/img/{h['images'][0]}.webp" srcset="/assets/img/{h['images'][0]}-t.webp 480w, /assets/img/{h['images'][0]}.webp 900w" sizes="(max-width:800px) 92vw, 440px" width="900" height="1125" alt="{e(h['name'])}" fetchpriority="high"><span>{e(h['name'])} · {h['price']:,} EGP</span></a></div></section>
<ul class="wrap trust"><li><b>Delivery across Egypt</b>All governorates</li><li><b>InstaPay or wallet</b>Full, or 50% deposit</li><li><b>35–45 days</b>Standard estimate</li><li><b>Order on WhatsApp</b>Confirm before you pay</li></ul>'''
      +sec('Shop by Category',cat_tiles(),'/categories/')+sec('Featured Picks',grid(feat),'/shop/')+sec('New Arrivals',grid(newest),'/shop/?sort=new')
      +sec('Order in a Few Messages',HOW+HOW_BTNS,'/how-to-order/')+sec('Delivery Times',SHIP,'/policies/#delivery')
      +sec('Common Questions','<div class="faq">'+faq+'</div>')+sec('Shop by Brand',brandcards,'/brands/')
      +'<section class="wrap" id="recent" hidden><div class="head"><h2>Recently Viewed</h2></div><div class="grid"></div></section>',extra=jl(ORG))
    page('/shop/',"Shop All Men's Clothing & Shoes",f"Browse {len(P)} EDGE products with prices in EGP: jackets, T-shirts, shoes, bags and accessories.",
      f'<section class="wrap"><h1>Shop</h1><div id="shop"><button class="btn alt" id="ftoggle" aria-expanded="false">Filters</button><form id="filters" aria-label="Filters"></form><div><div class="tools"><input id="q" type="search" placeholder="Search / ابحث" aria-label="Search"><select id="sort" aria-label="Sort"><option value="featured">Featured</option><option value="new">Newest</option><option value="low">Price: Low to High</option><option value="high">Price: High to Low</option><option value="az">Alphabetical</option></select></div><p id="count" aria-live="polite"></p>{grid(P,"id=results",h="h2")}<p class="more"><button class="btn alt" id="more" hidden>Load more</button></p><div class="empty" id="none" hidden><p>No products match these filters. <span lang="ar" dir="rtl">مفيش نتائج.</span></p><button class="btn" id="clear">Clear all</button></div></div></div></section>',crumbs=[('Shop','/shop/')])
    page('/search/','Search','Search EDGE products in Arabic or English.','<section class="wrap"><h1>Search</h1><form id="sform" role="search" class="tools"><input id="sq" type="search" list="sug" placeholder="جاكيت, shoes, Nike, XL…" aria-label="Search products" autocomplete="off"><button type="button" class="btn alt" id="sclear">Clear</button></form><datalist id="sug"></datalist><div id="chips" class="row"></div><p id="scount" aria-live="polite"></p><div class="grid" id="sres"></div><div class="empty" id="snone" hidden><p>No exact match. These are the closest items we have. <span lang="ar" dir="rtl">دي أقرب حاجات عندنا.</span></p><a class="btn alt" target="_blank" rel="noopener" href="{e(wa(SHEIN))}">Request it from SHEIN</a></div></section>',crumbs=[('Search','/search/')],noindex=True)
    page('/categories/','Categories',"Men's clothing categories at EDGE.",f'<section class="wrap"><h1>Categories</h1>{cat_tiles()}</section>',crumbs=[('Categories','/categories/')])
    cats=[(slug(c),c,[p for p in P if incat(p,c)]) for c in S['categories']]+[(k,k.title()+' Collection',[p for p in P if k in p['collections']]) for k in('winter','summer')]
    for s,n,m in cats:
        u=f'/category/{s}/';page(u,f'Men\'s {n}' if "Men" not in n else n,f"{n} at EDGE Men's Wear, Egypt. Prices in EGP, order on WhatsApp.",f'<section class="wrap"><h1>{e(n)}</h1>{grid(m,h="h2") if m else empty("Nothing listed here yet.")}</section>',crumbs=[('Categories','/categories/'),(n,u)],noindex=not m)
    page('/brands/','Brands','SHEIN, Adidas, Nike and Puma items at EDGE.',f'<section class="wrap"><h1>Brands</h1>{brandcards}</section>',crumbs=[('Brands','/brands/')])
    for b,d in S['brands'].items():
        u=f'/brand/{slug(b)}/';x='<p class="row">'+btn('Request a SHEIN Product',wa(SHEIN))+btn('Official SHEIN Men collection',S['shein'],'btn alt')+'</p>' if b=='SHEIN' else '<p class="note">EDGE is an independent seller and does not claim any official partnership with this brand.</p>'
        page(u,f'{b} Men\'s Products' if b!='SHEIN' else 'SHEIN Men\'s Clothing',d,f'<section class="wrap"><h1>{b}</h1><p class="lead">{d}</p>{x}{grid([p for p in P if p["brand"]==b],h="h2")}</section>',crumbs=[('Brands','/brands/'),(b,u)])
    for p in P:
        u=f"/product/{p['slug']}/";im=p['images'];can=p['status'] not in('out','soon')
        def opts(label,key,vals):
            if not vals: return f'<p class="opt"><b>{label}:</b> Not specified, confirm on WhatsApp</p>'
            return f'<fieldset class="opt" data-opt="{key}"><legend>{label}</legend>'+''.join(f'<label><input type="radio" name="{key}" value="{e(v)}" {"checked" if len(vals)==1 else ""}><span>{e(v)}</span></label>' for v in vals)+'</fieldset>'
        deliv={'available':'Posted as available for same-day delivery. Please confirm it is still available today.','preorder':'Ordered for you. Standard shipping 35–45 days (customs may change this); air 10–15 days during certain periods only. Estimates, not guarantees.'}.get(p['status'],'Confirm delivery timing on WhatsApp. Imports: standard 35–45 days, air 10–15 days (certain periods). Estimates, not guarantees.')
        if not can: deliv='Currently not available to order.'
        gal=f'<div class="gallery"><div class="slides" id="slides" tabindex="0" aria-label="Product photos">'+''.join(f'<button type="button" class="slide" data-zoom="{i}" aria-label="Zoom photo {i+1}"><img src="/assets/img/{x}.webp" srcset="/assets/img/{x}-t.webp 480w, /assets/img/{x}.webp 900w" sizes="(max-width:800px) 82vw, 600px" width="900" height="1125" alt="{e(p["name"])}, photo {i+1}" {"fetchpriority=high" if i==0 else "loading=lazy"}></button>' for i,x in enumerate(im))+'</div>'+('<div class="thumbs">'+''.join(f'<button type="button" data-i="{i}" aria-label="Photo {i+1}" {"class=on" if i==0 else ""}><img src="/assets/img/{x}-t.webp" width="96" height="120" loading="lazy" alt="{e(p["name"])} photo {i+1}"></button>' for i,x in enumerate(im))+'</div>' if len(im)>1 else '')+'</div>'
        acts=f'''<label class="qty">Quantity <input id="qty" type="number" min="1" max="20" value="1" inputmode="numeric"></label><div class="row buy"><button class="btn" id="order">Order via WhatsApp</button><button class="btn alt" id="add">Add to bag</button></div>''' if can else btn('Ask about this item',wa(f"Hello EDGE, will {p['name']} be available again? {BASE}{u}"))
        bar=f'''<div class="buybar" id="buybar" hidden><span><b>{p['price']:,} EGP</b><small>{e(p['name'])}</small></span><button class="btn" id="order2">Order via WhatsApp</button></div>''' if can else ''
        eta='<p id="eta" data-min="35" data-max="45"></p>' if p['status'] in('preorder','reservation') else ''
        rel=sorted([x for x in P if x is not p],key=lambda x:(x['category']!=p['category'],x['brand']!=p['brand'],abs(x['price']-p['price'])))[:4]
        desc=f"{p['price']:,} EGP · {p['description']} {STATUS[p['status']]} at EDGE Men's Wear."
        ld={"@context":"https://schema.org","@type":"Product","name":p['name'],"sku":p['id'],"description":p['description'],"image":[f'{BASE}/assets/img/{x}.webp' for x in im],"brand":{"@type":"Brand","name":p['brand']},"offers":{"@type":"Offer","url":BASE+u,"priceCurrency":"EGP","price":p['price'],"availability":"https://schema.org/"+{'available':'InStock','reservation':'PreOrder','preorder':'PreOrder','out':'OutOfStock','soon':'PreOrder'}[p['status']]}}
        cu=f"/category/{slug(p['category'])}/"
        page(u,f"{p['name']} – {p['price']:,} EGP",desc,f'''<section class="wrap product" data-product="{p['slug']}">{gal}<div><p class="br">{e(p['brand'])} · {p['id']}</p><h1>{e(p['name'])}</h1><p lang="ar" dir="rtl" class="ar">{e(p['name_ar'])}</p><p class="price big">{p['price']:,} EGP</p><p><span class="badge static s-{p['status']}">{STATUS[p['status']]} · {STATUS_AR[p['status']]}</span></p>
{opts('Color','color',p['colors'])}{opts('Size','size',p['sizes'])}<p id="err" role="alert"></p>{acts}
<p class="row small"><button class="link" data-wish="{p['slug']}" aria-pressed="false">♥ Wishlist</button></p>
<details open><summary>Description</summary><p>{e(p['description'])}</p></details>
<details open><summary>Delivery</summary><p>{deliv}</p>{eta}</details>
<details><summary>Payment &amp; deposit</summary><p>InstaPay or mobile wallet: pay in full, or a 50% deposit to reserve. The deposit can be refunded until the order is placed, and not after. <a href="/policies/">Full policy</a></p></details>
<div class="share"><b>Share:</b><a target="_blank" rel="noopener" href="https://wa.me/?text={urllib.parse.quote(p['name']+' – '+format(p['price'],',')+' EGP '+BASE+u)}">WhatsApp</a><a target="_blank" rel="noopener" href="https://www.facebook.com/sharer/sharer.php?u={urllib.parse.quote(BASE+u,safe='')}">Facebook</a><button id="copy">Copy link</button><button id="native" hidden>Share…</button></div></div></section>{bar}<dialog id="zoom" aria-label="Photo zoom"><button type="button" id="zclose" aria-label="Close">✕</button><div><img alt=""></div></dialog>'''+sec('Related Products',grid(rel)),
          img=f"/assets/img/{p['slug']}-og.jpg",crumbs=[('Shop','/shop/'),(p['category'],cu),(p['name'],u)],extra=jl(ld)+f'<meta property="product:price:amount" content="{p["price"]}"><meta property="product:price:currency" content="EGP">')
    def simple(path,t,d,b,**k): page(path,t,d,f'<section class="wrap text"><h1>{t}</h1>{b}</section>',crumbs=[(t,path)],**k)
    simple('/how-to-order/','How to Order','Order from EDGE or request any SHEIN product on WhatsApp.',HOW+HOW_BTNS+'<h2>Payment</h2>'+PAY)
    simple('/policies/','Policies','EDGE payment, deposit and delivery policies.',f'<h2 id="payment">Payment</h2>{PAY}<h2 id="delivery">Shipping &amp; Delivery</h2>{SHIP}')
    simple('/about/','About EDGE',"EDGE is an Egyptian men's fashion business by Karim Attia.",f'<p class="lead">EDGE is an Egyptian men\'s fashion business by Karim Attia. {S["tagline"]}</p><p>Winter and summer clothing, sneakers, accessories, phone covers and men\'s essentials, sourced mainly from SHEIN, with selected Adidas, Nike and Puma items. We deliver to all governorates.</p><p dir="rtl" lang="ar">إيدج: لبس رجالي من SHEIN بسعر مناسب وتوصيل لكل المحافظات.</p>')
    simple('/contact/','Contact','Contact EDGE on WhatsApp.',f'<p>WhatsApp is the way to order and ask questions.</p><p class="big">{S["phone_display"]}</p><p class="row">{btn("Chat on WhatsApp",wa(GEN))}{btn("View WhatsApp Catalog",S["catalog"],"btn alt")}{btn("Request a SHEIN Product",wa(SHEIN),"btn alt")}</p>')
    simple('/wishlist/','Wishlist','Your saved EDGE products.','<div class="grid" id="wish"></div><div class="empty" id="wnone" hidden><p>Nothing saved yet.</p><a class="btn" href="/shop/">Browse products</a></div>',noindex=True)
    simple('/cart/','Your Bag','Your EDGE bag.','<div id="cart"></div>',noindex=True)
    page('/404.html','Page Not Found','Page not found.','<section class="wrap empty"><h1>404</h1><p>This page does not exist.</p><p class="row"><a class="btn" href="/shop/">Go to the shop</a></p></section>',noindex=True)
    open(f'{D}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{e(u)}</loc></url>' for u in urls)+'</urlset>')
    open(f'{D}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
    open(f'{D}/.nojekyll','w').close()
    print(len(urls),'indexable pages; base =',BASE or '(none)')
build()
