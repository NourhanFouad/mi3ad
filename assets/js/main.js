(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hdr = document.querySelector('header.site');
  function onScroll() {
    if (hdr) hdr.classList.toggle('stuck', window.scrollY > 8);
    var bar = document.getElementById('mbar');
    if (bar) bar.classList.toggle('show', window.scrollY > 320);
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var burger = document.getElementById('burger'), m = document.getElementById('mmenu');
  if (burger && m) {
    burger.addEventListener('click', function () { var o = m.classList.toggle('open'); burger.setAttribute('aria-expanded', o ? 'true' : 'false'); });
    Array.prototype.forEach.call(m.querySelectorAll('a'), function (a) { a.addEventListener('click', function () { m.classList.remove('open'); }); });
  }
  var rev = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    Array.prototype.forEach.call(rev, function (el) { io.observe(el); });
  } else { Array.prototype.forEach.call(rev, function (el) { el.classList.add('in'); }); }
  function arabic(x) { return String(x).replace(/[0-9]/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[+d]; }); }
  function runCounter(el) {
    var target = parseFloat(el.getAttribute('data-count')), final = el.getAttribute('data-final') || String(target), done = false;
    function finish() { if (done) return; done = true; el.textContent = final; }
    if (reduce) { finish(); return; }
    var t0 = Date.now(), dur = 1300;
    var timer = setInterval(function () {
      var p = Math.min(1, (Date.now() - t0) / dur), e = 1 - Math.pow(1 - p, 3), v = target * e;
      if (p >= 1) { clearInterval(timer); finish(); return; }
      el.textContent = target % 1 ? arabic(v.toFixed(1)) : arabic(Math.round(v).toLocaleString('en-US'));
    }, 50);
    setTimeout(finish, dur + 250);
  }
  var nums = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window) {
    var io2 = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { runCounter(e.target); io2.unobserve(e.target); } }); }, { threshold: 0.4 });
    Array.prototype.forEach.call(nums, function (el) { io2.observe(el); });
  } else { Array.prototype.forEach.call(nums, function (el) { runCounter(el); }); }
  var f = document.getElementById('trialform');
  if (f) { var submit = f.querySelector("[data-preview-submit]"); if (submit) submit.disabled = false; }
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault();
    var name = f.elements.namedItem("name").value.trim(), phone = f.phone.value.trim(), clinic = f.clinic.value.trim();
    if (name.length < 2 || !clinic) {
      (name.length < 2 ? f.elements.namedItem("name") : (!clinic ? f.clinic : f.phone)).focus(); return;
    }
    var lines = ['معاينة التسجيل · ميعاد', 'الاسم: ' + name, 'الموبايل: ' + phone, 'العيادة: ' + clinic,
                 'العدد: ' + f.size.value, 'النشاط: ' + f.kind.value];
    if (f.notes.value.trim()) lines.push('ملاحظات: ' + f.notes.value.trim());
      var view = f.querySelector(".demo-preview");
      if (view) { view.textContent = lines.filter(function(line) { return !line.includes("رقم غير حقيقي"); }).join("\n"); view.hidden = false; view.focus(); }
  });
})();
