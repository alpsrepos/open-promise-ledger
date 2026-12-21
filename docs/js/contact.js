/* Open Promise Ledger: message form on contact.html. Sends the form to a small service that
   e-mails it to the editor. Nothing is stored. The spam check script is loaded only when
   somebody starts to fill in the form. */
(function () {
  "use strict";
  var ENDPOINT = "https://opl-form.editor-1c8.workers.dev/";
  var SITEKEY = "0x4AAAAAAGsgfwNyZOm1AP9K";
  var CHECK_SRC = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=oplCheckReady";
  var EDITOR = "editor@openpromise.org";
  var form = document.getElementById("contact-form");
  if (!form || !window.fetch) return;
  var status = document.getElementById("cf-status");
  var button = document.getElementById("cf-send");
  var widget = null, loading = false, waiting = false, timer = null;

  function say(text, kind) {
    status.textContent = text;
    status.className = "form-status" + (kind ? " is-" + kind : "");
  }
  function topic() {
    var r = form.querySelector('input[name="topic"]:checked');
    return r ? r.value : "";
  }
  function showLineFields() {
    var on = topic() === "line";
    Array.prototype.forEach.call(form.querySelectorAll('[data-for="line"]'), function (el) { el.hidden = !on; });
  }
  function loadCheck() {
    if (loading) return;
    loading = true;
    window.oplCheckReady = function () {
      widget = window.turnstile.render("#cf-check", {
        sitekey: SITEKEY,
        callback: function () { if (waiting) { stopWaiting(); if (problems()) { button.disabled = false; return; } send(); } },
        "error-callback": function () { if (waiting) giveUp(); return true; }
      });
    };
    var s = document.createElement("script");
    s.src = CHECK_SRC;
    s.async = true;
    s.onerror = function () { loading = false; if (waiting) giveUp(); };
    document.head.appendChild(s);
  }
  function stopWaiting() {
    waiting = false;
    if (timer) { clearTimeout(timer); timer = null; }
  }
  function giveUp() {
    stopWaiting();
    button.disabled = false;
    say("The spam check did not go through. Please try again, or write to " + EDITOR + ".", "error");
  }
  function mark(el, bad) {
    if (bad) el.setAttribute("aria-invalid", "true"); else el.removeAttribute("aria-invalid");
    return bad;
  }
  function problems() {
    var f = form.elements, first = null, text = "";
    function need(el, bad, msg) { if (mark(el, bad) && !first) { first = el; text = msg; } }
    if (topic() === "line") {
      need(f.line, !f.line.value.trim(), "Please say which bond or line is wrong.");
      need(f.source, !/^https?:\/\/\S+$/i.test(f.source.value.trim()), "Please give the web address of the public source.");
    }
    need(f.message, !f.message.value.trim(), "Please write a message.");
    need(f.email, f.email.value.trim() !== "" && !/^[^\s@<>",;:]+@[^\s@<>",;:]+\.[^\s@<>",;:]+$/.test(f.email.value.trim()), "Please check the e-mail address, or leave it empty.");
    if (first) { say(text, "error"); first.focus(); }
    return !!first;
  }
  function send() {
    var token = widget !== null && window.turnstile ? window.turnstile.getResponse(widget) : "";
    if (!token) {
      waiting = true;
      if (!timer) timer = setTimeout(giveUp, 60000);
      say("Waiting for the spam check. It may ask you to tick a box above.", "");
      loadCheck();
      return;
    }
    stopWaiting();
    var f = form.elements, line = topic() === "line";
    var data = { topic: topic(), line: line ? f.line.value : "", source: line ? f.source.value.trim() : "", message: f.message.value,
      email: f.email.value.trim(), website: f.website.value, token: token };
    say("Sending.", "");
    var stop = window.AbortController ? new AbortController() : null;
    var limit = setTimeout(function () { if (stop) stop.abort(); }, 30000);
    fetch(ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data), signal: stop ? stop.signal : undefined })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, body: j }; }); })
      .then(function (r) {
        if (r.ok && r.body.ref) {
          form.reset(); showLineFields();
          say("Sent. Your reference is " + r.body.ref + ".", "done");
        } else {
          say(r.body.error || "The message could not be sent. Please write to " + EDITOR + ".", "error");
        }
      })
      .catch(function () { say("The message could not be sent. Please write to " + EDITOR + ".", "error"); })
      .then(function () {
        clearTimeout(limit);
        button.disabled = false;
        if (window.turnstile && widget !== null) window.turnstile.reset(widget);   /* a check counts once */
      });
  }

  form.addEventListener("change", showLineFields);
  form.addEventListener("focusin", loadCheck);
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (problems()) return;
    button.disabled = true;
    send();
  });
  showLineFields();
})();
