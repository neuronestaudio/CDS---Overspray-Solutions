/* CDS booking wizard — tile-driven, auto-advancing.
   Flow (Nov 2026, Andy's restructure):
     1 booking  · Book Your Car Detail / Book Your Truck Detail / Book Your Ceramic Coating
     2 package  · Standard Detail / Full Deluxe (details) · 5 Year / 10 Year Ceramic Coating (coatings)
     3 vehicle + condition (label flips to "Paint condition" for coatings)
     4 details
   No budget step any more. The lead is posted to /api/lead (GHL upsert + alerts);
   `service` carries "<booking> - <package>" so nothing downstream had to change.
   --------------------------------------------------------------------------- */
(function () {
  "use strict";
  var CONFIG = { GHL_ENDPOINT: "/api/lead" };  // writes the contact via the GHL API, then pokes the workflow webhook

  var form = document.getElementById("bookingForm");
  if (!form) return;

  var steps   = Array.prototype.slice.call(form.querySelectorAll(".wiz-step"));
  var dots    = Array.prototype.slice.call(form.querySelectorAll("[data-step-dot]"));
  var backBtn = form.querySelector("[data-wiz-back]");
  var nextBtn = form.querySelector("[data-wiz-next]");
  var subBtn  = form.querySelector("[data-wiz-submit]");
  var okEl    = document.getElementById("bookOk");
  var title   = document.querySelector("[data-book-title]");
  var titleDefault = title ? title.textContent : "";
  var pkgLegend = form.querySelector("[data-pkg-legend]");
  var cur = 0, advancing = false;

  var ATTR = firstTouch();

  function checked(name) { return form.querySelector('input[name="' + name + '"]:checked'); }

  // the chosen booking drives the heading, the package list and the condition label
  function syncConditional() {
    var b = checked("booking");
    var kind = b ? b.getAttribute("data-kind") : "";
    if (title) title.textContent = (b && b.getAttribute("data-title")) || titleDefault;
    if (pkgLegend) pkgLegend.textContent = kind === "ceramic" ? "Which coating?" : "Which package?";
    form.querySelectorAll(".wiz-tile[data-for]").forEach(function (tile) {
      var show = !kind || tile.getAttribute("data-for") === kind;
      tile.hidden = !show;
      if (!show) {
        var r = tile.querySelector("input");
        if (r && r.checked) { r.checked = false; tile.classList.remove("checked"); }
      }
    });
    var lbl = form.querySelector("[data-cond-label]");
    if (lbl) lbl.textContent = kind === "ceramic" ? "Paint condition" : "Overall condition";
  }

  /* Animate the panel between step heights. `transition:height` alone does
     nothing — the height has to be an explicit value on both sides, so we pin
     the outgoing height, swap, measure the incoming one, then release to auto
     once the transition ends. */
  function swapHeight(mutate) {
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !form.getBoundingClientRect) { mutate(); return; }
    var from = form.getBoundingClientRect().height;
    mutate();
    var to = form.getBoundingClientRect().height;
    if (Math.abs(to - from) < 2) return;
    form.style.height = from + "px";
    void form.offsetHeight;                 // force the start frame
    form.style.height = to + "px";
    var done = function () {
      form.style.height = "";
      form.removeEventListener("transitionend", done);
    };
    form.addEventListener("transitionend", done);
    setTimeout(done, 600);                  // belt and braces if the event is missed
  }

  function show(i) {
    cur = i;
    swapHeight(function () {
      steps.forEach(function (s, j) { s.hidden = j !== i; });
    });
    dots.forEach(function (d, j) {
      d.classList.toggle("on", j === i);
      d.classList.toggle("done", j < i);
    });
    backBtn.hidden = i === 0;
    var last = i === steps.length - 1;
    nextBtn.hidden = last;
    subBtn.hidden = !last;
    var cnt = form.querySelector("[data-wiz-count]");
    if (cnt) cnt.textContent = "Step " + (i + 1) + " of " + steps.length;
    syncConditional();
    var f = steps[i].querySelector('.field:not([hidden]) input:not([type="radio"]), .field:not([hidden]) select, .field:not([hidden]) textarea');
    if (f) { try { f.focus({ preventScroll: true }); } catch (e) {} }
  }

  function validStep(i) {
    var s = steps[i], ok = true;
    s.querySelectorAll("[required]").forEach(function (el) {
      var host = el.closest(".field");
      if (host && host.hidden) return;                 // skip conditional-hidden fields
      var good;
      if (el.type === "radio") good = !!s.querySelector('input[name="' + el.name + '"]:checked');
      else good = !!el.value.trim();
      var h = host || el.closest(".wiz-choices");
      if (h) h.classList.toggle("invalid", !good);
      if (!good) ok = false;
    });
    return ok;
  }

  function goNext() { if (validStep(cur)) show(Math.min(cur + 1, steps.length - 1)); }
  nextBtn.addEventListener("click", goNext);
  backBtn.addEventListener("click", function () { show(Math.max(cur - 1, 0)); });

  // the two choice-only steps auto-advance a beat after a tap
  function maybeAutoNext() {
    if (advancing || cur >= steps.length - 1) return;
    var ready = false;
    if (cur === 0) ready = !!checked("booking");
    else if (cur === 1) ready = !!checked("package");
    if (!ready) return;
    advancing = true;
    setTimeout(function () { advancing = false; if (validStep(cur)) show(cur + 1); }, 340);
  }

  form.addEventListener("change", function (e) {
    var el = e.target;
    if (el && el.type === "radio") {
      form.querySelectorAll('input[name="' + el.name + '"]').forEach(function (r) {
        var label = r.closest(".wiz-pill, .wiz-choice, .wiz-tile");
        if (label) label.classList.toggle("checked", r.checked);
      });
      syncConditional();
      maybeAutoNext();
    }
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!validStep(cur)) return;

    var data = { lead_source: "website_booking", form_name: "booking", currency: "AUD" };
    new FormData(form).forEach(function (v, k) { data[k] = v; });
    // one readable service string for GHL + the alert email, plus the parts on their own
    data.type_of_service = data.booking || "";
    data.service_option = data.package || "";
    data.service = [data.booking, data.package].filter(Boolean).join(" - ");
    // single phone field (country code + mobile) so GHL can match/create the contact cleanly
    if (data.mobile) {
      var cc = (data.country_code || "").replace(/[^\d+]/g, "");
      var num = data.mobile.replace(/[^\d]/g, "").replace(/^0/, "");
      data.phone = (cc ? cc + num : data.mobile);
      data.full_name = data.name || "";
    }
    for (var k in ATTR) data[k] = ATTR[k];

    window.dataLayer = window.dataLayer || [];
    var evt = { event: "generate_lead", lead_source: "website_booking", form_name: "booking", currency: "AUD" };
    for (var d in data) evt[d] = data[d];
    window.dataLayer.push(evt);

    if (CONFIG.GHL_ENDPOINT) {
      try {
        fetch(CONFIG.GHL_ENDPOINT, {
          method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify(data), keepalive: true
        }).catch(function () {});
      } catch (err) {}
    }

    form.querySelectorAll(".wiz-step,.wiz-nav,.wiz-progress,.form-note").forEach(function (el) { el.style.display = "none"; });
    if (okEl) okEl.classList.add("show");
  });

  function firstTouch() {
    var KEY = "cds_first_touch";
    try { var saved = JSON.parse(localStorage.getItem(KEY) || "null"); if (saved) return saved; } catch (e) {}
    var q = new URLSearchParams(location.search);
    var g = function (k) { return q.get(k) || ""; };
    var a = {
      utm_source: g("utm_source"), utm_medium: g("utm_medium"), utm_campaign: g("utm_campaign"),
      utm_term: g("utm_term"), utm_content: g("utm_content"),
      gclid: g("gclid"), fbclid: g("fbclid"), gbraid: g("gbraid"), wbraid: g("wbraid"),
      referrer: document.referrer || "", landing_page: location.pathname + location.search,
      first_seen: new Date().toISOString()
    };
    try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) {}
    return a;
  }

  show(0);
})();
