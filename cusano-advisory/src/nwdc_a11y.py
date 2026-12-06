"""NWDC accessibility pack (floating bottom-left control). Copied verbatim from NWDC scripts/nwdc_craft.py.
The CSS part is appended to site/css/styles.css by gen_site.py tooling; HTML/BOOT/JS are inlined per page."""

A11Y_CSS = """
.skiplink{position:absolute;left:-9999px;top:0;z-index:200;background:var(--a11y-accent,#C9973E);
  color:#1C1503;font:700 13px/1 'Segoe UI',Arial,sans-serif;padding:12px 18px;border-radius:0 0 4px 0}
.skiplink:focus{left:0}
.a11y-btn{position:fixed;left:18px;bottom:18px;z-index:150;width:48px;height:48px;
  border-radius:50%;border:1px solid var(--a11y-accent,#C9973E);background:rgba(14,12,8,.94);
  color:var(--a11y-accent,#C9973E);cursor:pointer;display:flex;align-items:center;
  justify-content:center;box-shadow:0 4px 18px rgba(0,0,0,.5)}
.a11y-btn:hover,.a11y-btn:focus-visible{background:var(--a11y-accent,#C9973E);color:#1C1503}
.a11y-panel[hidden]{display:none}
.a11y-panel{position:fixed;left:18px;bottom:76px;z-index:150;width:230px;
  background:rgba(12,10,7,.98);border:1px solid var(--a11y-accent,#C9973E);border-radius:6px;
  padding:14px;display:flex;flex-direction:column;gap:8px;box-shadow:0 10px 34px rgba(0,0,0,.6)}
.a11y-head{font:700 11px/1 'Segoe UI',Arial,sans-serif;letter-spacing:.14em;
  text-transform:uppercase;color:var(--a11y-accent,#C9973E);padding-bottom:4px}
.a11y-panel button{font:600 13px/1 'Segoe UI',Arial,sans-serif;text-align:left;color:#EDE6D6;
  background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.18);border-radius:4px;
  padding:11px 12px;cursor:pointer}
.a11y-panel button:hover{border-color:var(--a11y-accent,#C9973E);color:var(--a11y-accent,#C9973E)}
.a11y-panel button[aria-pressed="true"]{background:var(--a11y-accent,#C9973E);color:#1C1503;
  border-color:var(--a11y-accent,#C9973E)}
.a11y-panel .a11y-reset{background:none;border-style:dashed}
html.a11y-bigtext{font-size:118%}
html.a11y-bigtext2{font-size:136%}
html.a11y-underline a{text-decoration:underline !important}
html.a11y-nomotion *,html.a11y-nomotion *::before,html.a11y-nomotion *::after{
  animation:none !important;transition:none !important}
html.a11y-readable body,html.a11y-readable h1,html.a11y-readable h2,html.a11y-readable h3,
html.a11y-readable h4,html.a11y-readable p,html.a11y-readable span,html.a11y-readable a,
html.a11y-readable b{font-family:Verdana,Arial,sans-serif !important;font-style:normal !important}
html.a11y-contrast body,html.a11y-contrast section,html.a11y-contrast footer,
html.a11y-contrast header,html.a11y-contrast .a11y-panel,html.a11y-contrast div[class]{
  background:#000 !important;background-image:none !important}
html.a11y-contrast :is(h1,h2,h3,h4,p,span,b,i,em,figcaption){color:#fff !important}
html.a11y-contrast a:not(.btn-p):not(.res):not(.call){color:#FFD24D !important}
html.a11y-contrast .btn-p,html.a11y-contrast .res,html.a11y-contrast .call{
  background:#FFD24D !important;color:#000 !important}
html.a11y-contrast .btn-s{border-color:#FFD24D !important;color:#FFD24D !important}
html.a11y-contrast .eyebrow{color:#FFD24D !important}
"""

A11Y_HTML = """
<button class="a11y-btn" id="a11yBtn" aria-expanded="false" aria-controls="a11yPanel"
  aria-label="Accessibility menu" title="Accessibility menu">
  <svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M12 2a2 2 0 1 1 0 4 2 2 0 0 1 0-4zm9 5.5c.1.5-.2 1-.7 1.2l-5.3 1.2v2.6l2.4 7.2c.2.5-.1 1.1-.6 1.3-.5.2-1.1-.1-1.3-.6L13 14h-2l-2.5 6.4c-.2.5-.8.8-1.3.6-.5-.2-.8-.8-.6-1.3l2.4-7.2v-2.6L3.7 8.7c-.5-.2-.8-.7-.7-1.2.2-.5.7-.8 1.2-.7l6 1.4h3.6l6-1.4c.5-.1 1 .2 1.2.7z"/></svg>
</button>
<div class="a11y-panel" id="a11yPanel" role="dialog" aria-label="Accessibility options" hidden>
  <div class="a11y-head">Accessibility</div>
  <button data-a11y="bigtext">Bigger text</button>
  <button data-a11y="bigtext2">Biggest text</button>
  <button data-a11y="contrast">High contrast</button>
  <button data-a11y="nomotion">Pause motion</button>
  <button data-a11y="underline">Underline links</button>
  <button data-a11y="readable">Readable font</button>
  <button class="a11y-reset" id="a11yReset">Reset all</button>
</div>
"""

A11Y_BOOT = """<script>
(function(){try{var s=JSON.parse(localStorage.getItem('nwdc-a11y')||'{}');
for(var k in s){if(s[k])document.documentElement.classList.add('a11y-'+k);}}catch(e){}})();
</script>"""

A11Y_JS = """<script>
(function(){
  var KEY='nwdc-a11y', root=document.documentElement,
      btn=document.getElementById('a11yBtn'), panel=document.getElementById('a11yPanel');
  if(!btn||!panel)return;
  function state(){try{return JSON.parse(localStorage.getItem(KEY)||'{}');}catch(e){return {};}}
  function save(s){try{localStorage.setItem(KEY,JSON.stringify(s));}catch(e){}}
  function paint(){var s=state();
    panel.querySelectorAll('[data-a11y]').forEach(function(b){
      var k=b.getAttribute('data-a11y'), on=!!s[k];
      root.classList.toggle('a11y-'+k,on); b.setAttribute('aria-pressed',on);});}
  function toggle(open){
    if(open===undefined)open=panel.hidden;
    panel.hidden=!open; btn.setAttribute('aria-expanded',open);
    if(open)panel.querySelector('[data-a11y]').focus();}
  btn.addEventListener('click',function(){toggle();});
  panel.addEventListener('click',function(e){
    var b=e.target.closest('[data-a11y]'); if(!b)return;
    var k=b.getAttribute('data-a11y'), s=state();
    s[k]=!s[k];
    if(k==='bigtext'&&s[k])s.bigtext2=false;
    if(k==='bigtext2'&&s[k])s.bigtext=false;
    save(s); paint();
    /* collapse once a mode is chosen — a panel left open parks a stack of
       buttons over the bottom of the page on a phone (owner, 2026-08-28).
       The choice is persisted and re-painted, so reopening shows what is on. */
    toggle(false); btn.focus();});
  document.getElementById('a11yReset').addEventListener('click',function(){
    save({}); ['bigtext','bigtext2','contrast','nomotion','underline','readable']
      .forEach(function(k){root.classList.remove('a11y-'+k);}); paint();});
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape'&&!panel.hidden){toggle(false);btn.focus();}});
  document.addEventListener('click',function(e){
    if(!panel.hidden&&!panel.contains(e.target)&&e.target!==btn)toggle(false);});
  paint();
})();
</script>"""
