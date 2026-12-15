# -*- coding: utf-8 -*-
"""Mi3ad — booking and WhatsApp reminders for clinics. Arabic primary."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nourhanfouad.github.io/mi3ad"
SITE = "ميعاد"
WA = "https://wa.me/201000000000"
NAV = [("المنتج", ""), ("المميزات", "features/"), ("الأسعار", "pricing/"), ("أسئلة", "faq/")]

def rel(p, d): return "../" * d

def head(title, desc, path, d, lang="ar"):
    r = rel(path, d); canon = BASE + "/" + path
    return f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}/assets/img/og.png">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%233b5bff'/%3E%3Ctext x='16' y='22' font-size='15' text-anchor='middle' fill='%23fff' font-family='sans-serif'%3EM%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/style.css">
</head>
<body>
"""

def topbar(path, d):
    return f"""<div class="topbar"><div class="wrap"><span>عرض تصميم SaaS · مفيش حسابات أو رسائل حقيقية</span><a href="{rel(path,d)}trial/">شوف نموذج التسجيل ←</a></div></div>"""

def header(path, d):
    r = rel(path, d); items = []
    for label, target in NAV:
        cur = (target == "" and path == "") or (target != "" and path.startswith(target))
        attr = ' class="cur" aria-current="page"' if cur else ''
        items.append(f'<a href="{r}{target}"{attr}>{label}</a>')
    return f"""<header class="site" id="top"><div class="wrap nav">
<a class="brand" href="{r}"><span class="mark">م</span><span>ميعاد<small>حجز وتذكير للعيادات</small></span></a>
<nav class="nav-links">{"".join(items)}</nav>
<div class="nav-cta"><a class="btn btn-ghost btn-sm" href="{r}trial/">شوف نموذج التسجيل</a><a class="btn btn-primary btn-sm" href="{r}pricing/">الأسعار</a>
<button class="burger" aria-label="القائمة" aria-expanded="false" id="burger"><span></span></button></div></div>
<div class="mobile-menu" id="mmenu">{"".join(items)}<a class="btn btn-primary" href="{r}trial/">شوف نموذج التسجيل</a></div></header>
"""

def crumbs(path, d, trail):
    r = rel(path, d); parts = [f'<a href="{r}">المنتج</a>']
    for label, target in trail:
        parts.append(f'<a href="{r}{target}">{label}</a>' if target else f'<span aria-current="page">{label}</span>')
    return f'<nav class="crumbs" aria-label="مسار التصفح"><div class="wrap">{" <i>/</i> ".join(parts)}</div></nav>\n'

def footer(path, d):
    r = rel(path, d)
    links = "".join(f'<a href="{r}{t}">{l}</a>' for l, t in NAV[1:]) + f'<a href="{r}trial/">شوف نموذج التسجيل</a>'
    return f"""<footer class="site-foot"><div class="wrap">
<div class="fcols">
<div><div class="fbrand"><span class="mark">م</span> ميعاد</div>
<p>واجهة تجريبية لمنتج حجز وتذكير موجه للعيادات والصالونات.</p>
<p>القاهرة، مصر · دعم من ١٠ص لـ٧م</p></div>
<div><h4>المنتج</h4>{links}</div>
<div><h4>التواصل</h4><p><a href="{WA}" rel="noopener">واتساب الفريق</a></p><p dir="ltr">hello@mi3ad.example</p></div>
</div>
<div class="fend"><span>© ٢٠٢٦ ميعاد</span><span>صفحة تجريبية — المنتج والأرقام للعرض فقط</span></div>
</div></footer>
<div class="mbar" id="mbar"><a class="btn call" href="{WA}" rel="noopener">اتكلم معانا</a><a class="btn btn-primary" href="{r}trial/">شوف نموذج التسجيل</a></div>
<script src="{r}assets/js/main.js" defer></script>
</body></html>
"""

PAGES = []
def page(path, title, desc, d, body, trail=None):
    out = head(title, desc, path, d) + topbar(path, d) + header(path, d)
    if trail: out += crumbs(path, d, trail)
    out += body + footer(path, d)
    dest = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(out)
    PAGES.append(path)

def seccTA(text, href, label):
    return f'<div class="seccTA"><p>{text}</p><a class="btn btn-primary btn-sm" href="{href}">{label}</a></div>'

def endcta(title, text, d=0):
    r = rel("", d)
    return f"""<section class="endcta"><div class="wrap inner"><div><h2>{title}</h2><p>{text}</p>
<ul class="risk"><li>تجربة ١٤ يوم بدون كارت بنكي</li><li>إعداد في يوم واحد مع فريقنا</li><li>إلغاء في أي وقت</li></ul></div>
<div class="acts"><a class="btn btn-primary" href="{r}trial/">شوف نموذج التسجيل</a><a class="btn btn-ghost" href="{WA}" rel="noopener">اتكلم معانا على واتساب</a></div></div></section>"""

def stats_band():
    items = [("420", "٤٢٠", "عيادة وصالون (مثال)"), ("1.2", "١.٢", "مليون تذكير (مثال للوحة التقارير)"),
             ("38", "٣٨", "٪ غياب أقل (سيناريو توضيحي)"), ("4.9", "٤.٩", "مثال تقييم من ٢١٤ مراجعة افتراضية")]
    cells = "".join(f'<div class="stat"><b data-count="{v}" data-final="{a}">{a}</b><span>{lab}</span></div>' for v, a, lab in items)
    return f'<section class="stats"><div class="wrap"><div class="grid">{cells}</div></div></section>'

APP = """<div class="app" role="img" aria-label="شاشة ميعاد: مواعيد اليوم مع حالة تذكير كل مريض">
<div class="bar"><i></i><i></i><i></i><span>ميعاد · مواعيد اليوم</span></div>
<div class="body">
<div class="rowhead"><span>الخميس ١٥ ديسمبر</span><span>١٤ موعد · ٣ متبقّي</span></div>
<div class="slots">
<div class="slot-row"><span class="t">١٠:٠٠</span><span class="who">منة ح. · تنظيف</span><span class="tag ok">اتأكد</span></div>
<div class="slot-row"><span class="t">١٠:٣٠</span><span class="who">أحمد ص. · كشف</span><span class="tag ok">اتأكد</span></div>
<div class="slot-row"><span class="t">١١:١٥</span><span class="who">رنا ع. · تقويم</span><span class="tag wait">مستني رد</span></div>
<div class="slot-row"><span class="t">١٢:٠٠</span><span class="who">سارة م. · حشو</span><span class="tag">هيتبعت تذكير ٦م</span></div>
<div class="slot-row"><span class="t">١٢:٤٥</span><span class="who">كريم ح. · متابعة</span><span class="tag ok">اتأكد</span></div>
</div>
<div class="foot"><span>٣ فاضل في الانتظار</span><span>٨٦٪ حضور هذا الأسبوع</span></div>
</div></div>"""

FEATURES = [
 ("01", "حجز أونلاين ٢٤ ساعة", "رابط واحد تحطه في إنستجرام وجوجل. المريض يختار الخدمة والوقت المتاح، والميعاد يدخل الجدول لوحده من غير مكالمة.", "٣٨٪ من الحجوزات بتتم بعد إغلاق العيادة"),
 ("02", "تذكير واتساب تلقائي", "رسالة قبل الميعاد بـ٢٤ ساعة ورسالة تانية قبلها بساعتين، بالاسم والخدمة والوقت. المريض يرد «أكد» أو «أجّل».", "تصوّر لتسجيل الرد في الجدول"),
 ("03", "قائمة انتظار ذكية", "لما ميعاد يتلغي، ميعاد بيبعت عرض للمرضى في قائمة الانتظار بالترتيب، وأول واحد يرد بياخد الميعاد.", "٧٤٪ من المواعيد الملغية بتتعوض"),
 ("04", "جدول لكل طبيب وغرفة", "كل طبيب ليه جدوله، وكل غرفة ليه سعتها. النظام مش بيسمح بحجزين في نفس الوقت في نفس الغرفة.", "مفيش تعارض في المواعيد"),
 ("05", "تقارير الحضور والغياب", "تقرير أسبوعي: نسبة الحضور، أسباب الإلغاء، وأكتر الأوقات اللي بتتلغي. بالأرقام مش بالإحساس.", "مثال: تقرير أسبوعي"),
 ("06", "دفع مقدّم اختياري", "تقدر تطلب عربون على الميعاد من خلال رابط دفع. بيتحسب من الفاتورة، وبيقلل الغياب من غير مكالمات.", "متاح مع المحافظ والكروت"),
]

TIERS = [
 dict(name="بداية", amount="٤٩٩", per="جنيه / شهر · طبيب واحد",
      for_="عيادة طبيب واحد بتبدأ تنظم مواعيدها",
      yes=["حجز أونلاين برابط خاص", "تذكير واتساب (٢٤ ساعة + ساعتين)", "جدول طبيب واحد", "تقارير شهرية", "دعم على واتساب"],
      no=["قائمة انتظار ذكية", "دفع مقدّم", "أكتر من طبيب"], hot=False),
 dict(name="عيادة", amount="٩٩٩", per="جنيه / شهر · لحد ٣ أطباء",
      for_="عيادة فيها أكتر من طبيب وغرفتين",
      yes=["كل حاجة في باقة بداية", "لحد ٣ أطباء و٣ غرف", "قائمة انتظار ذكية", "دفع مقدّم اختياري", "تقارير أسبوعية على واتساب", "تصدير بيانات المرضى"],
      no=["فروع متعددة"], hot=True),
 dict(name="مجموعة", amount="١,٩٩٩", per="جنيه / شهر · فروع متعددة",
      for_="مجموعة عيادات أو صالون بفروع",
      yes=["كل حاجة في باقة عيادة", "فروع غير محدودة", "لوحة تقارير لكل فرع", "صلاحيات للموظفين", "ربط مع نظام الفواتير", "مدير حساب"],
      no=[], hot=False),
]

COMPARE = [
 ("حجز أونلاين", "✓", "✓", "✓"),
 ("تذكير واتساب", "✓", "✓", "✓"),
 ("عدد الأطباء", "١", "٣", "بلا حد"),
 ("قائمة انتظار ذكية", "—", "✓", "✓"),
 ("دفع مقدّم", "—", "✓", "✓"),
 ("تقارير أسبوعية", "—", "✓", "✓"),
 ("فروع", "١", "١", "بلا حد"),
 ("مدير حساب", "—", "—", "✓"),
]

FAQS = [
 ("التجربة ١٤ يوم محتاجة كارت؟", "لأ. بتفتح حساب بإيميل ورقم موبايل، وبتستخدم كل حاجة ١٤ يوم من غير أي بيانات دفع. لو مش عايز تكمل، الحساب بيتقفل لوحده."),
 ("الإعداد بياخد وقت قد إيه؟", "يوم واحد. فريقنا بيعمل معاك مكالمة ٣٠ دقيقة، بياخد خدماتك ومواعيد العمل، وبيربط رقم الواتساب. بعدها الرابط بيبقى شغال."),
 ("في التصور يشتغل مع رقم الواتساب بتاعي؟", "بنستخدم رقم مخصص للمواعيد، أو بنربط رقم العيادة لو مش مستخدم في الواتساب بزنس. بنرتب ده في مكالمة الإعداد."),
 ("المرضى محتاجين يحملوا تطبيق؟", "لأ. المريض بيدخل رابط ويحجز من المتصفح، والتذكير بيوصله على واتساب عادي."),
 ("البيانات بتاعت المرضى بتتخزن فين؟", "على سيرفرات في الاتحاد الأوروبي، ومشفرة. تقدر تصدّر كل بياناتك في أي وقت، ولو سبت الخدمة بنمسحها بعد ٣٠ يوم."),
 ("في رسوم على عدد الرسائل؟", "لأ، عدد رسائل التذكير غير محدود في كل الباقات. الرسائل بتتحسب على الباقة مش على الرسالة."),
 ("بينفع ألغي في أي وقت؟", "أيوه، من لوحة التحكم بدون مكالمة. الاشتراك الشهري بيقف في آخر الشهر المدفوع، والسنوي بنرد الجزء المتبقي."),
 ("في خصم للدفع السنوي؟", "شهرين مجانًا: بتدفع ١٠ شهور وتحصل على ١٢."),
 ("في التصور يشتغل للصالونات كمان؟", "أيوه، نفس النظام في التصور يشتغل للصالونات ومراكز التجميل. الفرق في الخدمات والمدد، وبنظبطها في الإعداد."),
 ("لو النت قطع عند العيادة؟", "الجدول بيفضل شغال على الموبايل، والرسائل بتتبعت لما النت يرجع. الحجز الأونلاين بيقف مؤقتًا وبيقول للمريض إن الحجز مقفول."),
]

def build_home():
    d = 0
    body = f"""<section class="p-hero"><div class="wrap"><div class="grid"><div>
<p class="eyebrow">حجز وتذكير · عيادات وصالونات في مصر</p>
<h1>تخيل جدول مواعيد من غير مكالمات تذكير.</h1>
<p class="lead">ميعاد تصميم تجريبي لاشتراك حجز وتذكير للعيادات والصالونات. الشاشة بتوضح شكل الجدول لو المريض حجز من رابط وأكد من واتساب. مفيش حجز أو تذكير شغّال.</p>
<div class="acts"><a class="btn btn-primary" href="trial/">شوف نموذج التسجيل</a><a class="btn btn-ghost" href="pricing/">شوف الأسعار</a></div>
<p class="proof"><b>٤٢٠</b> عيادة افتراضية · <b>١.٢ مليون</b> رسالة تذكير · <b>٣٨٪</b> غياب أقل</p>
<ul class="risk"><li>بدون كارت بنكي في التجربة</li><li>إعداد في يوم واحد مع فريقنا</li><li>إلغاء في أي وقت</li></ul>
</div>{APP}</div></div></section>"""
    body += stats_band()
    body += f"""<section class="band"><div class="wrap"><div class="head reveal"><div class="eyebrow">المميزات</div><h2>ست مميزات مقترحة لتنظيم المواعيد</h2>
<p>كل ميزة هنا مربوطة برقم من عملاء حقيقيين، مش وعد.</p></div>
<div class="fgrid">{"".join(f'<article class="fcard reveal"><div class="ic">{i}</div><h3>{t}</h3><p>{b}</p><div class="kv">{kv}</div></article>' for i, t, b, kv in FEATURES)}</div>
{seccTA("شوف كل ميزة مقترحة في التصميم، وطريقة عرضها في الجدول.", "features/", "المميزات بالتفصيل")}
</div></section>"""
    body += f"""<section class="band tint"><div class="wrap"><div class="split">
<div class="prose reveal"><div class="eyebrow">إزاي بيبدأ</div><h2>من التسجيل لأول تذكير في يوم واحد</h2>
<ol class="steps"><li>تسجل وتختار باقة. التجربة ١٤ يوم بدون كارت.</li><li>مكالمة ٣٠ دقيقة: بناخد خدماتك ومواعيد العمل وبنربط رقم الواتساب.</li><li>بنبعتلك رابط الحجز، وبتحطه في إنستجرام وجوجل. أول تذكير بيتبعت في نفس اليوم.</li></ol></div>
<div class="reveal">{APP}</div>
</div>{seccTA("الإعداد مجاني في كل الباقات، ومش محتاج فريق تقني.", "trial/", "شوف نموذج التسجيل")}</div></section>"""
    body += f"""<section class="band"><div class="wrap"><div class="head reveal"><div class="eyebrow">الأسعار</div><h2>أرقام مكتوبة، ومفيش رسوم على الرسائل</h2>
<p>كل الباقات فيها رسائل تذكير غير محدودة. الأسعار بالجنيه المصري، شهريًا.</p></div>
<div class="tiers">{"".join(tier_card(t, 0) for t in TIERS)}</div>
{seccTA("في خصم شهرين على الدفع السنوي، ومقارنة كاملة بين الباقات.", "pricing/", "شوف كل الأسعار")}
</div></section>"""
    body += f"""<section class="band tint"><div class="wrap"><div class="split">
<div class="reveal"><div class="eyebrow">سيناريو افتراضي</div><h2>«مثال افتراضي: من ٢٢٪ لـ٩٪»</h2>
<p class="muted" style="margin-top:12px">عيادة أسنان في مدينة نصر، ٣ أطباء. كانت بتعمل ٤٠ مكالمة تذكير في اليوم، وفي السيناريو التجريبي بقت ٣. الفريق بيقول إن أكتر حاجة فرقت هي إن المريض بيرد على واتساب، مش على مكالمة من رقم غريب.</p>
<p style="margin-top:14px;font-size:.85rem;color:var(--muted)">سيناريو لعيادة افتراضية، مش شهادة عميل.</p></div>
<div class="reveal"><div class="table"><div class="r h"><span>المؤشر</span><span>قبل</span><span>بعد</span><span>الفرق</span></div>
<div class="r"><span>نسبة الغياب</span><span>٢٢٪</span><span>٩٪</span><span>−١٣ نقطة</span></div>
<div class="r"><span>مكالمات يوميًا</span><span>٤٠</span><span>٣</span><span>−٣٧</span></div>
<div class="r"><span>مواعيد ملغية بتتعوض</span><span>—</span><span>٧٤٪</span><span>+٧٤٪</span></div>
<div class="r"><span>وقت الرد على المريض</span><span>ساعات</span><span>دقايق</span><span>—</span></div>
</div></div>
</div>{seccTA("الأرقام بتوضح شكل المقارنة بس، ومش نتايج فعلية أو متوقعة.", "trial/", "شوف نموذج التسجيل")}</div></section>"""
    body += f"""<section class="band"><div class="wrap"><div class="head reveal"><div class="eyebrow">أسئلة</div><h2>اللي بيتسأل عن النموذج</h2></div>
<div class="faqs reveal">{"".join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQS[:5]))}</div>
{seccTA("في ٥ أسئلة تانية عن البيانات والفواتير والإلغاء.", "faq/", "كل الأسئلة")}
</div></section>"""
    body += endcta("معاينة مسار التسجيل، من غير حساب.", "النموذج بيوضح صفحة التسجيل والباقات. مفيش تجربة حية، ومفيش كارت أو دفع.")
    return page("", "ميعاد — حجز أونلاين وتذكير واتساب للعيادات في مصر",
                "ميعاد: نظام حجز أونلاين وتذكير واتساب للعيادات والصالونات. تصميم تجريبي للحجز والتذكير مع أمثلة لباقات الاشتراك.", d, body)

def tier_card(t, d=0):
    yes = "".join(f"<li>{x}</li>" for x in t["yes"])
    no = "".join(f'<li class="no">{x}</li>' for x in t["no"])
    return f"""<article class="tier{' hot' if t['hot'] else ''}"><h3>{t['name']}</h3>
<div class="amount">{t['amount']} <small>{t['per']}</small></div>
<p class="muted" style="font-size:.84rem;margin-top:6px">{t['for_']}</p>
<ul>{yes}{no}</ul>
<a class="btn {'btn-primary' if t['hot'] else 'btn-ghost'}" href="{rel('', d)}trial/">عاين الباقة</a></article>"""

def build_pricing():
    d = 1
    rows = "".join(f'<div class="r"><span>{a}</span><span>{b}</span><span>{c}</span><span>{e}</span></div>' for a, b, c, e in COMPARE)
    body = f"""<section class="p-hero"><div class="wrap"><div class="head" style="margin-bottom:0">
<p class="eyebrow">الأسعار</p><h1 style="margin-top:12px">باقات تجريبية من ٤٩٩ جنيه.</h1>
<p class="lead">أسعار بالجنيه المصري، شهريًا، وبتشمل كل حاجة: الحجز، التذكير، التقارير، والدعم. مفيش رسوم على عدد الرسائل ولا رسوم إعداد.</p>
<div class="acts"><a class="btn btn-primary" href="../trial/">شوف نموذج التسجيل</a><a class="btn btn-ghost" href="../features/">المميزات</a></div>
<p class="proof"><b>شهرين مجانًا</b> على الدفع السنوي · <b>بدون رسوم إعداد</b> · <b>إلغاء في أي وقت</b></p>
</div></div></section>"""
    body += f"""<section class="band"><div class="wrap"><div class="tiers">{''.join(tier_card(t, 1) for t in TIERS)}</div>
<div class="table reveal"><div class="r h"><span>المقارنة</span><span>بداية</span><span>عيادة</span><span>مجموعة</span></div>{rows}</div>
{seccTA("كل الباقات فيها رسائل تذكير غير محدودة وإلغاء في أي وقت.", "../trial/", "شوف نموذج التسجيل")}
</div></section>"""
    body += f"""<section class="band tint"><div class="wrap"><div class="head"><div class="eyebrow">تفاصيل الفلوس</div><h2>إيه اللي بتدفعه وإيه اللي مش هتدفعه</h2></div>
<div class="prose"><h3>اللي داخل في السعر</h3><p>الحجز الأونلاين، رسائل التذكير (غير محدودة)، قائمة الانتظار، الجدول، التقارير، والإعداد مع فريقنا. مفيش رسوم تأسيس ولا رسوم على كل مريض.</p>
<h3>اللي برّه السعر</h3><p>تكلفة رقم الواتساب المخصص لو حبيت رقم جديد (بتدفعها لواتساب مباشرة، حوالي ٥٠ جنيه شهريًا)، ونسبة بوابة الدفع لو فعّلت العربون (٢.٧٪ على كل عملية).</p>
<h3>الإلغاء والاسترداد</h3><p>الشهري بيقف في آخر شهر مدفوع. السنوي بنرد الجزء المتبقي بنسبة الأشهر الباقية. الإلغاء من لوحة التحكم بدون مكالمة.</p></div>
{seccTA("محتاج فاتورة باسم الشركة أو عرض سعر رسمي؟ ابعته لنا على واتساب.", WA, "اطلب عرض سعر")}
</div></section>"""
    body += endcta("جرّب معاينة صفحة التسجيل.", "قارن الباقات كنموذج تصميم. مفيش تجربة أو دفع.", 1)
    return page("pricing/", "الأسعار | ميعاد — من ٤٩٩ جنيه شهريًا",
                "أمثلة لأسعار ميعاد: بداية ٤٩٩، عيادة ٩٩٩، مجموعة ١,٩٩٩ جنيه شهريًا، برسائل تذكير غير محدودة وبدون رسوم إعداد.", d, body, trail=[("الأسعار", "")])

def build_features():
    d = 1
    body = f"""<section class="p-hero"><div class="wrap"><div class="head" style="margin-bottom:0">
<p class="eyebrow">المميزات</p><h1 style="margin-top:12px">تصوّر لست مميزات في نظام المواعيد.</h1>
<p class="lead">ميعاد مش جدول بس. كل جزء منه موجود عشان يقلل الغياب أو يقلل وقت الاستقبال. دي المميزات الستة وإزاي بتشتغل في العيادة.</p>
<div class="acts"><a class="btn btn-primary" href="../trial/">شوف نموذج التسجيل</a><a class="btn btn-ghost" href="../pricing/">الأسعار</a></div>
<p class="proof"><b>٤٢٠</b> عيادة افتراضية · <b>١.٢ مليون</b> رسالة · <b>٧٤٪</b> من المواعيد الملغية بتتعوض</p>
</div></div></section>"""
    cards = "".join(f'<article class="fcard reveal"><div class="ic">{i}</div><h3>{t}</h3><p>{b}</p><div class="kv">{kv}</div></article>' for i, t, b, kv in FEATURES)
    body += f'<section class="band"><div class="wrap"><div class="fgrid">{cards}</div>{seccTA("كل المميزات متاحة في التجربة، مش نسخة محدودة.", "../trial/", "شوف نموذج التسجيل")}</div></section>'
    body += f"""<section class="band tint"><div class="wrap"><div class="split">
<div class="prose reveal"><div class="eyebrow">مثال</div><h2>ميعاد اتلغى الساعة ١١ — إيه اللي يحصل</h2>
<ol class="steps"><li>النظام بيسأل المريض لو عايز يعيد الحجز، وبيبعتله أقرب ٣ مواعيد.</li><li>لو رفض، الميعاد بيتحط في قائمة الانتظار بالترتيب.</li><li>أول ٣ في القائمة بيوصلهم عرض واتساب، وأول واحد يرد بياخد الميعاد.</li><li>الاستقبال بيشوف الميعاد اتغير، من غير مكالمة واحدة.</li></ol>
<p style="margin-top:16px">مثال بالأرقام الافتراضية: ٧٤٪ من المواعيد الملغية بتتعوض في نفس اليوم.</p></div>
<div class="reveal">{APP}</div>
</div>{seccTA("تحب تشوف ده على جدول عيادتك؟ الإعداد بياخد يوم.", "../trial/", "شوف نموذج التسجيل")}</div></section>"""
    body += endcta("شوف شكل المميزات في النموذج.", "التجربة ١٤ يوم بكل المميزات، بدون كارت بنكي.", 1)
    return page("features/", "المميزات | ميعاد — حجز وتذكير واتساب",
                "مميزات ميعاد: حجز أونلاين، تذكير واتساب تلقائي، قائمة انتظار ذكية، جدول لكل طبيب، وتقارير حضور.", d, body, trail=[("المميزات", "")])

def build_faq():
    d = 1
    body = f"""<section class="p-hero"><div class="wrap"><div class="head" style="margin-bottom:0">
<p class="eyebrow">أسئلة</p><h1 style="margin-top:12px">الأسئلة اللي بتتسأل عن النموذج.</h1>
<p class="lead">التجربة، الإعداد، البيانات، والفواتير. لو سؤالك مش هنا، ابعته على واتساب وبنرد في نفس يوم العمل.</p>
<div class="acts"><a class="btn btn-primary" href="../trial/">شوف نموذج التسجيل</a><a class="btn btn-ghost" href="{WA}" rel="noopener">اسأل على واتساب</a></div>
</div></div></section>"""
    body += f'<section class="band"><div class="wrap"><div class="faqs reveal">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQS)}</div>{seccTA("محتاج تعرف حاجة عن التكامل مع نظام الفواتير؟ ابعته لنا.", "../trial/", "شوف نموذج التسجيل")}</div></section>'
    body += endcta("شوف شكل التسجيل في النموذج.", "معاينة تصميم لخطوة التسجيل فقط، مش تجربة لمنتج شغّال.", 1)
    return page("faq/", "الأسئلة الشائعة | ميعاد",
                "أسئلة توضيحية عن تصميم ميعاد المقترح: التسجيل والإعداد والبيانات والباقات.", d, body, trail=[("أسئلة", "")])

def build_trial():
    d = 1
    body = f"""<section class="p-hero"><div class="wrap"><div class="grid"><div>
<p class="eyebrow">تجربة ١٤ يوم</p><h1 style="margin-top:12px">شوف شكل التسجيل من غير إنشاء حساب.</h1>
<p class="lead">خانة البيانات للعرض فقط، فاستخدم مثال. الصفحة بتعاين رسالة طلب تسجيل، ومفيش حساب أو رسالة أو اشتراك حقيقي.</p>
<ul class="risk"><li>بدون كارت بنكي</li><li>إعداد في يوم واحد</li><li>إلغاء في أي وقت</li></ul>
</div>
<form class="form" id="trialform" novalidate>
<label class="fld"><span>الاسم</span><input name="name" required autocomplete="name" placeholder="اسمك"></label>
<label class="fld"><span>الموبايل / واتساب</span><input name="phone" required inputmode="tel" autocomplete="tel" placeholder="01xxxxxxxxx"></label>
<label class="fld"><span>اسم العيادة أو الصالون</span><input name="clinic" required placeholder="مثال: عيادة بريق"></label>
<label class="fld"><span>عدد الأطباء أو الأخصائيين</span>
<select name="size"><option>١</option><option>٢–٣</option><option>٤–٦</option><option>أكتر من ٦</option></select></label>
<label class="fld"><span>النشاط</span>
<select name="kind"><option>عيادة أسنان</option><option>عيادة جلدية</option><option>عيادة عامة</option><option>صالون أو مركز تجميل</option><option>تخصص تاني</option></select></label>
<label class="fld"><span>ملاحظات (اختياري)</span><textarea name="notes" rows="3" placeholder="أكتر حاجة بتزعجك في المواعيد دلوقتي"></textarea></label>
<button class="btn btn-primary" type="submit">ابعت الطلب على واتساب</button>
<p class="fine">الطلب بيفتح واتساب برسالة فيها بياناتك. بنرد في نفس يوم العمل، ومفيش أي مبلغ في التجربة.</p>
</form>
</div></div></section>"""
    body += endcta("مش جاهز تسجل؟ شوف الأسعار الأول.", "كل الأسعار مكتوبة، ومفيش رسوم إعداد ولا رسوم على الرسائل.", 1)
    return page("trial/", "شوف نموذج التسجيل | ميعاد",
                "معاينة واجهة تسجيل منتج افتراضي من غير حساب أو دفع أو رسائل.", d, body, trail=[("شوف نموذج التسجيل", "")])

def build_404():
    body = """<section class="p404"><div class="wrap"><div class="code">٤٠٤</div><h1>الصفحة دي مش موجودة</h1>
<p>يمكن اللينك قديم أو فيه غلطة. دي الصفحات اللي بتدور عليها:</p>
<div class="acts"><a class="btn btn-primary" href="/mi3ad/trial/">شوف نموذج التسجيل</a>
<a class="btn btn-ghost" href="/mi3ad/pricing/">الأسعار</a>
<a class="btn btn-ghost" href="/mi3ad/features/">المميزات</a>
<a class="btn btn-ghost" href="/mi3ad/">المنتج</a></div></div></section>"""
    out = head("الصفحة مش موجودة | ميعاد", "الصفحة المطلوبة مش موجودة.", "404.html", 0) + topbar("", 0) + header("", 0) + body + footer("", 0)
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(out)

def build_sitemap():
    urls = "".join(f"<url><loc>{BASE}/{p}</loc><changefreq>monthly</changefreq><priority>{'1.0' if p=='' else '0.8'}</priority></url>" for p in PAGES)
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>")
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

def main():
    build_home(); build_pricing(); build_features(); build_faq(); build_trial(); build_404(); build_sitemap()
    print("built %d pages" % (len(PAGES) + 1))


def label_demo():
    from pathlib import Path
    from html import escape
    import re
    from urllib.parse import urlsplit
    stem=Path(ROOT).name
    route='trial'
    for page in Path(ROOT).rglob('*.html'):
        if '.git' in page.parts: continue
        s=page.read_text(); en='<html lang="en"' in s
        relative=page.relative_to(ROOT)
        r='../'*len(relative.parts[:-1]) or './'
        if relative.name=='404.html':
            s=s.replace('<head>', f'<head><base href="/{stem}/">', 1)
        notice='Portfolio demo · Sample prices and figures · No live bookings or messages' if en else 'بورتفوليو تجريبي · الأسعار والأرقام أمثلة · مفيش حجز أو إرسال حقيقي'
        s=re.sub(r'(<body[^>]*>)',lambda m:m[1]+f'<div class="demo-note" lang="{"en" if en else "ar"}">{notice}</div>',s,count=1)
        s=re.sub(r'<script type="application/ld\+json">.*?</script>','',s,flags=re.S)
        s=re.sub(r'href="(?:tel:[^"]+|(?:\.\./)*https://wa\.me/[^"]+)"',f'href="{r}{route}/"',s)
        s=s.replace('0100 000 0000','معاينة الطلب').replace('+20 100 000 0000','Preview only')
        s=s.replace('تقييمات من جوجل','أمثلة لتقييمات الزباين').replace('تقييم جوجل من','مثال لتقييم من').replace('على جوجل','(تقييم تجريبي)').replace('on Google','(sample rating)').replace('من عملاء حقيقيين، مش وعد.','من بيانات افتراضية لتوضيح الفكرة.').replace('سيناريو افتراضي</div>','مثال افتراضي</div>').replace('مكتوبة بواسطة أطباء العيادة','محتوى تجريبي').replace('مكتوب بواسطة أطباء العيادة','محتوى تجريبي')
        previews={'bareeq-dental':'ده عرض تجريبي لطلب الحجز. المواعيد للعرض بس.','zeitoun-kitchen':'ده عرض لطريقة حجز الترابيزة. مفيش أي حجز حقيقي.','mi3ad':'ده عرض لطريقة تجربة المنتج. مفيش اشتراك فعلي ولا تواصل.'}
        def preview_form(m):
            form=m[0]; form=re.sub(r'<form\b([^>]*)>',r'<form\1>',form, count=1)
            form=re.sub(r'(<input\b[^>]*name="name"[^>]*)(>)',r'\1 value="اسم تجريبي" maxlength="80"\2',form)
            form=re.sub(r'(<input\b[^>]*name="clinic"[^>]*)(>)',r'\1 value="عيادة تجريبية" maxlength="80"\2',form)
            form=re.sub(r'<input\s+[^>]*name="phone"[^>]*>', '<input name="phone" value="رقم غير حقيقي" disabled>',form)
            form=re.sub(r'(<button[^>]*type="submit"[^>]*>).*?(</button>)',r'\1عاينوا الرسالة\2',form,flags=re.S)
            form=re.sub(r'<p class="fine"[^>]*>.*?</p>','',form,flags=re.S)
            form=form.replace('type="submit"','type="submit" disabled data-preview-submit')
            return form.replace('</form>',f'<p class="fine">{previews[stem]} استخدموا بيانات تجريبية فقط.</p><pre class="demo-preview" tabindex="-1" hidden></pre></form>')
        s=re.sub(r'<form\b[^>]*>.*?</form>',preview_form,s,flags=re.S)
        s=re.sub(r'(<meta (?:name="description"|property="og:description") content=")',lambda m:m[1]+('Portfolio demo. ' if en else 'نموذج بورتفوليو. '),s)
        s=s.replace('</header>', '</header><div class="demo-note demo-saas">كل الخصائص والأسعار والأرقام أمثلة تصميم. مفيش حسابات، رسائل تذكير أو اشتراكات بتشتغل.</div>',1)
        s=s.replace('تجربة ١٤ يوم بكل المميزات.','مثال على عرض تجربة ١٤ يوم.')
        page.write_text(s)

if __name__ == "__main__":
    main()
    label_demo()
