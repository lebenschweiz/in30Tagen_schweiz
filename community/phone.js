/* Required lead phone: mobile numbers from CH, DE, AT, LU only (existing policy).
   Bundled libphonenumber-js/mobile metadata, version 1.13.19, MIT license.
   Format/type checks cannot verify ownership or actual reachability. */
(function(){
  'use strict';
  var COUNTRIES=['CH','DE','AT','LU'];
  var EXAMPLE='+49 151 23456789';
  var ALLOWED='der Schweiz (+41), Deutschland (+49), Österreich (+43) oder Luxemburg (+352)';
  var EMPTY='Bitte gib deine Handynummer mit Ländervorwahl an, z. B. '+EXAMPLE+'.';
  function fail(msg){return {ok:false,value:'',msg:msg};}
  function check(raw){
    var v=String(raw == null ? '' : raw).trim();
    if(!v || /^(?:\+|00)(?:41|49|43|352)?\s*$/.test(v)) return {ok:true,value:'',msg:''};
    // Do not silently discard letters, extensions, extra + signs or arbitrary punctuation.
    if(!/^\+?[\d\s().-]+$/.test(v)) return fail('Bitte prüfe die Telefonnummer: nur Ziffern und übliche Trennzeichen sind erlaubt.');
    if(!window.libphonenumber) return fail('Die Nummernprüfung ist vorübergehend nicht verfügbar. Bitte lade die Seite neu.');
    v=v.replace(/\(0\)/g,'');
    var compact=v.replace(/[\s().-]/g,'');
    if(compact.indexOf('00')===0) compact='+'+compact.slice(2);
    var parse=window.libphonenumber.parsePhoneNumberFromString;
    var numbers=[];
    function add(p){
      if(p && COUNTRIES.indexOf(p.country)!==-1 && p.isValid() && p.getType()==='MOBILE' && !/0{7,}$/.test(p.nationalNumber) && numbers.indexOf(p.number)===-1) numbers.push(p.number);
    }
    if(compact.charAt(0)==='+'){
      // Accept an explicitly formatted national trunk zero after the calling code.
      compact=compact.replace(/^\+(41|49|43|352)0/, '+$1');
      add(parse(compact,{extract:false}));
    } else {
      COUNTRIES.forEach(function(c){add(parse(compact,{defaultCountry:c,extract:false}));});
    }
    if(numbers.length===1) return {ok:true,value:numbers[0],msg:''};
    if(numbers.length>1) return fail('Bitte ergänze die Ländervorwahl, damit wir die Nummer eindeutig zuordnen können.');
    return fail('Bitte gib eine gültige Handynummer aus '+ALLOWED+' an, z. B. '+EXAMPLE+'.');
  }
  window.LPPhone={
    check:check,
    normalize:function(v){var c=check(v);return c.ok?c.value:'';},
    valid:function(v){var c=check(v);return c.ok&&!!c.value;},
    required:function(v){var c=check(v);return c.ok&&c.value?c:fail(c.msg||EMPTY);}
  };
  function hint(inp,txt){
    if(!inp.id) inp.id='lp-phone-'+Array.prototype.indexOf.call(document.querySelectorAll('input[type=tel]'),inp);
    var id=inp.id+'-hint', h=document.getElementById(id);
    if(!h){h=document.createElement('p');h.id=id;h.setAttribute('role','alert');
      h.style.cssText='font-size:13px;line-height:1.4;margin:6px 0 0;color:inherit;display:none';
      inp.insertAdjacentElement('afterend',h);
      var desc=(inp.getAttribute('aria-describedby')||'').split(/\s+/).filter(Boolean);
      if(desc.indexOf(id)===-1){desc.push(id);inp.setAttribute('aria-describedby',desc.join(' '));}
    }
    h.textContent=txt||'';h.style.display=txt?'block':'none';
    if(txt){inp.setAttribute('aria-invalid','true');inp.setCustomValidity(txt);}
    else{inp.removeAttribute('aria-invalid');inp.setCustomValidity('');}
  }
  function init(inp){
    inp.placeholder=EXAMPLE;inp.setAttribute('inputmode','tel');inp.setAttribute('autocomplete','tel');
    inp.addEventListener('input',function(){inp.setCustomValidity('');if(inp.hasAttribute('aria-invalid')) hint(inp,'');});
    inp.addEventListener('blur',function(){var c=inp.required?window.LPPhone.required(inp.value):check(inp.value);if(c.ok&&c.value) inp.value=c.value;hint(inp,c.msg);});
  }
  document.querySelectorAll('input[type=tel]').forEach(init);
  // Capture before any existing form handler; invalid/empty required numbers cannot be submitted.
  document.addEventListener('submit',function(e){
    if(!e.target || !e.target.querySelectorAll) return;
    if(e.target.hasAttribute && e.target.hasAttribute('data-phone-self')) return; // Formular prüft selbst in Feldreihenfolge
    var bad=null;
    e.target.querySelectorAll('input[type=tel]').forEach(function(inp){
      var c=inp.required?window.LPPhone.required(inp.value):check(inp.value);
      if(c.ok){if(c.value) inp.value=c.value;hint(inp,'');}
      else{bad=bad||inp;hint(inp,c.msg);}
    });
    if(bad){e.preventDefault();e.stopImmediatePropagation();bad.focus();}
  },true);
})();
