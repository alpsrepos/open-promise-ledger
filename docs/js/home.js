/* Open Promise Ledger: home page. The four numbers and the table are counted from data/bonds.json,
   the same public file the Bonds page offers for download. The page works without this script:
   the numbers and the first rows are also written into the page. */
(function () {
  "use strict";
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var SHOWN = 8;
  function byId(id) { return document.getElementById(id); }
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function longDate(iso) { var p = iso.split("-"); return parseInt(p[2], 10) + " " + MONTHS[parseInt(p[1], 10) - 1] + " " + p[0]; }
  function distinct(list, key) { var seen = {}, n = 0; list.forEach(function (b) { if (!seen[b[key]]) { seen[b[key]] = 1; n += 1; } }); return n; }
  function years(b) { return b.promises.map(function (p) { return p.observation_date.slice(0, 4); }); }

  function row(b) {
    var tr = el("tr"), th = el("th", b.issuer), td, a, ul;
    th.scope = "row"; tr.appendChild(th);
    td = el("td", null, "mono"); a = el("a", b.isin); a.href = "bonds/" + encodeURIComponent(b.isin) + ".html"; td.appendChild(a); tr.appendChild(td);
    td = el("td"); ul = el("ul", null, "cell-list"); b.promises.forEach(function (p) { ul.appendChild(el("li", p.measure)); }); td.appendChild(ul); tr.appendChild(td);
    td = el("td"); ul = el("ul", null, "cell-list");
    b.promises.forEach(function (p) { var li = el("li"), t = el("time", longDate(p.observation_date)); t.dateTime = p.observation_date; li.appendChild(t); ul.appendChild(li); });
    td.appendChild(ul); tr.appendChild(td);
    tr.appendChild(el("td", b.country));
    return tr;
  }

  function start(bonds) {
    var body = byId("home-rows"), count = byId("home-count"), chips = byId("chips"), current = "all", allYears = {};
    byId("n-bonds").textContent = bonds.length;
    byId("n-issuers").textContent = distinct(bonds, "issuer");
    byId("n-promises").textContent = bonds.reduce(function (n, b) { return n + b.promises.length; }, 0);
    byId("n-countries").textContent = distinct(bonds, "country");
    bonds.forEach(function (b) { years(b).forEach(function (y) { allYears[y] = 1; }); });

    function draw() {
      var list = bonds.filter(function (b) { return current === "all" || years(b).indexOf(current) !== -1; });
      while (body.firstChild) body.removeChild(body.firstChild);
      list.slice(0, SHOWN).forEach(function (b) { body.appendChild(row(b)); });
      count.textContent = "Showing " + Math.min(SHOWN, list.length) + " of " + list.length + (list.length === 1 ? " bond" : " bonds") +
        (current === "all" ? "." : " with a promise observed in " + current + ".");
      Array.prototype.forEach.call(chips.children, function (c) { c.setAttribute("aria-pressed", c.value === current ? "true" : "false"); });
    }
    function chip(value, label) {
      var b = el("button", label, "chip"); b.type = "button"; b.value = value;
      b.addEventListener("click", function () { current = value; draw(); });
      chips.appendChild(b);
    }
    chip("all", "All years");
    Object.keys(allYears).sort().forEach(function (y) { chip(y, "Observed in " + y); });
    chips.setAttribute("role", "group"); chips.setAttribute("aria-label", "Filter the table by observation year");
    chips.hidden = false;
    draw();
  }

  if (!byId("home-rows") || !window.fetch) return;
  if (byId("n-ai")) fetch("data/ai-read.json").then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) { if (d && d.bonds && d.bonds.length) byId("n-ai").textContent = d.bonds.length; })
    .catch(function () { /* the number written into the page stays */ });
  fetch("data/bonds.json").then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) { if (d && d.bonds && d.bonds.length) start(d.bonds); })
    .catch(function () { /* the numbers and rows written into the page stay as they are */ });
})();
