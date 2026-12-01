/* Open Promise Ledger: search, filter and sort for the bonds index.
   Works on the table rows already in the page (they are written into the HTML), so the
   page reads in full without JavaScript. No framework, no network requests. */
(function (root) {
  "use strict";

  var COLLATOR = typeof Intl !== "undefined" ? new Intl.Collator("en", { sensitivity: "base", numeric: true }) : null;

  function norm(s) {
    s = String(s == null ? "" : s);
    if (s.normalize) s = s.normalize("NFD").replace(/[̀-ͯ]/g, "");
    return s.toLowerCase().replace(/\s+/g, " ").trim();
  }

  function cmp(a, b) {
    return COLLATOR ? COLLATOR.compare(a, b) : (a < b ? -1 : a > b ? 1 : 0);
  }

  /* item: {issuer, isin, country, years: [..], first, stage, measures}
     state: {q, country, year, stage} */
  function matches(item, state) {
    if (state.country && item.country !== state.country) return false;
    if (state.year && item.years.indexOf(state.year) === -1) return false;
    if (state.stage && item.stage !== state.stage) return false;
    var q = norm(state.q);
    if (!q) return true;
    var base = norm(item.issuer) + " " + norm(item.isin);
    var hay = base + " " + base.replace(/[^a-z0-9 ]/g, "") + " " + base.replace(/[^a-z0-9]+/g, " ");
    var terms = q.split(" ");
    for (var i = 0; i < terms.length; i++) if (hay.indexOf(terms[i]) === -1) return false;
    return true;
  }

  var KEYS = {
    issuer: function (x) { return norm(x.issuer); },
    isin: function (x) { return x.isin; },
    type: function (x) { return ""; },
    measures: function (x) { return norm(x.measures); },
    first: function (x) { return x.first || "9999"; },
    country: function (x) { return norm(x.country) || "~"; },
    stage: function (x) { return norm(x.stage); }
  };

  var PLAIN = { isin: 1, first: 1 };  /* codes and ISO dates: compare character by character */

  function sortItems(items, key, dir) {
    var f = KEYS[key] || KEYS.issuer, sign = dir === "descending" ? -1 : 1;
    return items.map(function (x, i) { return [x, i]; }).sort(function (a, b) {
      var ka = f(a[0]), kb = f(b[0]);
      var c = PLAIN[key] ? (ka < kb ? -1 : ka > kb ? 1 : 0) : cmp(ka, kb);
      if (c === 0) c = cmp(norm(a[0].issuer), norm(b[0].issuer));
      if (c === 0) c = cmp(a[0].isin, b[0].isin);
      return c * sign || a[1] - b[1];
    }).map(function (p) { return p[0]; });
  }

  function options(items, field) {
    var seen = {}, out = [];
    items.forEach(function (x) {
      var vals = field === "years" ? x.years : [x[field]];
      vals.forEach(function (v) { if (v && !seen[v]) { seen[v] = 1; out.push(v); } });
    });
    return out.sort(cmp);
  }

  function countText(shown, total) {
    if (shown === total) return total + (total === 1 ? " bond" : " bonds");
    return "Showing " + shown + " of " + total + " bonds";
  }

  var api = { norm: norm, matches: matches, sortItems: sortItems, options: options, countText: countText };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.OPLBonds = api;

  /* ---------- browser part ---------- */
  if (typeof document === "undefined") return;

  function init() {
    var table = document.getElementById("bonds-table");
    if (!table) return;
    var tbody = table.tBodies[0];
    var rows = Array.prototype.slice.call(tbody.rows);
    var items = rows.map(function (tr) {
      var d = tr.dataset;
      return { tr: tr, issuer: d.issuer, isin: d.isin, country: d.country, years: (d.years || "").split(" ").filter(Boolean),
               first: d.first, stage: d.stage, measures: d.measures };
    });

    var form = document.getElementById("bond-controls");
    var q = document.getElementById("f-q"), fc = document.getElementById("f-country"),
        fy = document.getElementById("f-year"), fs = document.getElementById("f-stage");
    var count = document.getElementById("count"), empty = document.getElementById("empty");

    function fill(sel, vals) { vals.forEach(function (v) { var o = document.createElement("option"); o.value = v; o.textContent = v; sel.appendChild(o); }); }
    fill(fc, options(items, "country"));
    fill(fy, options(items, "years"));
    fill(fs, options(items, "stage"));
    form.hidden = false;

    var sortKey = "issuer", sortDir = "ascending";
    var headers = Array.prototype.slice.call(table.tHead.rows[0].cells);

    headers.forEach(function (th) {
      var key = th.getAttribute("data-key");
      if (!key) return;
      var label = th.textContent;
      th.textContent = "";
      var b = document.createElement("button");
      b.type = "button"; b.className = "sort-btn"; b.textContent = label;
      b.addEventListener("click", function () {
        if (sortKey === key) sortDir = sortDir === "ascending" ? "descending" : "ascending";
        else { sortKey = key; sortDir = "ascending"; }
        render();
      });
      th.appendChild(b);
    });

    function readState() { return { q: q.value, country: fc.value, year: fy.value, stage: fs.value }; }

    function writeHash(s) {
      var p = [];
      if (s.q) p.push("q=" + encodeURIComponent(s.q));
      if (s.country) p.push("country=" + encodeURIComponent(s.country));
      if (s.year) p.push("year=" + encodeURIComponent(s.year));
      if (s.stage) p.push("stage=" + encodeURIComponent(s.stage));
      var h = p.length ? "#" + p.join("&") : " ";
      if (history.replaceState) history.replaceState(null, "", h === " " ? location.pathname + location.search : h);
    }

    function readHash() {
      var h = location.hash.replace(/^#/, "");
      if (!h) return;
      h.split("&").forEach(function (kv) {
        var i = kv.indexOf("="), k = kv.slice(0, i), v = decodeURIComponent(kv.slice(i + 1));
        var el = { q: q, country: fc, year: fy, stage: fs }[k];
        if (el) el.value = v;
      });
    }

    function render() {
      var s = readState();
      var sorted = sortItems(items, sortKey, sortDir);
      var shown = 0;
      sorted.forEach(function (x) {
        var ok = matches(x, s);
        x.tr.hidden = !ok;
        if (ok) shown++;
        tbody.appendChild(x.tr);
      });
      headers.forEach(function (th) {
        if (!th.getAttribute("data-key")) return;
        if (th.getAttribute("data-key") === sortKey) th.setAttribute("aria-sort", sortDir);
        else th.removeAttribute("aria-sort");
      });
      count.textContent = countText(shown, items.length);
      empty.hidden = shown !== 0;
      writeHash(s);
    }

    [q, fc, fy, fs].forEach(function (el) { el.addEventListener("input", render); el.addEventListener("change", render); });
    form.addEventListener("submit", function (e) { e.preventDefault(); });
    form.addEventListener("reset", function () { setTimeout(render, 0); });
    readHash();
    render();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})(typeof window !== "undefined" ? window : globalThis);
