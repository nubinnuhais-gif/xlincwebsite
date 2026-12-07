import os,json,random
os.chdir("/Users/nubinnuhais/Documents/x-trade website")
APP="https://web.x-linc.com"
DISC="X-LINC is an educational trading simulator. All balances, trades, deposits and withdrawals are virtual and have no monetary value. Nothing on this site is financial advice. Real-world trading, especially with leveraged products, carries a high risk of losing money. Market data is provided by third parties and may be delayed or inaccurate. X-LINC is not affiliated with or endorsed by Binance, Yahoo or TradingView."
def head(title,desc,path,extra=""):
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="theme-color" content="#050706"><link rel="canonical" href="https://www.x-linc.com{path}">
<link rel="icon" href="/assets/mark-64.png" type="image/png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="X-LINC"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://www.x-linc.com{path}"><meta property="og:image" content="https://www.x-linc.com/assets/og-image.png">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="https://www.x-linc.com/assets/og-image.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Cormorant+Garamond:wght@500;600;700&family=Sora:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css?v=45">{extra}</head><body>
<div class="progress" aria-hidden="true"><i></i></div>
<canvas id="bg" aria-hidden="true"></canvas>
<a class="skip" href="#main">Skip to content</a>
'''
CH='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
def nav(home):
    p="" if home else "/"
    a=lambda h,t:f'<a href="{p}#{h}">{t}</a>'
    dd=lambda t,items:f'<div class="dd"><button type="button" aria-haspopup="true" aria-expanded="false">{t}{CH}</button><div class="menu">'+"".join(a(h,x) for h,x in items)+'</div></div>'
    return f'''<header class="nav"><div class="wrap nav-in"><a class="logo" href="/" aria-label="X-LINC home"><img class="mark" src="/assets/mark-64.png" srcset="/assets/mark-64.png 1x,/assets/mark-192.png 3x" alt="" width="38" height="38"><span class="wm">X-Linc</span></a>
<nav class="links" id="links" aria-label="Main"><a class="on" href="/">Home</a>
{dd("Platform",[("features","Dashboard"),("features","Chart"),("features","Trades"),("wallet","Wallet")])}
{dd("Markets",[("markets","Forex"),("markets","Stocks"),("markets","Indices")])}
{dd("Tools",[("features","Indicators"),("features","Drawing tools"),("features","Limit orders")])}
{dd("Referral",[("referral","Bonus"),("referral","Cashback tiers")])}
{a("security","About Us")}{a("contact","Contact Us")}
</nav>
<div class="nav-cta"><a class="btn btn-secondary btn-sm" href="{APP}">Login</a><a class="btn btn-primary btn-sm" href="{APP}">Get Started</a></div>
<button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="links"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div></header>
'''
FOOT=f'''<footer id="contact"><div class="wrap"><div class="foot"><div><a class="logo" href="/"><img class="mark" src="/assets/mark-64.png" srcset="/assets/mark-64.png 1x,/assets/mark-192.png 3x" alt="" width="38" height="38"><span class="wm">X-Linc</span></a><p style="color:var(--muted);margin-top:14px;max-width:420px">A trading simulator for practice and learning, with live market prices. To get an account, ask your administrator for an access code.</p></div>
<nav aria-label="Footer"><a href="/#features">Features</a><a href="/#markets">Markets</a><a href="/#faq">FAQ</a><a href="/terms/">Terms</a><a href="/privacy/">Privacy</a><a href="/risk/">Risk</a></nav></div>
<p class="disc" role="note">{DISC}</p><p class="copy">© 2026 X-LINC</p></div></footer>
<script src="/js/main.js?v=45" defer></script></body></html>'''
def ic(p): return f'<div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg></div>'
feats=[("Buy and Sell by lot","Choose 0.01 to 0.10 lots and trade with margin and leverage, all simulated.",'<path d="M7 17V7M7 7l-3 3M7 7l3 3M17 7v10M17 17l-3-3M17 17l3-3"/>'),
("Market and limit orders","Instant market execution, or set a limit price on the chart.",'<path d="M4 20V4M4 16h16M8 12l3-3 3 2 5-5"/>'),
("Running trades on the chart","Entry lines with live profit and loss, and one-tap Close.",'<path d="M3 12h18M12 3v18"/><circle cx="12" cy="12" r="4"/>'),
("Live prices","Real market data for forex, gold, silver, bitcoin, indices and stocks.",'<path d="M3 17l5-5 4 4 8-9"/><path d="M15 7h5v5"/>'),
("Pro chart tools","Six chart types, drawing tools, SMA, EMA, Bollinger, RSI and MACD.",'<path d="M6 4v16M6 8h-2v6h2M18 7v13M18 10h-2v6h2M12 3v18"/>'),
("Smart dashboard","Performance rings, equity curve, weekly P&amp;L and streaks.",'<rect x="3" y="3" width="7" height="9" rx="2"/><rect x="14" y="3" width="7" height="5" rx="2"/><rect x="14" y="12" width="7" height="9" rx="2"/><rect x="3" y="16" width="7" height="5" rx="2"/>')]
fh="".join(f'<article class="glass lift card rv">{ic(p)}<h3>{t}</h3><p>{d}</p></article>' for t,d,p in feats)
steps=[("Get your access code","Your admin creates your account and gives you a personal code."),("Pick a market and a lot size","Choose an asset, a lot size, Market or Limit."),("Buy or Sell, then close","Watch the live P&amp;L and close when you decide.")]
sh="".join(f'<article class="glass lift card rv"><div class="step-n grad">0{i+1}</div><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate(steps))
random.seed(5)
def spark(up):
    y=50;pts=[]
    for i in range(10):
        y+=random.uniform(-9,9)+(-2 if up else 2);y=max(8,min(52,y));pts.append(f"{i*10.5:.0f},{y:.0f}")
    c="#4fdcab" if up else "#9aa7a0"
    return f'<svg viewBox="0 0 96 60" aria-hidden="true"><polyline points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
groups=[("Forex group",[("EUR/USD","Forex"),("GBP/USD","Forex"),("USD/JPY","Forex"),("Gold","Metal"),("Silver","Metal"),("Bitcoin","Crypto")]),("Stocks",[("Apple","Stocks"),("Tesla","Stocks")]),("Indices",[("Tech Index (Nasdaq-100)","Indices"),("Asia Composite (Nikkei 225)","Indices")])]
mh=""
for g,items in groups:
    mh+=f'<div class="mgroup"><h3>{g}</h3><div class="mgrid">'+"".join(f'<div class="glass lift mk rv"><div><b>{n}</b><span class="cat">{c}</span></div>{spark(i%2==0)}</div>' for i,(n,c) in enumerate(items))+'</div></div>'
sec=[("Server-side sign-in checks","Every login is verified on the server, never in your browser."),("Access codes never stored in plain text","Codes are kept only as keyed hashes."),("Rate-limited logins","Repeated failed attempts are slowed down automatically."),("HTTPS everywhere","Traffic between you and the platform is encrypted.")]
SHIELD=ic('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>')
sch="".join(f'<article class="glass lift card rv">{SHIELD}<h3 style="font-size:17px">{t}</h3><p style="font-size:15px">{d}</p></article>' for t,d in sec)
faq=[("Is this real money?","No. X-LINC is a simulator; every balance is virtual and nothing can be withdrawn as real money."),("What is a lot?","The trade size. X-LINC allows 0.01 to 0.10 lots per position."),("What is the difference between market and limit?","Market opens now at the live price; a limit order waits until the price reaches your level."),("What is a stop-out?","A position is closed automatically when its loss reaches the margin it holds."),("Where do prices come from?","Public market data (Binance and Yahoo Finance). Data can be delayed and is not a licensed feed."),("How do I get an account?","Accounts are created by an admin. Ask your admin for an access code."),("Can I lose real money?","No. Real-world leveraged trading carries a high risk of loss."),("Is this financial advice?","No. It is for education and practice only.")]
fq="".join(f'<details class="glass rv"><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)
ld=json.dumps([{"@context":"https://schema.org","@type":"Organization","name":"X-LINC","url":"https://www.x-linc.com/","logo":"https://www.x-linc.com/assets/logo-full.png"},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}])
DONUT='<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="34" fill="none" stroke="#9feeb4" stroke-width="14" stroke-dasharray="90 124"/><circle cx="50" cy="50" r="34" fill="none" stroke="#1f9f78" stroke-width="14" stroke-dasharray="60 154" stroke-dashoffset="-90"/><circle cx="50" cy="50" r="34" fill="none" stroke="#4fdcab" stroke-width="14" stroke-dasharray="63 151" stroke-dashoffset="-150"/></svg>'
def ring(pct,c):
    d=round(2*3.1416*24*pct/100,1)
    return f'<svg viewBox="0 0 60 60" style="width:56px" aria-hidden="true"><circle cx="30" cy="30" r="24" fill="none" stroke="rgba(255,255,255,.1)" stroke-width="6"/><circle cx="30" cy="30" r="24" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-dasharray="{d} 151" transform="rotate(-90 30 30)"/></svg>'
EQ='<svg viewBox="0 0 200 100" aria-hidden="true"><defs><linearGradient id="ea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fdcab" stop-opacity=".45"/><stop offset="1" stop-color="#4fdcab" stop-opacity="0"/></linearGradient></defs><path d="M0 80 L30 70 L60 74 L90 50 L120 56 L150 30 L200 14 V100 H0Z" fill="url(#ea)"/><path d="M0 80 L30 70 L60 74 L90 50 L120 56 L150 30 L200 14" fill="none" stroke="#9feeb4" stroke-width="2.5" stroke-linecap="round"/></svg>'
bars="".join(f'<rect x="{10+i*26}" y="{40+(i*37)%50}" width="3" height="{150-(40+(i*37)%50)}" fill="rgba(255,255,255,.05)"/>' for i in range(12))
ART=f'''<div class="art"><div class="fc a"><small>EUR/USD · Simulated</small><b>1.0852</b> <em>+0.12%</em></div><div class="fc b dn"><small>Gold · Simulated</small><b>2,318.4</b> <em>-0.21%</em></div></div>'''

wk=[("Mon",34),("Tue",-18),("Wed",52),("Thu",20),("Fri",-26),("Sat",44),("Sun",30)]
wb="".join(f'<div class="wb"><i class="{"u" if v>=0 else "d"}" style="height:{abs(v)}%"></i><small>{n}</small></div>' for n,v in wk)
legend=[("Forex","#9feeb4",45),("Metals","#1f9f78",25),("Crypto","#4fdcab",18),("Stocks","#9feeb4",12)]
lg="".join(f'<li><i style="background:{c}"></i>{n}<b>{p}%</b></li>' for n,c,p in legend)
trades=[("EUR/USD","Buy","0.05","1.0852","+AED 42.10",1),("Gold","Sell","0.02","2,318.4","-AED 18.60",0),("Bitcoin","Buy","0.03","67,250","+AED 76.35",1),("Apple","Sell","0.04","189.30","+AED 9.80",1)]
tr="".join(f'<tr><td><b>{a}</b></td><td class="{"up" if s=="Buy" else "dn"}">{s}</td><td>{l}</td><td>{e}</td><td class="{"up" if u else "dn"}">{p}</td><td><span class="cl">Close</span></td></tr>' for a,s,l,e,p,u in trades)
EQ2='<svg viewBox="0 0 400 150" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="e2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fdcab" stop-opacity=".4"/><stop offset="1" stop-color="#4fdcab" stop-opacity="0"/></linearGradient></defs><g stroke="rgba(255,255,255,.07)"><path d="M0 30H400M0 75H400M0 120H400"/></g><path d="M0 120 L40 108 L80 114 L120 90 L160 96 L200 70 L240 78 L280 52 L320 44 L360 30 L400 18 V150 H0Z" fill="url(#e2)"/><path d="M0 120 L40 108 L80 114 L120 90 L160 96 L200 70 L240 78 L280 52 L320 44 L360 30 L400 18" fill="none" stroke="#9feeb4" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/><circle cx="400" cy="18" r="4" fill="#e4fcef"/></svg>'
def donut4():
    out="";off=0
    for n,c,p in legend:
        d=round(p*2.136,1);out+=f'<circle cx="50" cy="50" r="34" fill="none" stroke="{c}" stroke-width="13" stroke-dasharray="{d} 214" stroke-dashoffset="{-off}"/>';off+=d
    return f'<svg viewBox="0 0 100 100" style="width:120px" aria-hidden="true"><g transform="rotate(-90 50 50)">{out}</g><text x="50" y="48" text-anchor="middle" fill="currentColor" font-size="9" font-weight="700">4</text><text x="50" y="59" text-anchor="middle" fill="#93a99f" font-size="6">groups</text></svg>'
SIDE="".join(f'<li class="{"on" if i==0 else ""}">{t}</li>' for i,t in enumerate(["Dashboard","Chart","Trades","Wallet","Referral"]))
DASH=f"""<div class="dash"><aside><div class="dl"><i></i>X-LINC</div><ul>{SIDE}</ul></aside>
<div class="dmain"><div class="dtop"><div><small>EA account balance</small><b class="mono">AED 50,000.00</b></div><div class="qt"><span>EUR/USD</span><span>0.05 lot</span><span class="bs b">Buy</span><span class="bs s">Sell</span></div></div>
<div class="kpis"><div><small>Open trades</small><b>4</b></div><div><small>Win rate</small><b>68%</b></div><div><small>Win streak</small><b>5</b></div><div><small>Margin used</small><b>12%</b></div></div>
<div class="drow"><div class="dp wide"><span>Equity curve <em>sample</em></span>{EQ2}<div class="xl"><small>Mon</small><small>Wed</small><small>Fri</small><small>Sun</small></div></div>
<div class="dp"><span>Performance</span><div class="rings3">{ring(72,"#9feeb4")}{ring(48,"#1f9f78")}{ring(86,"#4fdcab")}</div><div class="rl"><small>Win rate</small><small>Activity</small><small>Discipline</small></div></div></div>
<div class="drow r2"><div class="dp"><span>Weekly P&amp;L <em>sample</em></span><div class="wbars">{wb}</div></div>
<div class="dp"><span>Allocation</span><div class="alloc">{donut4()}<ul class="lg">{lg}</ul></div></div></div>
<div class="dp"><span>Running trades</span><table><thead><tr><th>Asset</th><th>Side</th><th>Lots</th><th>Entry</th><th>P&amp;L</th><th></th></tr></thead><tbody>{tr}</tbody></table></div>
<p class="dnote">Illustration with sample, simulated values. Not real results.</p></div></div>"""


import math as _m
def _arc(r,pct,c,w=9):
    circ=2*_m.pi*r
    return f'<circle cx="60" cy="60" r="{r}" fill="none" stroke="rgba(255,255,255,.07)" stroke-width="{w}"/><circle class="arc" cx="60" cy="60" r="{r}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{circ*pct:.1f} {circ:.1f}" transform="rotate(-90 60 60)" style="--circ:{circ:.1f}"/>'
def _seg(r,start,pct,c,w=16):
    circ=2*_m.pi*r
    return f'<circle class="arc" cx="60" cy="60" r="{r}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{circ*pct-2:.1f} {circ:.1f}" stroke-dashoffset="{-circ*start:.1f}" transform="rotate(-90 60 60)" style="--circ:{circ:.1f}"/>'
_I=lambda p:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
_rail=_I('<path d="M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>')+'|'+_I('<path d="M6 4v16M6 8H4v6h2M18 7v13M18 10h-2v6h2M12 3v18"/>')+'|'+_I('<path d="M7 17V7M7 7l-3 3M7 7l3 3M17 7v10M17 17l-3-3M17 17l3-3"/>')
_r1,_r2,_r3=_rail.split('|')
_res=[(1,62),(1,88),(-1,34),(1,48),(1,70),(-1,52),(1,40),(1,96),(-1,26),(1,58),(1,76),(1,44),(-1,38),(1,84)]
_resh="".join(f'<i class="{"u" if d>0 else "d"}" style="--h:{h};--i:{n}"></i>' for n,(d,h) in enumerate(_res))
_wk=[("Mon",1,48),("Tue",-1,22),("Wed",1,82),("Thu",1,36),("Fri",-1,30),("Sat",1,64),("Sun",1,54)]
_wkh="".join(f'<div><i class="{"u" if d>0 else "d"}" style="--h:{h}%;--i:{n}"></i><span>{l}</span></div>' for n,(l,d,h) in enumerate(_wk))
_tk=[("AS","Asia Composite","59,944.73","-0.18%",0),("EU","EUR/USD","1.0852","+0.12%",1),("GB","GBP/USD","1.2710","+0.03%",1),("JP","USD/JPY","156.42","-0.06%",0),("XA","Gold","2,318.4","+0.08%",1),("XG","Silver","29.84","-0.01%",0),("BT","Bitcoin","67,250","+0.40%",1)]
_tkh="".join(f'<span><i>{a}</i><b>{n}</b>{p}<em class="{"u" if u else "d"}">{"▲" if u else "▼"} {c}</em></span>' for a,n,p,c,u in _tk)
APPUI=f"""<div class="app"><aside class="rail"><img src="/assets/mark-64.png" alt="" width="34" height="34"><b class="on">{_r1}</b><b>{_r2}</b><b>{_r3}</b><div class="rsp"></div><b>{_I('<rect x="3" y="6" width="18" height="13" rx="3"/><path d="M3 10h18"/>')}</b><b>{_I('<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/>')}</b></aside>
<div class="amain"><div class="atop"><span class="burg">{_I('<path d="M4 7h16M4 12h16M4 17h16"/>')}</span><span class="tab on">Forex</span><span class="tab">Stocks</span><span class="tab">Indices</span><div class="bal"><small>EA account</small><b>AED 50,000.00</b></div><span class="av">P</span></div>
<div class="agrid"><div class="ac qtc"><h4>Quick trade</h4><div class="qrow"><div><label>Asset</label><div class="sel">EUR/USD {_I('<path d="M6 9l6 6 6-6"/>')}</div></div><div><label>Price</label><div class="px" id="qtPx">1.08520</div></div></div>
<div class="qrow"><div><label>Lot size</label><div class="lot"><span>–</span><b>0.02</b><span>+</span></div></div><div><label>Margin</label><div class="px sm">AED 79.55</div></div></div>
<div class="chipsr"><span>0.01</span><span class="on">0.02</span><span>0.05</span><span>0.10</span></div><div class="bs"><span class="b">Buy {_I('<path d="M12 19V5M5 12l7-7 7 7"/>')}</span><span class="s">Sell {_I('<path d="M12 5v14M5 12l7 7 7-7"/>')}</span></div></div>
<div class="ac ovc"><div class="ovh"><div><h4>Trading overview</h4><p>Net +AED 4.84 · 5 trades · win rate 67% · 2 open</p></div><em>Last 14 closed trades</em></div><div class="res"><s></s>{_resh}</div></div>
<div class="ac pfc"><div class="ovh"><h4>Performance</h4><em>Today</em></div><svg viewBox="0 0 120 120" class="rings" aria-hidden="true">{_arc(52,.67,"#4fdcab",9)}{_arc(39,.45,"#9feeb4",9)}{_arc(26,.82,"#1f9f78",9)}</svg><div class="pst"><span><b>67%</b>Win rate</span><span><b>5 / 20</b>Trades</span><span><b>+4.84</b>P/L today</span></div></div>
<div class="ac alc"><div class="ovh"><h4>Allocation</h4><em>By volume</em></div><div class="alr"><svg viewBox="0 0 120 120" class="don" aria-hidden="true">{_seg(44,0,.45,"#4fdcab")}{_seg(44,.45,.25,"#1f9f78")}{_seg(44,.70,.18,"#9feeb4")}{_seg(44,.88,.12,"#2b5f4e")}<text x="60" y="58" text-anchor="middle" class="dn">987</text><text x="60" y="73" text-anchor="middle" class="ds">Margin used</text></svg><ul><li><i style="background:#4fdcab"></i>EUR/USD<b>45%</b></li><li><i style="background:#1f9f78"></i>Gold<b>25%</b></li><li><i style="background:#9feeb4"></i>Bitcoin<b>18%</b></li><li><i style="background:#2b5f4e"></i>Apple<b>12%</b></li></ul></div></div>
<div class="ac wkc"><div class="ovh"><h4>Weekly P&amp;L</h4><em>7 days</em></div><div class="wkn"><b>+4.84</b><span>AED this week</span></div><div class="wkb">{_wkh}</div></div></div>
<div class="atick">{_tkh}</div><p class="afoot">Illustration with sample, simulated values. Not real results.</p></div></div>"""

index=head("X-LINC | Trading Simulator","Practise Buy and Sell trades on live market prices. Choose your lot size, use market or limit orders, and watch your running trades on the chart.","/",f'<script type="application/ld+json">{ld}</script>')+nav(True)+f'''<main id="main">
<section class="hero"><canvas id="scene" role="img" aria-label="Animated illustration of a live scrolling price chart with buy and sell markers"></canvas><div class="wrap hero-grid"><div>
<p class="eyebrow">Trading simulator</p><h1>Trade the markets,<br><span class="grad">risk-free.</span></h1>
<p class="lead">Practise Buy and Sell trades on live market prices. Choose your lot size, use market or limit orders, and watch your running trades on the chart.</p>
<div class="cta-row"><a class="btn btn-primary" href="{APP}">Open the platform</a><a class="btn btn-secondary" href="#how">See how it works</a></div>
<ul class="chips"><li>Live market prices</li><li>10 assets</li><li>Lots 0.01 to 0.10</li></ul></div>{ART}</div></section>
<div class="ticker" aria-label="Simulated price ticker"><div class="track" id="track"></div></div><p class="tknote">Ticker values are simulated for illustration.</p>
<section class="stats" aria-label="Platform at a glance"><div class="wrap"><div class="glass sgrid rv"><div><b>10</b><span>Live assets</span></div><div><b>0.01–0.10</b><span>Lot sizes</span></div><div><b>3</b><span>Market groups</span></div><div><b>2</b><span>Order types</span></div></div></div></section>
<section class="manifesto" aria-label="What X-LINC is"><div class="wrap"><p class="eyebrow">The idea</p><p class="mtext" id="mtext">Practise on live prices. Learn how lots, margin and orders really behave. Make every mistake, and keep every lesson.</p></div></section>
<section id="features"><div class="wrap"><div class="center rv"><p class="eyebrow">Features</p><h2>Everything you need to practise</h2><p class="lead">Real prices and pro tools, with none of the financial risk.</p></div><div class="grid g3">{fh}</div></div></section>
<section id="depth" class="depth" aria-label="Inside the terminal"><div class="wrap dgrid"><div class="rv"><p class="eyebrow">Inside the terminal</p><h2>Every layer of a real trade, <span class="grad">in view.</span></h2><p class="lead">A live chart, an order ticket and your open positions, stacked the way a professional desk works. All simulated, all risk-free.</p><ul class="dlist"><li><b>Chart</b><span>Six chart types, indicators and drawing tools.</span></li><li><b>Order ticket</b><span>Lot size, Market or Limit, then Buy or Sell.</span></li><li><b>Positions</b><span>Live profit and loss with one-tap Close.</span></li></ul></div>
<div class="xv" aria-hidden="true"><div class="xv-in" id="xvIn">
<div class="lay l3 glass"><span class="tag">Positions</span><table><tr><td class="u">BUY</td><td>EUR/USD 0.05</td><td class="u">+42.10</td></tr><tr><td class="d">SELL</td><td>Gold 0.02</td><td class="d">-18.40</td></tr><tr><td class="u">BUY</td><td>Bitcoin 0.01</td><td class="u">+96.75</td></tr></table><small>Simulated · AED</small></div>
<div class="lay l2 glass"><span class="tag">Order ticket</span><div class="ob"><ul><li class="a"><i style="width:40%"></i><span>1.0856</span><em>1.4</em></li><li class="a"><i style="width:62%"></i><span>1.0855</span><em>2.2</em></li><li class="a"><i style="width:28%"></i><span>1.0854</span><em>0.8</em></li></ul><b class="mid">1.0853</b><ul><li class="b"><i style="width:55%"></i><span>1.0852</span><em>1.9</em></li><li class="b"><i style="width:78%"></i><span>1.0851</span><em>3.1</em></li><li class="b"><i style="width:34%"></i><span>1.0850</span><em>1.2</em></li></ul></div><div class="tk2"><span class="sb">Sell</span><span class="bb">Buy</span></div></div>
<div class="lay l1 glass"><span class="tag">Chart</span><div class="lh"><b>EUR/USD</b><em>Simulated</em></div><svg viewBox="0 0 390 160" preserveAspectRatio="none"><g stroke="rgba(255,255,255,.06)"><line x1="0" y1="40" x2="390" y2="40"/><line x1="0" y1="80" x2="390" y2="80"/><line x1="0" y1="120" x2="390" y2="120"/></g><line x1="14" y1="45.3" x2="14" y2="76.3" stroke="#4fdcab" stroke-width="1.4"/><rect x="10" y="53.3" width="8" height="15.0" rx="1.5" fill="#4fdcab" opacity=".85"/><line x1="31" y1="45.3" x2="31" y2="74.7" stroke="#9aa7a0" stroke-width="1.4"/><rect x="27" y="53.3" width="8" height="13.3" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="48" y1="58.7" x2="48" y2="85.3" stroke="#9aa7a0" stroke-width="1.4"/><rect x="44" y="66.7" width="8" height="10.6" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="65" y1="60.1" x2="65" y2="85.3" stroke="#4fdcab" stroke-width="1.4"/><rect x="61" y="68.1" width="8" height="9.2" rx="1.5" fill="#4fdcab" opacity=".85"/><line x1="82" y1="51.6" x2="82" y2="76.1" stroke="#4fdcab" stroke-width="1.4"/><rect x="78" y="59.6" width="8" height="8.4" rx="1.5" fill="#4fdcab" opacity=".85"/><line x1="99" y1="51.6" x2="99" y2="83.3" stroke="#9aa7a0" stroke-width="1.4"/><rect x="95" y="59.6" width="8" height="15.7" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="116" y1="67.3" x2="116" y2="109.0" stroke="#9aa7a0" stroke-width="1.4"/><rect x="112" y="75.3" width="8" height="25.7" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="133" y1="93.0" x2="133" y2="110.3" stroke="#9aa7a0" stroke-width="1.4"/><rect x="129" y="101.0" width="8" height="3.0" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="150" y1="67.1" x2="150" y2="110.3" stroke="#4fdcab" stroke-width="1.4"/><rect x="146" y="75.1" width="8" height="27.2" rx="1.5" fill="#4fdcab" opacity=".85"/><line x1="167" y1="47.7" x2="167" y2="83.1" stroke="#4fdcab" stroke-width="1.4"/><rect x="163" y="55.7" width="8" height="19.4" rx="1.5" fill="#4fdcab" opacity=".85"/><line x1="184" y1="47.7" x2="184" y2="80.7" stroke="#9aa7a0" stroke-width="1.4"/><rect x="180" y="55.7" width="8" height="17.0" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="201" y1="64.7" x2="201" y2="116.0" stroke="#9aa7a0" stroke-width="1.4"/><rect x="197" y="72.7" width="8" height="35.3" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="218" y1="100.0" x2="218" y2="130.7" stroke="#9aa7a0" stroke-width="1.4"/><rect x="214" y="108.0" width="8" height="14.7" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="235" y1="100.9" x2="235" y2="130.7" stroke="#4fdcab" stroke-width="1.4"/><rect x="231" y="108.9" width="8" height="13.7" rx="1.5" fill="#4fdcab" opacity=".85"/><line x1="252" y1="87.4" x2="252" y2="116.9" stroke="#4fdcab" stroke-width="1.4"/><rect x="248" y="95.4" width="8" height="13.5" rx="1.5" fill="#4fdcab" opacity=".85"/><line x1="269" y1="87.4" x2="269" y2="108.5" stroke="#9aa7a0" stroke-width="1.4"/><rect x="265" y="95.4" width="8" height="5.1" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="286" y1="92.5" x2="286" y2="113.1" stroke="#9aa7a0" stroke-width="1.4"/><rect x="282" y="100.5" width="8" height="4.6" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="303" y1="76.7" x2="303" y2="113.1" stroke="#4fdcab" stroke-width="1.4"/><rect x="299" y="84.7" width="8" height="20.4" rx="1.5" fill="#4fdcab" opacity=".85"/><line x1="320" y1="44.0" x2="320" y2="92.7" stroke="#4fdcab" stroke-width="1.4"/><rect x="316" y="52.0" width="8" height="32.7" rx="1.5" fill="#4fdcab" opacity=".85"/><line x1="337" y1="36.5" x2="337" y2="60.0" stroke="#4fdcab" stroke-width="1.4"/><rect x="333" y="44.5" width="8" height="7.6" rx="1.5" fill="#4fdcab" opacity=".85"/><line x1="354" y1="36.5" x2="354" y2="79.8" stroke="#9aa7a0" stroke-width="1.4"/><rect x="350" y="44.5" width="8" height="27.3" rx="1.5" fill="#9aa7a0" opacity=".85"/><line x1="371" y1="63.8" x2="371" y2="107.6" stroke="#9aa7a0" stroke-width="1.4"/><rect x="367" y="71.8" width="8" height="27.9" rx="1.5" fill="#9aa7a0" opacity=".85"/></svg></div>
</div></div></div></section>
<section id="how" class="story" aria-label="How it works"><div class="story-pin"><div class="wrap sgrid2"><div class="st-copy"><p class="eyebrow">How it works</p><h2>Three steps to your first trade</h2><ol class="st-steps"><li data-i="0"><span>01</span><div><h3>Get your access code</h3><p>Your admin creates your account and gives you a personal code.</p></div></li><li data-i="1"><span>02</span><div><h3>Pick a market and a lot size</h3><p>Choose an asset, a lot size from 0.01 to 0.10, Market or Limit.</p></div></li><li data-i="2"><span>03</span><div><h3>Buy or Sell, then close</h3><p>Watch the live P&amp;L and close when you decide.</p></div></li></ol><div class="st-bar" aria-hidden="true"><i></i></div></div><div class="st-stage glass" aria-hidden="true"><div class="st-top"><b>EUR/USD</b><em>Simulated</em><span id="stPnl">AED 0.00</span></div><canvas id="stCv"></canvas><div class="st-ui"><div class="st-pane p0"><label>Access code</label><div class="st-code"><i></i><i></i><i></i><i></i><i></i><i></i></div></div><div class="st-pane p1"><label>Lot size <b id="stLot">0.01</b></label><div class="st-range"><i></i></div><div class="st-seg"><span class="on">Market</span><span>Limit</span></div></div><div class="st-pane p2"><div class="st-btns"><span class="b">Buy</span><span class="s">Sell</span></div><div class="st-close">Close trade</div></div></div></div></div></div></section>
<section id="markets"><div class="wrap"><div class="center rv"><p class="eyebrow">Markets</p><h2>10 assets across 3 groups</h2><p class="lead">Forex, metals, bitcoin, stocks and indices.</p></div>{mh}<p class="note center">Prices are live where available and simulated otherwise. Stock and index prices pause outside market hours.</p></div></section>
<section id="dashboard"><div class="wrap"><div class="center rv"><p class="eyebrow">Dashboard</p><h2>Know how you are doing</h2><p class="lead">Track performance, running trades and your equity curve in one view.</p></div>
<div class="dstage"><div class="dpin"><div class="dfit"><div class="glass preview rv" role="img" aria-label="Illustration of the X-LINC trading dashboard with sample, simulated numbers">{APPUI}</div></div></div></div>
<div class="callouts"><div><h3><b>01</b>Performance</h3><p>Rings, win streak and weekly P&amp;L.</p></div><div><h3><b>02</b>Equity curve</h3><p>Follow your balance over time.</p></div><div><h3><b>03</b>Running trades</h3><p>Live profit and loss with a Close button.</p></div></div></div></section>
<section id="wallet"><div class="wrap"><div class="split"><div class="glass rv"><p class="eyebrow">Wallet and withdrawals</p><h3>Like a real broker workflow</h3><p>Deposits are simulated. Withdrawal requests go to an administrator for approval; a rejected request returns the amount.</p></div><div class="glass rv"><p class="eyebrow">Your account</p><h3>EA account, AED 50,000 start</h3><p>One account to practise on. Positions stay open until you close them, or the system stops them out when the loss reaches the margin held.</p></div></div></div></section>
<section id="referral"><div class="wrap"><div class="glass ref rv"><div><p class="eyebrow">Referral programme</p><h2>Bring a friend, <span class="grad">earn a bonus.</span></h2><p class="lead">Each user has a referral code. The referrer gets an AED 50 bonus per friend.</p><p class="note"></p></div>
<div class="tiers" role="list" aria-label="Cashback tiers"><div class="tier" role="listitem">Starter <span>Cashback</span></div><div class="tier" role="listitem">Silver <span>Higher cashback</span></div><div class="tier gold" role="listitem">Gold <span>Highest cashback</span></div></div></div></div></section>
<section id="security"><div class="wrap"><div class="center rv"><p class="eyebrow">Security</p><h2>Built with care</h2><p class="lead">Simple, sensible protections for every account.</p></div><div class="grid g4">{sch}</div></div></section>
<section id="faq"><div class="wrap"><div class="center rv"><p class="eyebrow">FAQ</p><h2>Questions, answered</h2></div><div class="faq">{fq}</div></div></section>
<section><div class="wrap"><div class="glass cta rv"><h2>Ready to <span class="grad">practise?</span></h2><p class="lead" style="margin:0 auto 28px">Live prices. Lots 0.01 to 0.10.</p><a class="btn btn-primary" href="{APP}">Open the platform</a></div></div></section>
</main>
'''+FOOT
open("index.html","w").write(index)
def legal(slug,title,desc,body):
    h=head(f"{title} | X-LINC",desc,f"/{slug}/")+nav(False)+f'<main id="main"><div class="wrap legal"><p class="draft">Draft: this page is a plain-language draft and must be reviewed by a lawyer before launch.</p><h1>{title}</h1><p>Last updated: 3 December 2026.</p>{body}</div></main>'+FOOT
    open(f"{slug}/index.html","w").write(h)
legal("terms","Terms of Use","The terms for using the X-LINC trading simulator.",'''<h2>1. What X-LINC is</h2><p>X-LINC is an educational trading simulator. All balances, trades, deposits, withdrawals, bonuses and cashback are virtual and have no monetary value.</p>
<h2>2. Accounts</h2><p>Accounts are opened by an administrator, who issues a personal access code. Keep your code private. You are responsible for activity under your code.</p>
<h2>3. Acceptable use</h2><p>Do not attempt to break, overload or gain unauthorised access to the platform, or to use it to mislead others about real trading results.</p>
<h2>4. No financial advice</h2><p>Nothing on the site or in the platform is financial, investment or trading advice.</p>
<h2>5. Market data</h2><p>Prices come from third parties, may be delayed or inaccurate, and are not a licensed feed. Simulated results do not predict real-world results.</p>
<h2>6. Availability and changes</h2><p>The service is provided as is, without warranties. We may change or discontinue features, and may suspend accounts that breach these terms.</p>
<h2>7. Liability</h2><p>To the extent permitted by law, X-LINC is not liable for losses arising from use of the simulator or reliance on its data.</p>
<h2>8. Contact</h2><p>Contact your administrator for questions about your account.</p>''')
legal("privacy","Privacy Policy","How X-LINC handles your data.",'''<h2>What we store</h2><p>The app stores account data (such as your access-code hash, account settings, virtual balances and trade history) on the operator's server. Access codes are stored only as keyed hashes.</p>
<h2>What we do not do</h2><p>We do not sell your data. This marketing site sets no tracking cookies.</p>
<h2>Third parties</h2><p>Fonts load from Google Fonts, which may receive your IP address. The app's prices come from Binance and Yahoo Finance.</p>
<h2>Security</h2><p>Sign-ins are checked on the server, logins are rate-limited and traffic uses HTTPS. No system is perfectly secure.</p>
<h2>Your choices</h2><p>To access or delete your account data, contact your administrator.</p>''')
legal("risk","Risk Disclosure","Important risk and educational disclaimer for X-LINC.",f'''<p><strong style="color:var(--text)">{DISC}</strong></p>
<h2>Simulation is not reality</h2><p>Simulated trades do not face real-world slippage, spreads, liquidity, delays or emotions. Good results in a simulator do not mean you will profit with real money.</p>
<h2>Leveraged products</h2><p>Real leveraged products carry a high risk of losing all the money you stake. Many retail participants lose money. Only ever risk money you can afford to lose, and seek independent advice.</p>
<h2>Data</h2><p>Market data is provided by third parties and may be delayed, incomplete or wrong.</p>''')
