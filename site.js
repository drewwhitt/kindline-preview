/* Kindline Studio — shared behavior (site-v2) */
(function(){
  var doc=document.documentElement;
  // 1. Header: linen at top, forest after ~40px of scroll
  var hdr=document.querySelector('.site-header');
  function onScroll(){ if(hdr) hdr.classList.toggle('is-scrolled',(window.pageYOffset||doc.scrollTop)>40); }
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();

  // 2. Mobile overlay menu
  var btn=document.getElementById('menu-btn'),menu=document.getElementById('menu'),lbl=btn&&btn.querySelector('.lbl');
  function setMenu(open){
    if(!btn||!menu)return;
    doc.classList.toggle('menu-open',open);
    btn.setAttribute('aria-expanded',open?'true':'false');
    menu.setAttribute('aria-hidden',open?'false':'true');
    if(lbl)lbl.textContent=open?'Close':'Menu';
    if(open&&hdr){menu.style.setProperty('--menu-top',Math.max(0,Math.round(hdr.getBoundingClientRect().bottom))+'px')}
    if(open){var f=menu.querySelector('a');if(f)setTimeout(function(){f.focus({preventScroll:true})},60)}
  }
  if(btn&&menu){
    btn.addEventListener('click',function(){setMenu(btn.getAttribute('aria-expanded')!=='true')});
    menu.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&doc.classList.contains('menu-open')){setMenu(false);btn.focus()}});
    window.addEventListener('resize',function(){if(window.innerWidth>900)setMenu(false)});
  }

  // 3. Copper sticky booking bar (phones): show once the hero CTA is gone, hide near the page's own CTA and footer
  var sticky=document.getElementById('sticky');
  if(sticky){
    var watch=document.querySelectorAll('[data-hide-sticky]'),seen=new Set();
    function upd(){
      var y=window.pageYOffset||doc.scrollTop;
      var on=seen.size===0&&y>220;
      sticky.classList.toggle('show',on);
      document.body.classList.toggle('sticky-on',on&&window.innerWidth<=640);
    }
    if('IntersectionObserver' in window&&watch.length){
      var io=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?seen.add(e.target):seen.delete(e.target)});upd()});
      watch.forEach(function(el){io.observe(el)});
    }
    window.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',upd);upd();
  }

  // 4. FAQ: plus morphs into the logo's four-point star when an item opens
  //    Same path structure in both states (4 quadratic curves); only the control points move.
  // Each quadrant is two quadratic curves (tip -> waist -> next tip). Plus: waist at the centre, controls on the axes.
  // Star: the logo's North Star curve split at its midpoint (scaled to tip radius 7).
  var R=7,P={a:0,b:3.5,c:0},S={a:.77,b:4.27,c:2.52};
  function lerp(x,y,t){return x+(y-x)*t}
  function starPath(t){
    var a=lerp(P.a,S.a,t),b=lerp(P.b,S.b,t),c=lerp(P.c,S.c,t),r=R;
    function f(n){return (+n).toFixed(3)}
    function q(x1,y1,x2,y2){return 'Q'+f(x1)+' '+f(y1)+' '+f(x2)+' '+f(y2)}
    return 'M0 '+f(-r)+q(a,-b,c,-c)+q(b,-a,r,0)+q(b,a,c,c)+q(a,b,0,r)+q(-a,b,-c,c)+q(-b,a,-r,0)+q(-b,-a,-c,-c)+q(-a,-b,0,-r)+'Z';
  }
  function setShape(path,t){ // t: 0 = plus, 1 = star
    path.setAttribute('d',starPath(t));
    path.setAttribute('stroke-width',(2.2-1.7*t).toFixed(3));
  }
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('details').forEach(function(d){
    var p=d.querySelector('.morph path'); if(!p)return;
    var t=d.open?1:0,raf=null; setShape(p,t);
    d.addEventListener('toggle',function(){
      var from=t,to=d.open?1:0,start=null,dur=reduce?0:420;
      cancelAnimationFrame(raf);
      if(!dur){t=to;setShape(p,t);return}
      function step(ts){
        if(start===null)start=ts;
        var x=Math.min(1,(ts-start)/dur),e=x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;
        t=from+(to-from)*e; setShape(p,t);
        if(x<1)raf=requestAnimationFrame(step);
      }
      raf=requestAnimationFrame(step);
    });
  });
})();
