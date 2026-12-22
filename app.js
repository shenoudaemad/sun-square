/* Sun square: land needed to generate a country's electricity from solar. */
(function () {
  "use strict";
  var D = window.SUN;
  var $ = function (id) { return document.getElementById(id); };
  function lang() { return document.documentElement.getAttribute("data-lang"); }
  function n(v) { return v.toLocaleString("en-US"); }

  var eg = D.rows[0];
  var featured = ["Egypt", "Germany", "Japan", "United States", "China"];
  var feats = featured.map(function (name) {
    return D.rows.filter(function (r) { return r.en === name; })[0];
  });

  function render() {
    var l = lang();
    $("km2").textContent = n(Math.round(eg.km2));
    $("side").textContent = eg.side;
    $("side2").textContent = eg.side;
    $("side-en").textContent = eg.side;
    $("side2-en").textContent = eg.side;
    $("twh").textContent = n(eg.twh);
    $("twh-en").textContent = n(eg.twh);
    $("share").textContent = (eg.km2 / 1001450 * 100).toFixed(3) + "%";

    var body = $("tbody");
    body.innerHTML = "";
    D.rows.forEach(function (r) {
      var tr = document.createElement("tr");
      tr.innerHTML = "<td class='" + (r.en === "Egypt" ? "eg" : "") + "'>" + (l === "ar" ? r.ar : r.en) + "</td>" +
        "<td>" + n(r.twh) + "</td><td>" + n(Math.round(r.km2)) + "</td><td>" + r.side + "</td>";
      body.appendChild(tr);
    });
    draw();
  }

  // concentric squares to scale
  var W = 800, H = 420, PAD = 26;
  var maxSide = Math.max.apply(null, feats.map(function (r) { return r.side; }));
  var scale = (Math.min(W, H) - PAD * 2) / maxSide;
  var svg = document.getElementById("chart");
  var NS = "http://www.w3.org/2000/svg";
  var COLORS = { "Egypt": "#c9741a", "Germany": "#1f3a5f", "Japan": "#2f6f4e", "United States": "#7a3f8a", "China": "#8a2f2f" };
  function el(t, a, txt) {
    var e = document.createElementNS(NS, t);
    for (var k in a) if (a.hasOwnProperty(k)) e.setAttribute(k, a[k]);
    if (txt !== undefined) e.textContent = txt;
    svg.appendChild(e);
  }
  function draw() {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var l = lang();
    var list = feats.slice().sort(function (a, b) { return a.side - b.side; });
    var gap = 26, baseY = H - 46;
    var total = list.reduce(function (t, r) { return t + r.side; }, 0) * 1 + gap * (list.length - 1);
    var avail = W - PAD * 2;
    var k = (avail - gap * (list.length - 1)) / list.reduce(function (t, r) { return t + r.side; }, 0);
    var x = PAD;
    list.forEach(function (r) {
      var s = r.side * k;
      el("rect", {
        x: x, y: baseY - s, width: s, height: s,
        fill: COLORS[r.en], "fill-opacity": 0.12, stroke: COLORS[r.en], "stroke-width": 2, rx: 2
      });
      el("text", { x: x + s / 2, y: baseY - s - 8, "text-anchor": "middle", "font-size": 11.5, "font-weight": 700, fill: COLORS[r.en] },
        l === "ar" ? r.ar : r.en);
      el("text", { x: x + s / 2, y: baseY + 16, "text-anchor": "middle", "font-size": 11, fill: "#6b6455" }, r.side + " km");
      x += s + gap;
    });
    el("line", { x1: PAD, x2: W - PAD, y1: baseY, y2: baseY, stroke: "#d8d1c2", "stroke-width": 1 });
  }

  var btn = $("langbtn");
  function setLang(l) {
    document.documentElement.setAttribute("data-lang", l);
    document.documentElement.setAttribute("lang", l);
    document.documentElement.setAttribute("dir", l === "ar" ? "rtl" : "ltr");
    btn.textContent = l === "ar" ? "English" : "العربية";
    render();
  }
  btn.addEventListener("click", function () { setLang(lang() === "ar" ? "en" : "ar"); });
  render();
  var q = new URLSearchParams(window.location.search).get("lang");
  if (q === "en" || q === "ar") setLang(q);
  window.__sun = { egypt: eg, rows: D.rows.length, yield: D.yield_m2 };
})();
