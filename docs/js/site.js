/* Open Promise Ledger: shared script. The site works without it. */
(function () {
  "use strict";
  document.documentElement.classList.add("js");
  /* Folded lists of further documents are opened for printing, so that a printed record is complete. */
  window.addEventListener("beforeprint", function () {
    Array.prototype.slice.call(document.querySelectorAll("details")).forEach(function (d) { d.open = true; });
  });
})();
