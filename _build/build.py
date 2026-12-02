# -*- coding: utf-8 -*-
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND = "مِرصد"
TAG = "MIRSAD"
PHONE = "+20 2 2735 8890"
MAIL = "hello@mirsad.eg"
NAV = [("index.html", "الرئيسية"), ("places.html", "الأنشطة"), ("write.html", "أضف تقييمًا"),
       ("about.html", "كيف يعمل")]
CATS = ["المطاعم", "المقاهي", "الصحة", "الرياضة", "المخابز", "الخدمات"]

STAR = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.6l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.4 6.2 20.5l1.1-6.5L2.6 9.4l6.5-.9z"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L9 17l-5-5"/></svg>'

# name, category, score, count, area, tags, initials, gradient
BIZ = [
    ("مطعم زيتون", "المطاعم", "4.7", "342", "الزمالك", ["مأكولات شامية", "عائلي", "تراس"], "ز", "#0e7c6b,#0a5f52"),
    ("مقهى بيضاء", "المقاهي", "4.5", "218", "المعادي", ["قهوة مختصة", "واي فاي", "هدوء"], "ب", "#3b5b8c,#243b5e"),
    ("عيادة النخيل للأسنان", "الصحة", "4.8", "176", "مدينة نصر", ["أسنان", "حجز مسبق", "تأمين"], "ن", "#1c6f8a,#124a5c"),
    ("جيم أثلتيك كورنر", "الرياضة", "4.2", "401", "التجمع الخامس", ["حديد", "حصص", "مدرب خاص"], "أ", "#8a5a1c,#5e3c10"),
    ("مخبز السنابل", "المخابز", "4.9", "512", "المهندسين", ["خبز حجري", "حلويات", "توصيل"], "س", "#a04a2a,#6f3018"),
    ("استوديو عدسة", "الخدمات", "4.6", "94", "وسط البلد", ["تصوير", "منتجات", "بورتريه"], "ع", "#5b3b7a,#3c2753"),
    ("صيدلية العشرين", "الصحة", "4.4", "133", "الدقي", ["٢٤ ساعة", "توصيل", "روشتة"], "ص", "#2f6b3c,#1d4727"),
    ("مطعم بحر وملح", "المطاعم", "4.3", "267", "الإسكندرية", ["أسماك", "مشويات", "بحر"], "ح", "#1f5f7a,#123f52"),
]
REVIEWS = [
    ("منى عبد الحكيم", "م", "#0e7c6b", "5", "أفضل مزة أكلتها في القاهرة. الخدمة سريعة والتراس مريح جدًا في المسا.",
     "قبل ٣ أيام", "٢٤", True),
    ("كريم فتحي", "ك", "#3b5b8c", "4", "الأكل ممتاز، لكن الانتظار يوم الخميس طويل شوية. الحجز المسبق بيوفر وقت.",
     "قبل ٥ أيام", "١١", True),
    ("سارة الشامي", "س", "#a04a2a", "5", "جيت مع الأهل والجو كان هادي. الفتة والحمص على حقهم، والأسعار معقولة لحجم الطبق.",
     "قبل أسبوع", "٣١", False),
    ("أحمد الشرقاوي", "أ", "#5b3b7a", "4", "المكان نضيف والخدمة محترمة. الموسيقى عالية شوية بعد التاسعة.",
     "قبل ٩ أيام", "٧", True),
    ("نورهان مصطفى", "ن", "#1c6f8a", "5", "طلبت توصيل ووصل في ٣٥ دقيقة والأكل سخن. التغليف محترم جدًا.",
     "قبل ١٢ يومًا", "١٩", True),
    ("يوسف الديب", "ي", "#2f6b3c", "3", "الطعم حلو لكن الجزء صغير بالنسبة للسعر. المزة أحسن من المشاوي.",
     "قبل ١٤ يومًا", "٥", False),
]


def ar(x):
    tbl = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
    return str(x).translate(tbl).replace(".", "٫")


def stars(score, lg=False):
    n = float(score)
    out = []
    for i in range(1, 6):
        fill = "currentColor" if n >= i else ("url(#h)" if n >= i - 0.5 else "none")
        out.append(STAR)
    cls = "stars stars--lg" if lg else "stars"
    # simple: full stars for rounded value, rest muted via opacity
    html = ""
    for i in range(1, 6):
        op = "1" if n >= i - 0.4 else ".28"
        html += '<span style="opacity:%s">%s</span>' % (op, STAR)
    return '<span class="%s" aria-label="%s من ٥">%s</span>' % (cls, score, html)


def head(title, desc, active, extra=""):
    nav = "".join('<a href="%s"%s>%s</a>' % (h, ' class="is-on"' if h == active else "", t) for h, t in NAV)
    return """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s — %s</title>
<meta name="description" content="%s">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/style.css">
%s
</head>
<body>
<a href="#main" style="position:absolute;right:-9999px" class="skip">تخطَّ إلى المحتوى</a>
<header class="top">
  <div class="wrap top__in">
    <a href="index.html" class="brand"><span class="brand__mark">م</span>
      <span>%s<span class="brand__sub">%s</span></span></a>
    <nav class="nav" id="nav">%s</nav>
    <div class="top__cta">
      <a href="places.html" class="btn btn--ghost btn--sm">تصفّح الأنشطة</a>
      <a href="write.html" class="btn btn--primary btn--sm">أضف تقييمك</a>
      <button class="burger" id="burger" aria-label="القائمة"><span></span></button>
    </div>
  </div>
</header>
""" % (title, BRAND, desc, extra, BRAND, TAG, nav)


FOOT = """
<footer class="foot">
  <div class="wrap">
    <div class="foot__grid">
      <div>
        <div class="brand"><span class="brand__mark">م</span><span>%s<span class="brand__sub">%s</span></span></div>
        <p style="font-size:13.5px;max-width:34ch">دليل تقييمات عربي للأنشطة المحلية. كل تقييم يمر على مراجعة بشرية قبل النشر، ونرفض التقييمات المدفوعة.</p>
      </div>
      <div><h5>تصفّح</h5><a href="places.html">كل الأنشطة</a><a href="places.html">الأعلى تقييمًا</a><a href="index.html">أحدث التقييمات</a></div>
      <div><h5>للأنشطة</h5><a href="about.html">أضف نشاطك</a><a href="portal/">بوابة صاحب النشاط</a><a href="about.html">سياسة التقييمات</a></div>
      <div><h5>تواصل</h5><a href="contact.html">%s</a><a href="contact.html">%s</a><a href="about.html">الأسئلة الشائعة</a></div>
    </div>
    <div class="foot__bottom">
      <span>© ٢٠٢٦ %s — نسخة تجريبية للقالب. الأسماء والتقييمات وهمية.</span>
      <span>قالب من VIZORA · ترخيص تجاري</span>
    </div>
  </div>
</footer>
<script src="assets/js/main.js"></script>
</body>
</html>
""" % (BRAND, TAG, PHONE, MAIL, BRAND)


def bcard(b):
    name, cat, score, cnt, area, tags, ini, grad = b
    tg = "".join('<span class="tag">%s</span>' % t for t in tags)
    return """<a class="bcard reveal" href="place.html">
  <div class="bcard__top" style="background:linear-gradient(135deg,%s)">
    <span class="bcard__mark">%s</span><span class="bcard__cat">%s</span>
  </div>
  <div class="bcard__body">
    <div class="bcard__name">%s</div>
    <div class="bcard__line">%s <b>%s</b> <span>(%s تقييم)</span></div>
    <div class="bcard__line">%s</div>
    <div class="bcard__tags">%s</div>
  </div>
  <div class="bcard__foot"><span>اقرأ التقييمات</span><span>←</span></div>
</a>""" % (grad, ini, cat, name, stars(score), ar(score), ar(cnt), area, tg)


def rev(r):
    who, ini, col, sc, body, when, helpful, ver = r
    v = '<span class="verified">%s زيارة موثّقة</span>' % CHECK if ver else ""
    return """<article class="rev reveal">
  <div class="rev__head">
    <span class="avatar" style="background:%s">%s</span>
    <div><div class="rev__who">%s %s</div><div class="rev__when">%s</div></div>
    <div class="rev__score">%s</div>
  </div>
  <p class="rev__body">%s</p>
  <div class="rev__foot">
    <button class="helpful" data-helpful>مفيد (%s)</button>
    <span>هل كان هذا التقييم مفيدًا؟</span>
  </div>
</article>""" % (col, ini, who, v, when, stars(sc), body, helpful)


def page_index():
    cards = "".join(bcard(b) for b in BIZ[:6])
    revs = "".join(rev(r) for r in REVIEWS[:4])
    chips = "".join('<a class="chip" href="places.html">%s</a>' % c for c in CATS)
    return head("دليل تقييمات الأنشطة", "دليل تقييمات عربي للأنشطة المحلية: مطاعم، مقاهي، عيادات، جيم، خدمات. تقييمات موثّقة ومراجعة قبل النشر.", "index.html") + """
<main id="main">
<section class="hero">
  <div class="wrap hero__grid">
    <div>
      <span class="eyebrow"><i></i> ١٨٬٦٤٠ تقييمًا موثّقًا هذا العام</span>
      <h1>اقرأ التقييم <em>قبل</em> ما تجرّب</h1>
      <p class="lead">مِرصد دليل تقييمات عربي للأنشطة المحلية: مطاعم ومقاهي وعيادات وجيم وخدمات. كل تقييم يمر على مراجعة بشرية، ونرفض أي تقييم مدفوع.</p>
      <form class="search" onsubmit="return false">
        <input type="search" placeholder="ابحث باسم النشاط أو النوع أو المنطقة…" aria-label="بحث">
        <a href="places.html" class="btn btn--primary">ابحث</a>
      </form>
      <div class="chips">%s</div>
    </div>
    <aside class="scorecard reveal">
      <div class="scorecard__head">
        <div><div class="scorecard__name">مطعم زيتون</div><div class="scorecard__meta">الزمالك · مطاعم شامية</div></div>
        <span class="badge-ok">%s موثّق</span>
      </div>
      <div class="big"><b>٤٫٧</b><span>من ٥ — ٣٤٢ تقييمًا</span></div>
      <div style="margin-top:6px">%s</div>
      <div class="bars">
        <div class="bar"><span>٥ نجوم</span><div class="bar__track"><div class="bar__fill" style="width:72%%"></div></div><span>٧٢%%</span></div>
        <div class="bar"><span>٤ نجوم</span><div class="bar__track"><div class="bar__fill" style="width:19%%"></div></div><span>١٩%%</span></div>
        <div class="bar"><span>٣ نجوم</span><div class="bar__track"><div class="bar__fill" style="width:6%%"></div></div><span>٦%%</span></div>
        <div class="bar"><span>نجمتان</span><div class="bar__track"><div class="bar__fill" style="width:2%%"></div></div><span>٢%%</span></div>
        <div class="bar"><span>نجمة</span><div class="bar__track"><div class="bar__fill" style="width:1%%"></div></div><span>١%%</span></div>
      </div>
      <div class="scorecard__foot">آخر تقييم: قبل ٣ أيام · <a href="place.html" style="color:var(--teal);font-weight:700">كل التقييمات ←</a></div>
    </aside>
  </div>
</section>

<section class="wrap" style="margin-top:18px">
  <div class="stats reveal">
    <div class="stat"><b>٢٬٤١٨</b><span>نشاط مُدرج</span></div>
    <div class="stat"><b>١٨٬٦٤٠</b><span>تقييم منشور</span></div>
    <div class="stat"><b>٤٫٣</b><span>متوسط التقييم العام</span></div>
    <div class="stat"><b>٣٦ ساعة</b><span>أقصى وقت مراجعة</span></div>
  </div>
</section>

<section class="wrap" style="margin-top:56px">
  <div class="section-head">
    <div><h2 class="section">الأعلى تقييمًا هذا الشهر</h2><p>ترتيب حسب المتوسط المرجّح، مع استبعاد الأنشطة التي يقل عدد تقييماتها عن ٥٠.</p></div>
    <a href="places.html" class="more">كل الأنشطة ←</a>
  </div>
  <div class="cards">%s</div>
</section>

<section class="wrap" style="margin-top:56px">
  <div class="section-head">
    <div><h2 class="section">أحدث التقييمات</h2><p>ما كتبه الزوار خلال الأسبوعين الماضيين، بعد المراجعة.</p></div>
    <a href="write.html" class="more">أضف تقييمك ←</a>
  </div>
  <div class="reviews">%s</div>
</section>

<section class="wrap" style="margin-top:56px">
  <div class="section-head"><div><h2 class="section">كيف يعمل مِرصد</h2><p>ثلاث خطوات بين الزائر والتقييم المنشور.</p></div></div>
  <div class="steps">
    <div class="step reveal"><div class="step__n">١</div><h3>ابحث وقارن</h3><p>ابحث باسم النشاط أو النوع أو المنطقة، ورتّب النتائج بالتقييم أو عدد التقييمات أو الأحدث.</p></div>
    <div class="step reveal"><div class="step__n">٢</div><h3>اقرأ التفاصيل</h3><p>كل نشاط له صفحة فيها توزيع النجوم، وآخر التقييمات، والمواعيد والعنوان وأرقام التواصل.</p></div>
    <div class="step reveal"><div class="step__n">٣</div><h3>اكتب تقييمك</h3><p>اختر النجوم واكتب تجربتك. التقييم يمر على مراجعة قبل النشر، ويظهر اسمك الأول فقط إن أردت.</p></div>
  </div>
</section>

<section class="wrap" style="margin-top:56px">
  <div class="section-head"><div><h2 class="section">قواعد النزاهة</h2><p>ثلاثة قواعد نطبقها على كل تقييم قبل النشر.</p></div></div>
  <div class="policy">
    <div class="pol reveal">%s<div><h4>لا تقييمات مدفوعة</h4><p>لا نبيع ترتيبًا ولا نجومًا. أي نشاط يدفع مقابل تقييم يُحذف من الدليل نهائيًا.</p></div></div>
    <div class="pol reveal">%s<div><h4>مراجعة بشرية</h4><p>كل تقييم يقرأه مراجع قبل النشر خلال ٣٦ ساعة، ونرفض السبّ والبيانات الشخصية والتكرار.</p></div></div>
    <div class="pol reveal">%s<div><h4>حق الرد</h4><p>صاحب النشاط يرد على أي تقييم من بوابته، والرد يظهر تحت التقييم موسومًا باسم النشاط.</p></div></div>
  </div>
</section>

<section class="wrap" style="margin-top:56px">
  <div class="cta reveal">
    <div><h2>عندك نشاط؟ خلّي الزوار يلاقوك</h2><p>أضف نشاطك مجانًا، ورد على التقييمات من بوابة أصحاب الأنشطة. لا رسوم على الإدراج ولا على الردود.</p></div>
    <a href="about.html" class="btn btn--amber">أضف نشاطك</a>
  </div>
</section>
</main>
""" % (chips, CHECK, stars("4.7"), cards, revs, CHECK, CHECK, CHECK) + FOOT


def page_places():
    rows = ""
    for b in BIZ:
        name, cat, score, cnt, area, tags, ini, grad = b
        rows += """<a class="row reveal" href="place.html">
  <span class="row__mark" style="background:linear-gradient(135deg,%s)">%s</span>
  <div>
    <div class="row__name">%s <span class="tag">%s</span></div>
    <div class="row__meta"><span>%s</span><span>%s تقييم</span><span>%s</span></div>
  </div>
  <div class="row__score"><b>%s</b>%s</div>
</a>""" % (grad, ini, name, cat, area, ar(cnt), " · ".join(tags), ar(score), stars(score))
    chips = "".join('<button class="chip%s" data-cat>%s</button>' % (' is-on' if i == 0 else '', c)
                    for i, c in enumerate(["الكل"] + CATS))
    return head("كل الأنشطة", "تصفّح كل الأنشطة المدرجة في مِرصد مع التقييم وعدد المراجعات والمنطقة، مع تصفية بالنوع والترتيب.", "places.html") + """
<main id="main">
<section class="wrap phead">
  <div class="crumb"><a href="index.html">الرئيسية</a> / الأنشطة</div>
  <h1>كل الأنشطة</h1>
  <p class="lead">٨ أنشطة في هذه الصفحة التجريبية من أصل ٢٬٤١٨ في الدليل الكامل.</p>
</section>

<section class="wrap">
  <div class="filters">
    <div class="chips" style="margin:0">%s</div>
    <span class="grow"></span>
    <select aria-label="ترتيب">
      <option>الأعلى تقييمًا</option>
      <option>الأكثر تقييمات</option>
      <option>الأحدث إضافة</option>
      <option>الأقرب إليّ</option>
    </select>
  </div>
  <div class="rows">%s</div>
  <p style="margin-top:22px;font-size:13.5px;color:var(--muted)">الصفحة ١ من ٣٠٣ · <a href="#" style="color:var(--teal);font-weight:700">الصفحة التالية ←</a></p>
</section>
</main>
""" % (chips, rows) + FOOT


def page_place():
    b = BIZ[0]
    revs = "".join(rev(r) for r in REVIEWS)
    return head("مطعم زيتون — الزمالك", "صفحة نشاط في مِرصد: توزيع النجوم، آخر التقييمات، المواعيد والعنوان وأرقام التواصل.", "places.html") + """
<main id="main">
<section class="wrap phead">
  <div class="crumb"><a href="index.html">الرئيسية</a> / <a href="places.html">المطاعم</a> / مطعم زيتون</div>
</section>

<section class="wrap">
  <div class="place">
    <div>
      <div class="place__head reveal">
        <span class="place__mark" style="background:linear-gradient(135deg,#0e7c6b,#0a5f52)">ز</span>
        <div style="flex:1">
          <h1 class="place__title">مطعم زيتون</h1>
          <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-top:8px">
            %s <b style="font-size:19px">٤٫٧</b>
            <span style="color:var(--muted);font-size:14px">٣٤٢ تقييمًا</span>
            <span class="verified">%s نشاط موثّق</span>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px">
            <span class="tag">مأكولات شامية</span><span class="tag">عائلي</span><span class="tag">تراس</span><span class="tag">حجز مسبق</span>
          </div>
        </div>
        <a href="write.html" class="btn btn--primary">اكتب تقييمًا</a>
      </div>

      <div class="dist">
        <div style="display:contents">
          <div style="text-align:center">
            <div style="font-size:52px;font-weight:800;line-height:1;letter-spacing:-1.5px">٤٫٧</div>
            <div style="margin:8px 0">%s</div>
            <div style="font-size:13px;color:var(--muted)">٣٤٢ تقييمًا</div>
          </div>
          <div class="bars" style="margin:0">
            <div class="bar"><span>٥ نجوم</span><div class="bar__track"><div class="bar__fill" style="width:72%%"></div></div><span>٢٤٦</span></div>
            <div class="bar"><span>٤ نجوم</span><div class="bar__track"><div class="bar__fill" style="width:19%%"></div></div><span>٦٥</span></div>
            <div class="bar"><span>٣ نجوم</span><div class="bar__track"><div class="bar__fill" style="width:6%%"></div></div><span>٢١</span></div>
            <div class="bar"><span>نجمتان</span><div class="bar__track"><div class="bar__fill" style="width:2%%"></div></div><span>٧</span></div>
            <div class="bar"><span>نجمة</span><div class="bar__track"><div class="bar__fill" style="width:1%%"></div></div><span>٣</span></div>
          </div>
        </div>
      </div>

      <div style="display:flex;align-items:center;justify-content:space-between;margin:34px 0 16px">
        <h2 class="section">آخر التقييمات</h2>
        <select aria-label="ترتيب التقييمات" style="border:1px solid var(--line);border-radius:9px;padding:9px 12px;background:#fff;font-weight:600;font-size:14px">
          <option>الأحدث</option><option>الأعلى تقييمًا</option><option>الأكثر إفادة</option>
        </select>
      </div>
      <div class="reviews">%s</div>
      <button class="btn btn--ghost btn--block" style="margin-top:16px">اعرض ٣٣٦ تقييمًا آخر</button>
    </div>

    <aside class="side">
      <h4>بيانات النشاط</h4>
      <dl>
        <div><dt>العنوان</dt><dd>١٤ شارع البرازيل، الزمالك، القاهرة</dd></div>
        <div><dt>الهاتف</dt><dd>+20 2 2735 4410</dd></div>
        <div><dt>النوع</dt><dd>مطعم شامي — عائلي</dd></div>
        <div><dt>متوسط الفرد</dt><dd>٣٥٠–٥٠٠ ج.م</dd></div>
      </dl>
      <h4 style="margin-top:20px">المواعيد</h4>
      <div class="hours">
        <div><span>السبت — الخميس</span><b>١٢:٠٠ ظ — ١٢:٠٠ ص</b></div>
        <div><span>الجمعة</span><b>١:٠٠ ظ — ١:٠٠ ص</b></div>
        <div><span>التراس</span><b>حتى ٢:٠٠ ص</b></div>
      </div>
      <a href="write.html" class="btn btn--primary btn--block" style="margin-top:20px">اكتب تقييمًا</a>
      <p style="font-size:12.5px;color:var(--muted-2);margin-top:10px">التقييم يمر على مراجعة قبل النشر. لا نقبل تقييمات من صاحب النشاط أو منافسيه.</p>
    </aside>
  </div>
</section>
</main>
""" % (stars("4.7", True), CHECK, stars("4.7", True), revs) + FOOT


def page_write():
    opts = "".join("<option>%s</option>" % b[0] for b in BIZ)
    return head("أضف تقييمًا", "أضف تقييمك لنشاط في مِرصد: اختر النجوم، اكتب تجربتك، وأرفق تاريخ الزيارة. المراجعة قبل النشر خلال ٣٦ ساعة.", "write.html") + """
<main id="main">
<section class="wrap phead">
  <div class="crumb"><a href="index.html">الرئيسية</a> / أضف تقييمًا</div>
  <h1>أضف تقييمًا</h1>
  <p class="lead">اكتب تجربتك بصراحة. التقييم يمر على مراجعة بشرية قبل النشر، ويظهر باسمك الأول فقط.</p>
</section>

<section class="wrap wgrid">
  <div class="form-card">
    <div class="ok-msg" id="ok">تم استلام تقييمك. سيظهر بعد المراجعة خلال ٣٦ ساعة، ووصلتك رسالة تأكيد على بريدك.</div>
    <div class="note">لاحظ: هذه نسخة ديمو من القالب. النموذج يتحقق من البيانات ويعرض رسالة نجاح، لكنه لا يرسل شيئًا ولا يحفظ تقييمًا.</div>
    <form id="reviewForm" novalidate>
      <div class="field">
        <label for="biz">النشاط</label>
        <select id="biz" required>%s</select>
      </div>
      <div class="field">
        <label>تقييمك</label>
        <div class="rate" id="rate" data-value="0">
          <button type="button" aria-label="نجمة ١">%s</button>
          <button type="button" aria-label="نجمة ٢">%s</button>
          <button type="button" aria-label="نجمة ٣">%s</button>
          <button type="button" aria-label="نجمة ٤">%s</button>
          <button type="button" aria-label="نجمة ٥">%s</button>
        </div>
        <small id="rateHint">اختر من نجمة إلى خمس نجوم.</small>
      </div>
      <div class="two">
        <div class="field"><label for="nm">اسمك</label><input id="nm" required placeholder="الاسم الأول يكفي"><small>يظهر الاسم الأول وحرف العائلة.</small></div>
        <div class="field"><label for="dt">تاريخ الزيارة</label><input id="dt" type="date" required></div>
      </div>
      <div class="field">
        <label for="ttl">عنوان التقييم</label>
        <input id="ttl" required maxlength="70" placeholder="مثال: مزة ممتازة وخدمة سريعة">
        <small>حتى ٧٠ حرفًا.</small>
      </div>
      <div class="field">
        <label for="bd">تجربتك</label>
        <textarea id="bd" required placeholder="ما أعجبك؟ ما لم يعجبك؟ اكتب تفاصيل تساعد غيرك: الطلب، الخدمة، النظافة، الأسعار…"></textarea>
        <small>٣٠ حرفًا على الأقل. لا تكتب أرقام هواتف أو بيانات شخصية.</small>
      </div>
      <label class="check"><input type="checkbox" id="vf"><span>أؤكد أنني زرت هذا النشاط فعليًا، وأن هذا التقييم تجربتي الشخصية دون مقابل.</span></label>
      <button class="btn btn--primary btn--block" type="submit">أرسل التقييم للمراجعة</button>
    </form>
  </div>

  <aside class="side">
    <h4>قبل ما ترسل</h4>
    <div class="hours" style="font-size:13.5px">
      <div><span>طول التقييم</span><b>٣٠ حرفًا على الأقل</b></div>
      <div><span>وقت المراجعة</span><b>حتى ٣٦ ساعة</b></div>
      <div><span>التعديل</span><b>٧ أيام من النشر</b></div>
      <div><span>الحذف</span><b>في أي وقت</b></div>
    </div>
    <h4 style="margin-top:20px">ما نرفضه</h4>
    <p style="font-size:13.5px;color:var(--muted)">السبّ، التهديد، بيانات شخصية لأحد الموظفين، تقييمات متكررة لنفس الزيارة، وأي تقييم مكتوب مقابل مقابل مادي.</p>
    <h4 style="margin-top:20px">صاحب نشاط؟</h4>
    <p style="font-size:13.5px;color:var(--muted)">رد على التقييمات من <a href="portal/" style="color:var(--teal);font-weight:700">بوابة أصحاب الأنشطة</a>، والرد يظهر موسومًا باسم النشاط.</p>
  </aside>
</section>
</main>
""" % (opts, STAR, STAR, STAR, STAR, STAR) + FOOT


def page_about():
    return head("كيف يعمل مِرصد", "كيف يعمل دليل التقييمات: مراجعة بشرية، لا تقييمات مدفوعة، حق الرد لأصحاب الأنشطة، وكيف تضيف نشاطك.", "about.html") + """
<main id="main">
<section class="wrap phead">
  <div class="crumb"><a href="index.html">الرئيسية</a> / كيف يعمل</div>
  <h1>كيف يعمل مِرصد</h1>
  <p class="lead">دليل تقييمات يعتمد على تجارب حقيقية: مراجعة بشرية لكل تقييم، ولا بيع للترتيب أو النجوم.</p>
</section>

<section class="wrap">
  <div class="steps">
    <div class="step reveal"><div class="step__n">١</div><h3>الزائر يكتب</h3><p>يختار النجوم ويكتب تجربته مع تاريخ الزيارة. تسجيل الحساب اختياري، والاسم الأول يكفي.</p></div>
    <div class="step reveal"><div class="step__n">٢</div><h3>المراجع يفحص</h3><p>خلال ٣٦ ساعة كحد أقصى: نرفض السبّ والتكرار والبيانات الشخصية والتقييمات المدفوعة.</p></div>
    <div class="step reveal"><div class="step__n">٣</div><h3>ينشر ويظهر للجميع</h3><p>يظهر التقييم في صفحة النشاط وفي «أحدث التقييمات»، وصاحب النشاط يقدر يرد عليه.</p></div>
  </div>
</section>

<section class="wrap agrid" style="margin-top:52px">
  <div>
    <h2 class="section" style="margin-bottom:14px">سياسة التقييمات</h2>
    <div class="faq">
      <details class="qa" open><summary>هل يمكن شراء تقييمات أو ترتيب أعلى؟</summary><p>لا. لا نبيع الترتيب ولا النجوم. أي نشاط يدفع مقابل تقييم يُحذف من الدليل نهائيًا، وتُحذف كل تقييماته.</p></details>
      <details class="qa"><summary>من يقدر يكتب تقييمًا؟</summary><p>أي زائر زار النشاط فعليًا. نطلب تأكيد الزيارة، والتقييمات الموثّقة تحمل شارة «زيارة موثّقة».</p></details>
      <details class="qa"><summary>هل يحق لصاحب النشاط يحذف تقييمًا؟</summary><p>لا يحق له الحذف، لكن له حق الرد على أي تقييم. الحذف يحدث فقط لو خالف التقييم السياسة (سبّ، بيانات شخصية، تكرار).</p></details>
      <details class="qa"><summary>كيف أبلّغ عن تقييم مخالف؟</summary><p>من صفحة التقييم، اضغط «أبلغ عن التقييم». البلاغ يصل إلى فريق المراجعة ويُبت فيه خلال ٤٨ ساعة.</p></details>
      <details class="qa"><summary>هل أستطيع تعديل تقييمي؟</summary><p>نعم، خلال ٧ أيام من النشر، ومن حسابك. بعد ذلك يبقى التقييم كما هو مع إمكانية إضافة تعليق جديد.</p></details>
    </div>
  </div>
  <div>
    <h2 class="section" style="margin-bottom:14px">لأصحاب الأنشطة</h2>
    <div class="form-card" style="padding:22px">
      <h3 style="font-size:17px;margin-bottom:10px">أضف نشاطك مجانًا</h3>
      <p style="color:var(--muted);font-size:14.5px;margin-bottom:16px">الإدراج مجاني ولا رسوم على الردود. بعد التحقق من النشاط (سجل تجاري أو بطاقة ضريبية) تفتح لك بوابة أصحاب الأنشطة.</p>
      <div class="hours" style="font-size:13.5px">
        <div><span>التحقق</span><b>٢–٤ أيام عمل</b></div>
        <div><span>الإدراج</span><b>مجاني</b></div>
        <div><span>الردود</span><b>غير محدودة</b></div>
        <div><span>الشارة</span><b>«نشاط موثّق»</b></div>
      </div>
      <a href="write.html" class="btn btn--primary btn--block" style="margin-top:18px">ابدأ بإضافة نشاطك</a>
      <a href="portal/" class="btn btn--ghost btn--block" style="margin-top:8px">جرّب بوابة صاحب النشاط</a>
    </div>
  </div>
</section>

<section class="wrap" style="margin-top:52px">
  <div class="cta reveal">
    <div><h2>كل تقييم يبدأ بزيارة حقيقية</h2><p>لو شفت تقييمًا مخالفًا أو نشاطًا بيشتري تقييمات، بلّغنا. المراجعة البشرية هي الفرق بين دليل ودليل مفيد.</p></div>
    <a href="places.html" class="btn btn--amber">تصفّح الأنشطة</a>
  </div>
</section>
</main>
""" + FOOT


def page_contact():
    return head("تواصل معنا", "تواصل مع فريق مِرصد: إضافة نشاط، بلاغ عن تقييم، أو استفسار عن الدليل.", "about.html") + """
<main id="main">
<section class="wrap phead">
  <div class="crumb"><a href="index.html">الرئيسية</a> / تواصل</div>
  <h1>تواصل معنا</h1>
  <p class="lead">استفسار عن الدليل، إضافة نشاط، أو بلاغ عن تقييم مخالف. نرد خلال يوم عمل واحد.</p>
</section>
<section class="wrap wgrid">
  <div class="form-card">
    <div class="ok-msg" id="ok">وصلتنا رسالتك. نرد على البريد خلال يوم عمل واحد.</div>
    <div class="note">نسخة ديمو: النموذج يتحقق من البيانات ويعرض رسالة نجاح ولا يرسل بريدًا حتى تربطه بخدمة (الطريقة في دليل التركيب).</div>
    <form id="contactForm" novalidate>
      <div class="two">
        <div class="field"><label for="cn">الاسم</label><input id="cn" required placeholder="اسمك"></div>
        <div class="field"><label for="ce">البريد</label><input id="ce" type="email" required placeholder="name@mail.com"></div>
      </div>
      <div class="field"><label for="cs">الموضوع</label>
        <select id="cs"><option>إضافة نشاط جديد</option><option>بلاغ عن تقييم</option><option>مشكلة في حساب</option><option>استفسار عام</option></select>
      </div>
      <div class="field"><label for="cm">الرسالة</label><textarea id="cm" required placeholder="اكتب تفاصيل طلبك…"></textarea></div>
      <button class="btn btn--primary btn--block" type="submit">أرسل الرسالة</button>
    </form>
  </div>
  <aside class="side">
    <h4>بيانات التواصل</h4>
    <dl>
      <div><dt>البريد</dt><dd>hello@mirsad.eg</dd></div>
      <div><dt>الهاتف</dt><dd>+20 2 2735 8890</dd></div>
      <div><dt>العنوان</dt><dd>٢٢ شارع شريف، وسط البلد، القاهرة</dd></div>
      <div><dt>ساعات العمل</dt><dd>الأحد — الخميس، ١٠ ص — ٦ م</dd></div>
    </dl>
    <div class="mapbox" style="margin-top:16px"><span class="pin"></span></div>
  </aside>
</section>
</main>
""" + FOOT


PAGES = {"index.html": page_index, "places.html": page_places, "place.html": page_place,
         "write.html": page_write, "about.html": page_about, "contact.html": page_contact}

for fn, f in PAGES.items():
    with open(os.path.join(ROOT, fn), "w", encoding="utf-8") as fh:
        fh.write(f())
    print("wrote", fn)
