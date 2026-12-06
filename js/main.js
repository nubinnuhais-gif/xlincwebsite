(function(){
var d=document,R=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* menu */
var bg=d.getElementById('burger'),ln=d.getElementById('links');
if(bg)bg.addEventListener('click',function(){var o=ln.classList.toggle('open');bg.setAttribute('aria-expanded',o)});
d.addEventListener('keydown',function(e){if(e.key==='Escape'){ln&&ln.classList.remove('open');d.querySelectorAll('.dd.open').forEach(function(x){x.classList.remove('open')})}});
d.querySelectorAll('.dd>button').forEach(function(b){b.addEventListener('click',function(){var p=b.parentNode,o=p.classList.toggle('open');b.setAttribute('aria-expanded',o)})});
ln&&ln.addEventListener('click',function(e){if(e.target.closest('a'))ln.classList.remove('open')});
/* reveal with safety */
var els=d.querySelectorAll('.rv');
if('IntersectionObserver' in window&&!R){var io=new IntersectionObserver(function(es){es.forEach(function(e,i){if(e.isIntersecting){setTimeout(function(){e.target.classList.add('in');setTimeout(function(){e.target.classList.add('rvd')},1300)},(i%4)*70);io.unobserve(e.target)}})},{threshold:.12});els.forEach(function(e){io.observe(e)})}else els.forEach(function(e){e.classList.add('in')});
setTimeout(function(){els.forEach(function(e){e.classList.add('in')})},9000);
/* cursor spotlight + tilt */
d.querySelectorAll('.glass').forEach(function(c){c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;c.style.setProperty('--mx',x+'px');c.style.setProperty('--my',y+'px');if(c.classList.contains('lift')&&!R)c.style.transform='perspective(1000px) rotateX('+((y/r.height-.5)*-8)+'deg) rotateY('+((x/r.width-.5)*8)+'deg) translateY(-3px)'});c.addEventListener('pointerleave',function(){c.style.transform=''})});
/* ticker (simulated) */
var tr=d.getElementById('track');
if(tr){var S=[['EUR/USD',1.0852,4,'E'],['GBP/USD',1.2710,4,'G'],['USD/JPY',156.42,2,'Y'],['Gold',2318.4,1,'Au'],['Silver',29.84,2,'Ag'],['Bitcoin',67250,0,'B'],['Apple',189.3,2,'A'],['Tesla',178.6,2,'T'],['Tech Index',18420,0,'N'],['Asia Composite',38650,0,'J']];
var h='';S.forEach(function(s,i){var ch=((i*37)%23-11)/100;h+='<div class="tk"><i>'+s[3]+'</i><b>'+s[0]+'</b><span>'+s[1].toFixed(s[2])+'</span><em class="'+(ch>=0?'up':'dn')+'">'+(ch>=0?'+':'')+ch.toFixed(2)+'%</em></div>'});tr.innerHTML=h+h}
/* count up */
var cu=d.querySelectorAll('[data-count]');if(cu.length&&'IntersectionObserver' in window){var co=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;co.unobserve(e.target);var t=+e.target.dataset.count,s=performance.now();(function f(n){var k=Math.min(1,(n-s)/900);e.target.textContent=Math.round(t*k);if(k<1)requestAnimationFrame(f)})(s)})});cu.forEach(function(e){co.observe(e)})}
/* scroll-driven background: a different sharp trading scene for every section */
var cv=d.getElementById('bg');if(!cv)return;var x=cv.getContext('2d'),W,H,dpr=Math.min(devicePixelRatio||1,1.5);
var lw=0,kx=1;function size(){if(lw&&Math.abs(innerWidth-lw)<2&&cv.height)return;lw=innerWidth;W=innerWidth;kx=W<700?2.4:1;H=Math.max(innerHeight,screen.height>innerHeight?innerHeight:innerHeight);cv.width=W*dpr;cv.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0)}size();addEventListener('resize',size);
var M='79,220,171',L='159,238,180',D='31,159,120',G='154,167,160';
function hs(n){n=Math.sin(n*127.1+311.7)*43758.5453;return n-Math.floor(n)}
function tri(px,py,s,up,c){x.fillStyle=c;x.beginPath();if(up){x.moveTo(px,py-s);x.lineTo(px-s*.8,py+s*.6);x.lineTo(px+s*.8,py+s*.6)}else{x.moveTo(px,py+s);x.lineTo(px-s*.8,py-s*.6);x.lineTo(px+s*.8,py-s*.6)}x.closePath();x.fill()}
var TK=['EUR/USD 1.0852','GBP/USD 1.2710','USD/JPY 156.42','GOLD 2318.4','SILVER 29.84','BTC 67250','AAPL 189.30','TSLA 176.20','NDX 18240','N225 38460'];
var SC=[
/* 0 drifting market waves */
function(t,a){x.lineWidth=1;for(var l=0;l<6;l++){x.beginPath();for(var px=0;px<=W;px+=8){var y=H*(.22+l*.1)+Math.sin(px*.004*kx+t*.35+l*1.3)*H*.05+Math.sin(px*.011*kx-t*.5+l)*H*.022+Math.sin(px*.0023*kx+t*.15)*H*.04;px?x.lineTo(px,y):x.moveTo(px,y)}x.strokeStyle='rgba('+(l%2?M:L)+','+((.5-l*.05)*a)+')';x.stroke();
var dx=(t*(30+l*12)+l*220)%W,dy=H*(.22+l*.1)+Math.sin(dx*.004*kx+t*.35+l*1.3)*H*.05+Math.sin(dx*.011*kx-t*.5+l)*H*.022+Math.sin(dx*.0023*kx+t*.15)*H*.04;x.fillStyle='rgba('+L+','+(.9*a)+')';x.beginPath();x.arc(dx,dy,2.6,0,7);x.fill()}},
/* 1 liquidity heat-map */
function(t,a){var cs=26,cols=Math.ceil(W/cs),rows=Math.ceil(H/cs);for(var r=0;r<rows;r++)for(var c=0;c<cols;c++){var v=.5+.5*Math.sin(c*.32+t*.35)*Math.sin(r*.27-t*.28+c*.09);if(v>.58){var bid=r>rows/2;x.fillStyle='rgba('+(bid?M:G)+','+((v-.5)*.55*a)+')';x.fillRect(c*cs+1,r*cs+1,cs-2,cs-2)}}
var my=Math.round(H*.5)+.5;x.strokeStyle='rgba('+L+','+(.4*a)+')';x.lineWidth=1;x.setLineDash([6,6]);x.beginPath();x.moveTo(0,my);x.lineTo(W,my);x.stroke();x.setLineDash([])},
/* 2 momentum oscillator and histogram */
function(t,a){var base=H*.74,i,n=Math.ceil(W/12);x.lineWidth=1;x.setLineDash([3,6]);[.6,.88].forEach(function(f){var y=Math.round(H*f)+.5;x.strokeStyle='rgba('+M+','+(.25*a)+')';x.beginPath();x.moveTo(0,y);x.lineTo(W,y);x.stroke()});x.setLineDash([]);
for(i=0;i<n;i++){var h=Math.sin(i*.22+t*.5)*Math.cos(i*.06-t*.15)*H*.12;x.fillStyle='rgba('+(h>0?M:G)+','+(.4*a)+')';x.fillRect(i*12+1,h>0?base-h:base,8,Math.abs(h))}
x.beginPath();x.lineWidth=1.6;x.strokeStyle='rgba('+L+','+(.8*a)+')';for(i=0;i<=n;i++){var yy=base-Math.sin(i*.22+t*.5-.6)*Math.cos(i*.06-t*.15)*H*.12*1.15;i?x.lineTo(i*12,yy):x.moveTo(0,yy)}x.stroke()},
/* 3 stacked sparkline rows */
function(t,a,sp){x.font='11px JetBrains Mono,monospace';var rows=7,off=t*28*sp;for(var r=0;r<rows;r++){var y0=H*(.12+r*.125),amp=H*.035;x.beginPath();x.lineWidth=1.2;for(var px=0;px<=W;px+=10){var u=px+off*(1+r*.15),y=y0+Math.sin(u*.021*kx+r*2)*amp+Math.sin(u*.009*kx+r)*amp*.9;px?x.lineTo(px,y):x.moveTo(px,y)}x.strokeStyle='rgba('+(r%3===1?G:M)+','+(.5*a)+')';x.stroke();x.fillStyle='rgba('+L+','+(.6*a)+')';x.fillText(TK[r%TK.length],14,y0-amp-6)}},
/* 4 performance gauges, tick ring and volume bars */
function(t,a){var cx=W*.70,cy=H*.46,R=Math.min(W,H)*.30,i;x.lineWidth=1;for(i=0;i<72;i++){var an=i/72*6.2832,r2=R*1.18+(i%6===0?14:6);x.strokeStyle='rgba('+M+','+((i%6===0?.5:.22)*a)+')';x.beginPath();x.moveTo(cx+Math.cos(an)*R*1.18,cy+Math.sin(an)*R*1.18);x.lineTo(cx+Math.cos(an)*r2,cy+Math.sin(an)*r2);x.stroke()}
[[1,.67,M],[.78,.45,L],[.56,.82,D]].forEach(function(g,k){x.lineWidth=10;x.strokeStyle='rgba(255,255,255,'+.06*a+')';x.beginPath();x.arc(cx,cy,R*g[0],0,6.2832);x.stroke();var st=-1.5708+t*(.25+k*.12)*(k%2?-1:1);x.strokeStyle='rgba('+g[2]+','+(.9*a)+')';x.lineCap='round';x.beginPath();x.arc(cx,cy,R*g[0],st,st+g[1]*6.2832);x.stroke();x.lineCap='butt'});
x.lineWidth=1;var sa=t*1.1;x.strokeStyle='rgba('+L+','+(.6*a)+')';x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+Math.cos(sa)*R*1.15,cy+Math.sin(sa)*R*1.15);x.stroke();
var nb=Math.ceil(W/16);for(i=0;i<nb;i++){var h=(.12+.55*Math.abs(Math.sin(i*.31+t*.9)*Math.cos(i*.12-t*.4)))*H*.28;x.fillStyle='rgba('+(hs(i)>.35?M:G)+','+(.28*a)+')';x.fillRect(i*16+2,Math.round(H-h),11,Math.round(h))}},
/* 5 radar ripples */
function(t,a){var cx=W*.74,cy=H*.5,R=Math.min(W,H)*.45,k;x.lineWidth=1;for(k=0;k<5;k++){var r=((t*34+k*(R/5))%R);x.strokeStyle='rgba('+M+','+((1-r/R)*.55*a)+')';x.beginPath();x.arc(cx,cy,r,0,7);x.stroke()}
x.strokeStyle='rgba('+M+','+(.2*a)+')';x.beginPath();x.moveTo(cx-R,cy+.5);x.lineTo(cx+R,cy+.5);x.moveTo(cx+.5,cy-R);x.lineTo(cx+.5,cy+R);x.stroke();
var sa=t*.8,g=x.createLinearGradient(cx,cy,cx+Math.cos(sa)*R,cy+Math.sin(sa)*R);g.addColorStop(0,'rgba('+L+','+(.28*a)+')');g.addColorStop(1,'rgba('+L+',0)');x.fillStyle=g;x.beginPath();x.moveTo(cx,cy);x.arc(cx,cy,R,sa-.5,sa);x.closePath();x.fill();
for(k=0;k<7;k++){var an=hs(k)*6.28,rr=(.25+hs(k+9)*.7)*R,df=((sa-an)%6.28+6.28)%6.28,al=Math.max(0,1-df/2.6);x.fillStyle='rgba('+L+','+(al*.9*a)+')';x.fillRect(cx+Math.cos(an)*rr-2,cy+Math.sin(an)*rr-2,4,4)}}
];
var secs=[].slice.call(d.querySelectorAll('section'));
function sceneOf(s){if(s.classList.contains('hero'))return -1;var id=s.id;if(id==='depth')return 1;if(id==='how')return 2;if(id==='markets')return 3;if(id==='dashboard')return 4;if(id==='wallet'||id==='referral'||id==='security'||id==='faq')return 5;if(!id&&!s.classList.contains('stats')&&!s.classList.contains('manifesto'))return 5;return 0}
var GAIN=[.5,.55,.5,.5,1,.85];var cur=-1,prev=-1,fade=1,last=0,ly=scrollY,sy=0,T0=0;
function frame(now){requestAnimationFrame(frame);if(d.hidden||now-last<33)return;var dt=Math.min(.1,(now-last)/1000);last=now;
sy+=(Math.abs(scrollY-ly)-sy)*.15;ly=scrollY;var sp=R?0:1+Math.min(sy/10,6);T0+=dt*(R?0:1);
var mid=H*.5,tg=cur;for(var i=0;i<secs.length;i++){var r=secs[i].getBoundingClientRect();if(r.top<=mid&&r.bottom>mid){tg=sceneOf(secs[i]);break}}
if(tg!==cur){prev=cur;cur=tg;fade=0}fade=Math.min(1,fade+dt/.7);
x.clearRect(0,0,W,H);if(prev>=0&&fade<1)SC[prev](T0,(1-fade)*1.15*GAIN[prev],sp);if(cur>=0)SC[cur](T0,Math.min(1,fade)*1.15*GAIN[cur],sp)}
requestAnimationFrame(frame)})();

/* hero scene v4: layered price landscape (each ridge is a market series in perspective) */
(function(){
var cv=document.getElementById('scene');if(!cv)return;
var x=cv.getContext('2d'),W=0,H=0,dpr=Math.min(devicePixelRatio||1,1.5),R=matchMedia('(prefers-reduced-motion:reduce)').matches,vis=true;
function size(){var r=cv.getBoundingClientRect();W=r.width;H=Math.min(r.height,1000);cv.width=W*dpr;cv.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0)}size();addEventListener('resize',size);setTimeout(size,400);
new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(cv);
var FO='79,220,171',MI='159,238,180',MINT='79,220,171',GR='154,167,160';
var ROWS=40,SPAN=1500,S=72,SP=64,NEAR=150,off=0,mx=0,my=0,tx=0,ty=0,last=0,lsy=0;
function hgt(X,i){var e=Math.max(.16,Math.min(1,(X+700)/1500));return e*(110*Math.sin(X*.0038+i*.19)*Math.cos(i*.08-X*.0016)+62*Math.sin(X*.0105-i*.33)+30*Math.sin(X*.024+i*.55)+8*Math.sin(X*.07+i*1.3))}
addEventListener('pointermove',function(e){if(e.pointerType==='touch')return;tx=e.clientX/innerWidth-.5;ty=e.clientY/innerHeight-.5},{passive:true});
var camX=0,camY=0,hy=0,cx=0,f=0;
function P(X,Y,Z){var s=f/Z;return[cx+(X-camX)*s,hy+(camY-Y)*s]}
function mixc(a,b,t){return[Math.round(a[0]+(b[0]-a[0])*t),Math.round(a[1]+(b[1]-a[1])*t),Math.round(a[2]+(b[2]-a[2])*t)]}
function draw(now){
if(!R)requestAnimationFrame(draw);if(!vis&&!R)return;if(!R){if(now-last<33)return;last=now}
var sy=Math.min(scrollY,1200);mx+=(tx-mx)*.05;my+=(ty-my)*.05;
if(!R)off+=.033*30*(1+Math.min(2,Math.abs(sy-lsy)*.025));lsy=sy;
f=H*.9;cx=W>1100?W*.66:W*.5;camX=mx*260;camY=330-my*70+sy*.16;hy=H*.30-sy*.1+my*30;
var sky=x.createLinearGradient(0,0,0,H);sky.addColorStop(0,'#030504');sky.addColorStop(.5,'#07120e');sky.addColorStop(1,'#0b1d16');x.fillStyle=sky;x.fillRect(0,0,W,H);
var g=x.createRadialGradient(cx,hy+30,0,cx,hy+30,W*.5);g.addColorStop(0,'rgba('+MINT+',.20)');g.addColorStop(1,'rgba('+MINT+',0)');x.fillStyle=g;x.fillRect(0,0,W,H);
var t=off/SP,base=Math.floor(t),fr=t-base,far=NEAR+ROWS*SP,SKY=[10,26,20],NEARC=[4,7,6];
for(var j=ROWS-1;j>=0;j--){var z=NEAR+(j-fr)*SP,idx=base+j,d=(z-NEAR)/(far-NEAR),a=Math.pow(1-d,1.25);if(z<NEAR+90)a*=(z-NEAR)/90;if(a<.02)continue;
var pts=[],k,X;for(k=0;k<=S;k++){X=-SPAN+(2*SPAN)*k/S;pts.push(P(X,hgt(X,idx),z))}
x.beginPath();x.moveTo(pts[0][0],pts[0][1]);for(k=1;k<=S;k++)x.lineTo(pts[k][0],pts[k][1]);
var fc=mixc(NEARC,SKY,Math.min(1,d*1.1));var path=new Path2D();x.lineTo(pts[S][0],H+80);x.lineTo(pts[0][0],H+80);x.closePath();
x.fillStyle='rgb('+fc+')';x.fill();
x.beginPath();x.moveTo(pts[0][0],pts[0][1]);for(k=1;k<=S;k++)x.lineTo(pts[k][0],pts[k][1]);
x.strokeStyle='rgba('+(j%7===0?MI:FO)+','+(.12+.78*a*(j%7===0?1:.8))+')';x.lineWidth=.7+a*1.5;x.lineJoin='round';x.stroke();
/* buy / sell markers standing on the ridge */
if(idx%9===0){var up=(idx/9)%2===0,mxw=Math.sin(idx*2.1)*700+200,my0=hgt(mxw,idx),b=P(mxw,my0,z),sc=Math.max(.35,Math.min(1.3,f/z*.9));x.strokeStyle='rgba('+FO+','+(.7*a)+')';x.lineWidth=1;x.beginPath();x.moveTo(b[0],b[1]);x.lineTo(b[0],b[1]-46*sc);x.stroke();
x.fillStyle='rgba('+(up?FO:GR)+','+(.95*a)+')';x.beginPath();if(up){x.moveTo(b[0],b[1]-46*sc-9*sc);x.lineTo(b[0]-7*sc,b[1]-46*sc+3*sc);x.lineTo(b[0]+7*sc,b[1]-46*sc+3*sc)}else{x.moveTo(b[0],b[1]-46*sc+9*sc);x.lineTo(b[0]-7*sc,b[1]-46*sc-3*sc);x.lineTo(b[0]+7*sc,b[1]-46*sc-3*sc)}x.closePath();x.fill();
x.font='700 '+Math.round(10*Math.max(.8,sc))+'px JetBrains Mono,monospace';x.textAlign='center';x.fillStyle='rgba('+FO+','+(.85*a)+')';x.fillText(up?'BUY':'SELL',b[0],b[1]-46*sc-(up?16:-24)*sc)}}
/* live price dot riding the nearest ridge */
var zi=NEAR+(1-fr)*SP,id2=base+1,lx=Math.sin(now*.0005||0)*500+350,lp=P(lx,hgt(lx,id2),zi);
x.fillStyle='rgb('+FO+')';x.beginPath();x.arc(lp[0],lp[1],5,0,7);x.fill();x.strokeStyle='rgba('+FO+',.35)';x.lineWidth=1.5;x.beginPath();x.arc(lp[0],lp[1],10+4*Math.sin((now||0)*.004),0,7);x.stroke();
x.textAlign='left'}
if(R)draw(0);else requestAnimationFrame(draw)})();

/* scroll progress + active nav link */
(function(){var d=document,bar=d.querySelector('.progress i'),links=[].slice.call(d.querySelectorAll('.links>a[href*="#"]')),secs=links.map(function(a){return d.getElementById(a.getAttribute('href').split('#')[1])});
function on(){var h=d.documentElement,m=h.scrollHeight-innerHeight;if(bar)bar.style.width=(m>0?scrollY/m*100:0)+'%';var cur=-1;secs.forEach(function(s,i){if(s&&s.getBoundingClientRect().top<innerHeight*.4)cur=i});links.forEach(function(a,i){a.classList.toggle('on',i===cur)})}
addEventListener('scroll',on,{passive:true});on()})();

/* v15: word-by-word reveal + pinned scroll story */
(function(){var d=document,rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
var mt=d.getElementById('mtext');if(mt){var words=mt.textContent.trim().split(/\s+/);mt.innerHTML=words.map(function(w,i){return '<span class="w'+(/^(virtual|live|prices\.?)$/i.test(w.replace(/[,.]/g,''))?' g':'')+'">'+w+'</span>'}).join(' ');var ws=[].slice.call(mt.children);
function mw(){var r=mt.getBoundingClientRect(),p=(innerHeight*.85-r.top)/(r.height+innerHeight*.35);p=Math.max(0,Math.min(1,p));var n=Math.round(p*ws.length);ws.forEach(function(w,i){w.classList.toggle('on',i<n)})}
addEventListener('scroll',mw,{passive:true});mw()}
var st=d.getElementById('how'),cv=d.getElementById('stCv');if(!st||!cv||rm)return;
var cx=cv.getContext('2d'),dpr=Math.min(devicePixelRatio||1,2),W,H,steps=[].slice.call(st.querySelectorAll('.st-steps li')),panes=[].slice.call(st.querySelectorAll('.st-pane')),codes=[].slice.call(st.querySelectorAll('.st-code i')),rng=st.querySelector('.st-range i'),lot=d.getElementById('stLot'),pnl=d.getElementById('stPnl'),bar=st.querySelector('.st-bar i'),segs=st.querySelectorAll('.st-seg span');
var seed=7,pts=[];function rnd(){seed=(seed*16807)%2147483647;return seed/2147483647}
var v=0;for(var i=0;i<90;i++){v+=(rnd()-.46)*1.4+Math.sin(i/9)*.35;pts.push(v)}
var mn=Math.min.apply(0,pts),mx=Math.max.apply(0,pts);
function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cx.setTransform(dpr,0,0,dpr,0,0)}size();addEventListener('resize',function(){size();draw()});
var P=0;
function Y(val){return H-14-(val-mn)/(mx-mn)*(H-40)}
function draw(){cx.clearRect(0,0,W,H);cx.strokeStyle='rgba(255,255,255,.06)';cx.lineWidth=1;for(var g=1;g<5;g++){cx.beginPath();cx.moveTo(0,H*g/5);cx.lineTo(W,H*g/5);cx.stroke()}
var reveal=Math.min(1,.12+P*1.15),n=Math.max(2,Math.floor(reveal*(pts.length-1))),buy=36,sell=Math.floor(pts.length*.82),x=function(i){return i/(pts.length-1)*W};
var gr=cx.createLinearGradient(0,0,0,H);gr.addColorStop(0,'rgba(79,220,171,.28)');gr.addColorStop(1,'rgba(79,220,171,0)');
cx.beginPath();for(var i=0;i<=n;i++){i?cx.lineTo(x(i),Y(pts[i])):cx.moveTo(x(i),Y(pts[i]))}cx.lineTo(x(n),H);cx.lineTo(0,H);cx.closePath();cx.fillStyle=gr;cx.fill();
cx.beginPath();for(i=0;i<=n;i++){i?cx.lineTo(x(i),Y(pts[i])):cx.moveTo(x(i),Y(pts[i]))}cx.strokeStyle='#4fdcab';cx.lineWidth=2.4;cx.lineJoin='round';cx.stroke();
cx.beginPath();cx.arc(x(n),Y(pts[n]),5,0,7);cx.fillStyle='#fff';cx.fill();
var open=P>.38&&n>buy;if(open){var ey=Y(pts[buy]);cx.setLineDash([5,5]);cx.strokeStyle='rgba(255,255,255,.4)';cx.beginPath();cx.moveTo(x(buy),ey);cx.lineTo(W,ey);cx.stroke();cx.setLineDash([]);cx.fillStyle='#4fdcab';cx.beginPath();cx.arc(x(buy),ey,6,0,7);cx.fill();cx.font='700 11px JetBrains Mono,monospace';cx.fillText('BUY 0.05',x(buy)+10,ey-10)}
var cl=P>.9&&n>=sell;if(cl){cx.fillStyle='#9aa7a0';cx.beginPath();cx.arc(x(sell),Y(pts[sell]),6,0,7);cx.fill();cx.fillText('CLOSE',x(sell)-46,Y(pts[sell])-12)}
var live=open?(pts[Math.min(n,cl?sell:n)]-pts[buy])*180:0;pnl.textContent=(live<0?'-':'+')+'AED '+Math.abs(live).toFixed(2);pnl.classList.toggle('neg',live<0)}
function upd(){var r=st.getBoundingClientRect(),tot=st.offsetHeight-innerHeight,p=Math.max(0,Math.min(1,-r.top/tot));P=p;var k=p<.33?0:p<.7?1:2;
steps.forEach(function(s,i){s.classList.toggle('on',i===k);s.classList.toggle('done',i<k)});panes.forEach(function(e,i){e.classList.toggle('on',i===k)});
var f=Math.min(6,Math.round(Math.min(1,p/.28)*6));codes.forEach(function(c,i){c.classList.toggle('f',i<f)});
var lp=Math.max(0,Math.min(1,(p-.33)/.3));rng.style.width=(8+lp*70)+'%';lot.textContent=(0.01+Math.round(lp*9)/100).toFixed(2);segs[0].classList.toggle('on',lp<.7);segs[1].classList.toggle('on',lp>=.7&&false);
st.querySelector('.p2').classList.toggle('closed',p>.9);bar.style.width=(p*100)+'%';draw()}
addEventListener('scroll',function(){requestAnimationFrame(upd)},{passive:true});upd()})();

/* v19: exploded layers, dashboard tilt, order-book flicker, sparkline draw */
(function(){var d=document,rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
d.querySelectorAll('.mk polyline').forEach(function(p){p.setAttribute('pathLength','1')});
var xv=d.getElementById('xvIn'),ls=xv?[].slice.call(xv.querySelectorAll('.lay')):[],pv=d.querySelector('#dashboard .preview'),dep=d.getElementById('depth'),mxv=0,myv=0,tmx=0,tmy=0;
var SC=1.12,DX=0,DY=0;function calcSC(){if(!xv)return;var g=146;ls.forEach(function(l,i){l.style.setProperty('--z',((i-1)*g)+'px')});var tr=xv.style.transition;xv.style.transition='none';ls.forEach(function(l){l.style.transition='none'});xv.style.transform='rotateX(58deg) rotateZ(-36deg) scale(1)';DX=0;DY=0;var L=1e9,Rr=-1e9,T=1e9,B=-1e9;ls.forEach(function(l){var r=l.getBoundingClientRect();L=Math.min(L,r.left);Rr=Math.max(Rr,r.right);T=Math.min(T,r.top);B=Math.max(B,r.bottom)});var w=Rr-L,P=xv.parentNode.getBoundingClientRect(),xw=P.width;SC=Math.max(.4,Math.min(1.12,xw*.84/Math.max(1,w),P.height*.9/Math.max(1,B-T)));DX=(P.left+P.width/2-(L+Rr)/2)*SC;DY=(P.top+P.height/2-(T+B)/2)*SC;xv.style.transition=tr;lay();xv.getBoundingClientRect();ls.forEach(function(l){l.style.transition=''})}
function lay(){if(!xv)return;var r=dep.getBoundingClientRect(),p=Math.max(0,Math.min(1,(innerHeight-r.top)/(innerHeight+r.height*.4)));var e=rm?.6:Math.min(1,p*1.6),gap=36+e*110;ls.forEach(function(l,i){l.style.setProperty('--z',((i-1)*gap)+'px')});
xv.style.transform='translate('+DX.toFixed(1)+'px,'+DY.toFixed(1)+'px) rotateX('+(58-mxv*0)+'deg) rotateZ('+(-36+mxv*14+(p-.5)*18)+'deg) rotateX('+(myv*-8)+'deg) scale('+SC+')'}
function tilt(){if(!pv)return;var r=pv.getBoundingClientRect(),c=(r.top+r.height*.3)/innerHeight,t=Math.max(0,Math.min(1,(c-.35)/.6));pv.style.setProperty('--dt',rm?0:t.toFixed(3))}
function on(){lay();tilt()}
addEventListener('scroll',function(){requestAnimationFrame(on)},{passive:true});addEventListener('resize',function(){calcSC();on()});addEventListener('load',calcSC);
addEventListener('pointermove',function(e){if(e.pointerType==='touch'||rm)return;mxv=e.clientX/innerWidth-.5;myv=e.clientY/innerHeight-.5;lay()},{passive:true});calcSC();on();
if(!rm){var rows=[].slice.call(d.querySelectorAll('.ob li i')),mid=d.querySelector('.ob .mid'),px=1.0853;setInterval(function(){if(d.hidden||!dep||dep.getBoundingClientRect().top>innerHeight||dep.getBoundingClientRect().bottom<0)return;rows.forEach(function(i){i.style.width=(18+Math.random()*70)+'%'});px+=(Math.random()-.5)*.0003;if(mid)mid.textContent=px.toFixed(4)},900)}})();

/* v26: simulated live price in the quick-trade card */
(function(){var e=document.getElementById('qtPx');if(!e||matchMedia('(prefers-reduced-motion:reduce)').matches)return;var p=1.0852;setInterval(function(){if(document.hidden)return;p+=(Math.random()-.5)*.0003;e.textContent=p.toFixed(5)},900)})();

/* v39: fit the dashboard inside the screen while pinned, and walk a highlight across its cards */
(function(){var d=document,st=d.querySelector('.dstage'),pin=d.querySelector('.dpin'),fit=d.querySelector('.dfit');if(!st||!pin||!fit)return;
var pv=fit.firstElementChild,cards=[].slice.call(d.querySelectorAll('#dashboard .ac')),R=matchMedia('(prefers-reduced-motion:reduce)').matches;
function sizeIt(){if(R||innerWidth<=900){fit.style.transform='';return}fit.style.transform='none';var nh=pv.offsetHeight,nw=pv.offsetWidth,ph=pin.clientHeight,pw=pin.clientWidth,s=Math.min(1,(ph-10)/nh,pw/nw);fit.style.transform=s<1?'scale('+s.toFixed(4)+')':'none'}
function hl(){if(R||innerWidth<=900){cards.forEach(function(c){c.classList.remove('hl')});return}var r=st.getBoundingClientRect(),tot=st.offsetHeight-pin.clientHeight,p=Math.max(0,Math.min(1,-r.top/Math.max(1,tot)));var k=p<.04||p>.97?-1:Math.min(cards.length-1,Math.floor((p-.04)/.93*cards.length));cards.forEach(function(c,i){c.classList.toggle('hl',i===k)})}
addEventListener('resize',function(){sizeIt();hl()});addEventListener('scroll',function(){requestAnimationFrame(hl)},{passive:true});addEventListener('load',function(){sizeIt();setTimeout(sizeIt,500)});sizeIt();hl()})();
