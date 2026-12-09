# قالب موقع تقييمات — مِرصد
**VIZORA · Review & Ratings Website Template (Arabic, RTL)**

قالب موقع تقييمات كامل بالعربية: ست صفحات تعريفية، دليل أنشطة بتقييمات ونجوم، صفحة نشاط بتوزيع النجوم، نموذج كتابة تقييم، لوحة إدارة للمراجعة، وبوابة لصاحب النشاط — بلا أي مكتبة خارجية.

An Arabic (RTL) reviews directory template: six public pages with a searchable business directory, per-business rating breakdowns and a review form, plus a moderation dashboard and a business-owner portal. Plain HTML/CSS/JS, no frameworks, no external fonts.

| | |
| --- | --- |
| **معاينة مباشرة / Live preview** | https://volex960.github.io/reviews/ |
| **ديمو تفاعلي / Interactive demo** | https://volex960.github.io/reviews/demo/ |
| **لوحة الإدارة / Admin dashboard** | https://volex960.github.io/reviews/admin/ |
| **بوابة صاحب النشاط / Owner portal** | https://volex960.github.io/reviews/portal/ |
| **دليل التركيب** | [`INSTALL-ar.md`](INSTALL-ar.md) |
| **الترخيص** | VIZORA Commercial License v1.0 — [`LICENSE.md`](LICENSE.md) |

## بيانات دخول الديمو
| الدور | البريد | كلمة المرور |
| --- | --- | --- |
| مديرة المحتوى | `admin@demo.com` | `demo1234` |
| صاحب نشاط | `owner@demo.com` | `demo1234` |

الديمو يعمل في المتصفح فقط، ببيانات وهمية، ولا يحتاج خادمًا.

---

## ما يوجد داخل القالب

1. **الصفحة الرئيسية** — واجهة بحث، بطاقة تقييم مباشرة بتوزيع النجوم، أرقام الدليل، الأعلى تقييمًا، أحدث التقييمات، وقواعد النزاهة.
2. **دليل الأنشطة** (`places.html`) — قائمة أنشطة بتصفية بالنوع وترتيب، مع التقييم وعدد المراجعات والمنطقة.
3. **صفحة نشاط** (`place.html`) — متوسط التقييم، توزيع النجوم، بيانات النشاط والمواعيد، وقائمة تقييمات بأزرار «مفيد».
4. **أضف تقييمًا** (`write.html`) — اختيار النشاط، تقييم بالنجوم تفاعلي، عنوان ونص، تاريخ الزيارة، وتأكيد الزيارة، مع تحقق كامل من البيانات.
5. **كيف يعمل** (`about.html`) — خطوات المراجعة، سياسة التقييمات بأسئلة شائعة، وقسم لأصحاب الأنشطة.
6. **تواصل** (`contact.html`) — بيانات التواصل وخريطة توضيحية ونموذج رسالة.
7. **لوحة الإدارة** (`/admin/`) — طابور مراجعة بقبول ورفض، مؤشرات اليوم، توزيع النجوم، البلاغات المفتوحة، وجداول الأنشطة والتقييمات المنشورة.
8. **بوابة صاحب النشاط** (`/portal/`) — متوسط التقييم، توزيع النجوم، اتجاه ٦ أشهر، والرد على التقييمات.
9. **صفحة الديمو** (`/demo/`) — الدخول إلى اللوحة والبوابة بضغطة واحدة.

## الملفات

```
index.html  places.html  place.html  write.html  about.html  contact.html
admin/index.html      لوحة الإدارة (ديمو)
portal/index.html     بوابة صاحب النشاط (ديمو)
demo/index.html       صفحة الدخول للديمو
assets/css/style.css  تصميم الموقع
assets/css/dash.css   تصميم اللوحات
assets/js/main.js     حركة الموقع، النماذج، نجوم التقييم، وتصفية الأنشطة
assets/js/dash.js     منطق اللوحات (جلسة، تبويبات، طابور المراجعة، الردود)
assets/img/favicon.svg
_build/               سكربتات توليد الصفحات (اختيارية — الصفحات جاهزة كما هي)
INSTALL-ar.md         دليل التركيب خطوة بخطوة
LICENSE.md            الترخيص
```

## التقنية
HTML5 · CSS3 (متغيّرات، Grid، Flexbox) · JavaScript خالص. **لا** jQuery، **لا** Bootstrap، **لا** خطوط أو أيقونات خارجية. الأيقونات SVG مضمّنة، والخطوط من نظام الزائر.

## التخصيص في دقيقة
- الألوان: أول ٢٠ سطرًا في `assets/css/style.css`: `--ink` الكحلي، `--teal` الأخضر الأساسي، `--amber` لون النجوم.
- النصوص: مباشرة في ملفات HTML.
- الأنشطة: في `places.html` و`index.html`؛ انسخ بطاقة كاملة وبدّل الاسم والنوع والتقييم.
- الشعار: حرف «م» داخل `.brand__mark`.

## ما لا يفعله القالب
- لا يشمل خادمًا أو قاعدة بيانات: التقييمات والحجوزات في اللوحات تُحفظ في المتصفح فقط.
- لا يحسب متوسط التقييم فعليًا: الأرقام المكتوبة في الصفحات ثابتة، وتُحدَّث يدويًا أو من خادمك.
- نموذج التقييم يتحقق ويعرض رسالة نجاح، ولا يرسل شيئًا حتى تربطه بخدمة (الطريقة في دليل التركيب).
- لا يشمل حسابات مستخدمين حقيقية ولا رفع صور مع التقييم.

## الترخيص
الاستخدام بموجب **VIZORA Commercial License v1.0** (ترخيص VIZORA التجاري، الإصدار ١٫٠) — النص الكامل في [`LICENSE.md`](LICENSE.md). للباقة الكاملة (تعديل واستخدام في أعمال العملاء) تواصل معنا.

## الدعم
لا يتضمن الشراء فترة دعم. لأي سؤال قبل الشراء، أو لأي دعم لاحق يُتفق عليه كتابةً: إيميل volex131@gmail.com.

---

### English summary
Six-page Arabic RTL reviews directory (home, places, place detail, write review, how it works, contact) plus a moderation dashboard and a business-owner portal, written in plain HTML/CSS/JS with no frameworks, no external fonts and no icon libraries. The review form has an interactive star rating and full client-side validation; the dashboard has an approve/reject queue and the portal lets an owner reply to reviews. Demo logins are on `/demo/`. Install steps are in `INSTALL-ar.md` (Arabic). Licensed under the VIZORA commercial licence.
