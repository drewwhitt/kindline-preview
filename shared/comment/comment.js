/* Kindline shared comment layer (tap-to-comment). One copy used by every site in this repo.
   Configure on the <script> tag:
     data-comments="always"  -> tool is always on (the Kindline site itself)
     data-comments="review"  -> tool is completely hidden and inert unless the URL has ?review=on
                                (remembered for the browser session; ?review=off turns it off)
     data-site="<folder>"    -> site key used to namespace saved notes, e.g. "kindline" or "concepts/aldermere"
   Notes live in this browser's localStorage, keyed by site + page path. */
(function(){
var MARKUP="<div id=\"kc-pins\" aria-hidden=\"false\"></div>\n<div id=\"kc-dock\">\n  <p id=\"kc-hint\"><i>Comment mode on \u2014 tap anywhere to add a note</i></p>\n  <button type=\"button\" class=\"kc-btn\" id=\"kc-notes-btn\">Notes (0)</button>\n  <button type=\"button\" class=\"kc-btn\" id=\"kc-toggle\" aria-pressed=\"false\">Comment</button>\n</div>\n<div id=\"kc-note\" role=\"dialog\" aria-label=\"Note\">\n  <div class=\"kc-h\"><span id=\"kc-note-title\">Note</span><button type=\"button\" class=\"kc-x\" id=\"kc-note-x\" aria-label=\"Close\">\u00d7</button></div>\n  <textarea id=\"kc-text\" placeholder=\"What should change here?\"></textarea>\n  <div class=\"kc-row\"><button type=\"button\" class=\"kc-btn kc-solid\" id=\"kc-save\">Save</button><button type=\"button\" class=\"kc-btn kc-danger\" id=\"kc-del\">Delete</button></div>\n</div>\n<div id=\"kc-panel\" role=\"dialog\" aria-label=\"All notes\">\n  <div class=\"kc-h\"><span id=\"kc-panel-title\">Notes</span><button type=\"button\" class=\"kc-x\" id=\"kc-panel-x\" aria-label=\"Close\">\u00d7</button></div>\n  <p class=\"kc-scope\" id=\"kc-scope\"></p>\n  <ul id=\"kc-list\"></ul>\n  <p id=\"kc-empty\">No notes yet. Tap \u201cComment\u201d, then tap anywhere on the page.</p>\n  <div class=\"kc-row\"><button type=\"button\" class=\"kc-btn kc-solid\" id=\"kc-copy\">Copy all notes</button><button type=\"button\" class=\"kc-btn\" id=\"kc-copy-all\">Copy every page</button><button type=\"button\" class=\"kc-btn kc-danger\" id=\"kc-clear\">Clear all</button></div>\n  <textarea id=\"kc-fallback\" readonly></textarea>\n</div>\n";
(function(){
  var me=document.currentScript||document.querySelector('script[src*="comment.js"]');
  var de=document.documentElement;
  var MODE=((me&&me.getAttribute('data-comments'))||de.getAttribute('data-comments')||'always').toLowerCase();
  var SITE=(me&&me.getAttribute('data-site'))||de.getAttribute('data-site')||'kindline';
  var FLAG='kindline-review:'+SITE;
  function ss(fn){try{return fn(window.sessionStorage)}catch(e){return null}}
  if(MODE==='review'){
    var q=null;try{q=new URLSearchParams(location.search).get('review')}catch(e){}
    if(q==='on')ss(function(s){s.setItem(FLAG,'on')});
    else if(q==='off')ss(function(s){s.removeItem(FLAG)});
    if(ss(function(s){return s.getItem(FLAG)})!=='on'){window.__kcOff=true;return}
  }
  /* Load the stylesheet ourselves when the page didn't link it (review-mode sites don't ship it unless active). */
  if(!document.querySelector('link[href*="comment.css"]')&&me&&me.src){
    var lk=document.createElement('link');lk.rel='stylesheet';lk.href=me.src.replace(/comment\.js(\?.*)?$/,'comment.css');document.head.appendChild(lk);
  }
  var wrap=document.createElement('div');wrap.id='kc-root';wrap.innerHTML=MARKUP;
  while(wrap.firstChild)document.body.appendChild(wrap.firstChild);
  var PREFIX='kindline-notes-v3:'+SITE+':';
  var LEGACY='kindline-notes-v2:';
  var PATH=location.pathname.replace(/index\.html$/,'');
  var KEY=PREFIX+PATH;
  var PAGE=document.body.getAttribute('data-page')||document.title;
  var $=function(id){return document.getElementById(id)};
  var pinsEl=$('kc-pins'),toggle=$('kc-toggle'),notesBtn=$('kc-notes-btn'),noteBox=$('kc-note'),panel=$('kc-panel'),
      text=$('kc-text'),list=$('kc-list'),empty=$('kc-empty'),fb=$('kc-fallback'),copyBtn=$('kc-copy'),clearBtn=$('kc-clear');
  var notes=[],mode=false,current=null,isNew=false;
  try{notes=JSON.parse(localStorage.getItem(KEY)||'[]')||[]}catch(e){notes=[]}
  /* One-time carry-over of notes saved by the earlier Kindline-only version of this tool. */
  if(SITE==='kindline'&&!notes.length){try{var lg=JSON.parse(localStorage.getItem(LEGACY+PATH)||'[]');if(lg&&lg.length){notes=lg;localStorage.setItem(KEY,JSON.stringify(notes));localStorage.removeItem(LEGACY+PATH)}}catch(e){}}
  function save(){try{localStorage.setItem(KEY,JSON.stringify(notes))}catch(e){}}
  function docW(){return document.documentElement.clientWidth||window.innerWidth}
  function vp(){return window.innerWidth<761?'mobile':'desktop'}
  function esc(s){return String(s).replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}

  function clean(s){return String(s||'').replace(/\s+/g,' ').trim()}
  function locate(y){
    var secs=document.querySelectorAll('header,section[data-name],footer,.concept'),best=null,bestTop=-1,i,r,top,bot;
    for(i=0;i<secs.length;i++){
      r=secs[i].getBoundingClientRect();top=r.top+window.pageYOffset;bot=top+r.height;
      if(y>=top&&y<=bot&&top>=bestTop){best=secs[i];bestTop=top}
    }
    var id='',label='Page';
    if(best){
      id=best.id||'';
      if(best.matches('.concept'))label='Concept banner';
      else if(best.tagName==='HEADER')label='Header';
      else if(best.tagName==='FOOTER')label='Footer';
      else label=best.getAttribute('data-name')||id;
    }
    var sub='',hs=best?best.querySelectorAll('h3,summary'):[],h;
    for(i=0;i<hs.length;i++){h=hs[i].getBoundingClientRect().top+window.pageYOffset;if(h<=y+4)sub=clean(hs[i].textContent)}
    var heading='',h2=best?best.querySelector('h1,h2'):null;if(h2)heading=clean(h2.textContent);
    var full=PAGE+' > '+label+(sub?' > '+sub.slice(0,48):'');
    return{section:id,label:full,heading:heading.slice(0,60)};
  }

  function render(){
    pinsEl.innerHTML='';var W=docW();
    notes.forEach(function(n,i){
      var b=document.createElement('button');b.type='button';b.className='kc-pin'+(current===n?' kc-active':'');
      b.setAttribute('aria-label','Note '+(i+1));b.innerHTML='<span></span><b>'+(i+1)+'</b>';
      var x=Math.min(Math.max(n.xp*W,22),W-22);b.style.left=x+'px';b.style.top=n.y+'px';
      b.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();openNote(n,false)});
      pinsEl.appendChild(b);
    });
    notesBtn.textContent='Notes ('+notes.length+')';
    list.innerHTML='';
    notes.forEach(function(n,i){
      var li=document.createElement('li'),b=document.createElement('button');b.type='button';
      b.innerHTML='<em>'+(i+1)+'. '+esc(n.label)+' \u00b7 '+n.vp+'</em>'+esc(n.text||'(empty)');
      b.addEventListener('click',function(){closeAll();window.scrollTo(0,Math.max(0,n.y-160));openNote(n,false)});
      li.appendChild(b);list.appendChild(li);
    });
    empty.style.display=notes.length?'none':'block';
    copyBtn.style.display=clearBtn.style.display=notes.length?'':'none';
    $('kc-panel-title').textContent='Notes ('+notes.length+')';$('kc-scope').textContent='This page: '+PAGE+'. Notes are saved per page, on this device.';
  }

  function closeNote(){
    if(current&&isNew&&!current.text){notes.splice(notes.indexOf(current),1);save()}
    noteBox.classList.remove('kc-open');current=null;isNew=false;render();
  }
  function closeAll(){closeNote();panel.classList.remove('kc-open');fb.style.display='none'}
  function openNote(n,fresh){
    if(current&&current!==n)closeNote();
    panel.classList.remove('kc-open');
    current=n;isNew=fresh;text.value=n.text||'';
    $('kc-note-title').innerHTML='Note '+(notes.indexOf(n)+1)+'<small>'+esc(n.label)+' \u00b7 '+n.vp+'</small>';
    noteBox.classList.add('kc-open');render();
    setTimeout(function(){text.focus()},60);
  }
  function setMode(on){
    mode=on;document.body.classList.toggle('kc-on',on);
    toggle.classList.toggle('kc-on',on);toggle.textContent=on?'Done':'Comment';toggle.setAttribute('aria-pressed',on);
  }
  function addAt(pageX,pageY){
    var loc=locate(pageY),W=docW();
    var n={id:Date.now()+Math.random().toString(36).slice(2,6),xp:Math.min(Math.max(pageX/W,0),1),y:Math.round(pageY),
      section:loc.section,label:loc.label,page:PAGE,heading:loc.heading,vp:vp(),w:window.innerWidth,text:'',t:Date.now()};
    notes.push(n);save();openNote(n,true);
  }

  toggle.addEventListener('click',function(e){e.stopPropagation();closeAll();setMode(!mode)});
  notesBtn.addEventListener('click',function(e){e.stopPropagation();closeNote();fb.style.display='none';panel.classList.toggle('kc-open');render()});
  $('kc-panel-x').addEventListener('click',closeAll);
  $('kc-note-x').addEventListener('click',closeNote);
  $('kc-save').addEventListener('click',function(){if(current){current.text=text.value.trim();save()}isNew=false;closeNote()});
  $('kc-del').addEventListener('click',function(){if(current){notes.splice(notes.indexOf(current),1);save();current=null}closeNote()});

  function fmt(list){return list.map(function(n,i){return (i+1)+'. ['+n.label+'] ('+n.vp+') '+(n.text||'(no text)')}).join('\n')}
  function plain(){return fmt(notes)}
  function allPages(){
    var out=[],k,arr;
    for(var i=0;i<localStorage.length;i++){k=localStorage.key(i);
      var legacyKey=SITE==='kindline'&&k&&k.indexOf(LEGACY)===0&&localStorage.getItem(PREFIX+k.slice(LEGACY.length))===null;
      if(k&&(k.indexOf(PREFIX)===0||legacyKey)){try{arr=JSON.parse(localStorage.getItem(k)||'[]')}catch(e){arr=[]}if(arr.length)out=out.concat(arr)}}
    out.sort(function(a,b){return (a.page||'').localeCompare(b.page||'')||a.t-b.t});
    return fmt(out);
  }
  function doCopy(copyBtn,t,label){
    function fallback(){fb.value=t;fb.style.display='block';fb.focus();fb.select();try{fb.setSelectionRange(0,t.length)}catch(e){}copyBtn.textContent='Select & copy below'}
    function ok(){copyBtn.textContent='Copied \u2713';setTimeout(function(){copyBtn.textContent=label},1800)}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(ok,fallback)}
    else{
      fb.value=t;fb.style.display='block';fb.select();
      try{fb.setSelectionRange(0,t.length);document.execCommand('copy')?ok():fallback()}catch(e){fallback()}
    }
  }
  copyBtn.addEventListener('click',function(){doCopy(copyBtn,plain(),'Copy all notes')});
  $('kc-copy-all').addEventListener('click',function(){doCopy($('kc-copy-all'),allPages()||'(no notes on any page)','Copy every page')});
  var armed=null;
  clearBtn.addEventListener('click',function(){
    if(!clearBtn.classList.contains('kc-armed')){clearBtn.classList.add('kc-armed');clearBtn.textContent='Tap again to clear all';armed=setTimeout(disarm,3000);return}
    notes=[];save();disarm();render();
  });
  function disarm(){clearTimeout(armed);clearBtn.classList.remove('kc-armed');clearBtn.textContent='Clear all'}

  // Capture taps in comment mode: block links/buttons, drop a pin.
  function inUI(t){return t.closest&&t.closest('#kc-dock,#kc-note,#kc-panel,.kc-pin')}
  document.addEventListener('click',function(e){
    if(!mode||inUI(e.target))return;
    e.preventDefault();e.stopPropagation();e.stopImmediatePropagation();
    if(noteBox.classList.contains('kc-open')){closeNote()}
    panel.classList.remove('kc-open');
    addAt(e.clientX+window.pageXOffset,e.clientY+window.pageYOffset);
  },true);
  document.addEventListener('submit',function(e){if(mode)e.preventDefault()},true);
  var rt;window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(render,120)});
  window.addEventListener('load',function(){render();setTimeout(render,600)});
  if(window.ResizeObserver){try{new ResizeObserver(function(){clearTimeout(rt);rt=setTimeout(render,120)}).observe(document.body)}catch(e){}}
  window.__kc={site:SITE,mode:MODE,plain:plain,allPages:allPages,setMode:setMode,addAt:addAt,render:render,openPanel:function(){notesBtn.click()},get notes(){return notes}};
  render();
})();
})();
