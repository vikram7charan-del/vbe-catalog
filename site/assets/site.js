/* VBE कैटलॉग — खोज, कार्ट, कोटेशन-माँग (WhatsApp), अपनी पसंद, PWA. कोई बाहरी लाइब्रेरी नहीं. */
(function () {
  "use strict";
  var R = document.body.getAttribute("data-r") || "";
  var $ = function (s, e) { return (e || document).querySelector(s); };
  var $$ = function (s, e) { return Array.prototype.slice.call((e || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var WA = "919509553600";
  var store = {
    get: function (k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };

  /* ───── कार्ट ───── */
  var cart = store.get("vbe-cart", []);
  function save() { store.set("vbe-cart", cart); badge(); }
  function count() { return cart.reduce(function (a, l) { return a + (+l.qty || 1); }, 0); }
  function badge() {
    var n = cart.length;
    $$("[data-cn]").forEach(function (b) { b.textContent = n; b.hidden = !n; });
  }
  var ICS = '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">';
  function add(line) {
    var same = cart.filter(function (l) { return l.k === line.k && (l.v || "") === (line.v || "") && (l.note || "") === (line.note || ""); })[0];
    if (same && line.k !== "custom") same.qty = (+same.qty || 1) + (+line.qty || 1); else cart.push(line);
    save(); toast("✓ सूची में जुड़ा");
  }
  function toast(t) {
    var d = document.createElement("div"); d.className = "toast"; d.textContent = t; document.body.appendChild(d);
    setTimeout(function () { d.remove(); }, 1600);
    if (navigator.vibrate) try { navigator.vibrate(15); } catch (e) {}
  }

  /* ───── खोज ───── */
  var D = null, loading = null;
  function data() {
    if (D) return Promise.resolve(D);
    if (!loading) loading = fetch(R + "data.json").then(function (r) { return r.json(); }).then(function (j) {
      j.c.forEach(function (c) { j.cat = j.cat || {}; j.cat[c.k] = c; });
      j.i.forEach(function (it) {
        var c = j.cat[it.c] || {}, s = j.s[it.c + "." + it.s] || ["", ""];
        it._h = norm([it.hi, it.en, c.hi, c.en, s[0], s[1], (it.v || []).join(" ")].join(" "));
        it._n = norm(it.hi + " " + it.en);
      });
      D = j; return j;
    });
    return loading;
  }
  function norm(s) {
    return String(s || "").toLowerCase().normalize("NFC")
      .replace(/़/g, "").replace(/ँ/g, "ं").replace(/[।॥]/g, " ")
      .replace(/[^ऀ-ॿa-z0-9]+/g, " ").replace(/\s+/g, " ").trim();
  }
  function lev(a, b, max) {
    if (Math.abs(a.length - b.length) > max) return max + 1;
    var p = [], i, j;
    for (j = 0; j <= b.length; j++) p[j] = j;
    for (i = 1; i <= a.length; i++) {
      var c = [i], best = i;
      for (j = 1; j <= b.length; j++) {
        c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (c[j] < best) best = c[j];
      }
      if (best > max) return max + 1;
      p = c;
    }
    return p[b.length];
  }
  function search(q) {
    var toks = norm(q).split(" ").filter(Boolean);
    if (!toks.length) return [];
    var groups = toks.map(function (t) { var g = [t]; if (D.a[t]) g = g.concat(norm(D.a[t]).split(" ")); return g; });
    var out = [];
    D.i.forEach(function (it) {
      var sc = 0, hit = 0, words = it._h.split(" ");
      groups.forEach(function (g) {
        var best = 0;
        g.forEach(function (t) {
          var s = 0;
          if (t.length <= 2) { if ((" " + it._n + " ").indexOf(" " + t + " ") >= 0) s = 6; else if ((" " + it._h + " ").indexOf(" " + t + " ") >= 0) s = 3; }
          else if ((" " + it._n).indexOf(" " + t) >= 0) s = 6;
          else if (it._n.indexOf(t) >= 0) s = 4;
          else if ((" " + it._h).indexOf(" " + t) >= 0) s = 3;
          else if (t.length > 2 && it._h.indexOf(t) >= 0) s = 2;
          else if (/^[a-z]{4,}$/.test(t)) {
            var m = t.length > 6 ? 2 : 1;
            for (var w = 0; w < words.length; w++) if (/^[a-z]/.test(words[w]) && lev(t, words[w], m) <= m) { s = 1.5; break; }
          }
          if (s > best) best = s;
        });
        if (best) { hit++; sc += best; }
      });
      if (hit && hit >= Math.ceil(groups.length / 2)) out.push([sc + hit * 2 + (it.o ? .5 : 0), it]);
    });
    out.sort(function (a, b) { return b[0] - a[0]; });
    return out.slice(0, 40).map(function (x) { return x[1]; });
  }
  function thumb(it) {
    var c = (D && D.cat[it.c]) || {};
    return '<span class="si">' + (it.p ? '<img src="' + R + it.p + '-400.webp" alt="" loading="lazy">' : (c.ic ? ICS + c.ic + "</svg>" : "")) + "</span>";
  }
  function showRes() {
    var q = $("#sQ").value, box = $("#sR");
    if (!q.trim()) { box.innerHTML = '<p class="shint">हिंदी या English में लिखें — जैसे <b>पलंग</b>, <b>palang</b>, <b>RO</b>, <b>kursi</b>, <b>masala</b></p>' + cats(); return; }
    var r = search(q);
    if (!r.length) {
      box.innerHTML = '<p class="shint">"' + esc(q) + '" नहीं मिला — पर हम बहुत कुछ ला/बना सकते हैं।<br><br>' +
        '<a class="btn gold" href="https://wa.me/' + WA + "?text=" + encodeURIComponent("नमस्ते, मुझे यह चाहिए: " + q) + '">WhatsApp पर पूछें</a></p>' + cats();
      return;
    }
    box.innerHTML = r.map(function (it) {
      var c = D.cat[it.c] || {};
      return '<a class="sr" role="option" href="' + R + "i/" + it.k + '.html">' + thumb(it) + "<span><b>" + esc(it.hi) + "</b><small>" + esc(it.en) + "</small><br><em>" + esc(c.hi || "") + (it.o ? " · हम बनाते हैं" : "") + "</em></span></a>";
    }).join("");
  }
  function cats() { return '<div class="sc">' + D.c.map(function (c) { return '<a href="' + R + "c/" + c.k + '.html">' + esc(c.hi) + "</a>"; }).join("") + "</div>"; }
  function openSearch() {
    var b = $("#sBox"); if (!b) return;
    b.hidden = false; document.body.style.overflow = "hidden";
    var i = $("#sQ"); i.focus();
    data().then(showRes);
    history.pushState({ s: 1 }, "");
  }
  function closeSearch() { var b = $("#sBox"); if (b && !b.hidden) { b.hidden = true; document.body.style.overflow = ""; } }

  /* ───── वस्तु पेज ───── */
  function itemPage() {
    var m = $("main.item"); if (!m) return;
    var v = "";
    $$("#vOpt .opt").forEach(function (b) {
      b.addEventListener("click", function () {
        var on = !b.classList.contains("on");
        $$("#vOpt .opt").forEach(function (x) { x.classList.remove("on"); });
        if (on) b.classList.add("on"); v = on ? b.getAttribute("data-v") : "";
        var sm = $("#vSum"); if (sm) sm.textContent = "चुना: " + (v || "—");
      });
    });
    $$(".ctl button[data-q]", m).forEach(function (b) {
      b.addEventListener("click", function () { var i = $("#qN"); if (i) i.value = Math.max(1, (+i.value || 1) + (+b.getAttribute("data-q"))); });
    });
    $("#addC").addEventListener("click", function () {
      var img = $(".gal-m img"), q = $("#qN"), nt = $("#nT");
      add({ k: m.getAttribute("data-k"), hi: m.getAttribute("data-hi"), en: m.getAttribute("data-en"), qty: Math.max(1, +(q && q.value) || 1), v: v,
        note: ((nt && nt.value) || "").trim(), p: img ? img.getAttribute("src").replace(/[-]800\.webp$/, "").replace(/^(\.\.\/)+/, "") : "" });
    });
    $$(".th").forEach(function (t, i) {
      if (!i) t.classList.add("on");
      t.addEventListener("click", function () {
        var p = t.getAttribute("data-p"), im = $(".gal-m img");
        if (im) { im.src = p + "-800.webp"; im.srcset = p + "-800.webp 800w, " + p + "-1600.webp 1600w"; }
        $$(".th").forEach(function (x) { x.classList.remove("on"); }); t.classList.add("on");
      });
    });
  }

  /* ───── श्रेणी पेज ───── */
  function catPage() {
    var ch = $("#chips"); if (!ch) return;
    $$(".chip", ch).forEach(function (b) {
      b.addEventListener("click", function () {
        var s = b.getAttribute("data-s");
        $$(".chip", ch).forEach(function (x) { x.classList.toggle("on", x === b); });
        $$("#grid .card").forEach(function (c) { c.hidden = !!s && c.getAttribute("data-s") !== s; });
      });
    });
  }

  /* ───── कार्ट पेज ───── */
  function code() {
    var c = store.get("vbe-qc", null), d = new Date();
    var ymd = String(d.getFullYear()).slice(2) + ("0" + (d.getMonth() + 1)).slice(-2) + ("0" + d.getDate()).slice(-2);
    if (!c || c.d !== ymd) {
      var a = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789", s = "";
      for (var i = 0; i < 4; i++) s += a[Math.floor(Math.random() * a.length)];
      c = { d: ymd, c: "VBE-Q-" + ymd + "-" + s }; store.set("vbe-qc", c);
    }
    return c.c;
  }
  function who() { return { n: ($("#wN") || {}).value || "", m: ($("#wM") || {}).value || "", o: ($("#wO") || {}).value || "", p: ($("#wP") || {}).value || "", d: ($("#wD") || {}).value || "" }; }
  function waText() {
    var w = who(), L = ["नमस्ते, Vande Bharat Enterprises — कृपया कोटेशन भेजें।", "माँग: " + code(), ""];
    cart.forEach(function (l, i) {
      var x = [l.v, l.note].filter(Boolean).join("; ");
      L.push((i + 1) + ". " + l.hi + (l.en ? " (" + l.en + ")" : "") + " × " + (l.qty || 1) + (x ? " — " + x : "") + " [" + l.k + "]");
    });
    L.push("");
    if (w.n) L.push("नाम: " + w.n);
    if (w.m) L.push("मोबाइल: " + w.m);
    if (w.o) L.push("संस्था: " + w.o);
    if (w.p) L.push("जगह: " + w.p);
    if (w.d) L.push("कब तक: " + w.d);
    L.push("(ऑनलाइन कैटलॉग से)");
    return L.join("\n");
  }
  function renderCart() {
    var box = $("#cartL"); if (!box) return;
    var wb = $("#who"), dk = $("#cDock"), sm = $("#cSum");
    if (sm) sm.textContent = cart.length ? cart.length + " सामान · कुल " + count() + " नग" : "जो चाहिए वो चुनिए, कोटेशन हम भेजेंगे";
    if (!cart.length) { box.innerHTML = '<p class="empty">सूची ख़ाली है। <a href="index.html">सामान देखें</a></p>'; wb.hidden = true; if (dk) dk.hidden = true; return; }
    wb.hidden = false; if (dk) dk.hidden = false;
    var lst = ICS + '<path d="M7 4h10l2 3v13H5V7z"/><path d="M9 11h6M9 15h4"/></svg>';
    box.innerHTML = cart.map(function (l, i) {
      var p = l.p ? '<img src="' + R + l.p + '-400.webp" alt="">' : lst;
      var link = l.k === "custom" ? "custom.html" : "i/" + l.k + ".html";
      return '<div class="cl"><span class="si">' + p + '</span><div><a href="' + link + '"><b>' + esc(l.hi) + "</b></a><small>" + esc(l.en || "") + (l.v ? " · " + esc(l.v) : "") + "</small>" +
        '<div class="ctl"><button data-i="' + i + '" data-q="-1" aria-label="एक कम">−</button><input data-i="' + i + '" type="number" min="1" value="' + (l.qty || 1) + '" inputmode="numeric" aria-label="संख्या"><button data-i="' + i + '" data-q="1" aria-label="एक ज़्यादा">+</button>' +
        '<button class="rm" data-rm="' + i + '">हटाएँ</button></div><textarea data-n="' + i + '" rows="1" placeholder="नोट: नाप, रंग, किस्म…">' + esc(l.note || "") + "</textarea></div></div>";
    }).join("");
    $$("button[data-q]", box).forEach(function (b) { b.onclick = function () { var l = cart[+b.getAttribute("data-i")]; l.qty = Math.max(1, (+l.qty || 1) + (+b.getAttribute("data-q"))); save(); renderCart(); }; });
    $$("input[data-i]", box).forEach(function (n) { n.onchange = function () { cart[+n.getAttribute("data-i")].qty = Math.max(1, +n.value || 1); save(); renderCart(); }; });
    $$("button[data-rm]", box).forEach(function (b) { b.onclick = function () { cart.splice(+b.getAttribute("data-rm"), 1); save(); renderCart(); }; });
    $$("textarea[data-n]", box).forEach(function (t) { t.oninput = function () { cart[+t.getAttribute("data-n")].note = t.value; save(); }; });
  }
  function sheetHTML() {
    var w = who(), d = new Date();
    var rows = cart.map(function (l, i) { return "<tr><td>" + (i + 1) + "</td><td><b>" + esc(l.hi) + "</b><br>" + esc(l.en || "") + "</td><td>" + esc([l.v, l.note].filter(Boolean).join("; ")) + "</td><td>" + (l.qty || 1) + "</td></tr>"; }).join("");
    return '<div class="sh-h"><div><h1>कोटेशन-माँग</h1><div>Quotation request · ' + esc(code()) + '</div></div><div style="text-align:right"><b>Vande Bharat Enterprises</b><br>बाड़मेर, राजस्थान<br>WhatsApp 9509553600<br>' + d.toLocaleDateString("hi-IN") + "</div></div>" +
      '<div class="who-p">' + [["नाम", w.n], ["मोबाइल", w.m], ["संस्था", w.o], ["जगह", w.p], ["कब तक", w.d]].filter(function (x) { return x[1]; }).map(function (x) { return "<b>" + x[0] + ":</b> " + esc(x[1]); }).join(" &nbsp; ") + "</div>" +
      "<table><thead><tr><th>#</th><th>सामान</th><th>किस्म / नोट</th><th>संख्या</th></tr></thead><tbody>" + rows + "</tbody></table>" +
      '<p class="ft-p">यह माँग-पत्र ऑनलाइन कैटलॉग से बना है। पूरा कोटेशन Vande Bharat Enterprises भेजेगा।</p>';
  }
  function cartPage() {
    if (!$("#cartL")) return;
    var w = store.get("vbe-who", {});
    [["#wN", "n"], ["#wM", "m"], ["#wO", "o"], ["#wP", "p"], ["#wD", "d"]].forEach(function (x) { var e = $(x[0]); if (!e) return; e.value = w[x[1]] || ""; e.oninput = function () { store.set("vbe-who", who()); }; });
    renderCart();
    $("#sendWA").onclick = function () {
      if (!who().n.trim()) { $("#wN").focus(); toast("कृपया अपना नाम लिखें"); return; }
      window.open("https://wa.me/" + WA + "?text=" + encodeURIComponent(waText()), "_blank", "noopener");
    };
    $("#prn").onclick = function () { $("#sheet").innerHTML = sheetHTML(); try { window.print(); } catch (e) {} };
    $("#clr").onclick = function () { if (confirm("पूरी सूची ख़ाली करें?")) { cart = []; save(); store.set("vbe-qc", null); renderCart(); } };
  }

  /* ───── अपनी पसंद ───── */
  function customPage() {
    var f = $("#cf"); if (!f) return;
    var PH = { furn: 1, ro: 1, seat: 1, it: 1, int: 1 };
    function grp() { var o = $("#cT").selectedOptions[0]; return o ? o.getAttribute("data-g") : "any"; }
    function picks(fs) { return $$("button.on", fs).map(function (b) { return b.textContent.trim(); }); }
    function summ() {
      var out = [];
      $$("fieldset", f).forEach(function (fs) { if (fs.hidden) return; var on = picks(fs); if (on.length) out.push(on.join(", ")); });
      var sz = $("#cS").value.trim(); if (sz) out.push(sz);
      var q = +$("#cQ").value || 1; if (q > 1) out.push(q + " नग");
      var el = $("#cPick"); if (el) el.textContent = $("#cT").value + (out.length ? " · " + out.join(" · ") : "");
    }
    function show() {
      var g = grp(), ph = PH[g] ? g : "any";
      $$("fieldset", f).forEach(function (fs) { fs.hidden = fs.getAttribute("data-g") !== g; });
      $$("[data-ph]").forEach(function (x) { x.hidden = x.getAttribute("data-ph") !== ph; });
      summ();
    }
    $("#cT").onchange = show;
    $$("[data-n]", f).forEach(function (cs) {
      var multi = cs.classList.contains("m");
      $$("button", cs).forEach(function (b) {
        b.onclick = function () {
          if (!multi) $$("button", cs).forEach(function (x) { x.classList.remove("on"); });
          b.classList.toggle("on", multi ? !b.classList.contains("on") : true);
          var t = b.getAttribute("data-t");
          if (t) $$("[data-tn]").forEach(function (pth) { pth.setAttribute("fill", t); });
          summ();
        };
      });
    });
    $("#cS").oninput = summ; $("#cQ").oninput = summ;
    show();
    f.onsubmit = function (e) {
      e.preventDefault();
      var parts = [];
      $$("fieldset", f).forEach(function (fs) {
        if (fs.hidden) return;
        var on = picks(fs);
        if (on.length) parts.push($("legend", fs).textContent + ": " + on.join(", "));
      });
      var sz = $("#cS").value.trim(), nt = $("#cNote").value.trim();
      if (sz) parts.push("नाप: " + sz);
      if (nt) parts.push(nt);
      add({ k: "custom", hi: "अपनी पसंद से — " + $("#cT").value, en: "Made to order", qty: Math.max(1, +$("#cQ").value || 1), v: "", note: parts.join("; "), p: "" });
      setTimeout(function () { location.href = R + "cart.html"; }, 700);
    };
  }

  /* ───── कार्ड ───── */
  function cardPage() {
    var b = $("#shr"); if (!b) return;
    var url = location.href.replace(/card\.html.*$/, "");
    b.onclick = function () {
      var d = { title: "Vande Bharat Enterprises — कैटलॉग", text: "हमारा डिजिटल कैटलॉग — सामान चुनें और कोटेशन माँगें:", url: url };
      if (navigator.share) navigator.share(d).catch(function () {});
      else window.open("https://wa.me/?text=" + encodeURIComponent(d.text + " " + url), "_blank", "noopener");
    };
    var p = $("#pcard"); if (p) p.onclick = function () { document.body.classList.add("pcard"); try { window.print(); } catch (e) {} setTimeout(function () { document.body.classList.remove("pcard"); }, 500); };
  }

  /* ───── शुरू ───── */
  document.addEventListener("DOMContentLoaded", function () {
    badge(); itemPage(); catPage(); cartPage(); customPage(); cardPage();
    ["#sBtn", "#sBtn2", "#sBtn3"].forEach(function (s) { var b = $(s); if (b) b.addEventListener("click", openSearch); });
    var x = $("#sX"); if (x) x.onclick = function () { closeSearch(); if (history.state && history.state.s) history.back(); };
    var q = $("#sQ"), t;
    if (q) q.addEventListener("input", function () { clearTimeout(t); t = setTimeout(function () { data().then(showRes); }, 120); });
    window.addEventListener("popstate", closeSearch);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeSearch(); if (e.key === "/" && document.activeElement.tagName !== "INPUT" && document.activeElement.tagName !== "TEXTAREA") { e.preventDefault(); openSearch(); } });
    try { if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register(R + "sw.js").catch(function () {}); } catch (e) {}
  });
})();
