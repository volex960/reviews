/* VIZORA — مِرصد : حركة الموقع والنماذج */
(function () {
  'use strict';
  var animOff = /(\?|&)anim=off/.test(location.search);
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- القائمة على الجوال ---- */
  var burger = document.getElementById('burger');
  var nav = document.getElementById('nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      nav.classList.toggle('is-open');
    });
  }

  /* ---- ظهور تدريجي: لا نخفي شيئًا لو لم يعمل السكربت ---- */
  var reveals = [].slice.call(document.querySelectorAll('.reveal'));
  if (reveals.length) {
    if (animOff || reduce || !('IntersectionObserver' in window)) {
      reveals.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      document.documentElement.classList.add('reveal-armed');
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add('is-in');
            io.unobserve(e.target);
          }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
      reveals.forEach(function (el) { io.observe(el); });
      window.addEventListener('load', function () {
        reveals.forEach(function (el) {
          if (el.getBoundingClientRect().top < window.innerHeight) el.classList.add('is-in');
        });
      });
    }
  }

  /* ---- زر «مفيد» ---- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('[data-helpful]') : null;
    if (!b) return;
    var m = (b.textContent || '').match(/\d+/);
    var n = m ? parseInt(m[0], 10) : 0;
    var on = b.classList.toggle('is-on');
    b.textContent = 'مفيد (' + (on ? n + 1 : Math.max(0, n - 1)) + ')';
  });

  /* ---- تصفية الأنشطة بالوسوم ---- */
  var chips = [].slice.call(document.querySelectorAll('[data-cat]'));
  if (chips.length) {
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        chips.forEach(function (x) { x.classList.remove('is-on'); });
        c.classList.add('is-on');
        var cat = c.textContent.trim();
        [].slice.call(document.querySelectorAll('.row')).forEach(function (r) {
          var tag = r.querySelector('.tag');
          var show = cat === 'الكل' || (tag && tag.textContent.trim() === cat);
          r.style.display = show ? '' : 'none';
        });
      });
    });
  }

  /* ---- نجوم النموذج ---- */
  var rate = document.getElementById('rate');
  if (rate) {
    var btns = [].slice.call(rate.querySelectorAll('button'));
    var hint = document.getElementById('rateHint');
    var labels = ['', 'ضعيف', 'مقبول', 'جيد', 'جيد جدًا', 'ممتاز'];
    function paint(v) {
      btns.forEach(function (b, i) { b.classList.toggle('is-on', i < v); });
      rate.setAttribute('data-value', String(v));
      if (hint) hint.textContent = v ? labels[v] + ' — ' + v + ' من ٥' : 'اختر من نجمة إلى خمس نجوم.';
    }
    btns.forEach(function (b, i) {
      b.addEventListener('click', function () { paint(i + 1); });
      b.addEventListener('mouseenter', function () {
        btns.forEach(function (x, j) { x.classList.toggle('is-on', j <= i); });
      });
    });
    rate.addEventListener('mouseleave', function () { paint(parseInt(rate.getAttribute('data-value'), 10) || 0); });
  }

  /* ---- النماذج: تحقق + رسالة نجاح ---- */
  function validate(form) {
    var ok = true;
    [].slice.call(form.querySelectorAll('[required]')).forEach(function (f) {
      var v = (f.value || '').trim();
      var bad = !v || (f.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v));
      if (f.tagName === 'TEXTAREA' && v && v.length < 30) bad = true;
      f.style.borderColor = bad ? 'var(--bad)' : '';
      if (bad) ok = false;
    });
    var r = document.getElementById('rate');
    if (r && form.id === 'reviewForm' && !(parseInt(r.getAttribute('data-value'), 10) > 0)) ok = false;
    return ok;
  }
  ['reviewForm', 'contactForm'].forEach(function (id) {
    var form = document.getElementById(id);
    if (!form) return;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!validate(form)) {
        var first = form.querySelector('[required]');
        if (first && first.style.borderColor) first.focus();
        return;
      }
      var ok = document.getElementById('ok');
      if (ok) { ok.classList.add('is-on'); ok.scrollIntoView({ block: 'center' }); }
      form.reset();
      var r = document.getElementById('rate');
      if (r) { r.setAttribute('data-value', '0'); [].slice.call(r.querySelectorAll('button')).forEach(function (b) { b.classList.remove('is-on'); }); }
    });
  });
})();
