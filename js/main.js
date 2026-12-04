(function () {
  "use strict";
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var root = document.documentElement;
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  var year = $("#year"); if (year) year.textContent = new Date().getFullYear();

  /* theme */
  $("#theme").addEventListener("click", function () {
    var dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
    root.dataset.theme = dark ? "light" : "dark";
    store.set("mv-theme", root.dataset.theme);
  });

  /* mobile menu */
  var burger = $("#burger"), menu = $("#menu");
  function setMenu(open) { menu.classList.toggle("open", open); burger.setAttribute("aria-expanded", String(open)); }
  burger.addEventListener("click", function () { setMenu(!menu.classList.contains("open")); });
  menu.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.classList.contains("open")) { setMenu(false); burger.focus(); } });
  document.addEventListener("click", function (e) { if (!e.target.closest(".top")) setMenu(false); });

  /* scroll progress and active link */
  var bar = $(".progress"), top = $(".top"), sections = $$("main > section[id]");
  function onScroll() {
    var max = root.scrollHeight - innerHeight;
    bar.style.transform = "scaleX(" + (max > 0 ? scrollY / max : 0) + ")";
    top.classList.toggle("stuck", scrollY > 8);
    if (!sections.length) return;
    var current = sections[0].id;
    sections.forEach(function (s) { if (s.getBoundingClientRect().top < innerHeight * 0.4) current = s.id; });
    if (max > 0 && scrollY >= max - 4) current = sections[sections.length - 1].id;
    $$("[data-nav]").forEach(function (a) { a.classList.toggle("active", a.dataset.nav === current); });
  }
  addEventListener("scroll", onScroll, { passive: true });
  addEventListener("resize", onScroll);
  onScroll();

  /* reveal on scroll (content is visible even without this) */
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (list) {
      list.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } });
    }, { threshold: 0.08 });
    $$(".reveal, .skill, .job, .card, .block").forEach(function (el) {
      if (el.getBoundingClientRect().top > innerHeight) { if (!el.matches(".skill")) el.classList.add("reveal"); io.observe(el); }
    });
  }

  /* project filters */
  var chips = $$(".chip"), cards = $$(".card");
  function filter(key, animate) {
    var n = 0;
    chips.forEach(function (c) { c.setAttribute("aria-pressed", String(c.dataset.filter === key)); });
    cards.forEach(function (card) {
      var show = key === "all" || card.dataset.cat.split(" ").indexOf(key) > -1;
      card.hidden = !show;
      card.classList.remove("pop", "in", "reveal");
      if (show) { if (animate) { void card.offsetWidth; card.style.animationDelay = (n * 60) + "ms"; card.classList.add("pop"); } n++; }
    });
    $$(".pending").forEach(function (p) { p.hidden = p.dataset.for !== key; });
    var count = $("#count"); if (count && animate) count.textContent = n + " projects shown";
    try { sessionStorage.setItem("mv-filter", key); } catch (e) {}
    onScroll();
  }
  chips.forEach(function (c) { c.addEventListener("click", function () { filter(c.dataset.filter, true); }); });
  try { var saved = sessionStorage.getItem("mv-filter"); if (saved && saved !== "all" && chips.some(function (c) { return c.dataset.filter === saved; })) filter(saved, false); } catch (e) {}

  /* card tilt */
  if (matchMedia("(hover: hover) and (pointer: fine)").matches && !reduce) {
    $$(".shot").forEach(function (s) {
      s.addEventListener("pointermove", function (e) {
        var r = s.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        s.style.setProperty("--ry", (x - 0.5) * 5 + "deg"); s.style.setProperty("--rx", (0.5 - y) * 5 + "deg");
      });
      s.addEventListener("pointerleave", function () { ["--rx", "--ry"].forEach(function (p) { s.style.removeProperty(p); }); });
    });
  }

  /* copy buttons */
  function copy(text, button, field) {
    var label = button.textContent;
    function done(msg) { button.textContent = msg; setTimeout(function () { button.textContent = label; }, 2200); }
    function fail() { if (field) { field.focus(); field.select(); } done(field ? "Text selected, press copy" : "Select the text to copy"); }
    if (!navigator.clipboard) return fail();
    navigator.clipboard.writeText(text).then(function () { done("Copied"); }, fail);
  }
  $$("[data-copy]").forEach(function (b) { b.addEventListener("click", function () { copy(b.dataset.copy, b); }); });

  /* email and phone: the link opens the default app. Below it we offer backups for visitors without one. */
  $$("[data-fallback]").forEach(function (a) {
    a.addEventListener("click", function () {
      var value = a.dataset.fallback, note = $("#contact-note"), isMail = value.indexOf("@") > -1;
      if (!note) return;
      function show(copied) {
        note.textContent = (isMail ? "No email app opened? " : "No phone app opened? ") + (copied ? value + " is copied. " : "Use " + value + ". ");
        if (!isMail) return;
        var gmail = document.createElement("a");
        gmail.href = "https://mail.google.com/mail/?view=cm&fs=1&to=" + encodeURIComponent(value);
        gmail.target = "_blank"; gmail.rel = "noopener noreferrer"; gmail.textContent = "Write in Gmail";
        note.appendChild(gmail);
      }
      show(false);
      if (navigator.clipboard) navigator.clipboard.writeText(value).then(function () { show(true); }, function () {});
    });
  });

  /* resume: normal download on the web; the claude.ai preview needs its own save API */
  var resumes = $$("[data-resume]");
  if (resumes.length && window.claude && window.claude.use) {
    window.claude.use("downloads").then(function (downloads) {
      if (!downloads) return;
      resumes.forEach(function (resume) {
        resume.addEventListener("click", function (e) {
          e.preventDefault();
          var note = resume.closest("div").parentNode.querySelector("[data-note]");
          fetch(resume.getAttribute("href")).then(function (r) { if (!r.ok) throw new Error(); return r.blob(); })
            .then(function (b) { return downloads.save({ filename: "Mansi-Vasani-Resume.pdf", data: b }); })
            .then(function () { note.textContent = "Resume saved."; })
            .catch(function (err) { note.textContent = err && err.code === "declined" ? "Download cancelled." : "The resume could not be downloaded here."; });
        });
      });
    });
  }
})();
