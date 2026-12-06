/* Telefonnummer immer im Format +49 … (Eugen 2026-10-20): Feld startet mit "+49 ",
   0151… -> +49151…, 0049… -> +49…, Ländervorwahlen mit + bleiben erhalten. */
(function(){
  var PRE='+49 ';
  function norm(v){
    v=(v||'').trim(); if(!v) return '';
    var plus=/^\s*(\+|00)/.test(v);
    var d=v.replace(/\D/g,'');
    if(v.trim().indexOf('00')===0) d=d.slice(2);
    if(!plus){ d=d.replace(/^0+/,''); if(d.indexOf('49')!==0||d.length<11) d='49'+d; }
    if(d==='49'||!d) return '';
    return '+'+d;
  }
  function valid(v){ return /^\+[1-9]\d{7,14}$/.test(v); }
  function hint(inp,show){
    var id=inp.id?inp.id+'-hint':null, h=id&&document.getElementById(id);
    if(!h&&id){ h=document.createElement('p'); h.id=id; h.style.cssText='font-size:12px;margin:4px 0 0;color:#EAD59A;display:none';
      h.textContent='Bitte mit Ländervorwahl angeben, z.B. +49 151 23456789'; inp.insertAdjacentElement('afterend',h); }
    if(h) h.style.display=show?'block':'none';
  }
  var tels=document.querySelectorAll('input[type=tel]');
  tels.forEach(function(inp,i){
    if(!inp.id) inp.id='tel'+i;
    inp.placeholder='+49 151 23456789';
    if(!inp.value) inp.value=PRE;
    inp.addEventListener('focus',function(){ if(!inp.value.trim()) inp.value=PRE; });
    inp.addEventListener('blur',function(){ var n=norm(inp.value); if(n){ inp.value=n; hint(inp,!valid(n)); } });
  });
  document.addEventListener('submit',function(e){
    var bad=null;
    e.target.querySelectorAll('input[type=tel]').forEach(function(inp){
      var n=norm(inp.value); inp.value=n;
      if((inp.required&&!n)||(n&&!valid(n))){ bad=bad||inp; hint(inp,true); } else hint(inp,false);
    });
    if(bad){ e.preventDefault(); e.stopPropagation(); e.stopImmediatePropagation(); if(!bad.value) bad.value=PRE; bad.focus(); }
  },true);
})();
