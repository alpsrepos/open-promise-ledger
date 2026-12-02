/* Open Promise Ledger: search, facets and sort for the bonds index.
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

  /* A permalink to one bond is bonds.html#<ISIN>; any other hash holds the filters. */
  var ISIN_RE = /^[A-Z]{2}[A-Z0-9]{9}[0-9]$/;
  function isinFromHash(h) {
    h = String(h == null ? "" : h).replace(/^#/, "");
    try { h = decodeURIComponent(h); } catch (e) { return ""; }
    h = h.trim().toUpperCase();
    return ISIN_RE.test(h) ? h : "";
  }

  /* Grouped view: consecutive runs of the same issuer, in the order given. */
  function groupItems(items) {
    var out = [], cur = null;
    items.forEach(function (x) {
      if (!cur || cur.issuer !== x.issuer) { cur = { issuer: x.issuer, items: [] }; out.push(cur); }
      cur.items.push(x);
    });
    return out;
  }

  /* Sort for the grouped view: issuer first, then the chosen column within each issuer. */
  function sortGrouped(items, key, dir) {
    var inner = sortItems(items, key, dir), pos = {};
    inner.forEach(function (x, i) { pos[x.isin] = i; });
    return inner.slice().sort(function (a, b) {
      return cmp(norm(a.issuer), norm(b.issuer)) || pos[a.isin] - pos[b.isin];
    });
  }

  /* Number of bonds each choice of one facet would show, with the other filters kept.
     field: "country", "year" or "stage". Returns {value: count, "": count for no choice}. */
  function facetCounts(items, state, field) {
    var out = { "": 0 }, rest = {};
    for (var k in state) rest[k] = state[k];
    rest[field] = "";
    items.forEach(function (x) {
      if (!matches(x, rest)) return;
      out[""]++;
      var vals = field === "year" ? x.years : [x[field]];
      vals.forEach(function (v) { if (v) out[v] = (out[v] || 0) + 1; });
    });
    return out;
  }

  var api = { norm: norm, matches: matches, sortItems: sortItems, options: options, countText: countText,
              isinFromHash: isinFromHash, groupItems: groupItems, sortGrouped: sortGrouped, facetCounts: facetCounts };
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
    var q = document.getElementById("f-q"), fg = document.getElementById("f-group");
    var count = document.getElementById("count"), empty = document.getElementById("empty");
    var FACETS = ["country", "year", "stage"];

    /* The choices of each facet are written into the page with their counts; a choice is a radio button. */
    function radios(name) { return Array.prototype.slice.call(form.querySelectorAll('input[type="radio"][name="' + name + '"]')); }
    function getFacet(name) {
      var r = radios(name).filter(function (el) { return el.checked; })[0];
      return r ? r.value : "";
    }
    function setFacet(name, value) {
      var found = false;
      radios(name).forEach(function (el) { el.checked = el.value === value; if (el.checked) found = true; });
      if (!found) radios(name).forEach(function (el) { el.checked = el.value === ""; });
    }
    form.hidden = false;
    /* The filters are folded on a narrow screen and always open on a wide one (the style sheet hides the fold line there). */
    var fold = document.getElementById("facet-fold");
    var wideScreen = window.matchMedia ? window.matchMedia("(min-width: 60.01rem)") : null;
    function setFold() { if (fold && wideScreen && wideScreen.matches) fold.open = true; }
    setFold();
    if (wideScreen && wideScreen.addEventListener) wideScreen.addEventListener("change", setFold);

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
        render(false);
      });
      th.appendChild(b);
    });

    function readState() {
      return { q: q.value, country: getFacet("country"), year: getFacet("year"), stage: getFacet("stage"), group: !!(fg && fg.checked) };
    }

    function writeHash(s) {
      var p = [];
      if (s.q) p.push("q=" + encodeURIComponent(s.q));
      if (s.country) p.push("country=" + encodeURIComponent(s.country));
      if (s.year) p.push("year=" + encodeURIComponent(s.year));
      if (s.stage) p.push("stage=" + encodeURIComponent(s.stage));
      if (s.group) p.push("group=1");
      var h = p.length ? "#" + p.join("&") : " ";
      if (history.replaceState) history.replaceState(null, "", h === " " ? location.pathname + location.search : h);
    }

    function readHash() {
      var h = location.hash.replace(/^#/, "");
      if (!h || isinFromHash(h)) return;
      h.split("&").forEach(function (kv) {
        var i = kv.indexOf("="), k = kv.slice(0, i), v;
        try { v = decodeURIComponent(kv.slice(i + 1)); } catch (e) { return; }
        if (k === "group" && fg) { fg.checked = v === "1"; return; }
        if (k === "q") { q.value = v; return; }
        if (FACETS.indexOf(k) !== -1) setFacet(k, v);
      });
    }

    function showCounts(s) {
      FACETS.forEach(function (name) {
        var c = facetCounts(items, s, name);
        radios(name).forEach(function (el) {
          var li = el.closest ? el.closest("li") : null;
          if (!li) return;
          var n = c[el.value] || 0, out = li.querySelector(".n");
          if (out) out.textContent = n;
          li.classList.toggle("zero", n === 0);
        });
      });
    }

    /* write: put the filters into the address. Not done on the first pass, so that a link to one
       bond (bonds.html#<ISIN>) keeps its address and the browser marks that row. */
    function render(write) {
      var s = readState();
      var sorted = s.group ? sortGrouped(items, sortKey, sortDir) : sortItems(items, sortKey, sortDir);
      Array.prototype.slice.call(tbody.querySelectorAll("tr.group-row")).forEach(function (tr) { tbody.removeChild(tr); });
      var visible = sorted.filter(function (x) { var ok = matches(x, s); x.tr.hidden = !ok; return ok; });
      var shown = visible.length;
      if (s.group) {
        groupItems(visible).forEach(function (g) {
          var tr = document.createElement("tr"), th = document.createElement("th");
          tr.className = "group-row";
          th.colSpan = headers.length; th.scope = "colgroup";
          th.textContent = g.issuer;
          var n = document.createElement("span");
          n.className = "n"; n.textContent = g.items.length + (g.items.length === 1 ? " bond" : " bonds");
          th.appendChild(n); tr.appendChild(th); tbody.appendChild(tr);
          g.items.forEach(function (x) { tbody.appendChild(x.tr); });
        });
        sorted.forEach(function (x) { if (x.tr.hidden) tbody.appendChild(x.tr); });
      } else {
        sorted.forEach(function (x) { tbody.appendChild(x.tr); });
      }
      headers.forEach(function (th) {
        if (!th.getAttribute("data-key")) return;
        if (th.getAttribute("data-key") === sortKey) th.setAttribute("aria-sort", sortDir);
        else th.removeAttribute("aria-sort");
      });
      count.textContent = countText(shown, items.length);
      empty.hidden = shown !== 0;
      showCounts(s);
      if (write) writeHash(s);
    }

    function clearAll() {
      q.value = "";
      FACETS.forEach(function (name) { setFacet(name, ""); });
      if (fg) fg.checked = false;
    }

    window.addEventListener("hashchange", function () {
      if (isinFromHash(location.hash)) return;   /* a link to one bond: the browser goes to its row */
      /* a filter address typed or followed within the page */
      clearAll();
      readHash();
      render(false);
    });

    form.addEventListener("input", function () { render(true); });
    form.addEventListener("change", function () { render(true); });
    form.addEventListener("submit", function (e) { e.preventDefault(); });
    form.addEventListener("reset", function () { setTimeout(function () { render(true); }, 0); });
    readHash();
    if (fold && (getFacet("country") || getFacet("year") || getFacet("stage") || (fg && fg.checked))) fold.open = true;
    render(false);
    var startIsin = isinFromHash(location.hash), tr = startIsin ? document.getElementById(startIsin) : null;
    if (tr) tr.scrollIntoView();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})(typeof window !== "undefined" ? window : globalThis);
