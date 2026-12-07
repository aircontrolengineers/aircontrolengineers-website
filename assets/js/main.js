/* Air Control Engineers — site interactions (no dependencies) */
(function () {
  "use strict";
  var WA_NUMBER = "919788505743"; // +91 97885 05743 — service helpline / WhatsApp
  var doc = document.documentElement;
  doc.classList.add("js");

  /* ---------- Header: scrolled state + mobile nav ---------- */
  var header = document.querySelector(".site-header");
  var topBtn = document.querySelector(".fab .top");
  function onScroll() {
    var y = window.scrollY || 0;
    if (header) header.classList.toggle("is-scrolled", y > 8);
    if (topBtn) topBtn.classList.toggle("show", y > 700);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (topBtn) topBtn.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });

  var toggle = document.querySelector(".nav-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".nav a").forEach(function (a) {
      a.addEventListener("click", function () { document.body.classList.remove("nav-open"); toggle.setAttribute("aria-expanded", "false"); });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { document.body.classList.remove("nav-open"); toggle.setAttribute("aria-expanded", "false"); }
    });
  }

  /* ---------- Reveal on scroll ---------- */
  var revealEls = document.querySelectorAll("[data-reveal]");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  }
  // Safety net: never leave content hidden
  setTimeout(function () { revealEls.forEach(function (el) { el.classList.add("in"); }); }, 4000);

  /* ---------- Count-up numbers ---------- */
  var counters = document.querySelectorAll("[data-count]");
  function runCount(el) {
    var end = parseFloat(el.getAttribute("data-count"));
    var fmt = el.hasAttribute("data-comma");
    var dur = 1600, start = null;
    function tick(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var v = Math.round(end * (1 - Math.pow(1 - p, 3)));
      el.textContent = fmt ? v.toLocaleString("en-IN") : v;
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
  if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { runCount(en.target); co.unobserve(en.target); } });
    }, { threshold: 0.4 });
    counters.forEach(function (el) { co.observe(el); });
  }

  /* ---------- Tabs (product filter) ---------- */
  document.querySelectorAll("[data-tabs]").forEach(function (group) {
    var target = document.querySelector(group.getAttribute("data-tabs"));
    group.querySelectorAll(".tab").forEach(function (tab) {
      tab.addEventListener("click", function () {
        group.querySelectorAll(".tab").forEach(function (t) { t.setAttribute("aria-selected", "false"); });
        tab.setAttribute("aria-selected", "true");
        var f = tab.getAttribute("data-filter");
        target.querySelectorAll("[data-cat]").forEach(function (item) {
          item.hidden = !(f === "all" || item.getAttribute("data-cat") === f);
        });
      });
    });
  });

  /* ---------- Clients table: search + sort ---------- */
  var table = document.querySelector("table.clients");
  if (table) {
    var tbody = table.tBodies[0];
    var search = document.querySelector("#client-search");
    var countEl = document.querySelector("#client-count");
    function updateCount() {
      var n = Array.prototype.filter.call(tbody.rows, function (r) { return !r.hidden; }).length;
      if (countEl) countEl.textContent = n + " of " + tbody.rows.length + " sites";
    }
    if (search) search.addEventListener("input", function () {
      var q = search.value.trim().toLowerCase();
      Array.prototype.forEach.call(tbody.rows, function (r) { r.hidden = q && r.textContent.toLowerCase().indexOf(q) === -1; });
      updateCount();
    });
    table.querySelectorAll("th").forEach(function (th, idx) {
      th.setAttribute("aria-sort", "none");
      th.setAttribute("tabindex", "0");
      function sort() {
        var asc = th.getAttribute("aria-sort") !== "ascending";
        table.querySelectorAll("th").forEach(function (t) { t.setAttribute("aria-sort", "none"); });
        th.setAttribute("aria-sort", asc ? "ascending" : "descending");
        var rows = Array.prototype.slice.call(tbody.rows);
        rows.sort(function (a, b) {
          var x = a.cells[idx].getAttribute("data-v") || a.cells[idx].textContent.trim();
          var y = b.cells[idx].getAttribute("data-v") || b.cells[idx].textContent.trim();
          var nx = parseFloat(x), ny = parseFloat(y);
          var c = (!isNaN(nx) && !isNaN(ny)) ? nx - ny : x.localeCompare(y);
          return asc ? c : -c;
        });
        rows.forEach(function (r) { tbody.appendChild(r); });
      }
      th.addEventListener("click", sort);
      th.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); sort(); } });
    });
    updateCount();
  }

  /* ---------- FAQ search + nav highlight ---------- */
  var faqSearch = document.querySelector("#faq-search");
  if (faqSearch) {
    faqSearch.addEventListener("input", function () {
      var q = faqSearch.value.trim().toLowerCase();
      document.querySelectorAll(".faq").forEach(function (f) {
        var hit = !q || f.textContent.toLowerCase().indexOf(q) !== -1;
        f.hidden = !hit;
        if (q && hit) f.open = true;
      });
      document.querySelectorAll(".faq-group").forEach(function (g) {
        g.hidden = !g.querySelector(".faq:not([hidden])");
      });
      var empty = document.querySelector("#faq-empty");
      if (empty) empty.hidden = !!document.querySelector(".faq:not([hidden])");
    });
  }

  /* ---------- AC tonnage calculator ---------- */
  var calc = document.querySelector("#tonnage-calc");
  if (calc) {
    var area = calc.querySelector("#calc-area");
    var areaOut = calc.querySelector("#calc-area-out");
    var people = calc.querySelector("#calc-people");
    var peopleOut = calc.querySelector("#calc-people-out");
    var resT = document.querySelector("#calc-result");
    var resNote = document.querySelector("#calc-note");
    var resSys = document.querySelector("#calc-system");
    function compute() {
      var a = +area.value, p = +people.value;
      var sun = calc.querySelector("input[name=sun]:checked").value;
      var floor = calc.querySelector("input[name=floor]:checked").value;
      var use = calc.querySelector("input[name=use]:checked").value;
      // Rule-of-thumb heat-load estimate (indicative only; a site survey decides the final size).
      // Base ~ 1 TR per 140 sq.ft for an average room in a hot-humid climate (matches the journal sizing table).
      var base = a / 140;
      var f = 1;
      if (sun === "high") f += 0.12;
      if (sun === "low") f -= 0.06;
      if (floor === "top") f += 0.1;
      if (use === "kitchen") f += 0.2;
      if (use === "office") f += 0.08;
      if (use === "hall") f += 0.12;
      var extraPeople = Math.max(0, p - 2) * 0.06; // ~ 600 BTU/hr per extra occupant
      var tr = base * f + extraPeople;
      var sizes = [0.75, 1, 1.5, 2, 2.5, 3];
      var pick = sizes.find(function (s) { return s >= tr - 0.15; });
      areaOut.textContent = a + " sq.ft";
      peopleOut.textContent = p;
      if (pick) {
        resT.innerHTML = pick + "<small>TON</small>";
        resSys.textContent = pick <= 2 ? "Hi-Wall Split AC (Inverter)" : "Hi-Wall Split / Floor Standing AC";
        resNote.textContent = "Estimated load ≈ " + tr.toFixed(2) + " TR. Indicative only; our engineer confirms the size after a free site visit.";
      } else {
        var t = Math.ceil(tr * 2) / 2;
        resT.innerHTML = t + "<small>TR</small>";
        resSys.textContent = t <= 5 ? "Cassette / Floor Standing / Ductable" : "Ductable, VRV or Central system";
        resNote.textContent = "Large space: split the load across multiple units or a ducted / VRV system. Book a free heat-load survey.";
      }
      var link = document.querySelector("#calc-wa");
      if (link) link.href = "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(
        "Hi Air Control Engineers, I used your AC size calculator.\nArea: " + a + " sq.ft, People: " + p + ", Sun: " + sun + ", Floor: " + floor + ", Use: " + use + ".\nSuggested: " + resT.textContent + ". Please arrange a site visit.");
    }
    calc.addEventListener("input", compute);
    calc.addEventListener("change", compute);
    compute();
  }

  /* ---------- Forms → WhatsApp (static-host friendly) ---------- */
  document.querySelectorAll("form[data-wa-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var data = new FormData(form);
      var lines = ["Hello Air Control Engineers, " + (form.getAttribute("data-wa-form") || "I have an enquiry") + "."];
      data.forEach(function (v, k) { if (String(v).trim()) lines.push(k + ": " + v); });
      var url = "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(lines.join("\n"));
      window.open(url, "_blank", "noopener");
      var ok = form.querySelector(".form-ok");
      if (ok) ok.hidden = false;
    });
  });

  /* ---------- Year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
  document.querySelectorAll("[data-years-since]").forEach(function (el) {
    el.textContent = new Date().getFullYear() - parseInt(el.getAttribute("data-years-since"), 10);
  });
})();
