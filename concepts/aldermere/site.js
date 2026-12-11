/* Aldermere concept site: header, menu, sticky booking bar, placeholder form. */
(function(){
  var doc=document.documentElement;
  var hdr=document.querySelector('.site-header');
  function onScroll(){if(hdr)hdr.classList.toggle('is-scrolled',(window.pageYOffset||doc.scrollTop)>24)}
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();

  var btn=document.getElementById('menu-btn'),menu=document.getElementById('menu'),lbl=btn&&btn.querySelector('.lbl');
  function setMenu(open){
    if(!btn||!menu)return;
    doc.classList.toggle('menu-open',open);
    btn.setAttribute('aria-expanded',open?'true':'false');
    menu.setAttribute('aria-hidden',open?'false':'true');
    if(lbl)lbl.textContent=open?'Close':'Menu';
    if(open&&hdr)menu.style.setProperty('--menu-top',Math.max(0,Math.round(hdr.getBoundingClientRect().bottom))+'px');
    if(open){var f=menu.querySelector('a');if(f)setTimeout(function(){f.focus({preventScroll:true})},60)}
  }
  if(btn&&menu){
    btn.addEventListener('click',function(){setMenu(btn.getAttribute('aria-expanded')!=='true')});
    menu.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&doc.classList.contains('menu-open')){setMenu(false);btn.focus()}});
    window.addEventListener('resize',function(){if(window.innerWidth>=900)setMenu(false)});
  }

  /* Sticky book bar (phones): appears after the first screen, hides while a page's own booking CTA is in view. */
  var sticky=document.getElementById('sticky');
  if(sticky){
    var watch=document.querySelectorAll('[data-hide-sticky]'),seen=new Set();
    var upd=function(){
      var y=window.pageYOffset||doc.scrollTop,on=seen.size===0&&y>260&&window.innerWidth<900;
      sticky.classList.toggle('show',on);
      document.body.classList.toggle('sticky-on',on);
    };
    if('IntersectionObserver' in window&&watch.length){
      var io=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?seen.add(e.target):seen.delete(e.target)});upd()});
      watch.forEach(function(el){io.observe(el)});
    }
    window.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',upd);upd();
  }

  /* Placeholder booking form: nothing is sent anywhere. */
  var form=document.getElementById('book-form');
  if(form){
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var m=document.getElementById('form-msg');
      if(m){m.classList.add('show');m.focus()}
    });
  }
})();

/* Arriving on a treatment anchor (e.g. treatments.html#fillers) opens its "What to know" section. */
(function(){
  function openHash(){var h=location.hash&&document.getElementById(location.hash.slice(1));var d=h&&h.querySelector&&h.querySelector('details');if(d)d.open=true}
  openHash();window.addEventListener('hashchange',openHash);
})();
