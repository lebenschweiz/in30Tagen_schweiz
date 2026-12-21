/* Handynummer prüfen (Johannes 2026-12-21): nur Schweiz, Deutschland, Österreich, Luxemburg,
   und nur Handynummern mit richtiger Länge. Gespeichert wird immer im Format +41791234567.
   Eingaben wie 0151…, 0041 79…, +49 (0)151…, 079 123 45 67 werden umgewandelt.
   Gilt für alle input[type=tel] der Seite; window.LPPhone.check(wert) für eigene Prüfungen. */
(function(){
  var PRE='+49 ';
  // Ländervorwahl -> Muster für die Handynummer ohne führende 0 (nationale Nummer)
  var LAND={
    '41':{name:'Schweiz',re:/^7[5-9]\d{7}$/,pre:/^7[5-9]/,min:9,bsp:'+41 79 123 45 67'},
    '49':{name:'Deutschland',re:/^1(5\d{9}|[67]\d{8,9})$/,pre:/^1[5-7]/,min:10,bsp:'+49 151 23456789'},
    '43':{name:'Österreich',re:/^6[5-9]\d{7,11}$/,pre:/^6[5-9]/,min:10,bsp:'+43 664 1234567'},
    '352':{name:'Luxemburg',re:/^6[2-9]1\d{6}$/,pre:/^6[2-9]1/,min:9,bsp:'+352 621 123 456'}
  };
  var ERLAUBT='Schweiz (+41), Deutschland (+49), Österreich (+43) oder Luxemburg (+352)';
  function split(d){ // d = Ziffern nach dem +
    if(d.indexOf('352')===0) return ['352',d.slice(3)];
    var k=d.slice(0,2); if(LAND[k]) return [k,d.slice(2)];
    return [null,d];
  }
  function norm(v){
    v=(v||'').replace(/\(0\)/g,'').trim(); if(!v) return '';
    var plus=/^(\+|00)/.test(v), d=v.replace(/\D/g,'');
    if(!plus&&!d) return '';
    if(v.indexOf('00')===0) d=d.slice(2);
    if(!plus){
      d=d.replace(/^0+/,'');
      if(!d) return '';
      // ohne Ländervorwahl: Schweizer (07x, 10 Ziffern) erkennen, sonst Deutschland
      if(/^7[5-9]\d{7}$/.test(d)) d='41'+d;
      else if(!split(d)[0]||d.length<9) d='49'+d;
    }
    var s=split(d); if(s[0]) d=s[0]+s[1].replace(/^0+/,'');
    if(LAND[d]) return '';
    return '+'+d;
  }
  // {ok, value, msg}; leer = ok (Pflicht prüft das Formular)
  function check(v){
    var n=norm(v); if(!n) return {ok:true,value:'',msg:''};
    var s=split(n.slice(1));
    if(!s[0]) return {ok:false,value:n,msg:'Bitte gib eine Handynummer aus der '+ERLAUBT+' an.'};
    var L=LAND[s[0]];
    if(!L.re.test(s[1])){
      var why=!L.pre.test(s[1])?'Das ist keine Handynummer aus '+(s[0]==='41'?'der ':'')+L.name+'. ':(s[1].length<L.min?'Die Nummer ist zu kurz. ':'Die Nummer ist zu lang. ');
      return {ok:false,value:n,msg:why+'Beispiel: '+L.bsp};
    }
    return {ok:true,value:n,msg:''};
  }
  window.LPPhone={normalize:norm,check:check,valid:function(v){var c=check(v);return c.ok&&!!c.value;}};
  function hint(inp,txt){
    var id=inp.id+'-hint', h=document.getElementById(id);
    if(!h){ h=document.createElement('p'); h.id=id; h.setAttribute('role','alert');
      h.style.cssText='font-size:13px;line-height:1.4;margin:6px 0 0;color:#EAD59A;display:none';
      inp.insertAdjacentElement('afterend',h); }
    h.textContent=txt||''; h.style.display=txt?'block':'none';
    if(txt) inp.setAttribute('aria-invalid','true'); else inp.removeAttribute('aria-invalid');
  }
  var tels=document.querySelectorAll('input[type=tel]');
  tels.forEach(function(inp,i){
    if(!inp.id) inp.id='tel'+i;
    inp.placeholder='+49 151 23456789';
    inp.setAttribute('inputmode','tel');
    if(!inp.value) inp.value=PRE;
    inp.addEventListener('focus',function(){ if(!inp.value.trim()) inp.value=PRE; });
    inp.addEventListener('input',function(){ if(inp.getAttribute('aria-invalid')){ var c=check(inp.value); if(c.ok) hint(inp,''); } });
    inp.addEventListener('blur',function(){ var c=check(inp.value); if(c.value){ inp.value=c.value; hint(inp,c.msg); } else hint(inp,''); });
  });
  document.addEventListener('submit',function(e){
    var bad=null;
    e.target.querySelectorAll('input[type=tel]').forEach(function(inp){
      var c=check(inp.value); inp.value=c.value;
      if(inp.required&&!c.value){ bad=bad||inp; hint(inp,'Bitte gib deine Handynummer an, z. B. +49 151 23456789.'); }
      else if(!c.ok){ bad=bad||inp; hint(inp,c.msg); }
      else hint(inp,'');
    });
    if(bad){ e.preventDefault(); e.stopPropagation(); e.stopImmediatePropagation(); if(!bad.value) bad.value=PRE; bad.focus(); }
  },true);
})();
