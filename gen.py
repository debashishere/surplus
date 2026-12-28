# Writes index.html. Change the texts here, then run: python3 gen.py
from diagram import svg
# The address of the sign-up form. The buttons work when it is filled in
FORM='https://docs.google.com/forms/d/e/1FAIpQLSc_aATyWKbcp5G8OXLkVKbUOmMDiLH1RcJ4Pg_RK9j92mnHIg/viewform'
def seat(label):
    return f'<a class="cta" href="{FORM}">{label}</a>' if FORM else f'<span class="cta wait">{label}</span>'
def flow(steps):
    return '<ol class="flow" style="--n:%d">'%len(steps)+''.join(f'<li><div class="ui" aria-hidden="true">{ui}</div><h4>{h}</h4><p>{p}</p></li>' for ui,h,p in steps)+'</ol>'
row=lambda a,b,c='':f'<span class="row {c}"><b>{a}</b><i>{b}</i></span>'
btn=lambda t:f'<span class="btn">{t}</span>'
supplier=flow([
 (row('stock.xlsx','✓')+row('photo.jpg','✓')+row('Google Sheet','✓'),'Bring in your stock','Upload a file, scan a paper list or connect a sheet.'),
 (row('Sauce','35 days','hot')+row('Pasta','61 days','warm')+row('Rice','240 days'),'See what is urgent','Every lot shows the days it has left.'),
 (row('1. Regular buyers','now','on')+row('2. More buyers','day 4')+row('3. Marketplace','day 8'),'Offer it in steps','You choose who sees it first, and for how long.'),
 (row('Buyer A','$9.20','on')+row('Buyer B','$8.75')+btn('Accept'),'Pick the best bid','Compare the bids and answer them in one place.'),
 (row('Agreement','signed','on')+row('Pickup','Tue, 9:00'),'Sign and hand over','Sign online, then agree on pickup or delivery.')])
buyer=flow([
 (row('New offer','200 cases')+btn('See the lot'),'Get an offer by email','Only lots from suppliers who chose to show them to you.'),
 (row('Best by','35 days','warm')+row('Cases','200')+row('Pickup','Ohio'),'Check the details','Date, amount and place are clear before you bid.'),
 (row('Your bid','$9.20')+btn('Send bid'),'Make your bid','Bid on the lot. The supplier can accept or answer.'),
 (row('Agreement','ready')+btn('Sign'),'Sign online','No printing and no scanning.'),
 (row('Tue, 9:00','Dock 4','on')+row('Note','call first'),'Get your goods','Notes for the driver stay with the deal.')])
donate=flow([
 (row('Sauce','40 left','warm'),'Something is left','Not every case finds a buyer in time.'),
 (row('Give','40 cases')+btn('Donate'),'Choose the cases','Donate the whole lot or only a part of it.'),
 (row('Food bank','40 cases','on'),'Give it away','Good food goes to people, not to the landfill.'),
 (row('Donations','12')+row('This month','3'),'Keep the list','Look up past donations at any time.')])
helper=flow([
 ('<span class="say me">What expires this month?</span>','You ask','In normal words, as you would ask a colleague.'),
 ('<span class="say">3 lots. Shall I prepare an offer?</span>','It prepares','It looks at your stock and suggests the next step.'),
 (row('Offer','200 cases')+row('To','8 buyers'),'You check','You see what will happen before it happens.'),
 (btn('Confirm')+row('Offer','sent','on'),'You decide','Nothing important goes out without your yes.')])
cases=[
 ('The date is getting close','Lots with few days left stand out, so you can offer them while buyers still want them.'),
 ('You bought or made too much','Offer the extra cases to regular buyers first, and to others only if some are left.'),
 ('A customer cancelled the order','Put the lot in front of several buyers at once and compare what they bid.'),
 ('The label or recipe has changed','Sell the old version in one go, to buyers who don’t mind the old packaging.'),
 ('Your stock list is a mess','Bring in spreadsheets, photos and paper lists. You check them before anything is saved.'),
 ('Nobody bought the rest','Choose the cases for a food bank and keep the record.')]
cases=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in cases)
html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Surplus: sell short-dated food before it goes to waste</title>
<meta name="description" content="A B2B platform that helps food suppliers sell short-dated stock in time, and donate what is left.">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='7' fill='%23123b35'/><path d='M8 11h16v12H8z' fill='%23ffd23f'/></svg>">
<style>
:root{{color-scheme:light;--ink:#102a26;--soft:#4c625d;--deep:#123b35;--bg:#eef3f1;--card:#fff;--line:#c9d6d2;--sticker:#ffd23f;--hot:#c8371b;--ok:#17714f}}
*{{box-sizing:border-box;margin:0}}
html{{scroll-behavior:smooth;-webkit-text-size-adjust:100%}}
body{{font:17px/1.55 "Avenir Next",Avenir,"Segoe UI",Roboto,"Helvetica Neue",sans-serif;color:var(--ink);background:var(--bg)}}
.w{{max-width:1160px;margin:0 auto;padding:0 24px}}
a{{color:inherit}} a:focus-visible{{outline:3px solid var(--sticker);outline-offset:3px}}
h1,h2,h3{{line-height:1.1;letter-spacing:-.02em;text-wrap:balance}}
h2{{font-size:clamp(28px,4vw,42px);max-width:20ch}}
.lead{{color:var(--soft);max-width:58ch;margin-top:14px}}
section{{padding:84px 0}}
.top{{background:var(--deep);color:#fff}}
nav{{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:22px 0}}
.logo{{font-weight:800;font-size:22px;letter-spacing:-.02em;text-decoration:none}}
.logo:after{{content:"";display:inline-block;width:9px;height:9px;background:var(--sticker);margin-left:4px}}
nav div{{display:flex;gap:26px;font-size:15px}} nav div a{{text-decoration:none;opacity:.85}} nav div a:hover{{opacity:1;text-decoration:underline}}
.hero{{padding:64px 0 88px}}
h1{{font-size:clamp(38px,6.6vw,76px);font-weight:800;max-width:14ch}}
.hero .lead{{color:#c3d6d1;font-size:19px;margin-top:22px}}
.soon{{margin-top:16px;color:#c3d6d1;font-size:15px}}
#flow{{background:#dfe9e6}}
.pick{{display:flex;flex-wrap:wrap;gap:8px;margin:30px 0 16px}}
.pick button{{font:inherit;font-size:15px;font-weight:600;color:var(--deep);background:transparent;border:1.5px solid var(--deep);border-radius:6px;padding:8px 16px;cursor:pointer}}
.pick button[aria-pressed=true]{{background:var(--deep);color:#fff}} .pick button:focus-visible,.map:focus-visible{{outline:3px solid var(--ok);outline-offset:2px}}
.map{{overflow-x:auto;background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px}} .map svg{{display:block;min-width:1000px;width:100%;height:auto;font-family:inherit}}
.lane{{fill:#fff}} .lp{{fill:#eef3f1}} .lf{{fill:#fff8da}} .ln{{font-size:17px;font-weight:700;fill:var(--deep)}}
.e{{fill:none;stroke:var(--deep);stroke-width:2}} .dash{{stroke-dasharray:6 5}} .t{{font-size:14px;fill:var(--soft);text-anchor:middle}}
.n rect{{fill:#fff;stroke:#7d9c95;stroke-width:1.5}} .n text{{font-size:16px;font-weight:700;text-anchor:middle;fill:var(--ink)}} .n .s{{font-size:13.5px;font-weight:400;fill:var(--soft)}}
.np rect{{fill:var(--deep);stroke:var(--deep)}} .np text{{fill:#fff}} .np .s{{fill:#c3d6d1}} .nf rect{{fill:var(--sticker);stroke:#caa200}} .nf .s{{fill:var(--ink)}}
.map [data-r]{{transition:opacity .25s}} .off{{opacity:.13}} .hint{{display:none;font-size:14px;color:var(--soft);margin-top:8px}}
nav .go{{background:var(--sticker);color:var(--ink);font-weight:700;opacity:1;padding:8px 15px;border-radius:6px;white-space:nowrap}} nav .go:hover{{background:#ffe07a}} nav div{{align-items:center}}
/* The way of one lot: what is left gets smaller at every stop */
.lot{{margin-top:64px}}
.lot>p{{color:#c3d6d1;font-size:15px;margin-bottom:14px}}
.stops{{list-style:none;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:34px}}
.stops li{{position:relative;border-top:3px solid #4f7a71;padding-top:12px}}
.stops li:not(:last-child):after{{content:"→";position:absolute;right:-27px;top:58px;font-size:20px;color:var(--sticker)}}
.stops small{{display:block;color:#a9c4bd;font-size:14px}}
.stops strong{{display:block;font-size:34px;line-height:1.15;font-variant-numeric:tabular-nums}}
.stops span{{font-size:15px}}
.bar{{display:block;height:9px;background:#28564e;margin:10px 0 8px}} .bar i{{display:block;height:100%;background:var(--sticker);width:var(--v)}}
.stops li:last-child{{border-color:var(--sticker)}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:start}}
.two ul{{list-style:none;padding:0}} .two li{{padding:16px 0;border-bottom:1px solid var(--line)}} .two li b{{display:block}} .two li span{{color:var(--soft)}}
.two h3{{font-size:21px;margin-bottom:6px}}
#journeys{{background:var(--card)}}
.j{{margin-top:60px}} .j h3{{font-size:25px}} .j>p{{color:var(--soft);margin-top:4px}}
.flow{{list-style:none;padding:0;margin-top:20px;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:36px}}
.flow li{{position:relative;min-width:0}}
.flow li:not(:last-child):after{{content:"→";position:absolute;right:-28px;top:46px;font-size:21px;font-weight:700;color:var(--deep)}}
.ui{{height:122px;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:11px;display:flex;flex-direction:column;justify-content:center;gap:6px;font-size:13px;line-height:1.3}}
.row{{display:flex;justify-content:space-between;gap:6px;background:#fff;border-left:3px solid var(--line);padding:4px 7px}}
.row b{{font-weight:600}} .row i{{font-style:normal;white-space:nowrap;color:var(--soft)}}
.hot{{border-color:var(--hot)}} .hot i{{color:var(--hot);font-weight:700}} .warm{{border-color:var(--sticker)}} .on{{border-color:var(--ok)}} .on i{{color:var(--ok);font-weight:700}}
.btn{{align-self:flex-end;background:var(--deep);color:#fff;font-weight:600;padding:5px 12px;border-radius:5px}}
.say{{background:#fff;padding:8px 10px;border-radius:10px 10px 10px 2px}} .me{{background:var(--deep);color:#fff;border-radius:10px 10px 2px 10px}}
.flow h4{{font-size:17px;margin-top:13px;line-height:1.25}} .flow p{{font-size:15px;line-height:1.45;color:var(--soft);margin-top:4px}}
dl{{margin-top:36px;display:grid;grid-template-columns:1fr 1fr;column-gap:64px}}
dl div{{padding:22px 0;border-top:1px solid var(--line)}} dt{{font-weight:700;font-size:19px}} dd{{color:var(--soft);margin-top:4px}}
.end{{background:var(--sticker);padding:64px 0}} .end p{{max-width:56ch;margin-top:12px}} .end .big{{font-size:19px}}
.seats{{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin:34px 0 22px}} .seats>div{{background:#fff;border-radius:10px;padding:30px;display:flex;flex-direction:column;align-items:flex-start}}
.seats h3{{font-size:17px;letter-spacing:0;color:var(--soft)}} .seats strong{{font-size:32px;letter-spacing:-.02em;margin-top:6px}} .seats ul{{padding-left:20px;margin-top:14px}} .seats li{{margin-top:8px}} .seats .fit{{color:var(--soft);font-size:15px;margin:16px 0 22px}}
.cta{{display:inline-block;margin-top:auto;background:var(--deep);color:#fff;font-weight:700;text-decoration:none;padding:13px 22px;border-radius:7px}} .cta:hover{{background:#0b2824}} .hero .cta{{background:var(--sticker);color:var(--ink);margin:28px 0 0}} .hero .cta:hover{{background:#ffe07a}}
footer{{padding:26px 0;font-size:14px;color:var(--soft)}}
@media(max-width:940px){{
 .hint{{display:block}}
 .flow,.stops{{grid-template-columns:1fr;gap:38px}}
 .flow li{{display:grid;grid-template-columns:minmax(0,190px) 1fr;column-gap:18px;align-content:center;grid-template-rows:auto 1fr}} .ui{{grid-row:1/3}} .flow h4{{margin-top:4px}}
 .flow li:not(:last-child):after{{content:"↓";right:auto;left:min(88px,20%);top:auto;bottom:-34px}}
 .stops li:not(:last-child):after{{content:"↓";right:auto;left:0;top:auto;bottom:-33px}}
 .two,dl,.seats{{grid-template-columns:1fr;gap:36px}} dl{{gap:0}} section{{padding:60px 0}} .hero{{padding:36px 0 60px}}
}}
@media(max-width:520px){{nav div{{gap:16px;font-size:14px}} nav div a:first-child,nav div a:nth-child(3){{display:none}} .flow li{{grid-template-columns:minmax(0,1fr);}} .ui{{grid-row:auto}} .flow h4{{margin-top:12px}}}}
@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}} .map [data-r]{{transition:none}}}}
</style>
</head>
<body>
<header class="top"><div class="w">
<nav aria-label="Main"><a class="logo" href="#">Surplus</a><div><a href="#problem">The problem</a><a href="#flow">How it works</a><a href="#uses">Use cases</a><a class="go" href="#waitlist">Waitlist</a></div></nav>
<div class="hero">
<h1>Sell it before it expires.</h1>
<p class="lead">Surplus helps food suppliers find short-dated stock early, offer it to the right buyers, and donate what is left.</p>
<a class="cta" href="#waitlist">Join the waitlist</a>
<p class="soon">Become one of our first users.</p>
<div class="lot"><p>An example: how 200 cases of pasta sauce find a home</p>
<ol class="stops">
<li><small>35 days left</small><strong>200</strong><span class="bar"><i style="--v:100%"></i></span><span>cases in the warehouse</span></li>
<li><small>Regular buyers</small><strong>120</strong><span class="bar"><i style="--v:60%"></i></span><span>left after 80 are sold</span></li>
<li><small>More buyers</small><strong>70</strong><span class="bar"><i style="--v:35%"></i></span><span>left after 50 are sold</span></li>
<li><small>Marketplace</small><strong>40</strong><span class="bar"><i style="--v:20%"></i></span><span>left after 30 are sold</span></li>
<li><small>Food bank</small><strong>0</strong><span class="bar"><i style="--v:0%"></i></span><span>left. The last 40 are donated</span></li>
</ol></div>
</div></div></header>
<main>
<section id="problem"><div class="w two">
<div><h2>Good food is thrown away because selling it takes too long</h2><p class="lead">The stock is fine and somebody would buy it. But the days run out while people search lists, make calls and write papers.</p></div>
<div><ul>
<li><b>Found too late</b><span>The date is hidden in a long spreadsheet. Surplus shows the days left for every lot.</span></li>
<li><b>Offered one call at a time</b><span>Each buyer is asked by hand. Surplus sends the offer to one group after the other.</span></li>
<li><b>Bids lost in emails</b><span>Prices come from everywhere. Surplus keeps all bids for a lot together.</span></li>
<li><b>Paperwork at the end</b><span>The deal waits for a signature. Surplus prepares the agreement to sign online.</span></li>
</ul></div>
</div></section>
<section id="flow"><div class="w"><h2>The whole way on one page</h2><p class="lead">From the first stock list to the last case. Choose a role to see its part.</p>
<div class="pick" role="group" aria-label="Show the part of"><button aria-pressed="true" data-p="">Everyone</button><button aria-pressed="false" data-p="s">Supplier</button><button aria-pressed="false" data-p="b">Buyer</button><button aria-pressed="false" data-p="f">Food bank</button></div>
<div class="map" tabindex="0" role="region" aria-label="User flow diagram">{svg()}</div><p class="hint">Swipe sideways to see the whole diagram.</p></div></section>
<section id="journeys"><div class="w">
<h2>Four short journeys</h2><p class="lead">The small screens are simplified examples, not pictures of the product.</p>
<div class="j"><h3>The supplier sells</h3><p>From a stock list to a signed deal</p>{supplier}</div>
<div class="j"><h3>The buyer buys</h3><p>From an email to goods at the dock</p>{buyer}</div>
<div class="j"><h3>The rest is donated</h3><p>When some cases find no buyer</p>{donate}</div>
<div class="j"><h3>The assistant helps</h3><p>It prepares the work, and people make the decisions</p>{helper}</div>
</div></section>
<section id="control"><div class="w two"><div><h2>Made for teams that need control</h2><p class="lead">Selling faster must not mean losing the overview. People decide, and the platform remembers.</p></div><div><ul>
<li><b>Roles for every person</b><span>Admins, approvers and members can do different things.</span></li>
<li><b>You choose who sees a lot</b><span>Offer it to selected buyers, or open it to the marketplace.</span></li>
<li><b>A history of what happened</b><span>Important actions are written down with the person and the time.</span></li>
<li><b>An assistant that asks first</b><span>It suggests, and a person confirms before an offer goes out.</span></li>
</ul></div></div></section>
<section id="uses"><div class="w"><h2>When suppliers need it</h2><dl>{cases}</dl></div></section>
<section class="end" id="waitlist"><div class="w"><h2>Become one of our first users</h2>
<p class="big">The platform is still being built, so the first users have a real say in it.</p>
<div class="seats"><div><h3>For suppliers</h3><strong>3 first places</strong>
<ul><li>We import your first stock list together with you</li><li>You tell us what is missing, and it shapes what we build next</li><li>You talk directly to the people who build it</li></ul>
<p class="fit">For US suppliers of dry, packaged food.</p>{seat("Join as a supplier")}</div>
<div><h3>For buyers</h3><strong>Open waitlist</strong>
<ul><li>Tell us which food you buy, how much, and where</li><li>We write to you when lots like that become available</li><li>Joining the list doesn't oblige you to buy</li></ul>
<p class="fit">For US retailers, wholesalers and discount stores.</p>{seat("Join as a buyer")}</div></div>
<p>No payment now. We will contact you before anything starts.</p></div></section>
</main>
<footer><div class="w">Surplus is a working title.</div></footer>
<script>
// A refresh starts at the top: the address keeps no #section, and the old position is not restored
addEventListener('hashchange',()=>history.replaceState(null,'',location.pathname+location.search))
if(performance.getEntriesByType('navigation')[0]?.type==='reload'){{
  history.scrollRestoration='manual'
  scrollTo({{top:0,behavior:'instant'}})
  addEventListener('pagehide',()=>history.scrollRestoration='auto')
}}
const buttons=document.querySelectorAll('.pick button')
buttons.forEach(b=>b.onclick=()=>{{
  buttons.forEach(x=>x.setAttribute('aria-pressed',x===b))
  document.querySelectorAll('.map [data-r]').forEach(e=>e.classList.toggle('off',!!b.dataset.p&&!e.dataset.r.split(' ').includes(b.dataset.p)))
}})
</script>
</body>
</html>'''
open('index.html','w').write(html)
