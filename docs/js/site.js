/* Open Promise Ledger: shared script. The site works without it. */
(function () {
  "use strict";
  document.documentElement.classList.add("js");
  /* Open a FAQ answer when its address is linked directly, for example faq.html#reply */
  function openFromHash() {
    var id = location.hash.slice(1);
    if (!id) return;
    var el = document.getElementById(id);
    if (el && el.tagName === "DETAILS") { el.open = true; }
  }
  window.addEventListener("hashchange", openFromHash);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", openFromHash);
  else openFromHash();
})();
