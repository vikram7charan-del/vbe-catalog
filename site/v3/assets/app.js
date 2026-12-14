/* VBE वेबसाइट v3 — कार्ट (फ़ोन में याद), WhatsApp कोटेशन, खोज, स्लाइडर। कोई framework नहीं। */
(function(){
"use strict";
var D=window.VBE||{items:[]},ROOT=document.body.getAttribute("data-root")||"",WA="919509553600",
    K="vbe_cart_v1",KW="vbe_who_v1",BY={};
D.items.forEach(function(it){BY[it.m]=it});
function $(s,r){return (r||document).querySelector(s)}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function load(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v&&typeof v==="object"?v:d}catch(e){return d}}
function save(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function cart(){var c=load(K,{}),o={};Object.keys(c).forEach(function(m){var q=parseInt(c[m],10);if(BY[m]&&q>0)o[m]=Math.min(q,999)});return o}
function setQ(m,q){var c=cart();q=Math.max(0,Math.min(999,q|0));if(q)c[m]=q;else delete c[m];save(K,c);paint()}
function total(){var c=cart(),n=0;Object.keys(c).forEach(function(m){n+=c[m]});return n}
function waUrl(t){return "https://wa.me/"+WA+"?text="+encodeURIComponent(t)}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}

/* संदेश — विक्रम जी का तय रूप */
function quoteMsg(){
  var c=cart(),ms=Object.keys(c),w=load(KW,{}),i=0,L=["नमस्ते विक्रम जी, मुझे इनका कोटेशन चाहिए:"];
  ms.forEach(function(m){i++;L.push(i+". Model "+m+" – "+BY[m].wa+" – मात्रा "+c[m])});
  var who=[w.name,w.unit,w.city].map(function(x){return (x||"").trim()}).filter(Boolean).join(" / ");
  L.push("नाम / यूनिट / शहर: "+(who||"____"));
  return L.join("\n");
}
function askMsg(m){return "नमस्ते विक्रम जी, मुझे Model "+m+" – "+BY[m].wa+" के बारे में जानकारी चाहिए।"}

/* गिनती हर जगह */
function paint(){
  var n=total(),c=cart();
  $$("[data-cnt]").forEach(function(e){e.textContent=n;e.hidden=!n});
  var f=$(".fcart");if(f){f.hidden=!n;var nn=$(".n",f);if(nn)nn.textContent=n;f.setAttribute("aria-label","Cart, "+n+" items / कार्ट में "+n)}
  $$("[data-card]").forEach(function(el){
    var m=el.getAttribute("data-card"),q=c[m]||0,a=$(".add",el),s=$(".qty",el);
    if(a)a.hidden=!!q; if(s){s.hidden=!q;var o=$("output",s);if(o)o.textContent=q}
  });
  $$("[data-incart]").forEach(function(e){var m=e.getAttribute("data-incart"),q=c[m]||0;
    e.textContent=q?("✓ "+q+" in cart / कार्ट में "+q):""});
  if($("#cartPage"))drawCart();
  $$('[data-act="quote"]').forEach(function(q){q.href=waUrl(quoteMsg())});
}
function bump(){var f=$(".fcart");if(f){f.classList.remove("bump");void f.offsetWidth;f.classList.add("bump")}}

document.addEventListener("click",function(e){
  var b=e.target.closest("[data-act]");if(!b)return;
  var a=b.getAttribute("data-act"),m=b.getAttribute("data-m"),c=cart();
  if(a==="add"){setQ(m,(c[m]||0)+1);bump()}
  else if(a==="inc"){setQ(m,(c[m]||0)+1)}
  else if(a==="dec"){setQ(m,(c[m]||0)-1)}
  else if(a==="rm"){setQ(m,0)}
  else if(a==="pdadd"){var q=parseInt(($("#pdq")||{}).value,10)||1;setQ(m,(c[m]||0)+q);bump()}
  else if(a==="pdinc"||a==="pddec"){var i=$("#pdq"),v=(parseInt(i.value,10)||1)+(a==="pdinc"?1:-1);i.value=Math.max(1,Math.min(999,v))}
  else if(a==="ask"){if(b.tagName==="A")b.href=waUrl(askMsg(m));else window.open(waUrl(askMsg(m)),"_blank","noopener")}
  else if(a==="quote"){if(!total()){e.preventDefault();return}b.href=waUrl(quoteMsg())}
  else if(a==="clear"){ /* दो बार दबाने पर ख़ाली — confirm() हर जगह नहीं चलता */
    if(b.getAttribute("data-sure")){save(K,{});b.removeAttribute("data-sure");paint()}
    else{b.setAttribute("data-sure","1");var sp=$(".bi",b),old=sp.innerHTML;sp.innerHTML='Press again to clear<span class="h">ख़ाली करने के लिए फिर दबाएँ</span>';
      setTimeout(function(){b.removeAttribute("data-sure");sp.innerHTML=old},4000)}}
  else if(a==="search"){var s=$(".srch");s.hidden=!s.hidden;b.setAttribute("aria-expanded",String(!s.hidden));if(!s.hidden)$("input",s).focus()}
});

/* कार्ट पेज */
function drawCart(){
  var box=$("#cartPage"),c=cart(),ms=Object.keys(c),h="";
  if(!ms.length){h='<div class="empty"><b>Your cart is empty.</b><br>आपका कार्ट ख़ाली है।<br><br><a class="btn btn-o" href="'+ROOT+'index.html">Browse products / सामान देखें</a></div>'}
  else{h='<ul class="cl">'+ms.map(function(m){var it=BY[m];return '<li><div class="ph">'+(it.img?'<img src="'+ROOT+it.img+'" alt="" loading="lazy">':'')+
    '</div><div><div class="m">Model No. '+m+'</div><a class="t bi" href="'+ROOT+it.url+'">'+esc(it.en)+'<span class="h">'+esc(it.hi)+'</span></a>'+
    '<div class="row"><div class="qty" role="group" aria-label="Quantity / मात्रा"><button type="button" data-act="dec" data-m="'+m+'" aria-label="Less / कम">−</button><output>'+c[m]+'</output><button type="button" data-act="inc" data-m="'+m+'" aria-label="More / ज़्यादा">+</button></div>'+
    '<button type="button" class="rm" data-act="rm" data-m="'+m+'">Remove / हटाएँ</button></div></div></li>'}).join("")+'</ul>'}
  box.innerHTML=h;
  var f=$("#cartSend");if(f)f.hidden=!ms.length;
  var pv=$("#msgpv");if(pv)pv.textContent=quoteMsg();
}
var who=$("#who");
if(who){var w=load(KW,{});$$("input",who).forEach(function(i){i.value=w[i.name]||"";i.addEventListener("input",function(){var x=load(KW,{});x[i.name]=i.value.slice(0,60);save(KW,x);var pv=$("#msgpv");if(pv)pv.textContent=quoteMsg()})})}

/* खोज: नाम, SKU या मॉडल नंबर (10-02-01 या 100201) */
function norm(s){return String(s||"").toLowerCase().replace(/[\s\-–_.\/]+/g,"")}
function find(q){
  var n=norm(q),words=String(q).toLowerCase().split(/\s+/).filter(Boolean);if(!n)return[];
  return D.items.filter(function(it){
    var hay=(it.en+" "+it.hi+" "+it.sku+" "+it.m).toLowerCase();
    if(norm(it.m).indexOf(n)===0||norm(it.sku).indexOf(n)>-1)return true;
    return words.every(function(w){return hay.indexOf(w)>-1||norm(hay).indexOf(norm(w))>-1});
  }).slice(0,12);
}
var si=$("#q");
if(si){var ul=$("#res");si.addEventListener("input",function(){
  var r=find(si.value);
  ul.innerHTML=!si.value.trim()?"":(r.length?r.map(function(it){return '<li><a href="'+ROOT+it.url+'">'+(it.img?'<img src="'+ROOT+it.img+'" alt="">':'<span class="ph0"></span>')+
    '<span><span class="m">Model No. '+it.m+'</span><br><span class="t">'+esc(it.en)+'</span></span></a></li>'}).join(""):'<li class="none">No match. / कुछ नहीं मिला — WhatsApp पर पूछें।</li>');
});
$(".srch form").addEventListener("submit",function(e){e.preventDefault();var r=find(si.value);if(r[0])location.href=ROOT+r[0].url});}

/* स्लाइडर: हर 4 सेकंड, उँगली से भी, नीचे बिंदु, फोटो धीरे-धीरे लोड */
$$(".sld").forEach(function(s){
  var tr=$(".sl-tr",s),cs=$$(".sl-c",tr),dots=$(".sl-d",s),i=0,t=null,paused=false,
      rm=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
  if(cs.length<2){s.classList.add("one");return}
  dots.innerHTML=cs.map(function(_,k){return '<button type="button" aria-label="Photo '+(k+1)+' / फ़ोटो '+(k+1)+'"></button>'}).join("");
  var db=$$("button",dots);
  function place(){var fr=$(".fr",cs[0]);dots.style.top=(fr?fr.offsetHeight-32:8)+"px"}
  function mark(){db.forEach(function(b,k){b.setAttribute("aria-current",k===i?"true":"false")})}
  function go(k,sm){i=(k+cs.length)%cs.length;tr.scrollTo({left:cs[i].offsetLeft,behavior:sm===false||rm?"auto":"smooth"});mark()}
  db.forEach(function(b,k){b.addEventListener("click",function(){go(k);hold()})});
  $$(".sl-a",s).forEach(function(a){a.addEventListener("click",function(){go(i+(a.classList.contains("l")?-1:1));hold()})});
  var st;tr.addEventListener("scroll",function(){clearTimeout(st);st=setTimeout(function(){var k=Math.round(tr.scrollLeft/tr.clientWidth);if(k!==i){i=k;mark()}},80)},{passive:true});
  function tick(){if(!paused&&!document.hidden&&vis)go(i+1)}
  function hold(){paused=true;clearTimeout(s._h);s._h=setTimeout(function(){paused=false},8000)}
  ["touchstart","pointerdown","focusin"].forEach(function(ev){s.addEventListener(ev,hold,{passive:true})});
  s.addEventListener("mouseenter",function(){paused=true});s.addEventListener("mouseleave",function(){paused=false});
  var vis=true;if("IntersectionObserver" in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(s);
  s.addEventListener("keydown",function(e){if(e.key==="ArrowLeft"){go(i-1);hold()}if(e.key==="ArrowRight"){go(i+1);hold()}});
  mark();place();window.addEventListener("resize",place);
  $$("img",s).forEach(function(im){im.addEventListener("load",place)});
  if(!rm)t=setInterval(tick,4000);
});

paint();
window.addEventListener("storage",function(e){if(e.key===K)paint()});
})();
