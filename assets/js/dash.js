/* VIZORA — مِرصد : منطق اللوحات (جلسة ديمو + تبويبات + طابور المراجعة) */
(function () {
  'use strict';
  var KEY = 'mirsad-demo-session';

  function read() {
    try { return JSON.parse(sessionStorage.getItem(KEY) || 'null'); } catch (e) { return null; }
  }
  function go(url) { location.replace(url); }

  var body = document.body;
  var need = body.getAttribute('data-need'); /* admin | owner */
  var s = read();

  if (need) {
    if (!s || !s.kind) { go('../demo/'); return; }
    if (need === 'admin' && s.kind !== 'admin') { go('../demo/'); return; }
    if (need === 'owner' && s.kind !== 'owner') { go('../demo/'); return; }
  }

  [].slice.call(document.querySelectorAll('[data-name]')).forEach(function (el) {
    el.textContent = (s && s.name) || 'زائر';
  });
  [].slice.call(document.querySelectorAll('[data-role]')).forEach(function (el) {
    el.textContent = (s && s.role) || '';
  });
  [].slice.call(document.querySelectorAll('[data-initial]')).forEach(function (el) {
    el.textContent = ((s && s.name) || 'ز').trim().charAt(0);
  });
  [].slice.call(document.querySelectorAll('[data-email]')).forEach(function (el) {
    el.textContent = (s && s.email) || '';
  });

  var out = document.getElementById('logout');
  if (out) out.addEventListener('click', function (e) {
    e.preventDefault();
    sessionStorage.removeItem(KEY);
    go('../demo/');
  });

  /* تبويبات */
  [].slice.call(document.querySelectorAll('.tabs [data-tab]')).forEach(function (b) {
    b.addEventListener('click', function () {
      [].slice.call(document.querySelectorAll('.tabs [data-tab]')).forEach(function (x) {
        x.classList.remove('is-on');
      });
      b.classList.add('is-on');
      var t = b.getAttribute('data-tab');
      [].slice.call(document.querySelectorAll('[data-panel]')).forEach(function (p) {
        p.style.display = (t === 'all' || p.getAttribute('data-panel') === t) ? '' : 'none';
      });
    });
  });

  /* طابور المراجعة: قبول/رفض */
  var queue = document.querySelectorAll('.qitem');
  function pending() {
    return [].slice.call(document.querySelectorAll('.qitem')).filter(function (x) {
      return !x.classList.contains('is-gone');
    }).length;
  }
  function refresh() {
    var n = pending();
    [].slice.call(document.querySelectorAll('[data-pending]')).forEach(function (el) {
      el.textContent = n;
    });
    [].slice.call(document.querySelectorAll('[data-pending-num]')).forEach(function (el) {
      el.textContent = n;
    });
  }
  [].slice.call(document.querySelectorAll('[data-approve]')).forEach(function (b) {
    b.addEventListener('click', function () {
      var it = b.closest('.qitem');
      if (it) { it.classList.add('is-gone'); }
      var toast = document.getElementById('toast');
      if (toast) { toast.textContent = 'تم نشر التقييم وأصبح ظاهرًا في صفحة النشاط.'; toast.classList.add('on'); }
      refresh();
    });
  });
  [].slice.call(document.querySelectorAll('[data-reject]')).forEach(function (b) {
    b.addEventListener('click', function () {
      var it = b.closest('.qitem');
      if (it) { it.classList.add('is-gone'); }
      var toast = document.getElementById('toast');
      if (toast) { toast.textContent = 'تم رفض التقييم وإبلاغ صاحبه بسبب الرفض.'; toast.classList.add('on'); }
      refresh();
    });
  });
  refresh();

  /* بحث في الجداول */
  [].slice.call(document.querySelectorAll('[data-search]')).forEach(function (inp) {
    inp.addEventListener('input', function () {
      var q = inp.value.trim();
      var table = document.querySelector(inp.getAttribute('data-search'));
      if (!table) return;
      [].slice.call(table.querySelectorAll('tbody tr')).forEach(function (tr) {
        tr.style.display = tr.textContent.indexOf(q) > -1 ? '' : 'none';
      });
    });
  });

  /* رد صاحب النشاط */
  [].slice.call(document.querySelectorAll('[data-reply]')).forEach(function (b) {
    b.addEventListener('click', function () {
      var box = b.closest('.reply');
      var ta = box.querySelector('textarea');
      if (!ta.value.trim()) { ta.focus(); ta.style.borderColor = 'var(--bad)'; return; }
      ta.style.borderColor = '';
      var saved = box.querySelector('.saved');
      if (saved) { saved.textContent = 'تم حفظ الرد ونشره تحت التقييم.'; saved.classList.add('on'); }
      b.disabled = true;
      b.textContent = 'تم الرد';
    });
  });

  /* تنبيه صغير */
  var toast = document.getElementById('toast');
  if (toast) setTimeout(function () { toast.classList.remove('on'); }, 6000);
})();
