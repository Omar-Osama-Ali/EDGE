(()=>{const E=window.EDGE,R=E.path||'',$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const by=Object.fromEntries(E.products.map(p=>[p.s,p]));
const get=k=>{try{return JSON.parse(localStorage.getItem('edge_'+k))||[]}catch{return[]}};
const mem={};const load=k=>mem[k]||(mem[k]=get(k));const save=(k,v)=>{mem[k]=v;try{localStorage.setItem('edge_'+k,JSON.stringify(v))}catch{}};
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const money=n=>n.toLocaleString('en-US')+' EGP';
const link=s=>(E.base||location.origin+R)+'/product/'+s+'/';
const wa=m=>'https://wa.me/'+E.phone+'?text='+encodeURIComponent(m);
// an anchor click opens one new tab; window.open with noopener returns null and used to navigate this tab too
const open_=u=>{const a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';document.body.append(a);a.click();a.remove()};
const toast=m=>{const t=$('#toast');t.textContent=m;t.classList.add('show');clearTimeout(t.h);t.h=setTimeout(()=>t.classList.remove('show'),2000)};
const orderable=p=>p&&p.t!=='out'&&p.t!=='soon';
const card=p=>`<article class="card"><div class="ph"><a href="${R}/product/${p.s}/"><img src="${R}/assets/img/${p.i}-t.webp" width="480" height="600" loading="lazy" alt="${esc(p.n)}"></a><span class="badge s-${p.t}">${E.status[p.t]}</span><button class="heart" data-wish="${p.s}" aria-label="Wishlist ${esc(p.n)}">♥</button></div><p class="br">${p.b}</p><h3><a href="${R}/product/${p.s}/">${esc(p.n)}</a></h3><p class="price">${money(p.p)}</p><a class="ask" target="_blank" rel="noopener" href="${esc(wa(`Hello EDGE, I'm interested in ${p.n}. Please confirm availability. ${link(p.s)}`))}">Ask on WhatsApp</a></article>`;
function sync(){const w=load('wish');$$('[data-wish]').forEach(b=>b.setAttribute('aria-pressed',w.includes(b.dataset.wish)));$('[data-wc]').textContent=w.filter(s=>by[s]).length||'';$('[data-cc]').textContent=load('cart').reduce((a,x)=>a+(by[x.s]?x.q:0),0)||''}
document.addEventListener('click',ev=>{const b=ev.target.closest('[data-wish]');if(!b)return;const s=b.dataset.wish,w=load('wish');save('wish',w.includes(s)?w.filter(x=>x!==s):[...w,s]);sync();toast(w.includes(s)?'Removed from wishlist':'Saved to wishlist');if($('#wish'))wish()});
const menu=$('#menu'),setMenu=o=>{$('#nav').classList.toggle('open',o);menu.setAttribute('aria-expanded',o)};
menu.onclick=()=>setMenu(!$('#nav').classList.contains('open'));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&$('#nav').classList.contains('open')){setMenu(false);menu.focus()}});
// smart header: hide on the way down, return on the way up
const hdr=$('#hdr');let lastY=scrollY;addEventListener('scroll',()=>{const y=scrollY,d=y-lastY;if(Math.abs(d)<8)return;hdr.classList.toggle('away',d>0&&y>160&&!$('#nav').classList.contains('open')&&!hdr.contains(document.activeElement));lastY=y},{passive:true});
hdr.addEventListener('focusin',()=>hdr.classList.remove('away'));
const top_=$('#top');addEventListener('scroll',()=>top_.hidden=scrollY<600,{passive:true});top_.onclick=()=>scrollTo({top:0});

// search
const AR={'جاكيت':'jacket','جاكت':'jacket','تيشرت':'t-shirt','تيشيرت':'t-shirt','سويت شيرت':'sweatshirt','هودي':'hood','بنطلون':'trousers','شورت':'short','كوتشي':'shoes','كوتشيهات':'shoes','حذاء':'shoes','شبشب':'slippers','شنطه':'bag','شراب':'sock','شرابات':'sock','كوفيه':'scar','اسكارف':'scar','محفظه':'wallet','اكسسوارات':'accessories','كاب':'cap','جراب':'case','ترينج':'tracksuit','طقم':'set','اسود':'black','ابيض':'white','رمادي':'grey','كحلي':'navy','ازرق':'blue','زيتي':'olive','بني':'brown','بيج':'beige','اديداس':'adidas','نايكي':'nike','نايك':'nike','بوما':'puma','شي ان':'shein','شتوي':'winter','صيفي':'summer'};
const norm=s=>String(s).toLowerCase().replace(/[\u064B-\u065F\u0640]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/\bgray\b/g,'grey');
const ARN=Object.fromEntries(Object.entries(AR).map(([k,v])=>[norm(k),v]));
const hay=p=>norm([p.n,p.a,p.b,p.c,p.k.join(' '),p.l.join(' ')].join(' '));
const SZ=['s','m','l','xl','xxl'];
const SYN={tee:'t-shirt',tees:'t-shirt',tshirt:'t-shirt',tshirts:'t-shirt',sneaker:'shoes',sneakers:'shoes',trainers:'shoes',pants:'trousers',coat:'overcoat',beanie:'cap',hat:'cap',cover:'case',backpack:'bag',joggers:'sweatpants',pullover:'sweatshirt',sweater:'knit'};
const dist=(a,b)=>{let p=[...Array(b.length+1).keys()];for(let i=1;i<=a.length;i++){const c=[i];for(let j=1;j<=b.length;j++)c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]!==b[j-1]));p=c}return p[b.length]};
let VOCAB;const fix=w=>{VOCAB||(VOCAB=[...new Set([...E.products.flatMap(p=>hay(p).split(/[^a-z\u0600-\u06ff-]+/)),...Object.keys(ARN),...Object.keys(SYN),'shoes'])].filter(x=>x.length>2));
if(w.length<4||/\d/.test(w)||SYN[w]||ARN[w]||VOCAB.some(v=>v.includes(w)))return w;const max=w.length>6?2:1;let best=w,d=max+1;for(const v of VOCAB){if(Math.abs(v.length-w.length)>max)continue;const n=dist(w,v);if(n<d){d=n;best=v}}return best};
// closest items when nothing matches exactly, so search never dead-ends
const related=q=>{const ws=norm(q).split(/\s+/).filter(Boolean).map(fix);const score=p=>ws.filter(w=>match(p,w)).length*10+p.f;return[...E.products].sort((a,b)=>score(b)-score(a)).slice(0,8)};
function match(p,q){q=norm(q).trim();if(!q)return true;q=q.replace('سويت شيرت','sweatshirt').replace('شي ان','shein');const h=hay(p),words=h.split(/[^a-z0-9\u0600-\u06ff-]+/);
return q.split(/\s+/).every(w=>{if(SZ.includes(w))return p.z.some(z=>z.toLowerCase()===w);if(/^\d\d$/.test(w))return p.z.join(' ').includes(w);w=fix(w);const t=SYN[w]||ARN[w]||ARN[w.replace(/^ال/,'')]||w;
if(t==='shoes')return p.c==='Shoes';if(t==='t-shirt')return p.c==='T-Shirts';if(t==='shirt'||t==='shirts')return words.includes('shirt');return h.includes(t)})}
const SORT={featured:(a,b)=>b.f-a.f,new:(a,b)=>b.d.localeCompare(a.d),low:(a,b)=>a.p-b.p,high:(a,b)=>b.p-a.p,az:(a,b)=>a.n.localeCompare(b.n)};

function shop(){const f=$('#filters'),q=$('#q'),sort=$('#sort'),res=$('#results'),els=Object.fromEntries($$('.card',res).map(c=>[c.dataset.id,c]));
const uniq=a=>[...new Set(a)].sort();
const F=[['brand','Brand',p=>[p.b]],['category','Category',p=>[p.c]],['type','Collection / Type',p=>p.l],['size','Size',p=>p.z],['color','Color',p=>p.k],['status','Availability',p=>[p.t]]];
f.innerHTML='<fieldset><legend>Price (EGP)</legend><div class="pr"><input name="min" type="number" min="0" placeholder="Min" aria-label="Minimum price"><input name="max" type="number" min="0" placeholder="Max" aria-label="Maximum price"></div></fieldset>'+F.map(([k,t,g])=>`<fieldset><legend>${t}</legend>${uniq(E.products.flatMap(g)).map(v=>`<label><input type="checkbox" name="${k}" value="${esc(v)}"> ${esc(k==='status'?E.status[v]:v)}</label>`).join('')}</fieldset>`).join('')+'<button type="reset" class="btn alt">Reset</button>';
const u=new URLSearchParams(location.search);q.value=u.get('q')||'';sort.value=SORT[u.get('sort')]?u.get('sort'):'featured';
for(const [k] of [...F,['min'],['max']])for(const v of (u.get(k)||'').split(',').filter(Boolean)){const i=$$(`[name="${k}"]`,f).find(x=>x.type==='number'||x.value===v);if(i)i.type==='number'?i.value=v:i.checked=true}
const STEP=12,st=history.state||{};let shown=st.shown||STEP;
function run(){const d=new FormData(f),min=+d.get('min')||0,max=+d.get('max')||Infinity;
const list=E.products.filter(p=>match(p,q.value)&&p.p>=min&&p.p<=max&&F.every(([k,,g])=>{const s=d.getAll(k);return !s.length||g(p).some(v=>s.includes(v))})).sort(SORT[sort.value]);
Object.values(els).forEach(c=>c.hidden=true);list.forEach((p,i)=>{els[p.s].hidden=i>=shown;res.append(els[p.s])});const left=list.length-shown;$('#more').hidden=left<=0;$('#more').textContent=`Load more (${left} left)`;
$$('input[type=checkbox]',f).forEach(x=>{const[,,g]=F.find(y=>y[0]===x.name);const dead=!x.checked&&!E.products.some(p=>g(p).includes(x.value)&&match(p,q.value)&&p.p>=min&&p.p<=max&&F.every(([k,,h])=>{const s=d.getAll(k);return k===x.name||!s.length||h(p).some(v=>s.includes(v))}));x.disabled=dead;x.parentElement.classList.toggle('dead',dead)});$('#count').textContent=list.length+' products';$('#none').hidden=!!list.length;
const n=new URLSearchParams();if(q.value)n.set('q',q.value);if(sort.value!=='featured')n.set('sort',sort.value);for(const k of new Set(d.keys())){const v=d.getAll(k).filter(Boolean).join(',');if(v)n.set(k,v)}history.replaceState({shown},'',n.size?'?'+n:location.pathname)}
const fresh=()=>{shown=STEP;run()};$('#more').onclick=()=>{shown+=STEP;run()};
history.scrollRestoration='manual';addEventListener('pagehide',()=>history.replaceState({shown,y:scrollY},''));
f.oninput=fresh;f.onsubmit=e=>e.preventDefault();f.onreset=()=>setTimeout(fresh);q.oninput=fresh;sort.onchange=fresh;$('#clear').onclick=()=>{q.value='';f.reset()};$('#ftoggle').onclick=e=>e.currentTarget.setAttribute('aria-expanded',f.classList.toggle('open'));run();if(st.y)requestAnimationFrame(()=>scrollTo({top:st.y,behavior:'instant'}))}

function search(){const i=$('#sq');$('#sug').innerHTML=[...new Set(E.products.flatMap(p=>[p.n,p.c,p.b,p.a]))].map(v=>`<option value="${esc(v)}">`).join('');
$('#chips').innerHTML=['جاكيت','Shoes','Adidas','Black','XL','شرابات'].map(v=>`<button type="button" class="btn alt" data-q="${v}">${v}</button>`).join('');
const run=()=>{const q=i.value.trim(),l=q?E.products.filter(p=>match(p,q)):[];$('#sres').innerHTML=l.map(card).join('');$('#snone').hidden=!q||!!l.length;if(q&&!l.length)$('#sres').innerHTML=related(q).map(card).join('');$('#scount').textContent=q?l.length+' results':'';history.replaceState(0,'',q?'?q='+encodeURIComponent(q):location.pathname);sync()};
i.value=new URLSearchParams(location.search).get('q')||'';i.oninput=run;$('#sform').onsubmit=e=>{e.preventDefault();run()};$('#sclear').onclick=()=>{i.value='';run();i.focus()};$('#chips').onclick=e=>{if(e.target.dataset.q){i.value=e.target.dataset.q;run()}};run()}

const qn=v=>Math.min(20,Math.max(1,parseInt(v)||1));
function product(el){const p=by[el.dataset.product];save('recent',[p.s,...load('recent').filter(s=>s!==p.s)].slice(0,8));
const track=$('#slides'),slides=$$('.slide',track),thumbs=$$('.thumbs button'),mark=i=>thumbs.forEach((x,j)=>x.classList.toggle('on',i===j));
thumbs.forEach(b=>b.onclick=()=>{const i=+b.dataset.i;track.scrollTo({left:slides[i].offsetLeft-slides[0].offsetLeft});mark(i)});
track.addEventListener('scroll',()=>{const x=track.scrollLeft;let i=0;slides.forEach((s,j)=>{if(s.offsetLeft-slides[0].offsetLeft<=x+s.offsetWidth/2)i=j});if(x+track.clientWidth>=track.scrollWidth-4)i=slides.length-1;mark(i)},{passive:true});
const dlg=$('#zoom'),zi=$('img',dlg);slides.forEach(b=>b.onclick=()=>{const im=$('img',b);zi.src=im.getAttribute('src');zi.alt=im.alt;dlg.classList.remove('in');dlg.showModal()});
zi.onclick=()=>dlg.classList.toggle('in');$('#zclose').onclick=()=>dlg.close();
const eta=$('#eta');if(eta){const at=n=>new Date(Date.now()+n*864e5).toLocaleDateString('en-GB',{day:'numeric',month:'short'});eta.textContent=`If your order is placed today, estimated arrival is between ${at(+eta.dataset.min)} and ${at(+eta.dataset.max)} (standard shipping). Your order may be placed later, and customs can change the date.`}
const pick=()=>{const o={s:p.s,q:qn($('#qty').value),size:'',color:''},miss=[];$$('fieldset.opt').forEach(f=>{const c=$('input:checked',f);c?o[f.dataset.opt]=c.value:miss.push(f.dataset.opt)});$('#err').textContent=miss.length?'Please choose: '+miss.join(' and '):'';if(miss.length){const f=$(`fieldset[data-opt="${miss[0]}"] input`);f.scrollIntoView({block:'center'});f.focus({preventScroll:true})}return miss.length?null:o};
if($('#order')){$('#order').onclick=()=>{const o=pick();if(o)open_(wa(`Hello EDGE, I'd like to order:\nProduct: ${p.n}\nLink: ${link(p.s)}\nSize: ${o.size||'please confirm'}\nColor: ${o.color||'please confirm'}\nQuantity: ${o.q}\nDisplayed price: ${money(p.p)} each`))};
$('#order2').onclick=$('#order').onclick;new IntersectionObserver(([e])=>{const off=!e.isIntersecting&&e.boundingClientRect.top<0;$('#buybar').hidden=!off;document.body.classList.toggle('has-bar',off)}).observe($('#order'));
$('#add').onclick=()=>{const o=pick();if(!o)return;const c=load('cart'),x=c.find(y=>y.s===o.s&&y.size===o.size&&y.color===o.color);x?x.q=qn(x.q+o.q):c.push(o);save('cart',c);sync();toast('Added to bag')}}
$('#copy').onclick=async()=>{try{await navigator.clipboard.writeText(link(p.s));toast('Link copied')}catch{prompt('Copy this link:',link(p.s))}};
if(navigator.share){const n=$('#native');n.hidden=false;n.onclick=()=>navigator.share({title:p.n+' | EDGE',text:p.n+' – '+money(p.p),url:link(p.s)}).catch(()=>{})}}

function wish(){const l=load('wish').map(s=>by[s]).filter(Boolean);$('#wish').innerHTML=l.map(card).join('');$('#wnone').hidden=!!l.length;sync()}
function cart(){const el=$('#cart'),c=load('cart').filter(x=>orderable(by[x.s]));save('cart',c);sync();
if(!c.length){el.innerHTML=`<div class="empty"><p>Your bag is empty.</p><a class="btn" href="${R}/shop/">Start shopping</a></div>`;return}
const total=c.reduce((a,x)=>a+by[x.s].p*x.q,0);
el.innerHTML=c.map((x,i)=>{const p=by[x.s];return`<div class="line"><img src="${R}/assets/img/${p.i}-t.webp" width="80" height="100" alt=""><div><a href="${R}/product/${p.s}/"><b>${esc(p.n)}</b></a><p class="note">${esc([x.color,x.size].filter(Boolean).join(' · '))} ${E.status[p.t]}</p><p>${money(p.p)}</p><input class="qn" type="number" min="1" max="20" value="${x.q}" data-i="${i}" aria-label="Quantity"> <button class="link" data-rm="${i}">Remove</button></div></div>`}).join('')+`<p class="big">Subtotal: ${money(total)}</p><p class="note">Delivery fees and the final price are confirmed on WhatsApp. Offers such as “two for 200” are applied there too. Deposit is non-refundable once the order is placed. <a href="${R}/policies/">Policy</a></p><p class="row"><button class="btn" id="send">Send order via WhatsApp</button></p>`;
$$('[data-i]',el).forEach(i=>i.onchange=()=>{c[i.dataset.i].q=qn(i.value);save('cart',c);cart()});$$('[data-rm]',el).forEach(b=>b.onclick=()=>{c.splice(b.dataset.rm,1);save('cart',c);cart()});
$('#send').onclick=()=>open_(wa("Hello EDGE, I'd like to order:\n\n"+c.map((x,i)=>{const p=by[x.s];return`${i+1}) ${p.n}\n${link(p.s)}\nSize: ${x.size||'please confirm'} | Color: ${x.color||'please confirm'} | Qty: ${x.q} | ${money(p.p)} each`}).join('\n\n')+`\n\nDisplayed subtotal: ${money(total)}`))}

if(!E.base)$$('a[href*="wa.me"],a[href*="sharer"]').forEach(a=>a.href=a.getAttribute('href').replace(/%20(?=\/product\/)/g,'%20'+location.origin).replace(/u=%2Fproduct/,'u='+encodeURIComponent(location.origin)+'%2Fproduct'));
if($('#shop'))shop();if($('#sq'))search();const pr=$('[data-product]');if(pr)product(pr);if($('#wish'))wish();if($('#cart'))cart();
const rc=$('#recent');if(rc){const l=load('recent').map(s=>by[s]).filter(Boolean).slice(0,4);if(l.length){rc.hidden=false;$('.grid',rc).innerHTML=l.map(card).join('')}}
sync()})();
