/* Cusano Building Advisory: small, dependency-free site script */
(function () {
  var doc = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Header: border once scrolled
  var header = document.querySelector('.site-header');
  var onScroll = function () { if (header) header.classList.toggle('is-scrolled', window.scrollY > 8); };
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

  // Mobile menu: aria-expanded stays in sync; closes on choice, Escape or outside tap
  var toggle = document.querySelector('.nav-toggle'), nav = document.getElementById('primary-nav');
  if (toggle && nav) {
    var setOpen = function (open) { nav.classList.toggle('is-open', open); toggle.setAttribute('aria-expanded', open ? 'true' : 'false'); };
    toggle.addEventListener('click', function () { setOpen(toggle.getAttribute('aria-expanded') !== 'true'); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('is-open')) { setOpen(false); toggle.focus(); } });
    document.addEventListener('click', function (e) { if (nav.classList.contains('is-open') && !nav.contains(e.target) && !toggle.contains(e.target)) setOpen(false); });
    window.addEventListener('resize', function () { if (window.innerWidth > 980) setOpen(false); });
  }

  // Reveal sections and draw the cross-section (pre-states are armed in CSS only when html.js is set)
  var targets = document.querySelectorAll('.rv, .xs');
  if (!('IntersectionObserver' in window) || reduce) {
    targets.forEach(function (el) { el.classList.add('in', 'is-drawn'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add(en.target.classList.contains('xs') ? 'is-drawn' : 'in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    // Anything already on screen at load appears at once (no fade), so the first view is never mid-transition
    targets.forEach(function (el) {
      if (!el.classList.contains('xs') && el.getBoundingClientRect().top < window.innerHeight * 0.92) { el.classList.add('in', 'instant'); }
      else io.observe(el);
    });
    // Safety net: anything still hidden after load + 2.5s is shown (e.g. full-page captures, print)
    window.addEventListener('load', function () { setTimeout(function () { targets.forEach(function (el) { if (!el.classList.contains('in') && !el.classList.contains('is-drawn')) el.classList.add('in', 'instant', 'is-drawn'); }); }, 2500); });
  }
  window.addEventListener('beforeprint', function () { targets.forEach(function (el) { el.classList.add('in', 'is-drawn'); }); });

  // Footer year
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Preselect plan from ?plan= on the contact page
  var interest = document.getElementById('f-interest');
  if (interest) { var m = location.search.match(/[?&]plan=([a-z-]+)/); if (m) { for (var i = 0; i < interest.options.length; i++) if (interest.options[i].value === m[1]) interest.selectedIndex = i; } }

  // Fit-call form: submit to Netlify Forms without leaving the page; falls back to a normal POST
  var form = document.getElementById('fit-form');
  if (form && window.fetch && window.FormData) {
    form.addEventListener('submit', function (e) {
      if (!form.checkValidity()) return;
      e.preventDefault();
      var status = form.querySelector('.form-status'), btn = form.querySelector('button[type=submit]');
      btn.disabled = true; status.textContent = 'Sending...';
      fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() })
        .then(function (r) { if (!r.ok) throw new Error(r.status); window.location.href = 'thanks.html'; })
        .catch(function () { btn.disabled = false; status.textContent = 'That did not send. Please email hello@cusanobuildingadvisory.com and we will reply within one business day.'; });
    });
  }
})();
