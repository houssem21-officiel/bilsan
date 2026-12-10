# -*- coding: utf-8 -*-
# قوالب الواجهة (عربية، من اليمين لليسار، خلفية خضراء)
TEMPLATES = {}

TEMPLATES["base.html"] = r"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ center }}</title>
<style>
:root{--g9:#173f36;--g8:#1f4d43;--g7:#2a6153;--g5:#3f7c6c;--g2:#d9c7ad;--g1:#f3eadc;
--gold:#e4ab74;--goldl:#f0c9a0;--cream:#fbf7f0;--txt:#1f2a26;--mut:#6b6f66;--red:#b3261e;--amber:#9a6200;--line:#e2d3bd}
*{box-sizing:border-box}
html{min-height:100%;background:#12322b}
body{margin:0;font-family:Tahoma,"Segoe UI",Arial,sans-serif;color:var(--txt);font-size:17px;line-height:1.55;min-height:100vh;display:flow-root;
background:url({{ url_for('static', filename='pattern.png') }}) repeat,
radial-gradient(ellipse at 50% 45%,#33655a 0%,#28554b 40%,#1b4038 75%,#12322b 100%) fixed}
header{background:rgba(12,38,32,.82);color:var(--gold);padding:8px 18px;display:flex;align-items:center;gap:16px;flex-wrap:wrap;border-bottom:1px solid rgba(228,171,116,.45)}
header .logo{font-size:22px;font-weight:bold;display:flex;align-items:center;gap:10px;color:var(--gold)}
header .logo img{height:52px}
header .who{margin-inline-start:auto;font-size:15px;color:var(--goldl)}
header .who a{color:var(--goldl)}
nav{background:rgba(12,38,32,.55);display:flex;flex-wrap:wrap;padding:0 10px;border-bottom:1px solid rgba(228,171,116,.25)}
nav a{color:var(--goldl);text-decoration:none;padding:10px 12px;font-size:15px}
nav a:hover{background:rgba(228,171,116,.15);color:#fff}
nav a.on{background:var(--gold);color:var(--g9)}
main{max-width:1200px;margin:18px auto;padding:0 14px}
main>h1{color:var(--gold)}
.card{background:var(--cream);border:1px solid rgba(228,171,116,.55);border-radius:12px;padding:16px;margin-bottom:16px}
h1{font-size:24px;color:var(--g9);margin:0 0 14px}
h2{font-size:19px;color:var(--g8);margin:0 0 12px}
a{color:var(--g7)}
table{width:100%;border-collapse:collapse;font-size:16px}
th{background:#efe2cf;color:var(--g9);text-align:start;padding:8px;border-bottom:1px solid var(--line)}
td{padding:7px 8px;border-bottom:1px solid #ece2d3;vertical-align:middle}
tr.cx td{color:#999;text-decoration:line-through}
input,select,textarea{font:inherit;padding:7px 9px;border:1px solid var(--line);border-radius:8px;background:#fff;min-width:0}
textarea{width:100%}
input:focus,select:focus,textarea:focus{outline:2px solid var(--gold);border-color:var(--gold)}
.btn{display:inline-block;background:var(--g7);color:#fff;border:0;border-radius:8px;padding:8px 14px;
cursor:pointer;text-decoration:none;font:inherit;font-size:16px}
.btn:hover{background:var(--g9)}
.btn.sm{padding:5px 10px;font-size:14.5px}
.btn.light{background:var(--g1);color:var(--g9);border:1px solid var(--line)}
.btn.gold{background:var(--gold);color:var(--g9)}
.btn.red{background:var(--red)}
main>.row .btn{background:var(--gold);color:var(--g9)}
main>.row .btn.light{background:rgba(251,247,240,.9)}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:end}
.row label{display:flex;flex-direction:column;gap:4px;font-size:15px;color:var(--mut)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.stat{background:var(--cream);border:1px solid rgba(228,171,116,.55);border-top:4px solid var(--gold);border-radius:12px;padding:14px}
.stat .n{font-size:28px;font-weight:bold;color:var(--g8)}
.stat .l{color:var(--mut);font-size:15px}
.flash{padding:10px 14px;border-radius:8px;margin-bottom:12px}
.flash.ok{background:#e6f2ea;color:var(--g9);border:1px solid #b9d8c3}
.flash.err{background:#fdecea;color:var(--red);border:1px solid #f3c1bc}
.flash a{color:inherit}
.tag{display:inline-block;padding:2px 9px;border-radius:20px;font-size:13.5px;background:#e3efe8;color:var(--g9)}
.langs{display:inline-flex;gap:4px;align-items:center}.langs a{padding:1px 7px;border-radius:6px;border:1px solid rgba(228,171,116,.5);text-decoration:none;font-size:12px}.langs a.on{background:var(--gold);color:#173f36!important;font-weight:bold}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px}.chip{display:inline-flex!important;flex-direction:row!important;align-items:center;gap:4px;padding:4px 10px;border:1px solid #e0d2bb;border-radius:20px;background:#fffaf2;cursor:pointer;font-size:13px}
.chip:has(input:checked){background:#f3e3c8;border-color:#c99a5b;font-weight:bold}
.tag.amber{background:#fbeedd;color:var(--amber)}.tag.red{background:#fdecea;color:var(--red)}
.tag.gray{background:#eee;color:#555}
.mut{color:var(--mut);font-size:15px}
.right{text-align:left}
.picker{position:relative}.picker .list{position:absolute;z-index:5;background:#fff;border:1px solid var(--line);
border-radius:8px;width:100%;max-height:240px;overflow:auto;display:none}
.picker .list div{padding:7px 10px;cursor:pointer}.picker .list div:hover{background:var(--g1)}
.brandlogo{display:block;margin:0 auto}
.dd{position:relative}.dd summary{list-style:none;cursor:pointer;color:var(--goldl);padding:10px 12px;font-size:15px}
.dd summary::-webkit-details-marker{display:none}.dd[open] summary{background:rgba(228,171,116,.15)}
.ddm{position:absolute;z-index:20;background:#173f36;border:1px solid rgba(228,171,116,.5);border-radius:8px;min-width:220px;padding:6px 0;box-shadow:0 8px 20px rgba(0,0,0,.3)}
.ddm a{display:block;padding:8px 14px}
.ic{width:1.15em;height:1.15em;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;vertical-align:-.22em;flex:none}
nav a .ic,.dd summary .ic,.ddm a .ic{color:var(--gold);margin-inline-end:6px}
nav a.on .ic{color:inherit}
.ddm a{display:flex!important;align-items:center;justify-content:flex-start}
h1 .ic.pg{box-sizing:border-box;width:1.7em;height:1.7em;padding:.3em;margin-inline-end:.45em;border-radius:14px;vertical-align:middle;
 color:#0f4c45;background:linear-gradient(135deg,#f7e2bd,#e4ab74);box-shadow:0 3px 10px rgba(228,171,116,.45),inset 0 1px 0 rgba(255,255,255,.6);stroke-width:1.9}
h2 .ic{color:var(--gold);margin-inline-end:6px}
.itm{display:inline-flex;width:30px;height:30px;border-radius:9px;align-items:center;justify-content:center;margin-inline-end:8px;vertical-align:middle;
 color:#0f4c45;background:linear-gradient(135deg,#eef6f3,#cfe6df);box-shadow:inset 0 0 0 1px rgba(15,76,69,.12)}
.itm .ic{box-sizing:content-box;width:18px;height:18px;vertical-align:0}
.av{display:inline-flex;width:32px;height:32px;border-radius:50%;align-items:center;justify-content:center;margin-inline-end:8px;vertical-align:middle;
 font-weight:bold;font-size:15px;background:hsl(var(--h) 45% 88%);color:hsl(var(--h) 55% 26%);box-shadow:inset 0 0 0 2px hsl(var(--h) 45% 78%)}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin-bottom:16px}
.tile{display:flex;flex-direction:column;align-items:center;gap:8px;padding:16px 8px;border-radius:14px;text-decoration:none;
 background:var(--card,#fbf6ec);color:#0f4c45;font-weight:bold;box-shadow:0 4px 14px rgba(0,0,0,.12);transition:transform .15s,box-shadow .15s}
.tile:hover{transform:translateY(-3px);box-shadow:0 8px 22px rgba(0,0,0,.2)}
.tile .ic{box-sizing:border-box;width:56px;height:56px;padding:13px;border-radius:50%;color:#0f4c45;background:linear-gradient(135deg,#f7e2bd,#e4ab74);stroke-width:1.6}
.badge{display:inline-block;min-width:20px;padding:0 6px;border-radius:10px;background:#c0392b;color:#fff;font-size:12px;text-align:center}
.viewing{background:var(--gold);color:var(--g9);padding:6px 14px;border-radius:8px;margin-bottom:12px;display:flex;gap:10px;align-items:center}
@media(max-width:760px){
header{padding:6px 10px;gap:6px}header .logo{font-size:17px}header .logo img{height:38px}
header select{max-width:100%;font-size:14px}header .who{margin-inline-start:0;font-size:13px;width:100%}
nav{padding:0 4px}nav a,.dd summary{padding:8px 8px!important;font-size:14px!important}
main{margin:10px auto;padding:0 8px}.card{padding:12px;overflow-x:auto}
table{display:block;overflow-x:auto;font-size:14px}
input,select,textarea{max-width:100%}input[style*="width"]{max-width:100%}
.tiles{grid-template-columns:repeat(3,1fr);gap:8px}.tile{padding:10px 4px;font-size:13px;text-align:center}
.tile .ic{width:44px;height:44px;padding:10px}h1{font-size:20px}}
@media print{header,nav,.noprint{display:none!important}body,html{background:#fff!important}.card{border:0}}
.hj{display:block;font-size:13.5px;color:#7a5323;margin-top:3px}.hj b{background:#f6e9d6;border:1px solid #ecd3b0;border-radius:14px;padding:1px 9px;margin-inline-start:6px}
.hjd{display:flex;align-items:center;gap:10px;padding:11px 4px;border-bottom:1px solid #ece2d3;text-decoration:none;color:var(--txt)}.hjd:last-child{border:0}.hjd:hover{background:#f6efe3}
.nodebar{font-size:14px;color:var(--goldl);margin-bottom:8px}.nodebar a{color:var(--goldl)}
[dir=ltr]{unicode-bidi:isolate}
.hpill{background:var(--gold);color:var(--g9);border-radius:20px;padding:3px 12px;font-size:14px;font-weight:bold}
.gs{position:relative;flex:1;max-width:380px;min-width:200px}.gs input{width:100%;background:rgba(255,255,255,.95);border-radius:22px;padding:8px 16px;font-size:15px;border:1px solid var(--gold)}
#gsr{position:absolute;top:44px;inset-inline:0;background:#fff;border-radius:12px;box-shadow:0 10px 30px rgba(0,0,0,.3);z-index:50;display:none;max-height:420px;overflow:auto}
#gsr a{display:flex;justify-content:space-between;gap:8px;padding:10px 14px;color:#1f2a26;text-decoration:none;border-bottom:1px solid #f0e6d6}#gsr a:hover,#gsr a.sel{background:#eef6f2}
#gsr .m{color:#7a6f62;font-size:13px}
@media(max-width:760px){.gs{max-width:none;width:100%;order:3}}
</style></head><body>
{{ icon_sprite() }}
{% if cu %}
<header><div class="logo"><img src="{{ url_for('static', filename='logo.png') }}" alt="">{{ center }}</div>
{% if cu.role=='admin' %}<form action="{{ url_for('view_branch') }}" style="margin:0"><select name="b" onchange="this.form.submit()" style="background:rgba(255,255,255,.08);color:var(--goldl);border-color:rgba(228,171,116,.5)">
<option value="" style="color:#000">الحاسوب المركزي — كل الفروع</option>{% for b in all_branches %}<option value="{{ b.id }}" style="color:#000" {{ 'selected' if view_branch==b.id }}>عرض: {{ b.name }}</option>{% endfor %}</select></form>{% endif %}
<span class="hpill" id="hijama" style="display:none"></span>
<div class="gs noprint"><input id="gsq" placeholder="🔎 ابحث عن ملف شخص (الاسم أو الهاتف)" autocomplete="off"><div id="gsr"></div></div>
<div class="who">{{ cu.full_name or cu.username }} — {{ ROLES[cu.role] }}{% if cu.branch_id %} — {{ branch_name(cu.branch_id) }}{% endif %}
 | <a href="{{ url_for('change_password') }}">{{ ic('key') }} كلمة المرور</a> | <a href="{{ url_for('logout') }}">{{ ic('logout') }} خروج</a>
 | <span class="langs">{% for k, v in [('ar','ع'),('fr','FR'),('en','EN')] %}<a href="{{ url_for('set_lang', code=k) }}" class="{{ 'on' if cur_lang==k }}" title="{{ LANGS[k] }}">{{ v }}</a>{% endfor %}</span></div></header>
<nav>
{% set ep = request.endpoint %}
<a href="{{ url_for('dashboard') }}" class="{{ 'on' if ep in ('dashboard','branch_view') }}">{{ ic('home') }}الرئيسية</a>
{% if cu.role=='admin' or room %}<a href="{{ url_for('visit_queue') }}" class="{{ 'on' if ep in ('visit_queue','visit_view') }}">{{ ic('queue') }}{{ 'كل الأقسام الآن' if cu.role=='admin' else 'قائمة الانتظار' }}{% if queue_count %} <span class="badge">{{ queue_count }}</span>{% endif %}</a>{% endif %}
{% if perm('reception_visits') %}<a href="{{ url_for('visit_new') }}" class="{{ 'on' if ep in ('visit_new','visits_list') }}">{{ ic('reception') }}استقبال زبون</a>{% endif %}
{% if perm('collect') %}<a href="{{ url_for('reception') }}" class="{{ 'on' if ep in ('reception','receipt') }}">{{ ic('cash') }}{{ 'الاستقبال والتحصيل' if cu.role in ('admin','reception') else 'التحصيل' }}</a>
{% elif room %}<a href="{{ url_for('charge_new') }}" class="{{ 'on' if ep=='charge_new' }}">{{ ic('send') }}إرسال مبلغ للاستقبال</a>{% endif %}
{% if perm('pos') %}<a href="{{ url_for('pos') }}" class="{{ 'on' if ep=='pos' }}">{{ ic('cart') }}بيع المنتجات</a>
<a href="{{ url_for('sales_today') }}" class="{{ 'on' if ep=='sales_today' }}">{{ ic('reports') }}مبيعات اليوم</a>{% endif %}
<a href="{{ url_for('appointments') }}" class="{{ 'on' if ep in ('appointments','calendar') }}">{{ ic('calendar') }}المواعيد</a>
<a href="{{ url_for('plans') }}" class="{{ 'on' if ep in ('plans','plan_new','plan_view') }}">{{ ic('plans') }}الحصص</a>
<a href="{{ url_for('clients') }}" class="{{ 'on' if ep in ('clients','client_view','consent') }}">{{ ic('clients') }}الزبائن</a>
<details class="dd"><summary>{{ ic('more') }}المزيد ▾{% if alerts_count and perm('stock_alerts') %} <span class="badge">{{ alerts_count }}</span>{% endif %}</summary><div class="ddm">
{% if perm('calendar') %}<a href="{{ url_for('calendar') }}">{{ ic('rooms') }}جدول الغرف</a>{% endif %}
{% if perm('reception_visits') %}<a href="{{ url_for('visits_list') }}">{{ ic('visits') }}الزيارات</a>{% endif %}
{% if perm('direct_payment') %}<a href="{{ url_for('payment_new') }}">{{ ic('card') }}دفعة مباشرة</a>{% endif %}
{% if perm('debts') %}<a href="{{ url_for('debts') }}">{{ ic('debt') }}الديون</a>{% endif %}
{% if perm('cash_close') and cu.role!='admin' %}<a href="{{ url_for('cash_close') }}">{{ ic('lock') }}إغلاق صندوق اليوم</a>{% endif %}
{% if perm('expenses') and cu.role!='admin' %}<a href="{{ url_for('expenses') }}">{{ ic('expense') }}إخراج مبلغ (مصروف)</a>{% endif %}
{% if perm('products_edit') and cu.role!='admin' %}<a href="{{ url_for('products') }}">{{ ic('products') }}المنتجات والمخزون</a>{% endif %}
{% if perm('stock_use') and cu.role!='admin' %}<a href="{{ url_for('stock_use') }}">{{ ic('cream') }}استهلاك مواد العمل</a>{% endif %}
{% if perm('purchases') and cu.role!='admin' %}<a href="{{ url_for('purchases') }}">{{ ic('invoice') }}فواتير الشراء</a>{% endif %}
{% if perm('courses') %}<a href="{{ url_for('courses') }}">{{ ic('course') }}الدورات والشهادات</a>{% endif %}
{% if perm('attendance') %}<a href="{{ url_for('staff') }}">{{ ic('staff') }}العمال والحضور</a>{% endif %}
{% if perm('stock_alerts') %}<a href="{{ url_for('stock_alerts_page') }}">{{ ic('alert') }}تنبيهات المخزون{% if alerts_count %} <span class="badge">{{ alerts_count }}</span>{% endif %}</a>{% endif %}
</div></details>
{% if cu.role=='admin' %}<details class="dd"><summary>{{ ic('shield') }}الإدارة ▾</summary><div class="ddm">
<a href="{{ url_for('cash_daily') }}">{{ ic('safe') }}الصندوق اليومي</a>
<a href="{{ url_for('cashbox') }}">{{ ic('vault') }}{{ 'كل العمليات (الصندوق المركزي)' if not view_branch else 'عمليات الفرع' }}</a>
<a href="{{ url_for('reports') }}">{{ ic('reports') }}التقارير والأرباح</a>
<a href="{{ url_for('expenses') }}">{{ ic('expense') }}المصاريف</a>
<a href="{{ url_for('permissions') }}">{{ ic('key') }}صلاحيات العمال</a>
<a href="{{ url_for('audit_page') }}">{{ ic('audit') }}سجل العمليات</a>
<a href="{{ url_for('backup_page') }}">{{ ic('backup') }}النسخ الاحتياطي</a>
<a href="{{ url_for('products') }}">{{ ic('products') }}المنتجات والمخزون</a>
<a href="{{ url_for('stock_use') }}">{{ ic('cream') }}استهلاك مواد العمل</a>
<a href="{{ url_for('day_report') }}">{{ ic('reports') }}تقرير اليوم (الورقة اليومية)</a>
<a href="{{ url_for('month_report') }}">{{ ic('reports') }}تقرير الشهر (ورقة واحدة)</a>
<a href="{{ url_for('operations') }}">{{ ic('audit') }}إلغاء العمليات</a>
<a href="{{ url_for('cancelled_ops') }}">{{ ic('audit') }}العمليات الملغاة</a>
<a href="{{ url_for('stock_manage') }}">{{ ic('products') }}إدارة المخزون (الجرد)</a>
<a href="{{ url_for('stock_opening') }}">{{ ic('products') }}إدخال المخزون الموجود</a>
<a href="{{ url_for('services_profit') }}">{{ ic('services') }}فائدة كل خدمة</a>
<a href="{{ url_for('sessions_profit') }}">{{ ic('reports') }}فائدة كل حصة</a>
<a href="{{ url_for('purchases') }}">{{ ic('truck') }}المشتريات والموردون</a>
<a href="{{ url_for('services') }}">{{ ic('services') }}الخدمات والأسعار</a>
<a href="{{ url_for('branches') }}">{{ ic('branch') }}الفروع والغرف</a>
{% if not NODE %}<a href="{{ url_for('approvals') }}">{{ ic('key') }}طلبات الموافقة{% if napprovals %} <span class="tag red">{{ napprovals }}</span>{% endif %}</a>
<a href="{{ url_for('devices') }}">{{ ic('monitor') }}الحواسيب وكلمات السر</a>{% endif %}
<a href="{{ url_for('users') }}">{{ ic('users') }}المستخدمون</a>
<a href="{{ url_for('sms_page') }}">{{ ic('sms') }}رسائل SMS</a>
<a href="{{ url_for('settings') }}">{{ ic('settings') }}الإعدادات</a>
</div></details>{% endif %}
</nav>
{% endif %}
<main>
{% if NODE and node_status and node_status.clock_off >= 5 %}<div class="flash noprint" style="background:#fff4df;border:1px solid #e4ab74;color:#6b4a12">🕒 ساعة هذا الحاسوب متأخرة أو متقدمة بـ {{ node_status.clock_off }} دقيقة. البرنامج يسجّل بساعة الحاسوب المركزي (لا توجد أي مشكلة)، لكن يُرجى تصحيحها في Windows: الإعدادات ← الوقت واللغة ← المنطقة الزمنية (UTC+01:00) West Central Africa + «ضبط الوقت تلقائيًا».</div>{% endif %}
{% if NODE and node_status %}{% if node_status.newver %}<div class="flash noprint" style="background:#fff4df;border:1px solid #e4ab74;color:#6b4a12">{{ ic('sync') }}
<b>نسخة جديدة من البرنامج جاهزة في حاسوب المديرة.</b> يتحدث هذا الحاسوب تلقائيًا عند تشغيله أو بعد 5 دقائق دون استعمال.
العمليات المسجّلة هنا تُرسل عاديًا. <a href="{{ url_for('update_now') }}" onclick="return confirm('تحديث البرنامج الآن؟ يتوقف دقيقة ثم يرجع وحده.')"><b>حدّث الآن</b></a></div>
{% elif node_status.err %}<div class="flash err noprint">غير متصل بالحاسوب المركزي — البرنامج يعمل عاديًا والعمليات محفوظة هنا ({{ node_status.pending }} عملية تنتظر الإرسال)، وستُرسل تلقائيًا عند رجوع الإنترنت.
<a href="{{ url_for('sync_now_route') }}">إعادة المحاولة الآن</a></div>
{% elif node_status.ok %}<div class="nodebar noprint">🟢 متصل بالحاسوب المركزي — آخر مزامنة {{ node_status.ok[11:19] }}{% if node_status.ms %} ({{ node_status.ms }} ms){% endif %}{% if node_status.pending %} · {{ node_status.pending }} عملية تنتظر الإرسال{% endif %} · <a href="{{ url_for('sync_now_route') }}">مزامنة الآن</a></div>{% endif %}{% endif %}
{% if bk and bk.warn %}<div class="flash err noprint">تنبيه: لم تُصنع نسخة احتياطية منذ أكثر من يومين{% if bk.err %} ({{ bk.err }}){% endif %}. <a href="{{ url_for('backup_page') }}">النسخ الاحتياطي</a></div>{% endif %}
{% if cu and cu.role=='admin' and view_branch %}<div class="viewing noprint">أنت تعرض: <b>{{ branch_name(view_branch) }}</b> وحده — كل الصفحات مصفّاة على هذا الفرع.
<a class="btn sm" href="{{ url_for('view_branch', b='') }}" style="margin-inline-start:auto">عرض كل الفروع</a></div>{% endif %}
{% if cu and alerts_count and request.endpoint in ('dashboard','branch_view','reception','pos') %}<div class="flash err noprint">تنبيه: {{ alerts_count }} منتج قارب على النفاد أو اقتربت صلاحيته. <a href="{{ url_for('stock_alerts_page') }}">عرض القائمة</a></div>{% endif %}
{% for cat, m in get_flashed_messages(with_categories=true) %}<div class="flash {{ cat }}">{{ m }}</div>{% endfor %}
{% block body %}{% endblock %}
</main>

<script>
document.addEventListener('click',function(e){document.querySelectorAll('details.dd[open]').forEach(function(d){if(!d.contains(e.target))d.removeAttribute('open')})});
document.querySelectorAll('.toast').forEach(function(x,i){setTimeout(function(){x.classList.add('hide');setTimeout(function(){x.remove()},500)},4500+i*400)});
(function(){var h=document.querySelector('main>h1'),t=document.getElementById('ttl');if(t){
 var a=document.querySelector('.side nav a.on');t.textContent=(h?h.textContent:(a?a.textContent:'')).trim()}
 var g=document.getElementById('dtg')||{};
 var L=document.documentElement.lang||'ar',loc=L==='ar'?'ar-DZ':L==='fr'?'fr-FR':'en-GB';
 var d=new Date('{{ now_hm()[:10] }}T12:00:00');
 try{g.textContent=d.toLocaleDateString(loc,{weekday:'long',day:'numeric',month:'long',year:'numeric',numberingSystem:'latn'});
  var dh=document.getElementById('dth');if(dh)dh.textContent=new Intl.DateTimeFormat((L==='ar'?'ar':L)+'-u-ca-islamic-umalqura-nu-latn',{day:'numeric',month:'long',year:'numeric'}).format(d);
  var hd=+new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn',{day:'numeric'}).format(d);
  if(hd===17||hd===19||hd===21){var p=document.getElementById('hijama');p.textContent='اليوم من أيام الحجامة المسنونة ('+hd+')';p.style.display=''}
 }catch(e){}})();
/* الأيام القمرية: 17 و19 و21 من الشهر الهجري هي أيام الحجامة المسنونة */
function bilHday(d){try{return +new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn',{day:'numeric'}).format(d)}catch(e){return 0}}
function bilHtxt(d){var L=document.documentElement.lang||'ar';try{return new Intl.DateTimeFormat((L==='ar'?'ar':L)+'-u-ca-islamic-umalqura-nu-latn',{day:'numeric',month:'long',year:'numeric'}).format(d)}catch(e){return ''}}
function bilHijri(){document.querySelectorAll('input[type=date][data-hijri]').forEach(function(el){
 var s=el.parentNode.querySelector('.hj');if(!s){s=document.createElement('span');s.className='hj';el.insertAdjacentElement('afterend',s)}
 var html='';if(el.value){var d=new Date(el.value+'T12:00:00'),h=bilHday(d);
 html=bilHtxt(d)+((h===17||h===19||h===21)?' <b>يوم حجامة مسنون</b>':'')}
 if(s.dataset.v!==el.value){s.dataset.v=el.value;s.innerHTML=html}})}
document.addEventListener('input',function(e){if(e.target.matches&&e.target.matches('input[type=date][data-hijri]'))bilHijri()});
bilHijri();try{new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){for(var j=0;j<ms[i].addedNodes.length;j++){var n=ms[i].addedNodes[j];
 if(n.nodeType===1&&!n.classList.contains('hj')&&(n.matches('input[data-hijri]')||n.querySelector('input[data-hijri]'))){bilHijri();return}}}}).observe(document.body,{childList:true,subtree:true})}catch(e){}
(function(){var box=document.getElementById('hijama-days');if(!box)return;
 fetch('{{ url_for("api_hijama_days") }}',{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){
  var L=document.documentElement.lang||'ar',loc=L==='ar'?'ar-DZ':L==='fr'?'fr-FR':'en-GB',out=[],d=new Date(j.today+'T12:00:00');
  for(var i=0;i<75&&out.length<4;i++){var h=bilHday(d);if(h===17||h===19||h===21){var iso=d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2);
   out.push('<a class="hjd" href="{{ url_for("appointments") }}?date='+iso+'"><b>'+d.toLocaleDateString(loc,{weekday:'long',day:'numeric',month:'long',numberingSystem:'latn'})+'</b>'+
    '<span class="tag amber">'+bilHtxt(d)+'</span><span class="tag" style="margin-inline-start:auto">'+(j.counts[iso]||0)+' موعد</span></a>')}
   d.setDate(d.getDate()+1)}
  box.innerHTML=out.join('')||'<span class="mut">—</span>'}).catch(function(){})})();
document.querySelectorAll('.picker').forEach(function(pk){
  var inp=pk.querySelector('input[type=text]'), hid=pk.querySelector('input[type=hidden]'), list=pk.querySelector('.list'), t;
  inp.addEventListener('input',function(){hid.value='';clearTimeout(t);var q=inp.value.trim();
    if(q.length<1){list.style.display='none';return}
    t=setTimeout(function(){fetch('{{ url_for("api_clients") }}?q='+encodeURIComponent(q)).then(r=>r.json()).then(function(d){
      list.innerHTML='';d.items.forEach(function(c){var el=document.createElement('div');
        el.textContent=c.name+(c.phone?' — '+c.phone:'');el.onclick=function(){inp.value=c.name;hid.value=c.id;list.style.display='none'};
        list.appendChild(el)});
      if(!d.items.length){list.innerHTML='<div class="mut">لا يوجد — أضفه من زر «زبون جديد»</div>'}
      list.style.display='block'})},250)});
  document.addEventListener('click',function(e){if(!pk.contains(e.target))list.style.display='none'});
});
</script>
{% if cu %}<script>
/* تحديث تلقائي:
   - صفحات المتابعة (الرئيسية، التحصيل، المواعيد...) تتحدث تلقائيًا عند وصول معلومة جديدة.
   - كل الصفحات تتحدث عندما تفعّل المديرة مهمة أو توقفها، لتظهر أو تختفي فورًا.
   لا تتحدث إذا كان العامل يكتب في خانة. */
(function(){var s=null,p=null,dirty=false,live={{ 'true' if live_page() else 'false' }};
document.addEventListener('input',function(){dirty=true});document.addEventListener('change',function(){dirty=true});
function busy(){return dirty||document.querySelector('details[open].dd')}
function reload(){try{sessionStorage.setItem('bil_y',window.scrollY)}catch(e){}location.reload()}
/* انتظار دائم: الخادم يرد فور ما تتسجل معلومة جديدة */
/* لكل تبويب رقم: يتحرر انتظاره القديم عند فتح صفحة جديدة */
var tab=null;try{tab=sessionStorage.getItem('bil_tab');if(!tab){tab=Math.random().toString(36).slice(2);sessionStorage.setItem('bil_tab',tab)}}catch(e){}
var ctl=null,gone=false,day=null; /* يوم جديد: تنتقل الصفحة تلقائيًا إلى اليوم الجديد */window.addEventListener('pagehide',function(){gone=true;try{ctl&&ctl.abort()}catch(e){}});
function poll(){if(gone)return;try{ctl=new AbortController()}catch(e){ctl=null}
 fetch('/api/stamp?wait='+(s===null?'':'1')+'&s='+(s===null?'':s)+(tab?'&t='+tab:''),{cache:'no-store',signal:ctl?ctl.signal:undefined}).then(function(r){return r.json()}).then(function(d){
 if(p!==null&&d.p!==p&&d.p&&!busy()){reload();return}
 if(live&&s!==null&&d.s!==s&&!busy()){reload();return}
 if(d.d){if(day&&d.d!==day&&!busy()){location.href=location.pathname;return}day=d.d}
 if(d.x){tab=Math.random().toString(36).slice(2);try{sessionStorage.setItem('bil_tab',tab)}catch(e){}}
 s=d.s;if(d.p)p=d.p;setTimeout(poll,d.busy?3000:d.x?1000:200)}).catch(function(){if(!gone)setTimeout(poll,3000)})}
setTimeout(poll,800);  /* ننتظر قليلًا قبل أول طلب */
/* لا نرسل الاستمارة نفسها مرتين */
document.addEventListener('submit',function(e){var f=e.target;if(f.target==='_blank'||f.method.toLowerCase()!=='post')return;
 if(f.dataset.sent){e.preventDefault();return}f.dataset.sent=1;setTimeout(function(){delete f.dataset.sent},4000)},true);
try{var y=sessionStorage.getItem('bil_y');if(y){window.scrollTo(0,+y);sessionStorage.removeItem('bil_y')}}catch(e){}
})();</script>{% endif %}
<script>(function(){var q=document.getElementById('gsq'),r=document.getElementById('gsr');if(!q)return;var tm,items=[],sel=-1;
function esc(s){return (s||'').replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function show(){r.innerHTML='';items.forEach(function(c,i){var a=document.createElement('a');a.href='/clients/'+c.id;a.className=i==sel?'sel':'';
 a.innerHTML='<span><b>'+esc(c.name)+'</b> <span class="m" dir="ltr">'+esc(c.phone)+'</span></span><span class="m">'+(c.n_visits?('زيارات: '+c.n_visits):'ملف جديد')+'</span>';r.appendChild(a)});
 if(!items.length&&q.value.trim().length>=2){r.innerHTML='<a href="/clients?q='+encodeURIComponent(q.value.trim())+'"><span>لا يوجد ملف بهذا الاسم — فتح قائمة الزبائن</span></a>'}
 r.style.display=(items.length||q.value.trim().length>=2)?'block':'none'}
q.addEventListener('input',function(){clearTimeout(tm);var v=q.value.trim();if(v.length<2){items=[];show();return}
 tm=setTimeout(function(){fetch('/api/clients?q='+encodeURIComponent(v)).then(function(x){return x.json()}).then(function(d){items=d.items;sel=items.length?0:-1;show()})},200)});
q.addEventListener('keydown',function(e){if(e.key=='ArrowDown'){sel=Math.min(sel+1,items.length-1);show();e.preventDefault()}else if(e.key=='ArrowUp'){sel=Math.max(sel-1,0);show();e.preventDefault()}
 else if(e.key=='Enter'){e.preventDefault();if(items[sel])location='/clients/'+items[sel].id;else if(q.value.trim())location='/clients?q='+encodeURIComponent(q.value.trim())}else if(e.key=='Escape'){r.style.display='none'}});
document.addEventListener('click',function(e){if(!e.target.closest('.gs'))r.style.display='none'});})();</script>
</body></html>"""

TEMPLATES["macros.html"] = r"""
{% macro client_picker(sel=None, required=False) %}
<label>الزبون
<div class="picker"><input type="text" placeholder="ابحث بالاسم أو الهاتف" autocomplete="off" value="{{ sel.name if sel else '' }}" style="width:230px">
<input type="hidden" name="client_id" value="{{ sel.id if sel else '' }}" {{ 'required' if required }}>
<div class="list"></div></div></label>
<a class="btn light sm" href="#" onclick="document.getElementById('newc').style.display='block';return false">+ زبون جديد</a>
{% endmacro %}
{% macro new_client_box(back) %}
<div id="newc" class="card" style="display:none;background:#f6fbf6">
<h2>زبون جديد</h2>
<form method="post" action="{{ url_for('clients') }}" class="row">
<input type="hidden" name="back" value="{{ back }}">
<label>الاسم واللقب<input name="name" required></label>
<label>الهاتف<input name="phone" placeholder="05xxxxxxxx"></label>
<label>تاريخ الميلاد<input type="date" name="birth_date"></label>
<label>الجنس<select name="gender"><option value="">—</option><option>ذكر</option><option>أنثى</option></select></label>
<label>العنوان<input name="address"></label>
<label>أمراض مزمنة<input name="chronic" placeholder="سكري، ضغط..."></label>
<label>حساسية<input name="allergies"></label>
<label>أدوية يتناولها<input name="medications"></label>
{% if cu.role=='admin' %}<label>الفرع<select name="branch_id">{% for b in all_branches %}<option value="{{ b.id }}">{{ b.name }}</option>{% endfor %}</select></label>{% endif %}
<label>ملاحظات<input name="notes"></label>
<button class="btn">حفظ واختيار</button></form></div>
{% endmacro %}
{% macro branch_filter(br, extra='') %}
{% if cu.role=='admin' %}<label>الفرع<select name="branch"><option value="">كل الفروع</option>
{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>{% endif %}
{% endmacro %}
"""

TEMPLATES["login.html"] = r"""{% extends "base.html" %}{% block body %}
<div style="max-width:380px;margin:30px auto;text-align:center">
<img class="brandlogo" src="{{ url_for('static', filename='logo.png') }}" alt="{{ center }}" style="width:230px">
<div class="card" style="margin-top:18px">
{% if NODE and node_status and (node_status.first or not node_status.ok) %}<div class="flash err" style="text-align:right">هذا الحاسوب غير مربوط بعد بالحاسوب المركزي{% if node_status.first %}، فلا يمكن الدخول قبل الربط{% endif %}. {% if node_status.err %}<div class="mut" style="font-size:13px" dir="auto">{{ node_status.err[:160]|replace('<urlopen error ','')|replace('>','')|replace('[Errno 11001] getaddrinfo failed','لم يُعثر على اسم الحاسوب المركزي')|replace('timed out','انتهت مهلة الاتصال')|replace('[WinError 10061]','رفض الحاسوب المركزي الاتصال (البرنامج غير مفتوح فيه؟)') }}</div>{% endif %}
<form method="post" action="{{ url_for('node_central') }}" style="margin-top:8px"><button class="btn gold" style="width:100%">🔎 بحث تلقائي عن الحاسوب المركزي</button></form>
<form method="post" action="{{ url_for('node_central') }}" class="row" style="margin-top:8px"><input name="ip" placeholder="192.168.1.10" dir="ltr" style="flex:1;text-align:center" required><button class="btn light">ربط</button></form>
<div class="mut" style="font-size:13px">العنوان يظهر في حاسوب المديرة: الإدارة ← الحواسيب (تطبيق الهاتف للمديرة).</div></div>{% endif %}
<form method="post" style="display:flex;flex-direction:column;gap:10px">
{% if dev or (NODE and NODE.device) %}<div style="font-size:20px;font-weight:bold">{{ dev.full_name if dev else 'هذا الحاسوب' }}</div>
<input name="password" type="password" placeholder="كلمة سر الحاسوب" required autofocus style="text-align:center;font-size:20px">
{% else %}<input name="username" placeholder="اسم المستخدم" required autofocus>
<input name="password" type="password" placeholder="كلمة المرور" required>{% endif %}
<button class="btn">دخول</button></form>
<div class="langs" style="margin-top:12px;justify-content:center">{% for k, v in [('ar','العربية'),('fr','Français'),('en','English')] %}<a href="{{ url_for('set_lang', code=k) }}" class="{{ 'on' if cur_lang==k }}">{{ v }}</a>{% endfor %}</div></div></div>
{% endblock %}"""

TEMPLATES["password.html"] = r"""{% extends "base.html" %}{% block body %}
<div class="card" style="max-width:420px"><h1>{{ page_icon() }}تغيير كلمة المرور</h1>
<form method="post" style="display:flex;flex-direction:column;gap:10px">
<input type="password" name="old" placeholder="كلمة المرور الحالية" required>
<input type="password" name="new" placeholder="كلمة المرور الجديدة" required>
<button class="btn">حفظ</button></form></div>{% endblock %}"""

TEMPLATES["msg.html"] = r"""{% extends "base.html" %}{% block body %}
<div class="card"><h1>{{ page_icon() }}{{ msg }}</h1><a class="btn" href="{{ url_for('dashboard') }}">الرجوع للرئيسية</a></div>{% endblock %}"""

TEMPLATES["dash_admin.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}يومي في نظرة</h1>
<div class="card" style="border-inline-start:6px solid {{ '#b3261e' if alerts|selectattr(0,'equalto','red')|list else '#e4ab74' if alerts else '#2a8a57' }}">
<h2>{{ ic('alert') }}{% if alerts %}يحتاج انتباهك ({{ alerts|length }}){% else %}كل شيء على ما يرام ✅{% endif %}</h2>
{% for lvl, icn, txt, url in alerts %}<a href="{{ url }}" style="display:flex;align-items:center;gap:10px;padding:10px 12px;margin:6px 0;border-radius:10px;text-decoration:none;
 background:{{ '#fdecea' if lvl=='red' else '#fff4df' }};color:{{ '#8a1c1c' if lvl=='red' else '#6b4a12' }};font-weight:bold">
<span class="itm" style="background:#fff">{{ ic(icn) }}</span>{{ txt }}<span style="margin-inline-start:auto">←</span></a>{% endfor %}
{% if not alerts %}<p class="mut">لا طلبات، لا فرق في الصندوق، لا نقص في المخزون، كل الحواسيب متصلة.</p>{% endif %}</div>
{% if chk and not (chk|selectattr(0)|list|length == chk|length) %}<details class="card noprint" open style="border-inline-start:6px solid #e4ab74">
<summary style="cursor:pointer"><b style="font-size:19px">🧰 تجهيز المركز</b> <span class="mut">— {{ chk|selectattr(0)|list|length }} من {{ chk|length }} مكتملة</span></summary>
<div style="background:#efe2cf;border-radius:10px;height:10px;margin:10px 0"><div style="background:#2a6153;height:10px;border-radius:10px;width:{{ (100 * (chk|selectattr(0)|list|length) / chk|length)|round }}%"></div></div>
{% for done, txt, url in chk %}<a href="{{ url }}" style="display:flex;align-items:center;gap:10px;padding:9px 10px;margin:4px 0;border-radius:10px;text-decoration:none;background:{{ '#eef6f2' if done else '#fff' }};border:1px solid {{ '#cfe3d9' if done else '#eadcc6' }};color:{{ '#2a6153' if done else 'var(--txt)' }}">
<span style="font-size:18px">{{ '✅' if done else '⬜' }}</span>{{ txt }}{% if not done %}<span style="margin-inline-start:auto" class="btn gold sm">ابدئي</span>{% endif %}</a>{% endfor %}</details>{% endif %}
<div class="grid" style="margin-bottom:16px">
<a class="stat" href="{{ url_for('visit_queue') }}" style="text-decoration:none"><div class="l">زبائن في الأقسام الآن (التجميل، العلاج، الليزر)</div><div class="n">{{ waiting }}</div></a>
<div class="stat"><div class="l">مجموع مداخيل اليوم (كل الفروع)</div><div class="n">{{ grand|money }} {{ cur }}</div></div></div>
{% if rooms %}<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr));margin-bottom:16px">
{% for bname, b in rooms.items() %}<div class="card" style="margin:0"><h2>{{ ic('branch') }}{{ bname }} — {{ b.total|money }}</h2>
<table>{% for k, e in b.income.items() %}<tr><td><span class="itm">{{ ic({'hijama':'hijama','herbs':'leaf','laser':'laser','beauty':'face','director':'shield','product':'cart','course':'course'}.get(k,'services')) }}</span>{{ SECTIONS.get(k,k) }}</td><td><b>{{ e.amount|money }}</b></td></tr>{% endfor %}</table></div>{% endfor %}</div>{% endif %}
{% include "tiles.html" %}{% include "hijama_card.html" %}
<div class="grid" style="margin-bottom:16px">
{% for b in per_branch %}
<div class="stat"><div class="l"><a href="{{ url_for('branch_view', bid=b.id) }}">{{ b.name }}</a></div><div class="n">{{ b.total|money }} {{ cur }}</div>
<div class="mut">{{ b.cnt }} عملية · {{ b.pending }} مبلغ ينتظر التحصيل · {{ b.appts }} موعد اليوم</div></div>
{% endfor %}</div>
<div class="card"><h2>آخر الدفعات من كل الفروع</h2>
<table><tr><th>الوصل</th><th>الوقت</th><th>الفرع</th><th>الزبون</th><th>النوع</th><th>البيان</th><th>المبلغ</th><th>استلمه</th></tr>
{% for p in recent %}<tr class="{{ 'cx' if p.cancelled }}"><td><a href="{{ url_for('receipt', pid=p.id) }}">{{ p.id|rid }}</a></td>
<td>{{ p.created_at[:16] }}</td><td>{{ p.branch }}</td><td>{{ p.client or '-' }}</td><td>{{ PAY_KINDS[p.kind] }}</td>
<td>{{ p.description }}</td><td>{{ p.amount|money }}</td><td>{{ p.by_name or '' }}</td></tr>
{% else %}<tr><td colspan="8" class="mut">لا توجد دفعات بعد</td></tr>{% endfor %}</table>
<p><a class="btn light" href="{{ url_for('cashbox') }}">فتح الصندوق المركزي</a></p></div>
{% if due %}<div class="card"><h2>أجور مستحقة ({{ due|length }})</h2><table><tr><th>العامل</th><th>الفرع</th><th>الفترة</th><th>يوم الأجرة</th><th></th></tr>
{% for d in due %}<tr><td>{{ d.e.name }}</td><td>{{ branch_name(d.e.branch_id) }}</td><td>{{ d.d1 }} ← {{ d.d2 }}</td><td><span class="tag {{ 'red' if d.late else 'amber' }}">{{ d.due }}</span></td>
<td><a class="btn gold sm" href="{{ url_for('payslip', eid=d.e.id, month=d.mm) }}">الكشف والدفع</a></td></tr>{% endfor %}</table></div>{% endif %}
{% if low %}<div class="card"><h2>منتجات قاربت على النفاد</h2><table><tr><th>المنتج</th><th>الفرع</th><th>الكمية</th><th>حد التنبيه</th><th>الصلاحية</th></tr>
{% for l in low %}<tr><td>{{ l.name }}</td><td>{{ l.branch }}</td><td><span class="tag {{ 'red' if l.low else '' }}">{{ '%g'|format(l.qty) }}</span></td><td>{{ '%g'|format(l.min_qty) }}</td><td>{% if l.expiring %}<span class="tag amber">{{ l.expiry }}</span>{% endif %}</td></tr>{% endfor %}</table>
<p><a class="btn light" href="{{ url_for('stock_alerts_page') }}">صفحة التنبيهات والطباعة</a></p></div>{% endif %}
{% endblock %}"""

TEMPLATES["dash_staff.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}مرحبًا {{ cu.full_name or cu.username }}</h1>
{% include "tiles.html" %}{% include "hijama_card.html" %}
<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">مواعيد اليوم</div><div class="n">{{ appts|length }}</div></div>
{% if can_collect %}
<div class="stat"><div class="l">مبالغ تنتظر التحصيل</div><div class="n">{{ pending }}</div><a href="{{ url_for('reception') }}">فتح</a></div>

{% endif %}</div>
<div class="card"><h2>مواعيد اليوم <a class="btn light sm" href="{{ url_for('appointments') }}">كل المواعيد</a></h2>
{% set rows = appts %}{% set br = cu.branch_id %}{% include "appt_cards.html" %}
</div>
{% if perm('stock_alerts') and cu.role!='admin' and low %}<div class="card"><h2>منتجات قاربت على النفاد في فرعك</h2><table><tr><th>المنتج</th><th>الكمية</th><th>حد التنبيه</th></tr>
{% for l in low %}<tr><td>{{ l.name }}</td><td><span class="tag red">{{ '%g'|format(l.qty) }}</span></td><td>{{ '%g'|format(l.min_qty) }}</td></tr>{% endfor %}</table>
<p><a class="btn light" href="{{ url_for('stock_alerts_page') }}">عرض وطباعة القائمة</a></p></div>{% endif %}{% endblock %}"""

TEMPLATES["appt_table.html"] = r"""<table><tr><th>الساعة</th>{% if cu.role=='admin' %}<th>الفرع</th>{% endif %}<th>القسم</th><th>الزبون</th><th>الهاتف</th><th>الخدمة / الحصة</th><th>الغرفة</th><th>الحالة</th><th>الدفع</th><th>SMS</th><th></th></tr>
{% for a in (rows if rows is defined else appts) %}<tr>
<td>{{ a.start_at[11:16] }}</td>{% if cu.role=='admin' %}<td>{{ a.branch }}</td>{% endif %}
<td>{{ DEPTS[a.dept] }}</td><td><a href="{{ url_for('client_view', cid=a.client_id) }}">{{ avatar(a.client) }}{{ a.client }}</a></td><td>{{ a.phone }}</td>
<td>{% if a.plan_id %}<a href="{{ url_for('plan_view', pid=a.plan_id) }}">{{ a.plan_title }}</a><div><span class="tag">حصة {{ a.session_no }} من {{ a.plan_n }}</span></div>{% else %}{{ a.service or '-' }}{% endif %}{% if a.notes %}<div class="mut">{{ a.notes }}</div>{% endif %}</td>
<td>{{ a.room or '' }}</td>
<td><span class="tag {{ {'scheduled':'amber','cancelled':'red','noshow':'gray'}.get(a.status,'') }}">{{ APPT_STATUS[a.status] }}</span></td>
<td>{% if a.paid %}<span class="tag">مدفوعة</span>{% elif a.plan_id %}<span class="tag amber">غير مدفوعة{% if a.price %} ({{ '%g'|format(a.price) }}){% endif %}</span>{% else %}<span class="mut">-</span>{% endif %}</td>
<td>{% if a.sms_sent_at %}<span class="tag">أُرسل</span>{% endif %}{% if a.morning_sent_at %} <span class="tag" title="تذكير الصباح">☀ أُرسل</span>{% endif %}{% if not a.sms_sent_at and not a.morning_sent_at %}<span class="mut">-</span>{% endif %}</td>
<td>{% if a.status=='scheduled' %}
{% if perm('appointments') and a.start_at and a.start_at < now_hm() %}<a class="btn red sm" href="{{ url_for('appt_reschedule', aid=a.id) }}" title="فات الوقت: موعد جديد">لم تحضر ← موعد جديد</a>{% endif %}
{% if perm('appointments') %}<form method="post" action="{{ url_for('appt_arrived', aid=a.id) }}" style="display:inline"><button class="btn gold sm" title="تُرسَل إلى الغرفة، وتضيف الغرفة ما طلبته">{{ ic('send') }} وصل الزبون</button></form>{% endif %}
<form method="post" action="{{ url_for('appt_done', aid=a.id) }}" style="display:inline-flex;gap:4px">
{% if a.paid %}<input type="hidden" name="amount" value="0">{% else %}<input name="amount" {% if locked and a.dept not in MANUAL_DEPTS %}readonly title="السعر تحدده المديرة"{% endif %} placeholder="المبلغ" style="width:90px" value="{{ ('%g'|format(a.price) if a.price else '') if (a.plan_id or a.price) else ('%g'|format(a.sprice) if a.sprice else '') }}">{% endif %}
<button class="btn sm" title="إنهاء وإرسال المبلغ للاستقبال">تم ✓</button>
{% if can_collect and not a.paid %}<button class="btn gold sm" name="collect" value="1" title="إنهاء وتحصيل المبلغ هنا">تم + تحصيل</button>{% endif %}</form>
<form method="post" action="{{ url_for('appt_status', aid=a.id) }}" style="display:inline">
<select name="status" onchange="this.form.submit()" style="padding:3px"><option value="">…</option>
<option value="noshow">لم يحضر</option><option value="cancelled">إلغاء</option></select></form>
{% elif a.status in ('cancelled','noshow') %}
{% if a.status=='noshow' and perm('appointments') %}<a class="btn sm" href="{{ url_for('appt_reschedule', aid=a.id) }}">موعد جديد</a>{% endif %}
<form method="post" action="{{ url_for('appt_status', aid=a.id) }}" style="display:inline"><input type="hidden" name="status" value="scheduled"><button class="btn light sm">إرجاع</button></form>
{% endif %}</td></tr>
{% else %}<tr><td colspan="11" class="mut">لا توجد مواعيد</td></tr>{% endfor %}</table>"""

TEMPLATES["clients.html"] = r"""{% extends "base.html" %}{% from "macros.html" import new_client_box with context %}{% block body %}
<h1>{{ page_icon() }}الزبائن</h1>
<div class="card"><form class="row"><label>بحث<input name="q" value="{{ s }}" placeholder="الاسم أو الهاتف"></label><button class="btn">بحث</button>
<a class="btn light" href="#" onclick="document.getElementById('newc').style.display='block';return false">+ زبون جديد</a></form></div>
{{ new_client_box('') }}
{% if cu.role=='admin' and not NODE %}<details class="card noprint" style="border:2px solid #f3c1bc"><summary style="cursor:pointer;color:var(--red);font-weight:bold">🗑 حذف جميع الزبائن</summary>
<p>يحذف كل الزبائن من كل الفروع وكل الحواسيب، مع ملفاتهم الطبية وصورهم وبطاقات البشرة ومواعيدهم وخطط الحصص والزيارات والمبالغ غير المدفوعة.
<b>المداخيل المقبوضة تبقى</b> في الصندوق والتقارير لكن دون اسم الزبون. <b>تُصنع نسخة احتياطية تلقائيًا قبل الحذف.</b></p>
<form method="post" action="{{ url_for('clients_delete_all') }}" class="row" onsubmit="return confirm('حذف جميع الزبائن نهائيًا من كل الحواسيب؟')">
<label>كلمة مرور المديرة<input type="password" name="password" required autocomplete="new-password"></label>
<label>اكتبي كلمة «حذف» للتأكيد<input name="confirm" required style="width:140px"></label>
<button class="btn red">حذف جميع الزبائن</button></form></details>{% endif %}
<div class="card"><table><tr><th>#</th><th>الاسم</th><th>الهاتف</th><th>الفرع</th><th>تاريخ التسجيل</th></tr>
{% for c in rows %}<tr><td>{{ c.id|rid }}</td><td><a href="{{ url_for('client_view', cid=c.id) }}">{{ avatar(c.name) }}{{ c.name }}</a></td><td>{{ c.phone }}</td><td>{{ c.branch or '' }}</td><td>{{ (c.created_at or '')[:10] }}</td></tr>
{% else %}<tr><td colspan="5" class="mut">لا يوجد زبائن</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["client_view.html"] = r"""{% extends "base.html" %}{% block body %}
<style>
.cf-head{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.cf-name{font-size:26px;font-weight:bold;color:var(--green,#173f36)}
.cf-meta{color:#6b6257;font-size:15px}.cf-meta b{color:#2b2b2b}
.cf-alert{background:#fdecea;border:1px solid #f3c1bc;color:#9b2c22;border-radius:10px;padding:10px 14px;margin-top:10px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.chip{background:#efe2cf;border-radius:20px;padding:3px 12px;font-size:14px}
.tl{position:relative;margin:10px 0 0;padding:0 26px 0 0}
.tl:before{content:"";position:absolute;right:9px;top:6px;bottom:6px;width:3px;background:#e2d3bd;border-radius:3px}
.tli{position:relative;margin:0 0 14px;background:#fff;border:1px solid #eadcc6;border-radius:12px;padding:12px 14px}
.tli:before{content:"";position:absolute;right:-24px;top:16px;width:15px;height:15px;border-radius:50%;background:#e4ab74;border:3px solid #fbf7f0}
.tli.d-reception:before{background:#2a6153}.tli.d-beauty:before{background:#c06c84}.tli.d-laser:before{background:#6c5ce7}
.tli.d-sale:before{background:#e4ab74}.tli.d-note:before{background:#8a8a8a}.tli.miss{background:#fff6f5;border-color:#f3c1bc}
.tli.cx{opacity:.55}.tli .top{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.tli .dt{font-weight:bold;color:#173f36}.tli .ttl{font-size:17px;font-weight:bold}
.tli ul{margin:6px 0 0;padding-right:18px}.tli li{margin:2px 0}.tli .sub{color:#6b6257;font-size:14px;margin-top:4px}
.tli .ph{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}.tli .ph img{width:110px;height:85px;object-fit:cover;border-radius:8px;border:1px solid #e2d3bd}
.no{background:#173f36;color:#fff;border-radius:20px;padding:2px 10px;font-size:13px}
.fbar{display:flex;flex-wrap:wrap;gap:6px}.fbar button{border:1px solid #d9c7ad;background:#fbf7f0;border-radius:20px;padding:5px 14px;cursor:pointer;font-family:inherit;font-size:14px}
.fbar button.on{background:#173f36;color:#fff;border-color:#173f36}
@media print{.tli{break-inside:avoid}.fbar,.cf-actions{display:none!important}}
</style>
{% set DL = {'reception':'قسم العلاج','beauty':'قسم التجميل','laser':'قسم الليزر','sale':'منتجات','note':'ملاحظة','director':'المديرة'} %}
<div class="card">
<div class="cf-head"><div><div class="cf-name">{{ c.name }}</div>
<div class="cf-meta">{% if c.phone %}<span dir="ltr">{{ c.phone }}</span> · {% endif %}{% if c.birth_date %}<b>{{ c.birth_date|age }}</b> سنة · {% endif %}{% if c.gender %}{{ c.gender }} · {% endif %}
رقم الملف <b>{{ c.id|rid }}</b>{% if first %} · أول زيارة <b>{{ first[:10]|dmy }}</b>{% endif %} · عدد الحصص <b>{{ past|selectattr('no')|list|length }}</b></div></div>
<div class="row cf-actions noprint">{% if perm('reception_visits') %}<a class="btn gold" href="{{ url_for('visit_new', client_id=c.id) }}">＋ إضافة حصة جديدة</a>{% endif %}
<button class="btn light" type="button" onclick="window.print()">🖨 طباعة الملف</button></div></div>
{% if c.chronic or c.allergies or c.medications or (skin and skin.contra) %}<div class="cf-alert">⚠
{% if c.chronic %}<b>أمراض مزمنة:</b> {{ c.chronic }}. {% endif %}{% if c.allergies %}<b>حساسية:</b> {{ c.allergies }}. {% endif %}
{% if c.medications %}<b>أدوية:</b> {{ c.medications }}. {% endif %}{% if skin and skin.contra %}<b>موانع:</b> {{ skin.contra }}{% endif %}</div>{% endif %}
{% if c.notes %}<div class="sub mut" style="margin-top:8px">📝 {{ c.notes }}</div>{% endif %}
{% if summ %}<div class="chips">{% for s in summ %}<span class="chip">{{ s.nm }} × {{ s.n }}</span>{% endfor %}</div>{% endif %}
<p class="row noprint" style="margin-top:12px"><a class="btn light sm" href="{{ url_for('appointments', client_id=c.id) }}">＋ موعد</a>
<a class="btn light sm" href="{{ url_for('plan_new', client_id=c.id) }}">＋ خطة حصص</a>
{% if perm('pos') %}<a class="btn light sm" href="{{ url_for('pos', client_id=c.id) }}">بيع منتجات</a>{% endif %}
{% if perm('direct_payment') %}<a class="btn light sm" href="{{ url_for('payment_new', client_id=c.id) }}">دفعة مباشرة</a>{% endif %}</p>
<details class="noprint"><summary style="cursor:pointer;color:#2a6153">✎ تعديل معلومات الزبون</summary>
<form method="post" class="row" style="margin-top:8px">
<label>الاسم<input name="name" value="{{ c.name }}"></label><label>الهاتف<input name="phone" value="{{ c.phone or '' }}"></label>
<label>تاريخ الميلاد<input type="date" name="birth_date" value="{{ c.birth_date or '' }}"></label>
<label>الجنس<select name="gender"><option value="">—</option>{% for g in ('ذكر','أنثى') %}<option {{ 'selected' if c.gender==g }}>{{ g }}</option>{% endfor %}</select></label>
<label>العنوان<input name="address" value="{{ c.address or '' }}"></label>
<label>أمراض مزمنة<input name="chronic" value="{{ c.chronic or '' }}"></label>
<label>حساسية<input name="allergies" value="{{ c.allergies or '' }}"></label>
<label>أدوية يتناولها<input name="medications" value="{{ c.medications or '' }}"></label>
<label style="flex:1">ملاحظات<input name="notes" value="{{ c.notes or '' }}"></label><button class="btn">حفظ</button></form>
{% if deletable and perm('clients_edit') %}<form method="post" action="{{ url_for('client_delete', cid=c.id) }}" style="margin-top:8px" onsubmit="return confirm('حذف هذا الملف نهائيًا؟ (سُجّل خطأً ولا عمليات فيه)')"><button class="btn red sm">حذف هذا الملف (سُجّل خطأً)</button></form>{% endif %}
{% if perm('consent') %}<form class="row" action="{{ url_for('consent', cid=c.id) }}" style="margin-top:8px"><label>وثيقة الموافقة على<input name="procedure" list="procs2" style="width:240px" placeholder="اختر الإجراء"></label>
<datalist id="procs2">{% for s in services %}<option value="{{ s.name }}">{% endfor %}</datalist><button class="btn light sm">طباعة وثيقة الموافقة</button></form>{% endif %}</details></div>

{% if cdebts %}<div class="card" style="border-color:#c0392b"><h2>ديون على الزبون: {{ cdebts|sum(attribute='amount')|money }} {{ cur }}</h2>
<table>{% for d in cdebts %}<tr><td>{{ d.created_at[:10]|dmy }}</td><td>{{ d.description }}</td><td><b>{{ d.amount|money }}</b></td></tr>{% endfor %}</table>
{% if can_collect %}<p><a class="btn gold sm" href="{{ url_for('debts', client_id=c.id) }}">تسديد</a></p>{% endif %}</div>{% endif %}

<div class="card"><h2>الملف الطبي — كل ما قام به في المركز</h2>
<div class="fbar noprint"><button class="on" data-f="">الكل</button><button data-f="reception">العلاج</button><button data-f="beauty">التجميل</button>
<button data-f="laser">الليزر</button><button data-f="sale">المنتجات</button><button data-f="note">الملاحظات والصور</button></div>
<div class="tl" id="tl">
{% for e in past %}
<div class="tli d-{{ e.dept }}{{ ' miss' if e.status=='noshow' }}{{ ' cx' if e.status=='cancelled' }}" data-d="{{ e.dept }}">
<div class="top"><span class="dt">{{ e.at[:10]|dmy }}{% if e.at[11:16] %} <span class="mut" style="font-weight:normal">{{ e.at[11:16] }}</span>{% endif %}</span>
{% if e.no %}<span class="no">الحصة {{ e.no }}</span>{% endif %}<span class="tag">{{ DL.get(e.dept, '') }}</span>{% if e.branch %}<span class="mut">{{ e.branch }}</span>{% endif %}
{% if e.kind=='visit' and e.status not in ('paid','done') %}<span class="tag {{ 'red' if e.status=='cancelled' else 'amber' }}">{{ VISIT_STATUS[e.status] }}</span>{% endif %}
{% if e.kind=='appt' %}<span class="tag {{ 'red' if e.status=='noshow' else ('amber' if e.status=='scheduled' else '') }}">{{ 'لم يحضر' if e.status=='noshow' else APPT_STATUS.get(e.status, e.status) }}</span>{% endif %}</div>
{% if e.kind=='visit' %}
<div class="ttl">{{ e.title }}</div>
{% if e.svc and (e.svc|length > 1 or e.svc[0].session_no or (e.svc[0].qty and e.svc[0].qty != 1) or (e.svc[0].description and e.svc[0].sname and e.svc[0].description != e.svc[0].sname)) %}<ul>{% for i in e.svc %}<li>{{ i.sname or i.description }}{% if i.description and i.sname and i.description!=i.sname %} — {{ i.description }}{% endif %}{% if i.qty and i.qty!=1 %} × {{ i.qty|money }}{% endif %}
{% if i.session_no %} <span class="tag">حصة {{ i.session_no }}{% if i.plan %} من «{{ i.plan }}»{% endif %}</span>{% endif %}</li>{% endfor %}</ul>{% endif %}
{% if e.request and e.request!=e.title %}<div class="sub">الطلب: {{ e.request }}</div>{% endif %}
{% if e.prods %}<div class="sub">🛍 منتجات: {% for i in e.prods %}{{ i.description }}{% if i.qty and i.qty!=1 %} ×{{ i.qty|money }}{% endif %}{{ '، ' if not loop.last }}{% endfor %}</div>{% endif %}
{% if e.mats %}<div class="sub">🧴 المواد المستعملة: {% for m in e.mats %}{{ m.name }} ({{ m.q|money }}){{ '، ' if not loop.last }}{% endfor %}</div>{% endif %}
{% for n in e.notes %}<div class="sub" style="color:#2b2b2b">📝 {{ n.note }}</div>{% endfor %}
{% if e.who %}<div class="sub">نفّذها: {{ e.who }}</div>{% endif %}
{% if e.photos %}<div class="ph">{% for p in e.photos %}<a href="{{ url_for('photo', phid=p.id) }}" target="_blank" title="{{ p.note or '' }}"><img src="{{ url_for('photo', phid=p.id) }}"></a>{% endfor %}</div>{% endif %}
<div class="sub noprint">{% if cu.role=='admin' %}المبلغ: <b>{{ e.total|money }} {{ cur }}</b> · {% endif %}<a href="{{ url_for('visit_view', vid=e.vid) }}">تفاصيل الحصة</a></div>
{% elif e.kind=='appt' %}
<div class="ttl">{{ e.title }}{% if e.session_no %} <span class="tag">حصة {{ e.session_no }}{% if e.plan %} من «{{ e.plan }}»{% endif %}</span>{% endif %}</div>
{% if e.note %}<div class="sub">{{ e.note }}</div>{% endif %}
{% elif e.kind=='plan' %}
<div class="ttl">بداية خطة حصص: {{ e.title }}</div><div class="sub">{{ e.n }} حصص · {{ PLAN_STATUS[e.status] }} · <a class="noprint" href="{{ url_for('plan_view', pid=e.pid) }}">عرض الخطة</a></div>
{% if e.note %}<div class="sub">{{ e.note }}</div>{% endif %}
{% elif e.kind=='sale' %}
<div class="ttl">شراء منتجات</div>{% if e['items'] %}<ul>{% for i in e['items'] %}<li>{{ i.name }}{% if i.qty and i.qty!=1 %} × {{ i.qty|money }}{% endif %}</li>{% endfor %}</ul>{% else %}<div class="sub">{{ e.desc }}</div>{% endif %}
{% if cu.role=='admin' %}<div class="sub">المبلغ: <b>{{ e.total|money }} {{ cur }}</b> · <a class="noprint" href="{{ url_for('receipt', pid=e.pay) }}">الوصل</a></div>{% endif %}
{% elif e.kind=='note' %}
<div>📝 {{ e.note }}</div>{% if e.who %}<div class="sub">كتبها: {{ e.who }}</div>{% endif %}
{% if cu.role=='admin' %}<form method="post" action="{{ url_for('client_note', cid=c.id) }}" class="noprint" onsubmit="return confirm('حذف الملاحظة؟')"><input type="hidden" name="action" value="delete"><input type="hidden" name="id" value="{{ e.nid }}"><button class="btn red sm">حذف</button></form>{% endif %}
{% elif e.kind=='photos' %}
<div class="ttl">صور</div><div class="ph">{% for p in e.photos %}<a href="{{ url_for('photo', phid=p.id) }}" target="_blank"><img src="{{ url_for('photo', phid=p.id) }}"></a>{% endfor %}</div>
{% elif e.kind=='skin' %}
<div class="ttl">تحديث بطاقة البشرة</div>{% if e.who %}<div class="sub">{{ e.who }}</div>{% endif %}
{% endif %}</div>
{% else %}<p class="mut">لا شيء بعد. اضغطي «إضافة حصة جديدة» لتسجيل أول حصة.</p>{% endfor %}
{% if future %}<h2 style="margin:18px 0 8px">القادم</h2>{% for e in future %}
<div class="tli d-{{ e.dept }}" data-d="{{ e.dept }}"><div class="top"><span class="dt">{{ e.at[:10]|dmy }} <span class="mut" style="font-weight:normal">{{ e.at[11:16] }}</span></span>
<span class="tag">{{ DL.get(e.dept, '') }}</span><span class="mut">{{ e.branch }}</span><span class="tag amber">موعد قادم</span></div>
<div class="ttl">{{ e.title }}{% if e.session_no %} <span class="tag">حصة {{ e.session_no }}{% if e.plan %} من «{{ e.plan }}»{% endif %}</span>{% endif %}</div></div>{% endfor %}{% endif %}
</div>
<div class="noprint" style="border-top:1px dashed #d9c7ad;margin-top:10px;padding-top:12px">
{% if perm('reception_visits') %}<p><a class="btn gold" href="{{ url_for('visit_new', client_id=c.id) }}">＋ إضافة حصة جديدة</a></p>{% endif %}
{% if perm('medical') %}<form method="post" action="{{ url_for('client_note', cid=c.id) }}" class="row"><label style="flex:1">إضافة ملاحظة إلى الملف (تطور الحالة، توصيات...)<textarea name="note" rows="2"></textarea></label><button class="btn">إضافة</button></form>{% endif %}
{% if can_photos %}<form method="post" action="{{ url_for('client_photo', cid=c.id) }}" enctype="multipart/form-data" class="row" style="margin-top:8px">
<label>صور قبل / بعد<input type="file" name="photo" accept="image/*" multiple capture="environment"></label>
<label>النوع<select name="kind"><option value="before">قبل</option><option value="after">بعد</option><option value="other">أخرى</option></select></label>
<label>ملاحظة<input name="note" placeholder="مثلاً: الجلسة 3 — الوجه"></label><button class="btn">رفع</button></form>{% endif %}</div></div>

{% if perm('medical') %}<details class="card noprint"><summary style="cursor:pointer;font-weight:bold">بطاقة البشرة</summary>{% set cid = c.id %}{% include "skin_card.html" %}</details>{% endif %}
{% if cplans %}<div class="card noprint"><h2>الحصص</h2><table><tr><th>الخطة</th><th>الحصص المنجزة</th><th>الحصص المدفوعة</th><th>الحالة</th></tr>
{% for p in cplans %}<tr><td><a href="{{ url_for('plan_view', pid=p.id) }}">{{ p.title }}</a></td><td>{{ p.done }} / {{ p.n }}</td><td>{{ p.paid_n }} / {{ p.n }}</td><td>{{ PLAN_STATUS[p.status] }}</td></tr>{% endfor %}</table></div>{% endif %}
{% if pays and cu.role=='admin' %}<details class="card noprint"><summary style="cursor:pointer;font-weight:bold">المدفوعات ({{ pays|length }})</summary><table><tr><th>الوصل</th><th>التاريخ</th><th>الفرع</th><th>البيان</th><th>المبلغ</th></tr>
{% for p in pays %}<tr class="{{ 'cx' if p.cancelled }}"><td><a href="{{ url_for('receipt', pid=p.id) }}">{{ p.id|rid }}</a></td><td>{{ p.created_at[:16] }}</td><td>{{ p.branch }}</td><td>{{ p.description }}</td><td>{{ p.amount|money }}</td></tr>{% endfor %}</table></details>{% endif %}
<script>(function(){var bs=document.querySelectorAll('.fbar button');bs.forEach(function(b){b.onclick=function(){bs.forEach(function(x){x.classList.remove('on')});b.classList.add('on');
var f=b.dataset.f;document.querySelectorAll('#tl .tli').forEach(function(el){el.style.display=(!f||el.dataset.d==f)?'':'none'})}})})();</script>
{% endblock %}"""

TEMPLATES["appt_cards.html"] = r"""<style>.day-h{margin:16px 0 6px;color:#173f36;border-bottom:2px solid #e4ab74;padding-bottom:4px}
.ap{display:grid;grid-template-columns:70px 1fr auto;gap:10px;align-items:center;background:#fff;border:1px solid #eadcc6;border-radius:12px;padding:10px 12px;margin:6px 0}
.ap .tm{font-size:20px;font-weight:bold;color:#173f36;text-align:center}.ap .nm{font-size:17px;font-weight:bold}
.ap.done{opacity:.6}.ap.noshow{background:#fff6f5;border-color:#f3c1bc}.ap.cancelled{opacity:.45}
.ap .acts{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}
@media(max-width:760px){.ap{grid-template-columns:56px 1fr}.ap .acts{grid-column:1/-1;justify-content:flex-start}}</style>
{% set ns = namespace(day=None) %}
{% for a in rows %}{% if a.start_at[:10] != ns.day %}{% set ns.day = a.start_at[:10] %}<h3 class="day-h">{{ ns.day|dmy }} <span class="mut" data-hd="{{ ns.day }}"></span></h3>{% endif %}
<div class="ap {{ a.status }}"><div class="tm">{{ a.start_at[11:16] }}</div>
<div><div class="nm"><a href="{{ url_for('client_view', cid=a.client_id) }}">{{ a.client }}</a> <span class="mut" dir="ltr" style="font-size:14px;font-weight:normal">{{ a.phone or '' }}</span></div>
<div>{{ a.plan_title or a.service or DEPTS.get(a.dept) }}{% if a.plan_id %} — <a href="{{ url_for('plan_view', pid=a.plan_id) }}"><b>الحصة {{ a.session_no }} من {{ a.plan_n }}</b></a>{% endif %}
<span class="tag">{{ VISIT_TARGETS.get(a.dept, DEPTS.get(a.dept)) }}</span>{% if a.room %}<span class="mut"> {{ a.room }}</span>{% endif %}
{% if not br %}<span class="mut"> · {{ a.branch }}</span>{% endif %}
{% if a.status!='scheduled' %}<span class="tag {{ 'red' if a.status=='noshow' else '' }}">{{ APPT_STATUS[a.status] }}</span>{% endif %}
{% if a.paid %}<span class="tag">مدفوعة</span>{% endif %}</div>{% if a.notes %}<div class="mut">{{ a.notes }}</div>{% endif %}</div>
<div class="acts">{% if a.status=='scheduled' and perm('appointments') %}
<form method="post" action="{{ url_for('appt_arrived', aid=a.id) }}"><button class="btn sm">✓ وصل</button></form>
<form method="post" action="{{ url_for('appt_status', aid=a.id) }}"><input type="hidden" name="status" value="noshow"><button class="btn light sm">لم يحضر</button></form>
<a class="btn light sm" href="{{ url_for('appt_reschedule', aid=a.id) }}">أجّل</a>
<a class="btn light sm" href="{{ url_for('appt_edit', aid=a.id) }}">✎ تصحيح</a>
<form method="post" action="{{ url_for('appt_status', aid=a.id) }}" onsubmit="return confirm('إلغاء هذا الموعد؟')"><input type="hidden" name="status" value="cancelled"><button class="btn red sm">إلغاء</button></form>{% endif %}</div></div>
{% else %}<p class="mut" style="margin-top:12px">لا توجد مواعيد في هذه الفترة.</p>{% endfor %}
<script>document.querySelectorAll('[data-hd]').forEach(function(e){try{e.textContent=new Date(e.dataset.hd+'T12:00:00').toLocaleDateString('ar',{weekday:'long'})}catch(x){}});</script>"""

TEMPLATES["appointments.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<style>
.tabs{display:flex;flex-wrap:wrap;gap:6px;align-items:center}.tabs a,.tabs button{border:1px solid #d9c7ad;background:#fbf7f0;color:#173f36;border-radius:20px;padding:7px 16px;text-decoration:none;font-family:inherit;font-size:15px;cursor:pointer}
.tabs a.on{background:#173f36;color:#fff;border-color:#173f36}
.nf h3{margin:14px 0 6px;color:#173f36}.step{display:inline-flex;width:26px;height:26px;border-radius:50%;background:#e4ab74;color:#173f36;align-items:center;justify-content:center;font-weight:bold;margin-left:6px}
#cres{display:flex;flex-direction:column;gap:6px;margin-top:6px;max-height:280px;overflow:auto}
.cr{display:flex;justify-content:space-between;align-items:center;gap:8px;border:1px solid #eadcc6;border-radius:10px;padding:8px 12px;background:#fff;cursor:pointer}
.cr:hover{border-color:#2a6153;background:#eef6f2}.cr .m{color:#6b6257;font-size:13px}
#csel{display:none;align-items:center;gap:10px;background:#eef6f2;border:1px solid #2a6153;border-radius:10px;padding:10px 14px;font-size:17px}
.dbtn{display:flex;gap:6px;flex-wrap:wrap}.dbtn label{flex-direction:row;align-items:center;gap:6px;border:1px solid #d9c7ad;border-radius:10px;padding:8px 14px;background:#fff;cursor:pointer}
.dbtn input:checked+span{font-weight:bold;color:#173f36}
#ses td{padding:4px}.tot{font-size:18px;margin-top:6px}

</style>
<h1>{{ page_icon() }}المواعيد والحصص</h1>
<div class="row" style="margin-bottom:12px">{% if perm('appointments') %}<button class="btn gold" type="button" onclick="nf(true)">＋ موعد جديد</button>{% endif %}
<a class="btn light" href="{{ url_for('plans') }}">كل الحصص</a>
{% if perm('appointments') %}<a class="btn light" href="{{ url_for('appts_missed') }}">{{ ic('calendar') }} لم يحضروا</a>{% endif %}</div>

{% if perm('appointments') %}<div class="card nf" id="nf" style="display:{{ 'block' if open_form else 'none' }}">
<form method="post" action="{{ url_for('appt_quick') }}" id="qf">
<h3><span class="step">1</span>الشخص</h3>
<input type="hidden" name="client_id" id="cid" value="{{ sel_client.id if sel_client else '' }}">
<div id="csel"><b id="cname">{{ sel_client.name if sel_client else '' }}</b><span class="mut" id="cphone" dir="ltr">{{ sel_client.phone if sel_client else '' }}</span>
<a id="cfile" href="{{ url_for('client_view', cid=sel_client.id) if sel_client else '#' }}" target="_blank">فتح الملف</a><button type="button" class="btn light sm" onclick="pick(null)">تغيير</button></div>
<div id="cbox"><input id="cq" placeholder="اكتب الاسم أو رقم الهاتف..." autocomplete="off" style="width:100%;font-size:18px">
<div id="cres"></div>
<div id="cnew" style="display:none;margin-top:8px" class="row"><b style="width:100%">لا يوجد ملف بهذا الاسم أو الرقم — تسجيل شخص جديد:</b>
<label>الاسم واللقب<input name="new_name" id="nn"></label><label>الهاتف<input name="new_phone" id="np" placeholder="05xxxxxxxx" dir="ltr"></label></div></div>

<h3><span class="step">2</span>القسم والخدمة</h3>
<div class="row">{% if cu.role=='admin' %}<label>الفرع<select name="branch_id" id="brs" onchange="location='?new=1&branch='+this.value">{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if form_branch==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>{% endif %}
{% if room %}<input type="hidden" name="dept" value="{{ room }}">{% else %}
<div class="dbtn">{% for k in ('reception','beauty','laser') if k in depts %}<label><input type="radio" name="dept" value="{{ k }}" {{ 'checked' if loop.first }} onchange="flt()"><span>{{ VISIT_TARGETS.get(k, DEPTS[k]) }}</span></label>{% endfor %}</div>{% endif %}</div>
<div class="row" style="margin-top:8px"><label>الخدمة<select name="service_id" id="srv" onchange="sp()" style="width:100%;max-width:420px"><option value="" data-p="">—</option>
{% for s in services %}<option value="{{ s.id }}" data-dept="{{ s.dept }}" data-p="{{ '%g'|format(s.price or 0) }}">{{ s.name }}</option>{% endfor %}</select></label>
{% if posts %}<label>الغرفة<select name="post_id"><option value="">—</option>{% for p in posts %}<option value="{{ p.id }}">{{ p.name }}</option>{% endfor %}</select></label>{% endif %}
<label style="flex:1">ملاحظة<input name="notes"></label></div>

<h3><span class="step">3</span>الموعد أو الحصص</h3>
<table id="ses"><tr><th>الحصة</th><th>التاريخ</th><th>الساعة</th><th>السعر ({{ cur }})</th><th></th></tr></table>
<div class="row" style="margin-top:6px"><button type="button" class="btn light" onclick="addS()">＋ حصة</button>
<label>الحصة التالية بعد<select id="gap"><option value="1">يوم</option><option value="7" selected>أسبوع</option><option value="14">أسبوعين</option><option value="21">3 أسابيع</option><option value="30">شهر</option></select></label></div>
<div id="multi" style="display:none"><input type="hidden" name="multi" value="">
<div class="tot">المجموع: <b id="tot">0</b> {{ cur }}</div>
<div class="row"><label>اسم الحصص<input name="title" id="ttl" placeholder="مثلاً: مساج الجسم" style="width:240px"></label>
{% if can_collect %}<label>تسبيق الآن (اختياري)<input name="advance" type="number" min="0" step="any" style="width:120px"></label>
<label>طريقة الدفع<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select></label>{% endif %}</div></div>
<p style="margin-top:14px"><button class="btn gold" style="font-size:18px;padding:10px 30px">حفظ</button>
<button type="button" class="btn light" onclick="nf(false)">إغلاق</button></p></form></div>{% endif %}

<div class="card"><div class="tabs">
<a class="{{ 'on' if rng=='day' and d==t0 }}" href="?date={{ t0 }}&dept={{ dept }}">اليوم</a>
<a class="{{ 'on' if rng=='day' and d==t1 }}" href="?date={{ t1 }}&dept={{ dept }}">غدًا</a>
<a class="{{ 'on' if rng=='week' }}" href="?date={{ t0 }}&range=week&dept={{ dept }}">هذا الأسبوع</a>
<form style="display:inline-flex;gap:6px;align-items:center"><input type="date" name="date" value="{{ d }}" onchange="this.form.submit()"><input type="hidden" name="dept" value="{{ dept }}"></form>
{% if cu.role in ('admin','reception') %}<span style="margin-inline-start:12px"></span>
<a class="{{ 'on' if not dept }}" href="?date={{ d }}&range={{ rng }}">كل الأقسام</a>
{% for k in ('reception','beauty','laser') %}<a class="{{ 'on' if dept==k }}" href="?date={{ d }}&range={{ rng }}&dept={{ k }}">{{ VISIT_TARGETS[k] }}</a>{% endfor %}{% endif %}</div>
{% include "appt_cards.html" %}</div>

<script>
var SL={{ slots|tojson }}, BR='{{ form_branch }}', T0='{{ t0 }}';
function nf(on){var e=document.getElementById('nf');if(!e)return;e.style.display=on?'block':'none';if(on){e.scrollIntoView({behavior:'smooth'});var q=document.getElementById('cq');if(q&&!document.getElementById('cid').value)q.focus()}}
function esc(s){return (s||'').replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function pick(c){var s=document.getElementById('csel'),b=document.getElementById('cbox');
 if(c){document.getElementById('cid').value=c.id;document.getElementById('cname').textContent=c.name;document.getElementById('cphone').textContent=c.phone||'';
  document.getElementById('cfile').href='/clients/'+c.id;s.style.display='flex';b.style.display='none'}
 else{document.getElementById('cid').value='';s.style.display='none';b.style.display='';document.getElementById('cq').value='';document.getElementById('cres').innerHTML='';document.getElementById('cq').focus()}}
var tq;var cq=document.getElementById('cq');if(cq)cq.oninput=function(){clearTimeout(tq);var v=cq.value.trim();tq=setTimeout(function(){
 var r=document.getElementById('cres'),nw=document.getElementById('cnew');if(v.length<2){r.innerHTML='';nw.style.display='none';return}
 fetch('/api/clients?q='+encodeURIComponent(v)).then(function(x){return x.json()}).then(function(d){r.innerHTML='';
  d.items.forEach(function(c){var e=document.createElement('div');e.className='cr';e.innerHTML='<div><b>'+esc(c.name)+'</b> <span class="m" dir="ltr">'+esc(c.phone)+'</span></div><div class="m">'+(c.n_visits?('زيارات: '+c.n_visits+' · آخرها '+c.last_visit):'ملف بدون زيارات')+'</div>';
   e.onclick=function(){pick(c)};r.appendChild(e)});
  nw.style.display='flex';var dg=/^[0-9 +]+$/.test(v);document.getElementById(dg?'np':'nn').value=v;
  nw.querySelector('b').textContent=d.items.length?'ليس من هؤلاء؟ تسجيل شخص جديد:':'لا يوجد ملف بهذا الاسم أو الرقم — تسجيل شخص جديد:'})},250)};
{% if sel_client %}pick({id:'{{ sel_client.id }}',name:{{ sel_client.name|tojson }},phone:{{ (sel_client.phone or '')|tojson }}});{% endif %}
function dep(){var r=document.querySelector('input[name=dept]:checked')||document.querySelector('input[name=dept]');return r?r.value:''}
var MAN={{ MANUAL_DEPTS|tojson }},LK={{ 'true' if locked else 'false' }};
function lockP(){var ro=LK&&MAN.indexOf(dep())<0;document.querySelectorAll('#ses .pr').forEach(function(i){i.readOnly=ro;i.title=ro?'السعر تحدده المديرة':(MAN.indexOf(dep())>=0?'اكتب السعر حسب المنطقة':'')})}
function flt(){var d=dep(),s=document.getElementById('srv');[].forEach.call(s.options,function(o){o.hidden=!!(o.dataset.dept&&d&&o.dataset.dept!=d)});
 if(s.selectedOptions[0]&&s.selectedOptions[0].hidden)s.value='';sp();busy();lockP()}
function sp(){var o=document.getElementById('srv').selectedOptions[0],p=o?o.dataset.p:'';document.querySelectorAll('#ses .pr').forEach(function(i){if(!i.dataset.t)i.value=p});
 var tt=document.getElementById('ttl');if(tt&&!tt.dataset.t)tt.value=o&&o.value?o.textContent.trim():'';tot()}
function tot(){var s=0,rows=document.querySelectorAll('#ses tr.sr');rows.forEach(function(r,i){r.querySelector('.no').textContent=i+1;s+=parseFloat(r.querySelector('.pr').value)||0});
 document.getElementById('tot').textContent=s.toLocaleString('fr-FR');var m=rows.length>1;document.getElementById('multi').style.display=m?'':'none';
 document.querySelector('input[name=multi]').value=m?'1':''}
function addDays(d,n){var x=new Date(d+'T12:00:00');x.setDate(x.getDate()+n);return x.toISOString().slice(0,10)}
function addS(){var t=document.getElementById('ses'),rows=t.querySelectorAll('tr.sr'),last=rows[rows.length-1];
 var d=last?addDays(last.querySelector('input[type=date]').value||T0,parseInt(document.getElementById('gap').value)):'{{ d if d >= t0 else t0 }}';
 var tm=last?last.querySelector('select').value:'09:00',pr=last?last.querySelector('.pr').value:((document.getElementById('srv').selectedOptions[0]||{}).dataset||{}).p||'';
 var r=t.insertRow();r.className='sr';
 r.innerHTML='<td class="no"></td><td><input type="date" name="sd" value="'+d+'" required></td><td><select name="st">'+SL.map(function(s){return '<option'+(s==tm?' selected':'')+'>'+s+'</option>'}).join('')+'</select></td>'+
 '<td><input name="sp" class="pr" type="number" min="0" step="any" style="width:110px" value="'+pr+'"></td><td><button type="button" class="btn red sm">×</button></td>';
 r.querySelector('.pr').oninput=function(){this.dataset.t=1;tot()};r.querySelector('input[type=date]').onchange=function(){busy(r)};
 r.querySelector('button').onclick=function(){if(t.querySelectorAll('tr.sr').length>1){r.remove();tot()}};busy(r);tot();lockP()}
function busy(row){var rows=row?[row]:document.querySelectorAll('#ses tr.sr');rows.forEach(function(r){var d=r.querySelector('input[type=date]').value,s=r.querySelector('select');if(!d)return;
 fetch('/api/slots?date='+d+'&branch='+BR+'&dept='+dep()).then(function(x){return x.json()}).then(function(b){[].forEach.call(s.options,function(o){var n=b[o.value];o.textContent=o.value+(n?' — محجوز ('+n+')':'');o.style.color=n?'#b3261e':''})})})}
var tt=document.getElementById('ttl');if(tt)tt.oninput=function(){tt.dataset.t=1};
if(document.getElementById('ses')){addS();flt()}
var qf=document.getElementById('qf');if(qf)qf.onsubmit=function(){if(!document.getElementById('cid').value&&!document.getElementById('nn').value.trim()){alert('اختر الشخص من القائمة أو اكتب اسمه');return false}return true};
document.querySelectorAll('[data-hd]').forEach(function(e){try{e.textContent=new Date(e.dataset.hd+'T12:00:00').toLocaleDateString('ar',{weekday:'long'})}catch(x){}});
</script>{% endblock %}"""

TEMPLATES["charge_new.html"] = r"""{% extends "base.html" %}{% from "macros.html" import client_picker, new_client_box with context %}{% block body %}
<h1>{{ page_icon() }}إرسال مبلغ إلى الاستقبال</h1>
<div class="card"><p class="mut">بعد تقديم الخدمة، حدّد المبلغ هنا فيظهر عند الاستقبال ليحصّله من الزبون.</p>
<form method="post" class="row">
{{ client_picker(sel_client) }}
{% if cu.role in ('admin','reception') %}<label>القسم<select name="dept">{% for k in DEPTS if k in depts %}<option value="{{ k }}">{{ DEPTS[k] }}</option>{% endfor %}</select></label>{% endif %}
<label>الخدمة<select name="service_id" onchange="var o=this.selectedOptions[0],a=document.getElementById('amt');if(o.dataset.p&&o.dataset.p!='0')a.value=o.dataset.p;{% if locked %}var m={{ MANUAL_DEPTS|tojson }}.indexOf(o.dataset.dept)>=0;a.readOnly=!m;if(m&&o.dataset.p=='0')a.value='';{% endif %}">
<option value="">—</option>{% for s in services %}<option value="{{ s.id }}" data-p="{{ '%g'|format(s.price) }}" data-dept="{{ s.dept }}">{{ s.name }}</option>{% endfor %}</select></label>
<label>البيان<input name="description"></label>
<label>المبلغ ({{ cur }})<input name="amount" id="amt" {% if locked %}readonly title="السعر تحدده المديرة"{% endif %} required style="width:120px"></label>
<button class="btn">إرسال للاستقبال</button></form></div>
{{ new_client_box(request.path) }}{% endblock %}"""

TEMPLATES["reception.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}{{ 'الاستقبال والتحصيل' if cu.role in ('admin','reception') else 'التحصيل — ' ~ DEPTS[room or cu.role] }}</h1>
{% if cu.role=='admin' %}<div class="card"><form class="row">{{ branch_filter(br) }}<button class="btn light">عرض</button></form></div>{% endif %}
<div class="row" style="margin-bottom:14px">
{% if perm('reception_visits') %}<a class="btn gold" href="{{ url_for('visit_new') }}">استقبال زبون وإرساله للعلاج</a>{% endif %}
{% if perm('pos') %}<a class="btn" href="{{ url_for('pos', branch=br) }}">بيع منتجات</a>{% endif %}
{% if perm('direct_payment') %}<a class="btn" href="{{ url_for('payment_new', branch=br) }}">دفعة مباشرة</a>{% endif %}
{% if perm('appointments') %}<a class="btn light" href="{{ url_for('appointments') }}">موعد جديد</a>{% endif %}
{% if perm('cash_close') and cu.role!='admin' %}<a class="btn light" href="{{ url_for('cash_close') }}">إغلاق صندوق اليوم</a>{% endif %}</div>
{% if (old_pending or old_visits) and not show_old %}<div class="flash noprint" style="background:#f6efe3;border:1px solid #e0d2bb;color:#5b4a35">📅 هذه عمليات اليوم فقط. من أيام سابقة باقي: {% if old_pending %}{{ old_pending }} مبلغ غير مدفوع{% endif %}{% if old_pending and old_visits %} و{% endif %}{% if old_visits %}{{ old_visits }} زيارة لم تكتمل{% endif %} — <a href="?old=1">عرضها</a></div>{% endif %}
{% if show_old %}<div class="flash noprint" style="background:#f6efe3;border:1px solid #e0d2bb;color:#5b4a35">أنت تعرض الأيام السابقة أيضًا — <a href="{{ url_for('reception') }}">الرجوع إلى اليوم فقط</a></div>{% endif %}
{% if open_visits %}<div class="card"><h2>زبائن داخل العلاج الآن ({{ open_visits|length }})</h2><table><tr><th>#</th><th>الوصول</th><th>الزبون</th><th>عند</th><th>الحالة</th></tr>
{% for v in open_visits %}<tr><td><a href="{{ url_for('visit_view', vid=v.id) }}">{{ v.id|rid }}</a></td><td>{{ v.created_at[11:16] }}</td><td>{{ v.client }}</td><td>{{ VISIT_TARGETS.get(v.target,'') }}</td><td><span class="tag amber">{{ VISIT_STATUS[v.status] }}</span></td></tr>{% endfor %}</table></div>{% endif %}
<div class="card"><h2>مبالغ من الأقسام تنتظر التحصيل ({{ pending|length }})</h2>
<table><tr><th>#</th><th>الوقت</th>{% if cu.role=='admin' %}<th>الفرع</th>{% endif %}<th>القسم</th><th>الزبون</th><th>البيان</th><th>أرسله</th><th>المبلغ</th><th>التحصيل</th></tr>
{% for c in pending %}<tr><td>{{ c.id|rid }}</td><td>{{ c.created_at[11:16] }}</td>{% if cu.role=='admin' %}<td>{{ c.branch }}</td>{% endif %}
<td>{{ DEPTS[c.dept] }}</td><td>{{ c.client or '-' }}</td><td>{{ c.description }}</td><td>{{ c.by_name or '' }}</td>
<td><b>{{ (c.amount - (c.discount or 0))|money }}</b>{% if c.discount %}<div><span class="tag" style="background:#e2f5e9;color:#145c32">تخفيض موافق عليه {{ c.discount|money }}</span></div><div class="mut" style="text-decoration:line-through">{{ c.amount|money }}</div>{% endif %}
{% if c.req %}<div><span class="tag amber">⏳ {{ c.req }} — بانتظار المديرة</span></div>{% endif %}</td>
<td><form method="post" action="{{ url_for('charge_pay', chid=c.id) }}" style="display:inline-flex;gap:4px;flex-wrap:wrap">
{% if not locked %}<input name="discount" placeholder="تخفيض" style="width:70px" title="تخفيض (بإذن المديرة)">{% endif %}
<input name="paid" value="{{ '%g'|format(c.amount - (c.discount or 0)) }}" style="width:85px" title="المبلغ المدفوع الآن — إذا كان أقل يبقى الباقي دينًا على الزبون">
<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select>
<button class="btn sm">استلام المبلغ</button></form>
{% if cu.role=='admin' %}<form method="post" action="{{ url_for('charge_cancel', chid=c.id) }}" style="display:inline" onsubmit="return confirm('إلغاء هذا المبلغ؟')"><button class="btn red sm">إلغاء</button></form>
{% elif not c.req %}<details style="display:inline-block"><summary class="btn light sm" style="list-style:none">طلب تخفيض / إلغاء</summary>
<div style="background:#fff;border:1px solid #e0d2b8;border-radius:10px;padding:8px;margin-top:4px">
<form method="post" action="{{ url_for('approval_request') }}" style="display:flex;gap:4px;flex-wrap:wrap"><input type="hidden" name="kind" value="discount"><input type="hidden" name="ref_id" value="{{ c.id }}">
<input name="amount" type="number" min="1" step="any" placeholder="مبلغ التخفيض" style="width:110px" required><input name="reason" placeholder="السبب" style="width:140px"><button class="btn sm">طلب تخفيض</button></form>
<form method="post" action="{{ url_for('charge_cancel', chid=c.id) }}" style="display:flex;gap:4px;margin-top:6px"><input name="reason" placeholder="سبب الإلغاء" style="width:180px" required><button class="btn red sm">طلب إلغاء</button></form>
<div class="mut" style="font-size:12px">يصل إلى المديرة، ويظهر الرد هنا.</div></div></details>{% endif %}</td></tr>
{% else %}<tr><td colspan="9" class="mut">لا توجد مبالغ معلقة</td></tr>{% endfor %}</table></div>
<div class="card"><h2>{% if cu.role=='admin' %}عمليات اليوم — المجموع: {{ total|money }} {{ cur }}{% else %}الوصولات التي سلّمتها اليوم (لإعادة الطباعة){% endif %}</h2>
<table><tr><th>الوصل</th><th>الوقت</th><th>الزبون</th><th>النوع</th><th>البيان</th><th>الدفع</th><th>المبلغ</th></tr>
{% for p in todays %}<tr class="{{ 'cx' if p.cancelled }}"><td><a href="{{ url_for('receipt', pid=p.id) }}">{{ p.id|rid }}</a></td><td>{{ p.created_at[11:16] }}</td><td>{{ p.client or '-' }}</td>
<td>{{ PAY_KINDS[p.kind] }}</td><td>{{ p.description }}</td><td>{{ METHODS.get(p.method, p.method) }}</td><td>{{ p.amount|money }}</td></tr>
{% else %}<tr><td colspan="7" class="mut">لا شيء اليوم</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["payment_new.html"] = r"""{% extends "base.html" %}{% from "macros.html" import client_picker, new_client_box with context %}{% block body %}
<h1>{{ page_icon() }}دفعة مباشرة في الاستقبال</h1>
<div class="card"><form method="post" class="row">
{% if cu.role=='admin' %}<label>الفرع<select name="branch">{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>{% endif %}
{{ client_picker(sel_client) }}
<label>الخدمة<select name="service_id" onchange="var o=this.selectedOptions[0],a=document.getElementById('amt');if(o.dataset.p&&o.dataset.p!='0')a.value=o.dataset.p;{% if locked %}var m={{ MANUAL_DEPTS|tojson }}.indexOf(o.dataset.dept)>=0;a.readOnly=!m;if(m&&o.dataset.p=='0')a.value='';{% endif %}">
<option value="">— أخرى —</option>{% for s in services %}<option value="{{ s.id }}" data-p="{{ '%g'|format(s.price) }}" data-dept="{{ s.dept }}">{{ s.name }} ({{ SERVICE_KINDS[s.kind] }})</option>{% endfor %}</select></label>
<label>البيان<input name="description" placeholder="اختياري"></label>
{% if locked %}<label>العدد<input name="qty" value="1" style="width:60px"></label>{% endif %}
<label>المبلغ ({{ cur }})<input name="amount" id="amt" {% if locked %}readonly title="السعر تحدده المديرة"{% endif %} required style="width:120px"></label>
<label>الدفع<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select></label>
<button class="btn">تسجيل وطباعة الوصل</button></form></div>
{{ new_client_box(request.path) }}{% endblock %}"""

TEMPLATES["pos.html"] = r"""{% extends "base.html" %}{% from "macros.html" import client_picker, new_client_box with context %}{% block body %}
<h1>{{ page_icon() }}بيع المنتجات</h1>
{% if cu.role=='admin' %}<div class="card"><form class="row"><label>البيع باسم فرع<select name="branch" onchange="this.form.submit()">{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label></form></div>{% endif %}
<div style="display:grid;grid-template-columns:minmax(0,3fr) minmax(280px,2fr);gap:16px">
<div class="card"><div style="display:flex;gap:8px;margin-bottom:10px"><input id="search" placeholder="ابحث عن منتج أو امسح الباركود" style="flex:1" autofocus>
<button type="button" class="btn gold" onclick="qpShow(true,document.getElementById('search').value.trim())">{{ ic('products') }} منتج جديد غير مسجّل</button></div>
<div id="nores" class="mut" style="display:none;margin-bottom:8px">لم نجد هذا المنتج. <a href="#" onclick="qpShow(true,document.getElementById('search').value.trim());return false">أضفه كمنتج جديد</a></div>
<table id="plist"><tr><th>المنتج</th><th>الفئة</th><th>السعر</th><th>المخزون</th><th></th></tr></table>
{% if not prods %}<p class="mut">لا توجد منتجات بعد. اضغط «منتج جديد غير مسجّل» لإضافة واحد.</p>{% endif %}</div>
<div class="card"><h2>السلة</h2>
<table id="cart"><tr><th>المنتج</th><th>الكمية</th><th>السعر</th><th>المجموع</th><th></th></tr></table>
<p style="font-size:20px">المجموع: <b id="total">0.00</b> {{ cur }}</p>
<form method="post" onsubmit="var c=window.cart||[];document.getElementById('cartf').value=JSON.stringify(c);if(!c.length){alert('السلة فارغة');return false}">
<input type="hidden" name="branch" value="{{ br }}"><input type="hidden" name="cart" id="cartf">
<div class="row">{{ client_picker(None) }}</div>
<div class="row" style="margin-top:10px"><label>الدفع<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select></label>
<button class="btn">تأكيد البيع</button></div></form></div></div>
{{ new_client_box(request.path) }}
{% include "quick_product.html" %}
<script>
var P={{ prods|tojson }}, cart=[], QP_NEED_PRICE=true;
function qpDone(p,existed){if(!P.find(x=>x.id==p.id))P.unshift(p);add(p);var s=document.getElementById('search');s.value='';renderP('');
 if(existed)alert('هذا المنتج مسجّل من قبل، أضفناه للسلة')}
function fm(n){return (Math.round(n*100)/100).toFixed(2)}
function esc(s){var d=document.createElement('div');d.textContent=s==null?'':s;return d.innerHTML}
function renderP(q){var t=document.getElementById('plist');t.querySelectorAll('tr.p').forEach(r=>r.remove());
 var L=P.filter(p=>!q||p.name.indexOf(q)>-1||(p.barcode||'')==q||(p.category||'').indexOf(q)>-1);
 document.getElementById('nores').style.display=(q&&!L.length)?'':'none';
 L.slice(0,80).forEach(function(p){
  var r=t.insertRow();r.className='p';r.innerHTML='<td><span class="itm"><svg class="ic"><use href="#i-'+p.ic+'"/></svg></span>'+esc(p.name)+'</td><td class="mut">'+esc(p.category)+'</td><td>'+fm(p.price)+'</td><td>'+
  '<span class="tag '+(p.qty<=0?'red':p.qty<=3?'amber':'')+'">'+p.qty+'</span></td><td><button class="btn sm" type="button">+</button></td>';
  r.querySelector('button').onclick=function(){add(p)}})}
function add(p){var c=cart.find(x=>x.id==p.id);if(c)c.qty++;else cart.push({id:p.id,name:p.name,qty:1,price:p.price});renderC()}
function renderC(){var t=document.getElementById('cart'),tot=0;t.querySelectorAll('tr.c').forEach(r=>r.remove());
 cart.forEach(function(c,i){tot+=c.qty*c.price;var r=t.insertRow();r.className='c';
  r.innerHTML='<td>'+esc(c.name)+'</td><td><input type="number" min="0" step="any" value="'+c.qty+'" style="width:65px"></td><td>'+
  '<input type="number" min="0" step="any" value="'+c.price+'" style="width:85px" {{ "readonly" if locked }}></td><td>'+fm(c.qty*c.price)+'</td><td><button type="button" class="btn red sm">×</button></td>';
  var ins=r.querySelectorAll('input');ins[0].onchange=function(){c.qty=parseFloat(this.value)||0;renderC()};
  ins[1].onchange=function(){c.price=parseFloat(this.value)||0;renderC()};
  r.querySelector('button').onclick=function(){cart.splice(i,1);renderC()}});
 document.getElementById('total').textContent=fm(tot)}
var s=document.getElementById('search');s.oninput=function(){renderP(s.value.trim())};
s.onkeydown=function(e){if(e.key=='Enter'){e.preventDefault();var v=s.value.trim(),p=P.find(x=>x.barcode&&x.barcode==v);
 if(p){add(p);s.value='';renderP('')}else if(v){qpShow(true,v)}}};
renderP('');
</script>{% endblock %}"""

TEMPLATES["sales_today.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}مبيعات اليوم <span class="mut" style="font-size:18px">— {{ bname }} · {{ d|dmy }}</span></h1>
{% if cu.role=='admin' %}<div class="card noprint"><form class="row"><label>اليوم<input type="date" name="d" value="{{ d }}"></label><button class="btn light">عرض</button></form></div>{% endif %}
<div class="grid" style="margin-bottom:14px"><div class="stat"><div class="l">مجموع المبيعات</div><div class="n" style="color:#1d7a3a">{{ tt|money }} {{ cur }}</div></div>
<div class="stat"><div class="l">عدد القطع المباعة</div><div class="n">{{ '%g'|format(tq) }}</div></div>
<div class="stat"><div class="l">عدد عمليات البيع</div><div class="n">{{ nrec }}</div></div></div>
<div class="card">{% if rows %}
<table><tr><th>#</th><th>المادة</th><th>الكمية المباعة</th><th>سعر الوحدة</th><th>المجموع</th></tr>
{% for r in rows %}<tr><td class="mut">{{ loop.index }}</td><td><b>{{ r.name }}</b>{% if r.category %}<div class="mut" style="font-size:12px">{{ r.category }}</div>{% endif %}</td>
<td><b>{{ '%g'|format(r.qty) }}</b></td><td>{{ r.price|money }}</td><td><b>{{ r.total|money }}</b></td></tr>{% endfor %}
<tr style="background:#f3ead9"><td></td><td><b>المجموع</b></td><td><b>{{ '%g'|format(tq) }}</b></td><td></td><td><b>{{ tt|money }} {{ cur }}</b></td></tr></table>
<p class="noprint" style="margin-top:12px"><button class="btn light" onclick="window.print()">طباعة</button></p>
{% else %}<p class="mut">لم يُبع أي منتج {{ 'اليوم' if d==today else 'في هذا اليوم' }}.</p>{% endif %}</div>
{% endblock %}"""

TEMPLATES["quick_product.html"] = r"""<div id="qp" class="card" style="display:none;border:2px dashed var(--gold,#e4ab74)">
<h2>{{ ic('products') }}منتج جديد غير مسجّل</h2>
<p class="mut" style="margin-top:-6px">يُضاف إلى قائمة المنتجات مباشرة{% if cu.role!='admin' %}، وتراجعه المديرة ويمكنها تعديل سعره{% endif %}.</p>
<div class="row"><label>الاسم<input id="qp_name" style="min-width:220px"></label>
<label>سعر البيع<input id="qp_price" type="number" min="0" step="any" style="width:110px"></label>
<label>سعر الشراء<input id="qp_cost" type="number" min="0" step="any" style="width:110px"></label>
<label>الفئة<input id="qp_cat" style="width:130px" placeholder="عسل، زيوت..."></label>
<label>الباركود<input id="qp_bar" style="width:130px" placeholder="اختياري"></label>
<label>النوع<select id="qp_use">{% for k,v in PRODUCT_USAGE.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select></label>
<button type="button" class="btn gold" onclick="qpSave()">إضافة</button><button type="button" class="btn light" onclick="qpShow(false)">إلغاء</button></div>
<div id="qp_err" class="flash err" style="display:none;margin-top:8px"></div></div>
<script>
function qpShow(on,pre){var b=document.getElementById('qp');b.style.display=on?'':'none';if(on){
 document.getElementById('qp_name').value='';document.getElementById('qp_bar').value='';document.getElementById('qp_price').value='';document.getElementById('qp_cost').value='';
 if(pre){if(/^\d{6,}$/.test(pre))document.getElementById('qp_bar').value=pre;else document.getElementById('qp_name').value=pre}
 document.getElementById('qp_err').style.display='none';b.scrollIntoView({behavior:'smooth',block:'center'});document.getElementById('qp_name').focus()}}
function qpSave(){var e=document.getElementById('qp_err');var d={name:document.getElementById('qp_name').value.trim(),
 price:document.getElementById('qp_price').value,cost:document.getElementById('qp_cost').value,
 category:document.getElementById('qp_cat').value.trim(),barcode:document.getElementById('qp_bar').value.trim(),branch:'{{ br or "" }}',
 usage:(document.getElementById('qp_use')||{}).value||'sale'};
 if(!d.name){e.textContent='اكتب اسم المنتج';e.style.display='';return}
 if(QP_NEED_PRICE&&d.usage!='use'&&!(parseFloat(d.price)>0)){e.textContent='اكتب سعر البيع';e.style.display='';return}
 fetch('{{ url_for("product_quick") }}',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)})
 .then(function(r){return r.json()}).then(function(r){if(!r.ok){e.textContent=r.error||'خطأ';e.style.display='';return}
  qpShow(false);qpDone(r.product,r.existed)}).catch(function(){e.textContent='تعذّر الحفظ';e.style.display=''})}
</script>"""

TEMPLATES["payment_fix.html"] = r"""{% extends "base.html" %}{% from "macros.html" import client_picker with context %}{% block body %}
<h1>{{ page_icon() }}تصحيح الوصل رقم {{ p.id|rid }}</h1>
<div class="card" style="max-width:640px"><p class="mut">صحّحي ما أُدخل خطأً ثم احفظي. يبقى أثر التصحيح ظاهرًا في الوصل، وتطّلع عليه المديرة.</p>
<form method="post" class="row" style="flex-direction:column;align-items:stretch">
{{ client_picker(sel_client) }}
<label>المبلغ ({{ cur }}){% if has_items %} <span class="mut">— بيع منتجات: لتغيير المبلغ ألغي الوصل وأعيدي البيع</span>{% endif %}
<input name="amount" type="number" min="0" step="any" value="{{ '%g'|format(p.amount) }}" {{ 'readonly' if has_items }} style="font-size:20px"></label>
<label>طريقة الدفع<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}" {{ 'selected' if p.method==k }}>{{ v }}</option>{% endfor %}</select></label>
<label>البيان<input name="description" value="{{ p.description or '' }}"></label>
<label>سبب التصحيح (اختياري)<input name="reason" placeholder="مثلاً: كُتب المبلغ خطأً"></label>
<div class="row"><button class="btn gold">حفظ التصحيح</button><a class="btn light" href="{{ url_for('receipt', pid=p.id) }}">رجوع</a></div></form></div>{% endblock %}"""

TEMPLATES["appt_edit.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}تصحيح موعد: {{ a.client }}</h1>
<div class="card" style="max-width:720px"><form method="post" class="row">
{% if cu.role in ('admin','reception') %}<label>القسم<select name="dept">{% for k in ('reception','beauty','laser') if k in depts %}<option value="{{ k }}" {{ 'selected' if a.dept==k }}>{{ VISIT_TARGETS[k] }}</option>{% endfor %}</select></label>{% endif %}
<label>الخدمة<select name="service_id"><option value="">—</option>{% for s in services %}<option value="{{ s.id }}" {{ 'selected' if a.service_id==s.id }}>{{ s.name }} ({{ VISIT_TARGETS.get(s.dept, DEPTS[s.dept]) }})</option>{% endfor %}</select></label>
<label>التاريخ<input type="date" name="date" value="{{ (a.start_at or '')[:10] }}" data-hijri></label>
<label>الساعة<select name="time">{% for s in slots %}<option {{ 'selected' if (a.start_at or '')[11:16]==s }}>{{ s }}</option>{% endfor %}{% if (a.start_at or '')[11:16] and (a.start_at or '')[11:16] not in slots %}<option selected>{{ a.start_at[11:16] }}</option>{% endif %}</select></label>
{% if posts %}<label>الغرفة<select name="post_id"><option value="">—</option>{% for p in posts %}<option value="{{ p.id }}" {{ 'selected' if a.post_id==p.id }}>{{ p.name }}</option>{% endfor %}</select></label>{% endif %}
{% if a.plan_id %}<label>سعر الحصة<input name="price" type="number" min="0" step="any" value="{{ '%g'|format(a.price or 0) }}" {{ 'readonly' if (locked or a.paid) }} style="width:110px"></label>{% endif %}
<label style="flex:1">ملاحظة<input name="notes" value="{{ a.notes or '' }}"></label>
<div class="row" style="width:100%"><button class="btn gold">حفظ التصحيح</button><a class="btn light" href="{{ url_for('appointments', date=(a.start_at or '')[:10]) }}">رجوع</a></div></form></div>{% endblock %}"""

TEMPLATES["receipt.html"] = r"""{% extends "base.html" %}{% block body %}
<div class="card" style="max-width:420px;margin:auto" id="rc">
<div style="text-align:center"><img src="{{ url_for('static', filename='logo_full.jpg') }}" alt="" style="width:110px;border-radius:10px"><h1 style="margin:6px 0 4px">{{ center }}</h1><div class="mut">{{ p.branch }}</div>
<h2 style="margin:12px 0">وصل دفع رقم {{ p.id|rid }}</h2>{% if p.cancelled %}<span class="tag red">ملغى</span>{% endif %}</div>
<table><tr><td>التاريخ</td><td>{{ p.created_at[:16] }}</td></tr>
<tr><td>الزبون</td><td>{{ p.client or '-' }}</td></tr><tr><td>النوع</td><td>{{ PAY_KINDS[p.kind] }}</td></tr>
{% if not items and not vitems %}<tr><td>البيان</td><td>{{ p.description }}</td></tr>{% endif %}</table>
{% if vitems %}<table style="margin-top:8px"><tr><th>البند</th><th>الكمية</th><th>السعر</th><th>المجموع</th></tr>
{% for i in vitems %}<tr><td>{{ i.description }}</td><td>{{ '%g'|format(i.qty) }}</td><td>{{ i.unit_price|money }}</td><td>{{ (i.qty*i.unit_price)|money }}</td></tr>{% endfor %}</table>{% endif %}
{% if items %}<table style="margin-top:8px"><tr><th>المنتج</th><th>الكمية</th><th>السعر</th><th>المجموع</th></tr>
{% for i in items %}<tr><td>{{ i.name }}</td><td>{{ '%g'|format(i.qty) }}</td><td>{{ i.unit_price|money }}</td><td>{{ (i.qty*i.unit_price)|money }}</td></tr>{% endfor %}</table>{% endif %}
<p style="font-size:20px;text-align:center;margin:14px 0">المبلغ: <b>{{ p.amount|money }} {{ cur }}</b></p>
{% if rest %}<p style="text-align:center;color:#b3261e">بقي على الزبون (دين): <b>{{ rest|money }} {{ cur }}</b></p>{% endif %}
<div class="mut" style="text-align:center">طريقة الدفع: {{ METHODS.get(p.method, p.method) }} — استلمه: {{ p.by_name or '' }}</div>
<div class="row noprint" style="justify-content:center;margin-top:14px"><button class="btn" onclick="window.print()">طباعة</button>
<a class="btn light" href="{{ url_for('reception') if can_collect else url_for('dashboard') }}">رجوع</a>
{% if fixable and not p.cancelled %}<a class="btn light" href="{{ url_for('payment_fix', pid=p.id) }}">✎ تصحيح الوصل</a>
<details class="noprint"><summary class="btn red" style="list-style:none">إلغاء الوصل</summary>
<form method="post" action="{{ url_for('payment_void', pid=p.id) }}" class="row" style="margin-top:6px" onsubmit="return confirm('إلغاء هذا الوصل؟ يبقى محفوظًا في «العمليات الملغاة» ولا يدخل في الحسابات')">
<input name="reason" placeholder="السبب (مثلاً: خطأ في الإدخال)" style="min-width:200px"><button class="btn red sm">تأكيد الإلغاء</button></form></details>{% endif %}
{% if cu.role!='admin' and not p.cancelled and not fixable %}<details class="noprint" style="margin-top:10px"><summary class="btn light sm" style="list-style:none">طلب إلغاء هذا الوصل من المديرة</summary>
<form method="post" action="{{ url_for('approval_request') }}" class="row" style="margin-top:6px"><input type="hidden" name="kind" value="cancel_payment"><input type="hidden" name="ref_id" value="{{ p.id }}">
<input name="reason" placeholder="سبب الإلغاء" required style="min-width:200px"><button class="btn red sm">إرسال الطلب</button></form></details>{% endif %}
</div>
{% if p.fix_note %}<p class="mut noprint" style="font-size:13px;margin-top:10px">✎ {{ p.fix_note }}</p>{% endif %}
</div>{% endblock %}"""

TEMPLATES["cashbox.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}{{ 'الصندوق المركزي — كل مدفوعات الفروع' if cu.role=='admin' else 'صندوق الفرع' }}</h1>
<div class="card"><form class="row">
<label>من<input type="date" name="from" value="{{ d1 }}"></label><label>إلى<input type="date" name="to" value="{{ d2 }}"></label>
{{ branch_filter(br) }}
<label>النوع<select name="kind"><option value="">الكل</option>{% for k,v in PAY_KINDS.items() %}<option value="{{ k }}" {{ 'selected' if kind==k }}>{{ v }}</option>{% endfor %}</select></label>
<button class="btn">عرض</button>
{% if cu.role=='admin' %}<a class="btn light" href="{{ url_for('cashbox_csv', **request.args) }}">تصدير Excel (CSV)</a>{% endif %}</form></div>
<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">المجموع</div><div class="n">{{ total|money }} {{ cur }}</div><div class="mut">{{ rows|rejectattr('cancelled')|list|length }} عملية</div></div>
{% if cu.role=='admin' %}<div class="stat"><div class="l">حسب الفرع</div>{% for k,v in by_branch.items() %}<div>{{ k }}: <b>{{ v|money }}</b></div>{% endfor %}</div>{% endif %}
<div class="stat"><div class="l">حسب النوع</div>{% for k,v in by_kind.items() %}<div>{{ k }}: <b>{{ v|money }}</b></div>{% endfor %}</div>
<div class="stat"><div class="l">حسب طريقة الدفع</div>{% for k,v in by_method.items() %}<div>{{ k }}: <b>{{ v|money }}</b></div>{% endfor %}</div></div>
{% if rooms %}<h2 style="color:var(--gold,#e4ab74);margin:8px 0">{{ ic('rooms') }}حساب كل غرفة</h2>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(340px,1fr));margin-bottom:16px">
{% for bname, b in rooms.items() %}<div class="card" style="margin:0"><h2>{{ ic('branch') }}{{ bname }} <span class="mut" style="font-size:14px">— {{ b.total|money }} {{ cur }}</span></h2>
<table><tr><th>الغرفة / القسم</th><th>المداخيل</th>{% if b.use %}<th>مواد مستهلكة</th>{% endif %}</tr>
{% for k, e in b.income.items() %}{% set uk = 'director' if k=='director' else k %}<tr><td><span class="itm">{{ ic({'hijama':'hijama','herbs':'leaf','laser':'laser','beauty':'face','director':'shield','product':'cart','course':'course'}.get(k,'services')) }}</span>{{ SECTIONS.get(k,k) }}</td>
<td><b>{{ e.amount|money }}</b></td>{% if b.use %}<td class="mut">{% if b.use.get(uk) %}− {{ b.use[uk].cost|money }}{% endif %}</td>{% endif %}</tr>{% endfor %}
{% for k, x in b.use.items() if k not in b.income %}<tr><td class="mut">{{ USE_ROOMS.get(k,k) }}</td><td class="mut">—</td><td class="mut">− {{ x.cost|money }}</td></tr>{% endfor %}
</table>
<div class="mut" style="margin-top:10px"><b>الصناديق (من استلم المال):</b></div>
<table>{% for k, x in b.boxes.items() %}<tr><td>{{ ic('safe') }} صندوق {{ PLACES.get(k, k) }}</td><td>{{ x.total|money }}</td><td class="mut">منها نقدًا {{ x.cash|money }}</td></tr>{% endfor %}</table></div>{% endfor %}</div>{% endif %}
<div class="card"><table><tr><th>الوصل</th><th>التاريخ</th>{% if cu.role=='admin' %}<th>الفرع</th>{% endif %}<th>الزبون</th><th>النوع</th><th>البيان</th><th>الدفع</th><th>استلمه</th><th>المبلغ</th></tr>
{% for p in rows %}<tr class="{{ 'cx' if p.cancelled }}"><td><a href="{{ url_for('receipt', pid=p.id) }}">{{ p.id|rid }}</a></td><td>{{ p.created_at[:16] }}</td>
{% if cu.role=='admin' %}<td>{{ p.branch }}</td>{% endif %}<td>{{ p.client or '-' }}</td><td>{{ PAY_KINDS[p.kind] }}</td><td>{{ p.description }}</td>
<td>{{ METHODS.get(p.method, p.method) }}</td><td>{{ p.by_name or '' }}</td><td><b>{{ p.amount|money }}</b></td></tr>
{% else %}<tr><td colspan="9" class="mut">لا توجد عمليات في هذه الفترة</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["products.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}المنتجات والمخزون{% if br %} — {{ branch_name(br) }}{% endif %}</h1>
{% if admin %}{% if not NODE %}<form method="post" action="{{ url_for('catalog_restore') }}" class="noprint" style="margin:0 0 12px" onsubmit="return confirm('إعادة إدخال كل المنتجات والخدمات الأصلية بترتيبها وأسعارها الأصلية؟ الموجود من قبل لا يتكرر ولا يتغير سعره.')"><button class="btn light sm">{{ ic('sync') }}إعادة إدخال المنتجات والخدمات الأصلية</button></form>{% endif %}{% endif %}
{% if review %}<div class="card" style="border:2px solid var(--gold,#e4ab74)"><h2>{{ ic('alert') }}منتجات جديدة أو أسعار غيّرها العمال ({{ review|length }})</h2>
<p class="mut">راجع الاسم والسعر، ثم اضغط «تمت المراجعة».</p>
<table><tr><th>المنتج</th><th>سعر البيع</th><th>سعر الشراء</th><th>من</th><th></th></tr>
{% for p in review %}<tr><td>{{ item_ic(p.name, 'product') }}{{ p.name }}{% if p.review_note %}<div><span class="tag amber">{{ p.review_note }}</span></div>{% endif %}</td><td>{{ p.price|money }}</td><td>{{ (p.cost_price or 0)|money }}</td>
<td>{{ p.by_name or '' }}<div class="mut">{{ p.by_branch or '' }}</div></td>
<td style="white-space:nowrap"><a class="btn light sm" href="{{ url_for('products', edit=p.id) }}">تعديل</a>
<form method="post" action="{{ url_for('product_reviewed', pid=p.id) }}" style="display:inline"><button class="btn sm">تمت المراجعة ✓</button></form></td></tr>{% endfor %}</table></div>{% endif %}
<div class="card"><h2>{{ 'تعديل منتج' if edit else 'منتج جديد' }}</h2>
<form method="post">{% if edit %}<input type="hidden" name="id" value="{{ edit.id }}">{% endif %}
<div class="row">
<label>الاسم<input name="name" value="{{ edit.name if edit else '' }}" required></label>
<label>الفئة<input name="category" value="{{ edit.category or '' if edit else '' }}" placeholder="أعشاب، زيوت، عسل، تجميل..." list="cats"></label>
<datalist id="cats">{% for c in rows|map(attribute='category')|unique %}{% if c %}<option value="{{ c }}">{% endif %}{% endfor %}</datalist>
<label>سعر البيع ({{ cur }})<input name="price" value="{{ '%g'|format(edit.price) if edit else '' }}" style="width:110px" {% if not can_price %}readonly title="السعر تحدده المديرة"{% endif %}></label>
{% if can_cost %}<label>سعر الشراء ({{ cur }})<input name="cost_price" value="{{ '%g'|format(edit.cost_price or 0) if edit else '' }}" style="width:110px"></label>{% endif %}
<label>النوع<select name="usage">{% for k,v in PRODUCT_USAGE.items() %}<option value="{{ k }}" {{ 'selected' if edit and (edit.usage or 'sale')==k }}>{{ v }}</option>{% endfor %}</select></label>
<label>الباركود<input name="barcode" value="{{ edit.barcode or '' if edit else '' }}"></label>
<label>تاريخ انتهاء الصلاحية<input type="date" name="expiry" value="{{ edit.expiry or '' if edit else '' }}"></label>
{% if edit %}<label>الحالة<select name="active"><option value="1">نشط</option><option value="0" {{ 'selected' if not edit.active }}>موقوف</option></select></label>{% endif %}
</div>
<table style="margin-top:12px;max-width:720px"><tr><th>الفرع</th>{% if not edit %}<th>الكمية الأولية</th>{% endif %}<th>حد التنبيه (ينبّه البرنامج عندما تصل الكمية إليه)</th></tr>
{% for b in branches %}{% set st = stock.get((edit.id, b.id)) if edit else None %}<tr><td>{{ b.name }}</td>
{% if not edit %}<td><input name="qty_{{ b.id }}" style="width:90px" placeholder="0"></td>{% endif %}
<td><input name="min_{{ b.id }}" style="width:90px" value="{{ '%g'|format(st.min_qty or 0) if st else default_min }}"></td></tr>{% endfor %}</table>
<p class="row"><button class="btn">حفظ</button>{% if edit %}<a class="btn light" href="{{ url_for('products') }}">إلغاء</a>{% endif %}</p>
{% if not admin %}<p class="mut">المنتج الجديد وأي تبديل في السعر يظهران للمديرة لتراجعهما.</p>{% endif %}</form></div>
{% if admin %}<div class="card"><h2>استيراد قائمة منتجات من Excel</h2>
<form method="post" action="{{ url_for('products_import') }}" enctype="multipart/form-data" class="row">
<input type="file" name="file" accept=".csv" required><button class="btn light">استيراد</button>
<a class="btn light" href="{{ url_for('products_template') }}">تحميل قائمة المنتجات (Excel)</a></form>
<p class="mut">حمّل القائمة: فيها كل المنتجات بأسعارها. اكتب أمام كل منتج الكمية الموجودة في كل فرع وحد التنبيه،
احفظها بصيغة CSV UTF-8 ثم استوردها. المنتجات الموجودة تُحدَّث (والكمية تُضاف للمخزون)، والجديدة تُضاف.</p></div>{% endif %}
<div class="row noprint" style="margin-bottom:10px">
{% for k,lbl,icn in (('','كل المنتجات','products'),('sale','للبيع','cart'),('use','مواد العمل (للاستعمال)','cream')) %}
<a class="btn {{ '' if usage==k else 'light' }}" href="{{ url_for('products', usage=k or None, q=q or None) }}">{{ ic(icn) }} {{ lbl }} <span class="tag">{{ counts[k or 'all'] }}</span></a>{% endfor %}
{% if perm('stock_use') %}<a class="btn gold" href="{{ url_for('stock_use') }}">{{ ic('cream') }} تسجيل استهلاك مواد العمل</a>{% endif %}</div>
<div class="card"><form class="row" style="margin-bottom:10px"><input type="hidden" name="usage" value="{{ usage }}"><label>بحث<input name="q" value="{{ q }}"></label>
{% if admin %}<label>الفرع<select name="branch"><option value="">كل الفروع</option>{% for b in branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>{% endif %}
<button class="btn light">عرض</button></form>
<table><tr><th>المنتج</th><th>الفئة</th><th>السعر</th>{% if can_cost %}<th>الشراء</th>{% endif %}<th>الصلاحية</th>{% for b in show %}<th>{{ b.name }}<div class="mut">الكمية / الحد</div></th>{% endfor %}<th>تعديل الكمية أو الحد</th><th></th></tr>
{% for p in rows %}<tr class="{{ 'cx' if not p.active }}"><td>{{ item_ic(p.name, 'product') }}{{ p.name }}
{% if p.usage=='use' %}<span class="tag" style="background:#e3eefc;color:#1d4f91">مواد العمل</span>{% elif p.usage=='both' %}<span class="tag" style="background:#efe3fc;color:#5b2a91">للبيع وللاستعمال</span>{% endif %}</td><td>{{ p.category or '' }}</td><td>{% if p.usage!='use' %}{{ p.price|money }}{% else %}<span class="mut">—</span>{% endif %}</td>
{% if can_cost %}<td class="mut">{{ (p.cost_price or 0)|money }}</td>{% endif %}
<td>{% if p.expiry %}<span class="tag {{ 'red' if p.expiry<today else 'amber' if p.expiry<=soon else '' }}">{{ p.expiry }}</span>{% endif %}</td>
{% for b in show %}{% set st = stock.get((p.id,b.id)) %}{% set q = st.qty if st else 0 %}{% set m = st.min_qty or 0 if st else 0 %}
<td><span class="tag {{ 'red' if q<=0 else 'amber' if m and q<=m }}">{{ '%g'|format(q) }}</span> <span class="mut">/ {{ '%g'|format(m) }}</span></td>{% endfor %}
<td><form method="post" action="{{ url_for('product_stock', pid=p.id) }}" style="display:inline-flex;gap:4px">
<input type="hidden" name="next" value="{{ request.full_path }}">
<select name="branch_id">{% for b in show %}<option value="{{ b.id }}">{{ b.name }}</option>{% endfor %}</select>
<input name="qty" placeholder="+10 / -2" style="width:75px" title="كمية تُضاف أو تُنقص">
{% if can_cost %}<input name="cost" placeholder="سعر الشراء" style="width:85px" title="سعر شراء الوحدة (عند إدخال سلعة)">{% endif %}
<input name="min_qty" placeholder="الحد" style="width:60px" title="حد التنبيه الجديد">
<button class="btn sm">تطبيق</button></form></td>
<td><a class="btn light sm" href="?edit={{ p.id }}">تعديل</a></td></tr>
{% else %}<tr><td colspan="9" class="mut">لا توجد منتجات بعد</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["stock_alerts.html"] = r"""{% extends "base.html" %}{% block body %}
<style>@media print{.chk,.ctl{display:none!important}tr.skip{display:none}.printhead{display:block!important}main>h1{color:#000}}</style>
<h1 class="noprint">تنبيهات المخزون{% if br %} — {{ branch_name(br) }}{% endif %}</h1>
<div class="card noprint"><form class="row">
{% if cu.role=='admin' %}<label>الفرع<select name="branch"><option value="">كل الفروع</option>{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>{% endif %}
<label>النوع<select name="kind"><option value="">الكل</option><option value="low" {{ 'selected' if kind=='low' }}>كمية قاربت على النفاد</option><option value="expiry" {{ 'selected' if kind=='expiry' }}>صلاحية قريبة أو منتهية</option></select></label>
<button class="btn light">عرض</button>
<button type="button" class="btn gold" onclick="window.print()">طباعة القائمة</button>
{% if cu.role=='admin' %}<button type="button" class="btn" onclick="mkpo()">طلبية شراء من المحدد</button>{% endif %}</form>
<script>function mkpo(){var it=[],br='';document.querySelectorAll('.rowchk:checked').forEach(function(c){var tr=c.closest('tr');
var q=tr.querySelector('td input:not([type=checkbox]):not([type=hidden])');it.push(tr.dataset.pid+':'+((q&&q.value)||1));br=br||tr.dataset.br});
if(!it.length){alert('حدد منتجات');return}location='{{ url_for("purchase_new") }}?branch='+br+'&items='+it.join(',')}</script>
<p class="mut">ألغِ تحديد أي سطر لا تريده في الورقة المطبوعة، وعدّل «الكمية المطلوبة» قبل الطباعة.</p></div>
<div class="card">
<div class="printhead" style="display:none;text-align:center;margin-bottom:10px">
<img src="{{ url_for('static', filename='logo_full.jpg') }}" style="width:90px;border-radius:8px"><h2 style="margin:6px 0">{{ center }}</h2>
<div>قائمة المنتجات التي قاربت على النفاد — {{ branch_name(br) }}</div><div class="mut">{{ now }}</div></div>
<table><tr><th class="chk"><input type="checkbox" checked onclick="document.querySelectorAll('.rowchk').forEach(c=>{c.checked=this.checked;c.onchange()})"></th>
<th>المنتج</th><th>الفئة</th>{% if not br %}<th>الفرع</th>{% endif %}<th>الكمية الحالية</th><th>حد التنبيه</th><th>الصلاحية</th><th>الحالة</th><th>الكمية المطلوبة</th>{% if cu.role=='admin' %}<th class="ctl">تحكم</th>{% endif %}</tr>
{% for r in rows %}<tr data-pid="{{ r.product_id }}" data-br="{{ r.branch_id }}"><td class="chk"><input type="checkbox" class="rowchk" checked onchange="this.closest('tr').classList.toggle('skip',!this.checked)"></td>
<td>{{ item_ic(r.name, 'product') }}{{ r.name }}</td><td>{{ r.category or '' }}</td>{% if not br %}<td>{{ r.branch }}</td>{% endif %}
<td><b>{{ '%g'|format(r.qty) }}</b></td><td>{{ '%g'|format(r.min_qty) }}</td><td>{{ r.expiry or '' }}</td>
<td>{% if r.out %}<span class="tag red">نفد</span>{% elif r.low %}<span class="tag amber">قارب على النفاد</span>{% endif %}
{% if r.expired %}<span class="tag red">انتهت الصلاحية</span>{% elif r.expiring %}<span class="tag amber">صلاحية قريبة</span>{% endif %}</td>
<td><input value="{{ '%g'|format(r.suggest) if r.suggest else '' }}" style="width:70px" oninput="this.nextElementSibling.textContent=this.value"><span style="display:none"></span></td>
{% if cu.role=='admin' %}<td class="ctl"><form method="post" action="{{ url_for('product_stock', pid=r.product_id) }}" style="display:inline-flex;gap:4px">
<input type="hidden" name="branch_id" value="{{ r.branch_id }}"><input type="hidden" name="next" value="{{ request.full_path }}">
<input name="qty" placeholder="+ وصلت" style="width:70px" title="الكمية التي وصلت"><input name="min_qty" placeholder="الحد" style="width:55px" title="تغيير حد التنبيه">
<button class="btn sm">تطبيق</button></form></td>{% endif %}</tr>
{% else %}<tr><td colspan="10" class="mut">لا توجد تنبيهات. كل المخزون فوق حد التنبيه.</td></tr>{% endfor %}</table></div>
<style>@media print{td input{border:0;padding:0;width:auto!important;background:none}}</style>
{% endblock %}"""

TEMPLATES["branches.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}الفروع</h1>
<div class="card"><h2>{{ 'تعديل فرع' if edit else 'إضافة فرع جديد' }}</h2>
<form method="post">{% if edit %}<input type="hidden" name="id" value="{{ edit.id }}">{% endif %}
<div class="row">
<label>اسم الفرع<input name="name" value="{{ edit.name if edit else '' }}" placeholder="فرع ... للطب البديل" required style="width:260px"></label>
<label>العنوان<input name="address" value="{{ edit.address or '' if edit else '' }}"></label>
<label>الهاتف<input name="phone" value="{{ edit.phone or '' if edit else '' }}"></label>
{% if edit %}<label>الحالة<select name="active"><option value="1">نشط</option><option value="0" {{ 'selected' if not edit.active }}>موقوف</option></select></label>{% endif %}
</div>
<p><b>أقسام الفرع:</b>
{% for k,v in DEPTS.items() %}<label style="margin-inline-end:14px"><input type="checkbox" name="depts" value="{{ k }}" {{ 'checked' if k in edit_depts }} {{ 'checked disabled' if k=='reception' }}> {{ v }}</label>{% endfor %}
<span class="mut">(الاستقبال موجود في كل فرع)</span></p>
<p><b>أقسام تحصّل المال بنفسها (في غرفتها):</b>
{% for k in ('laser','beauty') %}<label style="margin-inline-end:14px"><input type="checkbox" name="collect" value="{{ k }}" {{ 'checked' if k in edit_collect }}> {{ DEPTS[k] }}</label>{% endfor %}
<span class="mut">— القسم يستلم المال ويسجله، ويدخل الصندوق، لكنه لا يرى الصندوق.</span></p>
<button class="btn">حفظ</button>{% if edit %} <a class="btn light" href="{{ url_for('branches') }}">إلغاء</a>{% endif %}</form></div>
<div class="grid">{% for b in rows %}
<div class="stat" style="{{ 'opacity:.6' if not b.active }}"><div class="n" style="font-size:18px">{{ b.name }}</div>
<div class="mut">{{ b.address or '' }} {{ b.phone or '' }}</div>
{% if last_sync.get(b.id|string) %}<div class="mut">آخر مزامنة من حاسوب الفرع: {{ last_sync[b.id|string] }}</div>{% endif %}
<p>{% for k in depts.get(b.id, []) %}<span class="tag">{{ DEPTS[k] }}{% if k in collect.get(b.id, []) %} · يحصّل{% endif %}</span> {% endfor %}{% if not b.active %}<span class="tag gray">موقوف</span>{% endif %}</p>
<div class="row"><a class="btn sm" href="{{ url_for('branch_view', bid=b.id) }}">لوحة الفرع والصندوق</a>
<a class="btn light sm" href="?edit={{ b.id }}">تعديل</a></div></div>{% endfor %}</div>{% endblock %}"""

TEMPLATES["branch_view.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}{{ b.name }}</h1>
<div class="row" style="margin-bottom:14px">
<a class="btn" href="{{ url_for('view_branch', b=b.id) }}">العمل على هذا الفرع فقط</a>
<a class="btn light" href="{{ url_for('cashbox', branch=b.id) }}">صندوق الفرع (كل الفترات)</a>
<a class="btn light" href="{{ url_for('products', branch=b.id) }}">منتجات الفرع</a>
<a class="btn light" href="{{ url_for('stock_alerts_page', branch=b.id) }}">تنبيهات مخزون الفرع</a>
<a class="btn light" href="{{ url_for('appointments', branch=b.id) }}">مواعيد الفرع</a></div>
<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">صندوق اليوم</div><div class="n">{{ day.s|money }} {{ cur }}</div><div class="mut">{{ day.n }} عملية</div></div>
<div class="stat"><div class="l">صندوق هذا الشهر</div><div class="n">{{ month.s|money }} {{ cur }}</div>
<div class="mut">{% for k in by_kind %}{{ PAY_KINDS[k.kind] }}: {{ k.s|money }} · {% endfor %}</div></div>
<div class="stat"><div class="l">قيمة المخزون (بسعر البيع)</div><div class="n">{{ stock_value|money }} {{ cur }}</div><div class="mut">{{ stock|length }} منتج · {{ alerts|length }} تنبيه</div></div>
<div class="stat"><div class="l">الأقسام والموظفون</div><div>{% for k in DEPTS if k in depts %}<span class="tag">{{ DEPTS[k] }}</span> {% endfor %}</div>
<div class="mut">{% for u in staff %}{{ u.full_name or u.username }} ({{ ROLES[u.role] }}){{ '، ' if not loop.last }}{% else %}لا يوجد موظفون بعد{% endfor %}</div></div></div>
<div class="card"><h2>مبالغ تنتظر التحصيل ({{ pending|length }})</h2><table><tr><th>#</th><th>القسم</th><th>الزبون</th><th>البيان</th><th>المبلغ</th></tr>
{% for c in pending %}<tr><td>{{ c.id|rid }}</td><td>{{ DEPTS[c.dept] }}</td><td>{{ c.client or '-' }}</td><td>{{ c.description }}</td><td>{{ c.amount|money }}</td></tr>
{% else %}<tr><td colspan="5" class="mut">لا شيء</td></tr>{% endfor %}</table></div>
<div class="card"><h2>عمليات الصندوق اليوم</h2><table><tr><th>الوصل</th><th>الوقت</th><th>الزبون</th><th>النوع</th><th>البيان</th><th>استلمه</th><th>المبلغ</th></tr>
{% for p in pays %}<tr class="{{ 'cx' if p.cancelled }}"><td><a href="{{ url_for('receipt', pid=p.id) }}">{{ p.id|rid }}</a></td><td>{{ p.created_at[11:16] }}</td><td>{{ p.client or '-' }}</td><td>{{ PAY_KINDS[p.kind] }}</td><td>{{ p.description }}</td><td>{{ p.by_name or '' }}</td><td>{{ p.amount|money }}</td></tr>
{% else %}<tr><td colspan="7" class="mut">لا شيء اليوم</td></tr>{% endfor %}</table></div>
<div class="card"><h2>مواعيد اليوم</h2>{% set rows = appts %}{% include "appt_table.html" %}</div>
<div class="card" id="posts"><h2>الوظائف والغرف في هذا الفرع</h2>
<p class="mut">مثال: غرفة الليزر، غرفة التجميل، الاستقبال، غرفة الحجامة... تُربط بها العمال والمواعيد.</p>
<table>
{% for p in posts %}<tr><td colspan="5" style="padding:4px 0"><form method="post" action="{{ url_for('branch_posts', bid=b.id) }}" class="row" style="align-items:center">
<input type="hidden" name="id" value="{{ p.id }}"><input name="name" value="{{ p.name }}" style="width:200px">
<select name="dept"><option value="">—</option>{% for k in DEPTS if k in depts %}<option value="{{ k }}" {{ 'selected' if p.dept==k }}>{{ DEPTS[k] }}</option>{% endfor %}</select>
<span class="tag">{{ post_counts.get(p.id, 0) }} عامل</span>
<select name="active"><option value="1">مفعّلة</option><option value="0" {{ 'selected' if not p.active }}>موقوفة</option></select>
<button class="btn sm" name="action" value="save">حفظ</button>
<button class="btn red sm" name="action" value="delete" onclick="return confirm('حذف؟')">حذف</button></form></td></tr>{% endfor %}
<tr><td colspan="5" style="padding-top:10px"><form method="post" action="{{ url_for('branch_posts', bid=b.id) }}" class="row" style="align-items:center">
<input name="name" placeholder="وظيفة أو غرفة جديدة" style="width:200px" required>
<select name="dept"><option value="">— القسم —</option>{% for k in DEPTS if k in depts %}<option value="{{ k }}">{{ DEPTS[k] }}</option>{% endfor %}</select>
<button class="btn gold sm">+ إضافة</button></form></td></tr></table></div>
<div class="card"><h2>عمال الفرع اليوم</h2>
<div class="row" style="margin-bottom:10px"><a class="btn sm" href="{{ url_for('attendance', branch=b.id) }}">تسجيل حضور اليوم</a>
<a class="btn light sm" href="{{ url_for('staff', branch=b.id) }}">قائمة العمال</a>
<a class="btn light sm" href="{{ url_for('staff_report', branch=b.id) }}">التقرير الشهري (حضور، غيابات، منح)</a></div>
<table><tr><th>العامل</th><th>الهاتف</th><th>اليوم</th><th>الدخول</th><th>أيام الشهر المحسوبة</th><th>غيابات الشهر</th><th>منح الشهر</th></tr>
{% for w in workers %}{% set ms = (msum|selectattr('e.id','equalto',w.id)|list)[0] %}<tr><td><a href="{{ url_for('employee_view', eid=w.id) }}">{{ w.name }}</a>{% if w.post %}<div class="mut">{{ w.post }}</div>{% endif %}</td><td>{{ w.phone or '' }}</td>
<td>{% if w.today_status %}<span class="tag {{ 'red' if w.today_status=='absent' else 'amber' if w.today_status in ('late','justified','sick','leave') else '' }}">{{ ATT_STATUS[w.today_status] }}</span>{% else %}<span class="mut">لم يُسجَّل</span>{% endif %}</td>
<td>{{ w.check_in or '' }}</td><td>{{ '%g'|format(ms.days) }}</td><td>{{ ms.cnt.absent }}{% if ms.cnt.justified %} <span class="mut">(+{{ ms.cnt.justified }} مبرر)</span>{% endif %}</td><td>{{ ms.plus|money }}</td></tr>
{% else %}<tr><td colspan="7" class="mut">لا يوجد عمال في هذا الفرع بعد. أضفهم من صفحة «العمال والحضور».</td></tr>{% endfor %}</table></div>
<div class="card"><h2>مخزون الفرع</h2><table><tr><th>المنتج</th><th>الفئة</th><th>السعر</th><th>الكمية</th><th>حد التنبيه</th><th>الصلاحية</th></tr>
{% for p in stock %}<tr><td>{{ item_ic(p.name, 'product') }}{{ p.name }}</td><td>{{ p.category or '' }}</td><td>{{ p.price|money }}</td>
<td><span class="tag {{ 'red' if p.qty<=0 else 'amber' if p.min_qty and p.qty<=p.min_qty }}">{{ '%g'|format(p.qty) }}</span></td><td>{{ '%g'|format(p.min_qty) }}</td><td>{{ p.expiry or '' }}</td></tr>
{% else %}<tr><td colspan="6" class="mut">لا توجد منتجات</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["services.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}الخدمات والأسعار</h1>
{% if not NODE %}<form method="post" action="{{ url_for('catalog_restore') }}" class="noprint" style="margin:0 0 12px" onsubmit="return confirm('إعادة إدخال كل المنتجات والخدمات الأصلية بترتيبها وأسعارها الأصلية؟ الموجود من قبل لا يتكرر ولا يتغير سعره.')"><button class="btn light sm">{{ ic('sync') }}إعادة إدخال المنتجات والخدمات الأصلية</button></form>{% endif %}
<div class="card"><h2>{{ 'تعديل خدمة' if edit else 'خدمة جديدة' }}</h2>
<form method="post" class="row">{% if edit %}<input type="hidden" name="id" value="{{ edit.id }}">{% endif %}
<label>الاسم<input name="name" value="{{ edit.name if edit else '' }}" required></label>
<label>النوع<select name="kind">{% for k,v in SERVICE_KINDS.items() %}<option value="{{ k }}" {{ 'selected' if edit and edit.kind==k }}>{{ v }}</option>{% endfor %}</select></label>
<label>القسم<select name="dept">{% for k,v in DEPTS.items() %}<option value="{{ k }}" {{ 'selected' if edit and edit.dept==k }}>{{ v }}</option>{% endfor %}</select></label>
<label>التصنيف<input name="category" list="scats" value="{{ edit.category or '' if edit else '' }}" placeholder="مثلاً: تنظيف البشرة"></label>
<datalist id="scats">{% for c in scats %}<option value="{{ c }}">{% endfor %}</datalist>
<label>السعر ({{ cur }})<input name="price" value="{{ '%g'|format(edit.price) if edit else '' }}" style="width:110px"></label>
<label>المدة (دقيقة)<input name="duration" value="{{ edit.duration or 30 if edit else 30 }}" style="width:70px"></label>
<label>الفرع<select name="branch_id"><option value="">كل الفروع</option>{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if edit and edit.branch_id==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>
{% if edit %}<label>الحالة<select name="active"><option value="1">نشطة</option><option value="0" {{ 'selected' if not edit.active }}>موقوفة</option></select></label>{% endif %}
<div style="flex-basis:100%;border-top:1px dashed #d9cbb3;margin-top:6px;padding-top:8px"><b>{{ ic('plans') }} الباقة (للخدمات بعدة حصص):</b>
<span class="mut">عندما يختار العامل هذه الخدمة في «خطة حصص»، يملأ البرنامج عدد الحصص وتواريخها وسعرها تلقائيًا.</span></div>
<label>عدد الحصص<input name="pkg_sessions" type="number" min="1" value="{{ edit.pkg_sessions or 1 if edit else 1 }}" style="width:70px"></label>
<label>كل كم يوم حصة<input name="pkg_interval" type="number" min="0" value="{{ edit.pkg_interval or 0 if edit else 0 }}" style="width:70px"></label>
<label>سعر الباقة كاملة ({{ cur }})<input name="pkg_total" value="{{ '%g'|format(edit.pkg_total or 0) if edit else '' }}" placeholder="فارغ = سعر الحصة × العدد" style="width:150px"></label>
<label>طريقة الدفع<select name="pkg_pay"><option value="session">بالحصة (كل حصة تُدفع على حدة)</option><option value="full" {{ 'selected' if edit and edit.pkg_pay=='full' }}>الباقة كاملة مسبقًا</option></select></label>
<div style="flex-basis:100%;border-top:1px dashed #d9cbb3;margin-top:6px;padding-top:8px"><b>{{ ic('cream') }} المواد المعتادة لهذه الخدمة:</b>
<span class="mut">تُملأ هذه المواد تلقائيًا في كل حصة من هذه الخدمة، وما على الغرفة إلا التأكيد (وعدّل الكمية إذا لزم).</span></div>
<input type="hidden" name="mats_form" value="1">
<label style="flex-basis:100%">{{ ic('print') }} نصائح بعد الجلسة (تُطبع للزبونة) <span class="mut">— إذا تركتها فارغة تظهر نصائح جاهزة حسب نوع الخدمة</span>
<textarea name="aftercare" rows="3" placeholder="كل نصيحة في سطر">{{ edit.aftercare or '' if edit else '' }}</textarea></label>
<div id="smrows" style="flex-basis:100%">{% set cur_m = smats.get(edit.id, []) if edit else [] %}
{% for r in cur_m + [None, None] %}<div class="row" style="margin-bottom:6px"><select name="sm_id" style="min-width:260px"><option value="">— مادة —</option>
{% for m in mat_products %}<option value="{{ m.id }}" {{ 'selected' if r and r.product_id==m.id }}>{{ m.name }}</option>{% endfor %}</select>
<input name="sm_qty" type="number" min="0" step="any" placeholder="الكمية" value="{{ '%g'|format(r.qty) if r else '' }}" style="width:90px"></div>{% endfor %}</div>
<button type="button" class="btn light sm" onclick="var r=document.querySelector('#smrows .row').cloneNode(true);r.querySelectorAll('input').forEach(x=>x.value='');r.querySelector('select').value='';document.getElementById('smrows').appendChild(r)">+ مادة أخرى</button>
{% if not mat_products %}<span class="mut">لا يوجد أي منتج من نوع «مواد العمل» — غيّر نوعه في صفحة المنتجات.</span>{% endif %}
<div style="flex-basis:100%"></div>
<button class="btn">حفظ</button></form></div>
<div class="card"><table><tr><th>الخدمة</th><th>التصنيف</th><th>النوع</th><th>القسم</th><th>الفرع</th><th>المدة</th><th>السعر</th><th>الباقة</th><th>المواد المعتادة</th><th></th></tr>
{% for s in rows %}<tr class="{{ 'cx' if not s.active }}"><td>{{ item_ic(s.name) }}{{ s.name }}</td><td><span class="tag">{{ s.category or '—' }}</span></td><td>{{ SERVICE_KINDS[s.kind] }}</td><td>{{ DEPTS[s.dept] }}</td><td>{{ s.branch or 'كل الفروع' }}</td><td class="mut">{{ s.duration or 30 }} د</td>
<td>{{ s.price|money }}{% if not s.price %} <span class="tag amber">حدد السعر</span>{% endif %}</td>
<td class="mut">{% if (s.pkg_sessions or 1)>1 %}{{ s.pkg_sessions }} حصص{% if s.pkg_interval %} · كل {{ s.pkg_interval }} يوم{% endif %}{% if s.pkg_total %} · {{ s.pkg_total|money }}{% endif %} · {{ 'مسبقًا' if s.pkg_pay=='full' else 'بالحصة' }}{% endif %}</td>
<td class="mut">{% set ms = smats.get(s.id, []) %}{% for m in ms %}{{ m.name }} ×{{ '%g'|format(m.qty) }}{{ '، ' if not loop.last }}{% endfor %}
{% if ms %}<div><span class="tag">تكلفة {% set ns = namespace(c=0) %}{% for m in ms %}{% set ns.c = ns.c + m.qty*m.unit %}{% endfor %}{{ ns.c|money }}</span></div>{% endif %}</td>
<td><a class="btn light sm" href="?edit={{ s.id }}">تعديل</a></td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["users.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}المستخدمون</h1>
<div class="card"><h2>{{ 'تعديل مستخدم' if edit else 'مستخدم جديد' }}</h2>
<form method="post" class="row">{% if edit %}<input type="hidden" name="id" value="{{ edit.id }}">{% endif %}
<label>اسم الدخول<input name="username" value="{{ edit.username if edit else '' }}" {{ 'disabled' if edit else 'required' }}></label>
<label>الاسم الكامل<input name="full_name" value="{{ edit.full_name or '' if edit else '' }}"></label>
<label>الدور<select name="role">{% for k,v in ROLES.items() %}<option value="{{ k }}" {{ 'selected' if edit and edit.role==k }}>{{ v }}</option>{% endfor %}</select></label>
<label>الفرع<select name="branch_id"><option value="">—</option>{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if edit and edit.branch_id==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>
<label>كلمة المرور<input name="password" type="password" placeholder="{{ 'اتركها فارغة لعدم التغيير' if edit }}"></label>
{% if edit %}<label>الحالة<select name="active"><option value="1">نشط</option><option value="0" {{ 'selected' if not edit.active }}>موقوف</option></select></label>{% endif %}
<button class="btn">حفظ</button></form>
<p class="mut">كل مستخدم مرتبط بفرع، ولا يرى إلا عمليات فرعه. أقسام كل فرع تُحدَّد من صفحة الفروع. المدير يعمل على الحاسوب المركزي ويرى كل الفروع.</p></div>
<div class="card"><table><tr><th>اسم الدخول</th><th>الاسم</th><th>الدور</th><th>الفرع</th><th>الحالة</th><th></th></tr>
{% for u in rows %}<tr class="{{ 'cx' if not u.active }}"><td>{{ u.username }}</td><td>{{ u.full_name or '' }}</td><td>{{ ROLES[u.role] }}</td><td>{{ u.branch or 'المركزي' }}</td>
<td>{{ 'نشط' if u.active else 'موقوف' }}</td><td><a class="btn light sm" href="?edit={{ u.id }}">تعديل</a></td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["settings.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}الإعدادات</h1>
<form method="post">
<div class="card"><h2>عام</h2><div class="row">
<label>اسم المركز<input name="center_name" value="{{ s.center_name }}" style="width:300px"></label>
<label>العملة<input name="currency" value="{{ s.currency }}" style="width:80px"></label></div></div>
<div class="card"><h2>رسائل SMS (يدوية)</h2>
<p class="mut">البرنامج لا يرسل أي رسالة وحده. أنتِ تختارين النص والزبائن من صفحة «رسائل SMS» ← «إرسال رسالة».</p>
<h2>بوابة الإرسال</h2>
<p><label><input type="checkbox" name="sms_enabled" value="1" {{ 'checked' if s.sms_enabled=='1' }}> تفعيل بوابة الإرسال</label></p>
<p class="mut">هاتف أندرويد فيه شريحة مع تطبيق «SMS Gateway for Android» (Cloud server). ضعي هنا اسم المستخدم وكلمة المرور من التطبيق.</p>
<div class="row">
<label>رابط البوابة<input name="sms_url" value="{{ s.sms_url }}" style="width:380px" dir="ltr"></label>
<label>اسم المستخدم<input name="sms_user" value="{{ s.sms_user }}" dir="ltr"></label>
<label>كلمة المرور<input name="sms_pass" type="password" placeholder="{{ '••••• (محفوظة)' if s.sms_pass else '' }}" dir="ltr"></label></div>
<h2>نصوص جاهزة (تختارينها عند الإرسال)</h2>
<p><label>تذكير بموعد<textarea name="sms_template" rows="2">{{ s.sms_template }}</textarea></label></p>
<p><label>تذكير صباح يوم الموعد<textarea name="sms_morning_template" rows="2">{{ s.sms_morning_template }}</textarea></label></p>
<p><label>تأكيد الحجز<textarea name="sms_confirm_template" rows="2">{{ s.sms_confirm_template }}</textarea></label></p>
<p><label>تهنئة بعيد الميلاد<textarea name="sms_birthday_template" rows="2">{{ s.sms_birthday_template }}</textarea></label></p>
<p class="mut">المتغيرات: {name} اسم الزبون، {center} اسم المركز، {branch} الفرع، {date} تاريخ الموعد، {time} ساعة الموعد.</p></div>
<div class="card"><h2>تنبيهات المخزون</h2><div class="row">
<label>حد التنبيه الافتراضي للمنتجات الجديدة<input name="default_min_qty" value="{{ s.default_min_qty }}" style="width:80px"></label>
<label>التنبيه قبل انتهاء الصلاحية بـ (يوم)<input name="expiry_days" value="{{ s.expiry_days }}" style="width:80px"></label>
<label>هاتف المديرة<input name="manager_phone" value="{{ s.manager_phone }}" placeholder="05xxxxxxxx"></label></div>
</div>
{% if not NODE %}<div class="card"><h2>ربط حاسوب فرع (العمل بدون إنترنت)</h2>
<p>مفتاح المزامنة: <code dir="ltr" style="background:#efe2cf;padding:3px 8px;border-radius:6px">{{ s.sync_key }}</code></p>
<p class="mut">ضع هذا المفتاح في ملف node.json على حاسوب استقبال الفرع (التفاصيل في اقرأني.txt).</p></div>{% endif %}
<div class="card" id="cert"><h2>نص الشهادة الافتراضي</h2>
<div class="row"><label>العنوان<input name="cert_title" value="{{ s.cert_title }}"></label><label>صفة الموقّع(ة)<input name="cert_signer" value="{{ s.cert_signer }}"></label></div>
<p><label>النص<textarea name="cert_body" rows="3">{{ s.cert_body }}</textarea></label></p>
<p><label>السطر الأخير<input name="cert_footer" value="{{ s.cert_footer }}" style="width:100%"></label></p>
<p class="mut">المتغيرات: {name} الاسم، {birth_date} تاريخ الميلاد، {course} الدورة، {start} {end} التواريخ، {hours} الساعات، {trainer} المكوّن، {center} المركز، {sayed} السيد/السيدة، {mawlud} المولود/المولودة، {tabaa} تابع/تابعت.</p></div>
<div class="card"><h2>وثيقة الموافقة</h2>
<p><label>العنوان<input name="consent_title" value="{{ s.consent_title }}" style="width:100%"></label></p>
<p><label>النص (كل سطر بند)<textarea name="consent_body" rows="9">{{ s.consent_body }}</textarea></label></p>
<p class="mut">المتغيرات: {name} الاسم، {procedure} الإجراء، {center} المركز، {birth_date}، {phone}، {date}.</p></div>
<div class="card"><h2>الأسعار</h2>
<p><label><input type="checkbox" name="reception_can_edit_prices" value="1" {{ 'checked' if s.reception_can_edit_prices=='1' }}> مكتب الاستقبال يغيّر الأسعار يدويًا مباشرة (البيع، التحصيل، المواعيد، الحصص)</label></p>
<p><label><input type="checkbox" name="staff_can_edit_prices" value="1" {{ 'checked' if s.staff_can_edit_prices=='1' }}> السماح للأقسام الأخرى أيضًا (التجميل، غرفة المديرة...) بتغيير السعر</label></p>
<p><label><input type="checkbox" name="staff_direct_cancel" value="1" {{ 'checked' if s.staff_direct_cancel!='0' }}> السماح للاستقبال بتصحيح أو إلغاء عمليات <b>اليوم</b> مباشرة (تظهر لكِ في الصفحة الرئيسية وفي سجل العمليات). عمليات الأمس تحتاج موافقتك دائمًا.</label></p>
<p class="mut">إذا لم يُفعَّل: الأسعار تُعدَّل من المديرة فقط في «الخدمات والأسعار» و«المنتجات»، والعمال يستعملونها كما هي.</p></div>
<div class="card"><h2>المديرة</h2><div class="row"><label>فرع المديرة<select name="director_branch"><option value="">—</option>{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if s.director_branch==b.id|string }}>{{ b.name }}</option>{% endfor %}</select></label></div></div>
<div class="card"><h2>العمال والرواتب</h2>
<p><b>طريقة الحضور:</b>
<label style="margin-inline-end:14px"><input type="radio" name="attendance_mode" value="absences" {{ 'checked' if (s.attendance_mode or 'absences')=='absences' }}> العامل حاضر تلقائيًا، نسجّل الغياب فقط (مستحسن)</label>
<label><input type="radio" name="attendance_mode" value="presence" {{ 'checked' if s.attendance_mode=='presence' }}> نسجّل الحضور كل يوم</label></p>
<p><b>أيام الراحة الأسبوعية:</b> {% set dn = ['الإثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت','الأحد'] %}
{% for i in range(7) %}<label style="margin-inline-end:10px"><input type="checkbox" name="weekly_off" value="{{ i }}" {{ 'checked' if i|string in (s.weekly_off or '').split(',') }}> {{ dn[i] }}</label>{% endfor %}</p>
<div class="row">
<label>عدد أيام العمل في الشهر (لأصحاب الراتب الشهري)<input name="work_days" value="{{ s.work_days }}" style="width:80px"></label></div>
<p><b>أيام تُدفع رغم عدم الحضور:</b> {% for k in ('justified','sick','leave','off') %}<label style="margin-inline-end:12px"><input type="checkbox" name="paid_statuses" value="{{ k }}" {{ 'checked' if k in (s.paid_statuses or '').split(',') }}> {{ ATT_STATUS[k] }}</label>{% endfor %}</p>
<p class="mut">أصحاب الأجرة اليومية: الأجرة الشهرية = (أيام الحضور + نصف الأيام × 0.5 + الأيام المدفوعة أعلاه) × أجرة اليوم.</p>
<p><label><input type="checkbox" name="deduct_absence" value="1" {{ 'checked' if s.deduct_absence=='1' }}> أصحاب الراتب الشهري: خصم الغياب غير المبرر ونصف الأيام (الراتب ÷ أيام العمل × أيام الغياب)</label></p></div>
<button class="btn gold">حفظ الإعدادات</button></form>
<div class="card" id="images" style="margin-top:16px"><h2>الختم وإمضاء المديرة (للشهادات)</h2>
<form method="post" action="{{ url_for('settings_images') }}" enctype="multipart/form-data">
<div class="grid">
<div><b>الختم</b><div style="height:110px;margin:8px 0">{% if s.stamp_img %}<img src="{{ s.stamp_img }}" style="max-height:110px">{% else %}<span class="mut">لا يوجد</span>{% endif %}</div>
<input type="file" name="stamp_img" accept="image/png,image/jpeg">{% if s.stamp_img %}<label><input type="checkbox" name="del_stamp_img" value="1"> حذف</label>{% endif %}</div>
<div><b>الإمضاء</b><div style="height:110px;margin:8px 0">{% if s.signature_img %}<img src="{{ s.signature_img }}" style="max-height:110px">{% else %}<span class="mut">لا يوجد</span>{% endif %}</div>
<input type="file" name="signature_img" accept="image/png,image/jpeg">{% if s.signature_img %}<label><input type="checkbox" name="del_signature_img" value="1"> حذف</label>{% endif %}</div></div>
<p class="mut">الأفضل صورة PNG بخلفية شفافة. تصل تلقائيًا إلى حاسوب سكيكدة.</p>
<button class="btn">حفظ الصور</button></form></div>{% endblock %}"""

TEMPLATES["sms.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}رسائل SMS</h1>
<p class="mut">لا تُرسل أي رسالة تلقائيًا. كل رسالة تخرج لأنك اخترتِها.</p>
<div class="row" style="margin-bottom:12px"><a class="btn gold" href="{{ url_for('sms_campaign') }}">✉ إرسال رسالة</a>
<a class="btn light" href="{{ url_for('sms_campaign', kind='tomorrow') }}">تذكير مواعيد الغد</a>
<a class="btn light" href="{{ url_for('sms_campaign', kind='today') }}">تذكير مواعيد اليوم</a>
<a class="btn light" href="{{ url_for('sms_campaign', kind='birthday') }}">تهنئة أعياد ميلاد اليوم</a></div>
{% if not enabled %}<div class="flash err">بوابة الإرسال غير مفعّلة. فعّليها من <a href="{{ url_for('settings') }}">الإعدادات</a>.</div>{% endif %}
{% if queued %}<div class="card" style="border-color:#c99a5b"><form method="post" class="row" onsubmit="return confirm('إيقاف كل الرسائل التي لم تُرسل بعد؟')">
<input type="hidden" name="action" value="stop"><b>{{ queued }} رسالة في انتظار الإرسال (تخرج تباعًا من الهاتف)</b><button class="btn red sm">إيقافها كلها</button></form></div>{% endif %}
<div class="card"><h2>رسالة تجريبية</h2><form method="post" class="row"><input type="hidden" name="action" value="test">
<label>رقم الهاتف<input name="phone" placeholder="05xxxxxxxx" required></label><button class="btn">إرسال</button></form></div>
<div class="card"><h2>سجل الرسائل</h2><table><tr><th>الوقت</th><th>الزبون</th><th>الهاتف</th><th>الرسالة</th><th>الحالة</th></tr>
{% for l in log %}<tr><td>{{ l.created_at[:16] }}</td><td>{{ l.client or '' }}</td><td dir="ltr">{{ l.phone }}</td><td>{{ l.message }}</td>
<td>{% if l.status=='sent' %}<span class="tag">أُرسلت</span>{% elif l.status=='queued' %}<span class="tag amber">في الانتظار</span>
{% else %}{% if l.status=='stopped' %}<span class="tag">أُوقفت</span>{% else %}<span class="tag red" title="{{ l.response }}">فشل</span><div class="mut" style="font-size:13px">{{ (l.response or '')[:120] }}</div>{% endif %}
<form method="post" style="display:inline"><input type="hidden" name="action" value="retry"><input type="hidden" name="lid" value="{{ l.id }}"><button class="btn light sm">إعادة</button></form>{% endif %}</td></tr>
{% else %}<tr><td colspan="5" class="mut">لا شيء بعد</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["staff.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}العمال{% if br %} — {{ branch_name(br) }}{% endif %}</h1>
<div class="row" style="margin-bottom:14px">
<a class="btn" href="{{ url_for('attendance', branch=br) }}">ورقة الحضور اليومية</a>
<a class="btn light" href="{{ url_for('staff_report', branch=br) }}">التقرير الشهري والأجور</a></div>
{% if due %}<div class="card" style="border-color:#c99a5b"><h2>أجور مستحقة ({{ due|length }})</h2><table><tr><th>العامل</th><th>الفترة</th><th>يوم الأجرة</th><th></th></tr>
{% for d in due %}<tr><td>{{ d.e.name }}</td><td>{{ d.d1 }} ← {{ d.d2 }}</td><td>{% if d.late %}<span class="tag red">{{ d.due }} — حان</span>{% else %}<span class="tag amber">{{ d.due }}</span>{% endif %}</td>
<td><a class="btn gold sm" href="{{ url_for('payslip', eid=d.e.id, month=d.mm) }}">الكشف والدفع</a></td></tr>{% endfor %}</table></div>{% endif %}
{% if cu.role=='admin' %}<div class="card"><h2>{{ 'تعديل بيانات عامل' if edit else 'إضافة عامل' }}</h2>
<form method="post" class="row">{% if edit %}<input type="hidden" name="id" value="{{ edit.id }}">{% endif %}
<h2 style="width:100%;margin:4px 0 0;font-size:15px">المعلومات الشخصية</h2>
<label>الاسم واللقب<input name="name" value="{{ edit.name if edit else '' }}" required></label>
<label>رقم الهاتف<input name="phone" value="{{ edit.phone or '' if edit else '' }}" placeholder="05xxxxxxxx"></label>
<label>تاريخ الميلاد<input type="date" name="birth_date" value="{{ edit.birth_date or '' if edit else '' }}"></label>
<label>مكان الميلاد<input name="birth_place" value="{{ edit.birth_place or '' if edit else '' }}"></label>
<label>العنوان<input name="address" value="{{ edit.address or '' if edit else '' }}" style="width:240px"></label>
<label>رقم بطاقة التعريف<input name="id_card" value="{{ edit.id_card or '' if edit else '' }}"></label>
<label>الحالة العائلية<select name="marital_status">{% for v in ('','أعزب / عزباء','متزوج(ة)','مطلق(ة)','أرمل(ة)') %}<option value="{{ v }}" {{ 'selected' if edit and edit.marital_status==v }}>{{ v or '—' }}</option>{% endfor %}</select></label>
<label>عدد الأولاد<input name="children" value="{{ edit.children or '' if edit else '' }}" style="width:70px"></label>
<label>زمرة الدم<input name="blood_type" value="{{ edit.blood_type or '' if edit else '' }}" style="width:70px"></label>
<label>شخص يُتصل به عند الطوارئ<input name="emergency_contact" value="{{ edit.emergency_contact or '' if edit else '' }}" placeholder="الاسم والهاتف"></label>
<h2 style="width:100%;margin:10px 0 0;font-size:15px">الضمان الاجتماعي</h2>
<label>مؤمَّن في الضمان الاجتماعي؟<select name="social_security" onchange="document.getElementById('ssn').style.display=this.value=='1'?'':'none'">
<option value="0">لا</option><option value="1" {{ 'selected' if edit and edit.social_security }}>نعم</option></select></label>
<label id="ssn" style="{{ '' if edit and edit.social_security else 'display:none' }}">رقم الضمان الاجتماعي<input name="ss_number" value="{{ edit.ss_number or '' if edit else '' }}"></label>
<h2 style="width:100%;margin:10px 0 0;font-size:15px">العمل والأجر</h2>
<label>الفرع<select name="branch_id">{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if (edit.branch_id if edit else form_branch)==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>
<label>الوظيفة / الغرفة<select name="post_id" id="postsel"><option value="" data-b="">—</option>
{% for p in posts %}<option value="{{ p.id }}" data-b="{{ p.branch_id }}" {{ 'selected' if edit and edit.post_id==p.id }}>{{ p.name }}</option>{% endfor %}</select></label>
<script>(function(){var b=document.querySelector('select[name=branch_id]'),p=document.getElementById('postsel');
function f(){[].forEach.call(p.options,function(o){o.hidden=o.dataset.b&&o.dataset.b!=b.value;if(o.hidden&&o.selected)p.value=''})}
b.addEventListener('change',f);f()})()</script>
<label>تاريخ بداية العمل<input type="date" name="hire_date" value="{{ edit.hire_date or '' if edit else '' }}"></label>
<label>يوم استلام الأجرة (1-28)<input name="pay_day" value="{{ edit.pay_day or '' if edit else '' }}" placeholder="يوم بداية العمل" style="width:80px"></label>
<label>طريقة الأجر<select name="pay_type" onchange="document.getElementById('dw').style.display=this.value=='daily'?'':'none';document.getElementById('ms').style.display=this.value=='monthly'?'':'none'">
{% for k,v in PAY_TYPES.items() %}<option value="{{ k }}" {{ 'selected' if edit and (edit.pay_type or 'daily')==k }}>{{ v }}</option>{% endfor %}</select></label>
<label id="dw" style="{{ 'display:none' if edit and edit.pay_type=='monthly' }}">أجرة اليوم ({{ cur }})<input name="daily_wage" value="{{ '%g'|format(edit.daily_wage or 0) if edit else '' }}" style="width:100px"></label>
<label id="ms" style="{{ '' if edit and edit.pay_type=='monthly' else 'display:none' }}">الراتب الشهري ({{ cur }})<input name="base_salary" value="{{ '%g'|format(edit.base_salary) if edit else '' }}" style="width:110px"></label>
<label>ملاحظات<input name="notes" value="{{ edit.notes or '' if edit else '' }}" style="width:240px"></label>
{% if edit %}<label>الحالة<select name="active"><option value="1">يعمل</option><option value="0" {{ 'selected' if not edit.active }}>توقف عن العمل</option></select></label>{% endif %}
<button class="btn">حفظ</button>{% if edit %}<a class="btn light" href="{{ url_for('staff') }}">إلغاء</a>{% endif %}</form></div>{% endif %}
<div class="card"><table><tr><th>العامل</th>{% if not br %}<th>الفرع</th>{% endif %}<th>الوظيفة</th><th>الهاتف</th><th>السن</th><th>الضمان الاجتماعي</th><th>بداية العمل</th>{% if cu.role=='admin' %}<th>الأجر</th><th>يوم الأجرة / القادمة</th>{% endif %}<th>اليوم</th><th></th></tr>
{% for e in rows %}<tr class="{{ 'cx' if not e.active }}"><td><a href="{{ url_for('employee_view', eid=e.id) }}">{{ e.name }}</a></td>{% if not br %}<td>{{ e.branch }}</td>{% endif %}
<td>{{ e.post or '' }}</td><td>{{ e.phone or '' }}</td><td>{{ e.birth_date|age }}</td><td>{% if e.social_security %}<span class="tag">نعم</span>{% else %}<span class="tag gray">لا</span>{% endif %}</td><td>{{ e.hire_date or '' }}</td>{% if cu.role=='admin' %}<td>{% if (e.pay_type or 'daily')=='daily' %}{{ e.daily_wage|money }} <span class="mut">/ يوم</span>{% else %}{{ e.base_salary|money }} <span class="mut">/ شهر</span>{% endif %}</td>
<td>{% if e.active %}يوم {{ pay_info[e.id][0] }} · <span class="mut">{{ pay_info[e.id][1] }}</span>{% else %}<span class="tag gray">غادر {{ e.end_date or '' }}</span>{% endif %}</td>{% endif %}
<td>{% if e.today_status %}<span class="tag {{ 'red' if e.today_status=='absent' else 'amber' if e.today_status not in ('present',) else '' }}">{{ ATT_STATUS[e.today_status] }}</span>{% else %}<span class="mut">لم يُسجَّل</span>{% endif %}</td>
<td><a class="btn light sm" href="{{ url_for('employee_view', eid=e.id) }}">الملف</a>{% if cu.role=='admin' %} <a class="btn light sm" href="?edit={{ e.id }}">تعديل</a>{% endif %}</td></tr>
{% else %}<tr><td colspan="8" class="mut">لا يوجد عمال بعد</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["attendance.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}ورقة الحضور — {{ branch_name(br) }}</h1>
<div class="card noprint"><form class="row">
<label>اليوم<input type="date" name="date" value="{{ d }}"></label>
{% if cu.role=='admin' %}<label>الفرع<select name="branch">{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>{% endif %}
<button class="btn light">عرض</button></form></div>
<div class="card"><form method="post"><input type="hidden" name="date" value="{{ d }}"><input type="hidden" name="branch" value="{{ br }}">
{% if is_off %}<div class="flash err noprint">هذا يوم راحة: لا يُخصم شيء. إذا عمل أحد اليوم سجّله «حاضر» فيُضاف له يوم.</div>{% endif %}
<div class="row noprint" style="margin-bottom:10px">{% if not auto %}<button type="button" class="btn light sm" onclick="document.querySelectorAll('select.st').forEach(s=>{if(!s.value)s.value='present'})">تحديد غير المسجَّلين «حاضر»</button>{% endif %}
<button type="button" class="btn light sm" onclick="window.print()">طباعة</button></div>
{% if auto %}<p class="mut noprint">كل العمال حاضرون تلقائيًا ويأخذون أجرتهم كاملة. سجّل فقط من غاب: «غياب يوم» يُخصم يومًا، و«غياب نصف يوم» يُخصم نصف يوم. تُحسب الأجرة تلقائيًا.</p>
{% else %}<p class="mut noprint">«نصف يوم» يُحسب نصف أجرة اليوم. الحاضر والمتأخر يومٌ كامل.</p>{% endif %}
<table><tr><th>العامل</th><th>الحالة</th><th>ساعة الدخول</th><th>ساعة الخروج</th><th>ملاحظة</th></tr>
{% for e in emps %}{% set a = att.get(e.id) %}<tr><td>{{ e.name }}{% if e.post %}<div class="mut">{{ e.post }}</div>{% endif %}</td>
<td>{% if auto %}<span class="noprint"><button type="button" class="btn red sm" onclick="this.closest('td').querySelector('select').value='absent'">غياب يوم</button>
<button type="button" class="btn sm" style="background:#9a6200" onclick="this.closest('td').querySelector('select').value='half'">نصف يوم</button>
<button type="button" class="btn light sm" onclick="this.closest('td').querySelector('select').value=''">حاضر</button></span>{% endif %}
<select name="st_{{ e.id }}" class="st"><option value="">{{ '✓ حاضر (تلقائي)' if auto else '— لم يُسجَّل —' }}</option>{% for k,v in ATT_STATUS.items() %}<option value="{{ k }}" {{ 'selected' if a and a.status==k }}>{{ v }}</option>{% endfor %}</select></td>
<td><input type="time" name="in_{{ e.id }}" value="{{ a.check_in or '' if a else '' }}"></td>
<td><input type="time" name="out_{{ e.id }}" value="{{ a.check_out or '' if a else '' }}"></td>
<td><input name="note_{{ e.id }}" value="{{ a.note or '' if a else '' }}" placeholder="سبب الغياب..."></td></tr>
{% else %}<tr><td colspan="5" class="mut">لا يوجد عمال في هذا الفرع. {% if cu.role=='admin' %}<a href="{{ url_for('staff') }}">أضف عمالًا</a>{% endif %}</td></tr>{% endfor %}</table>
{% if emps %}<p><button class="btn">حفظ الحضور</button></p>{% endif %}</form></div>{% endblock %}"""

TEMPLATES["employee.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}{{ e.name }}</h1>
<div class="card"><h2>معلومات العامل {% if cu.role=='admin' %}<a class="btn light sm noprint" href="{{ url_for('staff', edit=e.id) }}">تعديل</a>{% endif %}</h2>
<table><tr><td class="mut">الهاتف</td><td>{{ e.phone or '-' }}</td><td class="mut">الفرع / الوظيفة</td><td>{{ e.branch }}{% if e.post %} — <b>{{ e.post }}</b>{% endif %}</td></tr>
<tr><td class="mut">تاريخ الميلاد</td><td>{{ e.birth_date or '-' }}{% if e.birth_date %} ({{ e.birth_date|age }} سنة){% endif %}</td><td class="mut">مكان الميلاد</td><td>{{ e.birth_place or '-' }}</td></tr>
<tr><td class="mut">العنوان</td><td>{{ e.address or '-' }}</td><td class="mut">بطاقة التعريف</td><td>{{ e.id_card or '-' }}</td></tr>
<tr><td class="mut">الحالة العائلية</td><td>{{ e.marital_status or '-' }}{% if e.children %} — {{ e.children }} أولاد{% endif %}</td><td class="mut">زمرة الدم</td><td>{{ e.blood_type or '-' }}</td></tr>
<tr><td class="mut">الضمان الاجتماعي</td><td>{% if e.social_security %}<span class="tag">مؤمَّن</span> {{ e.ss_number or '' }}{% else %}<span class="tag gray">غير مؤمَّن</span>{% endif %}</td><td class="mut">عند الطوارئ</td><td>{{ e.emergency_contact or '-' }}</td></tr>
<tr><td class="mut">بداية العمل</td><td>{{ e.hire_date or '-' }}</td><td class="mut">الأجر</td><td>{% if cu.role=='admin' %}{% if (e.pay_type or 'daily')=='daily' %}{{ e.daily_wage|money }} {{ cur }} لليوم{% else %}{{ e.base_salary|money }} {{ cur }} شهريًا{% endif %}{% endif %}</td></tr>
{% if e.notes %}<tr><td class="mut">ملاحظات</td><td colspan="3">{{ e.notes }}</td></tr>{% endif %}</table>
<p>{% if s %}فترة الأجرة: <b>{{ s.d1 }}</b> ← <b>{{ s.d2 }}</b> · يوم الأجرة: <b>{{ s.due }}</b>{% if s.paid %} <span class="tag">دُفعت</span>{% endif %}{% endif %}
{% if e.end_date %} · <span class="tag gray">غادر العمل يوم {{ e.end_date }}{% if e.end_reason %} ({{ e.end_reason }}){% endif %}</span>{% endif %}</p>
<form class="row noprint" style="margin-top:12px"><label>الفترة التي تبدأ في شهر<input type="month" name="month" value="{{ mm }}"></label><button class="btn light">عرض</button>
{% if cu.role=='admin' %}<a class="btn red" href="{{ url_for('employee_leave', eid=e.id) }}">{{ 'مغادرة العمل نهائيًا' if e.active else 'تصفية الحساب' }}</a>{% endif %}
{% if cu.role=='admin' %}<a class="btn gold" href="{{ url_for('payslip', eid=e.id, month=mm) }}">كشف الأجرة الشهرية (طباعة)</a>{% endif %}</form></div>
{% if s %}<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">أيام العمل المحسوبة ({{ mm }})</div><div class="n">{{ '%g'|format(s.days) }}</div>
<div class="mut">{% if s.auto %}أيام العمل: {{ s.wdays }} − غياب: {{ '%g'|format(s.lost) }}{% if s.extra %} + عمل يوم الراحة: {{ '%g'|format(s.extra) }}{% endif %}{% else %}كامل: {{ s.cnt.present + s.cnt.late }} · نصف يوم: {{ s.cnt.half }}{% endif %}</div></div>
<div class="stat"><div class="l">الغيابات</div><div class="n">{{ s.cnt.absent }}{% if s.cnt.half %} <span style="font-size:15px">+ {{ s.cnt.half }} نصف يوم</span>{% endif %}</div><div class="mut">مبرر: {{ s.cnt.justified }} · مرضية: {{ s.cnt.sick }} · عطلة: {{ s.cnt.leave }}</div></div>
{% if cu.role=='admin' %}
<div class="stat"><div class="l">الأجرة المستحقة</div><div class="n">{{ s.gross|money }}</div><div class="mut">{% if s.ptype=='daily' %}{{ '%g'|format(s.days) }} يوم × {{ s.rate|money }}{% if s.ded %} (خُصم {{ s.ded|money }} للغياب){% endif %}{% else %}الراتب − خصم الغياب ({{ s.ded|money }}){% endif %}</div></div>
<div class="stat"><div class="l">المنح / التسبيقات</div><div class="n" style="font-size:18px"><bdi dir="ltr">+{{ s.plus|money }}</bdi> / <bdi dir="ltr">−{{ s.advance|money }}</bdi></div><div class="mut">{{ s.advances|length }} تسبيق يُقتطع هذا الشهر</div></div>
<div class="stat"><div class="l">الصافي للدفع</div><div class="n">{{ s.net|money }} {{ cur }}</div></div>{% endif %}
</div>{% endif %}
{% if cu.role=='admin' %}<div class="card noprint"><h2>تسجيل تسبيق أو منحة</h2>
<form method="post" class="row"><label>النوع<select name="kind" id="gk" onchange="document.getElementById('dmw').style.display=this.value=='advance'?'':'none'">
{% for k,v in GRANT_KINDS.items() %}<option value="{{ k }}" {{ 'selected' if k=='advance' }}>{{ v }}</option>{% endfor %}</select></label>
<label>المبلغ ({{ cur }})<input name="amount" required style="width:110px"></label>
<label>تاريخ الأخذ<input type="date" name="day" value="{{ today }}"></label>
<label id="dmw">يُقتطع من أجرة شهر<input type="month" name="deduct_month" value="{{ today[:7] }}"></label>
<label>ملاحظة<input name="note"></label><button class="btn">تسجيل</button></form>
<p class="mut">التسبيق يُقتطع تلقائيًا من أجرة الشهر المحدد ويظهر بتاريخه في كشف الأجرة المطبوع.</p></div>{% endif %}
<div class="card"><h2>التسبيقات والمنح</h2><table><tr><th>التاريخ</th><th>النوع</th><th>المبلغ</th><th>يُقتطع من شهر</th><th>ملاحظة</th>{% if cu.role=='admin' %}<th class="noprint"></th>{% endif %}</tr>
{% for g in grants %}<tr><td>{{ g.day }}</td><td><span class="tag {{ 'red' if g.kind=='advance' else '' }}">{{ GRANT_KINDS[g.kind] }}</span></td><td>{{ g.amount|money }}</td>
<td>{{ g.deduct_month if g.kind=='advance' else '' }}</td><td>{{ g.note or '' }}</td>
{% if cu.role=='admin' %}<td class="noprint"><form method="post" action="{{ url_for('grant_delete', gid=g.id) }}" onsubmit="return confirm('حذف؟')"><button class="btn red sm">حذف</button></form></td>{% endif %}</tr>
{% else %}<tr><td colspan="6" class="mut">لا شيء</td></tr>{% endfor %}</table></div>
<div class="card"><h2>سجل الحضور خلال الشهر</h2><table><tr><th>اليوم</th><th>الحالة</th><th>الدخول</th><th>الخروج</th><th>ملاحظة</th></tr>
{% for a in att %}<tr><td>{{ a.day }}</td><td><span class="tag {{ 'red' if a.status=='absent' else '' if a.status=='present' else 'amber' }}">{{ ATT_STATUS[a.status] }}</span></td>
<td>{{ a.check_in or '' }}</td><td>{{ a.check_out or '' }}</td><td>{{ a.note or '' }}</td></tr>
{% else %}<tr><td colspan="5" class="mut">لا يوجد تسجيل</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["payslip_body.html"] = r"""<div class="card slip" style="max-width:760px;margin:0 auto 18px;page-break-after:always">
<div style="display:flex;align-items:center;gap:14px;border-bottom:2px solid #e4ab74;padding-bottom:10px;margin-bottom:10px">
<img src="{{ url_for('static', filename='logo_full.jpg') }}" style="width:76px;border-radius:8px">
<div><h2 style="margin:0">{{ center }}</h2><div class="mut">{{ s.e.branch }}</div></div>
<div style="margin-inline-start:auto;text-align:left"><b>كشف الأجرة الشهرية</b><div>{{ s.d1 }} ← {{ s.d2 }}</div><div class="mut">يوم الأجرة: {{ s.due }}</div></div></div>
<table><tr><td>العامل: <b>{{ s.e.name }}</b>{% if s.e.post %} — {{ s.e.post }}{% endif %}</td><td>الضمان الاجتماعي: {{ s.e.ss_number if s.e.social_security and s.e.ss_number else ('مؤمَّن' if s.e.social_security else 'غير مؤمَّن') }}</td><td>طريقة الأجر: {{ PAY_TYPES[s.ptype] }}</td></tr></table>
<h2 style="margin-top:14px">الحضور</h2>
{% if s.auto %}<table><tr><th>أيام العمل في الشهر</th><th>غياب يوم كامل</th><th>غياب نصف يوم</th><th>غياب مبرر/مرضية/عطلة</th><th>عمل يوم الراحة</th><th>أيام محسوبة</th></tr>
<tr><td>{{ s.wdays }}</td><td>{{ s.cnt.absent }}</td><td>{{ s.cnt.half }}</td><td>{{ s.cnt.justified + s.cnt.sick + s.cnt.leave }}</td><td>{{ '%g'|format(s.extra) }}</td><td><b>{{ '%g'|format(s.days) }}</b></td></tr></table>
{% else %}<table><tr><th>حاضر</th><th>متأخر</th><th>نصف يوم</th><th>غائب</th><th>غياب مبرر</th><th>مرضية</th><th>عطلة</th><th>أيام محسوبة</th></tr>
<tr><td>{{ s.cnt.present }}</td><td>{{ s.cnt.late }}</td><td>{{ s.cnt.half }}</td><td>{{ s.cnt.absent }}</td><td>{{ s.cnt.justified }}</td><td>{{ s.cnt.sick }}</td><td>{{ s.cnt.leave }}</td><td><b>{{ '%g'|format(s.days) }}</b></td></tr></table>{% endif %}
<h2 style="margin-top:14px">الحساب</h2>
<table>
{% if s.ptype=='daily' %}<tr><td>الأجرة المستحقة: {{ '%g'|format(s.days) }} يوم × {{ s.rate|money }}</td><td class="right">{{ s.gross|money }}</td></tr>
{% else %}<tr><td>الراتب الشهري</td><td class="right">{{ s.e.base_salary|money }}</td></tr>
{% if s.ded %}<tr><td>خصم الغياب</td><td class="right"><bdi dir="ltr">−{{ s.ded|money }}</bdi></td></tr>{% endif %}{% endif %}
{% for g in s.grants %}<tr><td>{{ GRANT_KINDS[g.kind] }} ({{ g.day }}){% if g.note %} — {{ g.note }}{% endif %}</td><td class="right"><bdi dir="ltr">+{{ g.amount|money }}</bdi></td></tr>{% endfor %}
{% for g in s.advances %}<tr><td>تسبيق مأخوذ يوم {{ g.day }}{% if g.note %} — {{ g.note }}{% endif %}</td><td class="right" style="color:#b3261e"><bdi dir="ltr">−{{ g.amount|money }}</bdi></td></tr>{% endfor %}
<tr style="background:#efe2cf"><td><b>الصافي للدفع</b></td><td class="right"><b style="font-size:18px">{{ s.net|money }} {{ cur }}</b></td></tr></table>
{% if s.advances %}<p class="mut">مجموع التسبيقات المقتطعة هذا الشهر: {{ s.advance|money }} {{ cur }} ({{ s.advances|length }})</p>{% endif %}
<div style="display:flex;justify-content:space-between;margin-top:34px"><div>إمضاء المسؤول</div><div>إمضاء العامل</div></div>
<div class="mut" style="margin-top:8px">طُبع في {{ now }}</div></div>"""

TEMPLATES["payslip.html"] = r"""{% extends "base.html" %}{% block body %}
<div class="row noprint" style="margin-bottom:12px"><button class="btn gold" onclick="window.print()">طباعة الكشف</button>
{% if s.paid %}<span class="tag">دُفعت يوم {{ s.paid.day }}: {{ s.paid.amount|money }}</span>{% else %}<form method="post" action="{{ url_for('salary_paid', eid=s.e.id) }}" class="row" onsubmit="return confirm('تسجيل دفع الأجرة كمصروف؟')"><input type="hidden" name="month" value="{{ mm }}">
<input name="amount" value="{{ '%g'|format(s.net) }}" style="width:100px"><button class="btn">تسجيل دفع الأجرة في المصاريف</button></form>{% endif %}
<a class="btn light" href="{{ url_for('employee_view', eid=s.e.id, month=mm) }}">رجوع</a></div>
{% include "payslip_body.html" %}{% endblock %}"""

TEMPLATES["payslips_all.html"] = r"""{% extends "base.html" %}{% block body %}
<div class="row noprint" style="margin-bottom:12px"><button class="btn gold" onclick="window.print()">طباعة كل الكشوف ({{ rows|length }})</button>
<a class="btn light" href="{{ url_for('staff_report', month=mm) }}">رجوع</a></div>
{% for s in rows %}{% include "payslip_body.html" %}{% else %}<div class="card">لا يوجد عمال</div>{% endfor %}{% endblock %}"""

TEMPLATES["staff_report.html"] = r"""{% extends "base.html" %}{% block body %}
<style>@media print{.printhead{display:block!important}}</style>
<h1 class="noprint">التقرير الشهري للعمال — {{ branch_name(br) }}</h1>
<div class="card noprint"><form class="row"><label>الشهر<input type="month" name="month" value="{{ mm }}"></label>
{% if cu.role=='admin' %}<label>الفرع<select name="branch"><option value="">كل الفروع</option>{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>{% endif %}
<button class="btn light">عرض</button><button type="button" class="btn gold" onclick="window.print()">طباعة التقرير</button>
{% if show_money %}<a class="btn light" href="{{ url_for('payslips_all', month=mm, branch=br or '') }}">طباعة كشوف الأجرة لكل العمال</a>{% endif %}</form></div>
<div class="card"><div class="printhead" style="display:none;text-align:center;margin-bottom:10px">
<img src="{{ url_for('static', filename='logo_full.jpg') }}" style="width:90px;border-radius:8px"><h2 style="margin:6px 0">{{ center }}</h2>
<div>تقرير الحضور والغيابات والمنح — {{ branch_name(br) }} — شهر {{ mm }}</div><div class="mut">{{ now }}</div></div>
<table><tr><th>العامل</th>{% if not br %}<th>الفرع</th>{% endif %}<th>الفترة</th><th>حضور</th><th>نصف يوم</th><th>تأخر</th><th>غياب</th><th>غياب مبرر</th><th>مرضية / عطلة</th><th>أيام محسوبة</th>
{% if show_money %}<th>الأجر</th><th>المستحق</th><th>المنح</th><th>التسبيقات</th><th>الصافي</th><th class="noprint"></th>{% endif %}</tr>
{% for r in rows %}<tr><td><a href="{{ url_for('employee_view', eid=r.e.id, month=mm) }}">{{ r.e.name }}</a>{% if r.e.post %}<div class="mut">{{ r.e.post }}</div>{% endif %}</td>{% if not br %}<td>{{ r.e.branch }}</td>{% endif %}<td class="mut">{{ r.d1[5:] }} ← {{ r.d2[5:] }}{% if r.e.end_date %}<div>غادر {{ r.e.end_date }}</div>{% endif %}</td>
<td>{{ r.cnt.present }}</td><td>{{ r.cnt.half }}</td><td>{{ r.cnt.late }}</td><td>{% if r.cnt.absent %}<span class="tag red">{{ r.cnt.absent }}</span>{% else %}0{% endif %}</td><td>{{ r.cnt.justified }}</td><td>{{ r.cnt.sick }} / {{ r.cnt.leave }}</td><td><b>{{ '%g'|format(r.days) }}</b></td>
{% if show_money %}<td>{% if r.ptype=='daily' %}{{ r.rate|money }}<span class="mut">/يوم</span>{% else %}{{ r.e.base_salary|money }}<span class="mut">/شهر</span>{% endif %}</td><td>{{ r.gross|money }}</td><td>{{ r.plus|money }}</td><td>{{ r.advance|money }}</td><td><b>{{ r.net|money }}</b></td>
<td class="noprint"><a class="btn light sm" href="{{ url_for('payslip', eid=r.e.id, month=mm) }}">الكشف</a></td>{% endif %}</tr>
{% else %}<tr><td colspan="13" class="mut">لا يوجد عمال</td></tr>{% endfor %}
{% if show_money and rows %}<tr style="background:#efe2cf"><td colspan="{{ 8 if br else 9 }}"><b>المجموع</b></td><td>{{ '%g'|format(tot.days) }}</td><td></td><td>{{ tot.gross|money }}</td><td>{{ tot.plus|money }}</td><td>{{ tot.adv|money }}</td><td><b>{{ tot.net|money }}</b></td><td class="noprint"></td></tr>{% endif %}
</table></div>{% endblock %}"""

TEMPLATES["plans.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}الحصص{% if br %} — {{ branch_name(br) }}{% endif %}</h1>
<div class="row" style="margin-bottom:14px"><a class="btn" href="{{ url_for('plan_new') }}">+ خطة حصص جديدة</a></div>
<div class="card"><form class="row"><label>بحث<input name="q" value="{{ s }}" placeholder="الزبون أو الهاتف أو الخطة"></label>
<label>الحالة<select name="status"><option value="all">الكل</option>{% for k,v in PLAN_STATUS.items() %}<option value="{{ k }}" {{ 'selected' if status==k }}>{{ v }}</option>{% endfor %}</select></label>
<button class="btn light">عرض</button></form></div>
<div class="card"><table><tr><th>الزبون</th><th>الخطة</th>{% if not br %}<th>الفرع</th>{% endif %}<th>القسم</th><th>الحصص المنجزة</th><th>الحصة القادمة</th><th>السعر</th><th>المدفوع</th><th>الباقي</th><th>الحالة</th></tr>
{% for p in rows %}{% set total = p.total_price if p.price_mode=='total' else p.sum_price %}<tr>
<td><a href="{{ url_for('client_view', cid=p.client_id) }}">{{ p.client }}</a><div class="mut">{{ p.phone or '' }}</div></td>
<td><a href="{{ url_for('plan_view', pid=p.id) }}"><b>{{ p.title }}</b></a></td>{% if not br %}<td>{{ p.branch }}</td>{% endif %}<td>{{ DEPTS[p.dept] }}</td>
<td>{{ p.done }} / {{ p.n }}</td><td>{{ p.next_at or '-' }}</td><td>{{ total|money }}</td><td>{{ p.paid|money }}</td>
<td>{% if total - p.paid > 0 %}<span class="tag amber">{{ (total - p.paid)|money }}</span>{% else %}<span class="tag">خالص</span>{% endif %}</td>
<td>{{ PLAN_STATUS[p.status] }}</td></tr>
{% else %}<tr><td colspan="10" class="mut">لا توجد خطط</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["plan_new.html"] = r"""{% extends "base.html" %}{% from "macros.html" import client_picker, new_client_box with context %}{% block body %}
<h1>{{ page_icon() }}خطة حصص جديدة (موعد بعدة جلسات)</h1>
<div class="card"><form method="post">
<div class="row">{{ client_picker(sel_client, True) }}
{% if cu.role=='admin' %}<label>الفرع<select name="branch_id" onchange="location='?branch_id='+this.value">{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>{% else %}<input type="hidden" name="branch_id" value="{{ br }}">{% endif %}
{% if cu.role in ('admin','reception') %}<label>القسم<select name="dept">{% for k in DEPTS if k in depts %}<option value="{{ k }}" >{{ DEPTS[k] }}</option>{% endfor %}</select></label>{% endif %}
<label>الخدمة<select name="service_id" id="svc" onchange="fillPkg()" required><option value="">—</option>{% for s in services %}{% if not room or s.dept==room %}<option value="{{ s.id }}" data-n="{{ s.pkg_sessions or 1 }}" data-i="{{ s.pkg_interval or 0 }}" data-p="{{ s.price or 0 }}" data-t="{{ s.pkg_total or 0 }}" data-pay="{{ s.pkg_pay or 'session' }}" data-d="{{ s.dept }}">{{ s.name }}</option>{% endif %}{% endfor %}</select></label>
<label>الغرفة<select name="post_id"><option value="">—</option>{% for p in posts %}<option value="{{ p.id }}">{{ p.name }}</option>{% endfor %}</select></label>
<label>اسم الخطة<input name="title" placeholder="يُكتب تلقائيًا من الخدمة" style="width:240px"></label></div>
<h2 style="margin-top:16px">{{ ic('plans') }} الحصص والسعر</h2>
<div class="row">
<label>عدد الحصص<input name="n" id="n" type="number" min="1" max="100" value="1" style="width:80px" required oninput="dates()"></label>
<label>تاريخ الحصة الأولى<input type="date" name="first_date" id="d0" oninput="dates()" data-hijri></label>
<label>الساعة<input type="time" name="time" id="tm" value="09:00" oninput="dates()"></label>
<label>كل كم يوم حصة؟<input name="interval" id="iv" type="number" min="0" value="7" style="width:70px" oninput="dates()"></label></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr));margin:10px 0">
<div class="stat"><div class="l">سعر الباقة</div><div class="n" id="tot">—</div><div class="mut" id="each"></div></div>
<div class="stat"><div class="l">طريقة الدفع</div><div class="n" style="font-size:18px" id="paylbl">—</div><div class="mut">حسب نظام المركز (تحدده المديرة في الخدمة)</div></div></div>
{% if cu.role=='admin' %}<div class="row"><label>سعر آخر لهذه الزبونة ({{ cur }})<input name="total_price" placeholder="فارغ = سعر الباقة" style="width:150px"></label>
<label>طريقة الدفع<select name="pay_mode" id="pm"><option value="session">بالحصة</option><option value="full">الباقة كاملة مسبقًا</option></select></label></div>
{% else %}<details style="margin:6px 0"><summary class="btn light sm" style="list-style:none">طلب سعر آخر من المديرة</summary>
<div class="row" style="margin-top:6px"><label>السعر المطلوب للباقة كاملة<input name="want_price" type="number" min="0" step="any" style="width:130px"></label>
<label>السبب<input name="want_reason" style="width:220px"></label></div>
<p class="mut">تُسجَّل الخطة بالسعر العادي، وإذا وافقت المديرة يتغيّر السعر تلقائيًا.</p></details>{% endif %}
<h2 style="margin-top:12px">{{ ic('calendar') }} مواعيد الحصص <span class="mut" style="font-size:13px">(تُملأ تلقائيًا، ويمكنك تعديل أي تاريخ)</span></h2>
<table id="sess" style="max-width:520px"><tr><th>الحصة</th><th>التاريخ</th><th>الساعة</th></tr></table>
<label style="margin-top:8px">ملاحظة<input name="notes" style="width:300px"></label>
<p class="mut">إذا تركت التاريخ فارغًا، تُسجَّل الحصة بدون موعد. وعند انتهاء كل حصة، يحدد البرنامج تاريخ الحصة التالية تلقائيًا.</p>
<script>
var OFF={{ weekly_off|tojson }}, ADMIN={{ 'true' if cu.role=='admin' else 'false' }}, CUR='{{ cur }}';
function fmt(x){return Number(x).toLocaleString('fr-FR',{maximumFractionDigits:2})+' '+CUR}
function fillPkg(){var o=document.getElementById('svc').selectedOptions[0];if(!o||!o.value)return;
 document.getElementById('n').value=o.dataset.n||1;document.getElementById('iv').value=(+o.dataset.i||7);
 if(ADMIN&&document.getElementById('pm'))document.getElementById('pm').value=o.dataset.pay;
 if(!document.getElementById('d0').value){document.getElementById('d0').value='{{ now_hm()[:10] }}'}
 dates()}
function price(){var o=document.getElementById('svc').selectedOptions[0];if(!o||!o.value){return}
 var n=+document.getElementById('n').value||1,t=(+o.dataset.t>0&&n==(+o.dataset.n||1))?+o.dataset.t:(+o.dataset.p)*n;
 document.getElementById('tot').textContent=fmt(t);document.getElementById('each').textContent=n>1?('يعني '+fmt(Math.round(t/n*100)/100)+' للحصة'):'';
 var pay=ADMIN&&document.getElementById('pm')?document.getElementById('pm').value:o.dataset.pay;
 document.getElementById('paylbl').textContent=pay=='full'?'الباقة كاملة مسبقًا':'بالحصة'}
function dates(){price();var tb=document.getElementById('sess');tb.querySelectorAll('tr.s').forEach(r=>r.remove());
 var n=Math.min(+document.getElementById('n').value||1,100),d0=document.getElementById('d0').value,iv=+document.getElementById('iv').value||0,tm=document.getElementById('tm').value||'09:00';
 for(var i=0;i<n;i++){var v='';if(d0&&(i==0||iv>0)){var d=new Date(d0+'T12:00:00');d.setDate(d.getDate()+iv*i);
   for(var k=0;k<7&&OFF.indexOf((d.getDay()+6)%7)>-1;k++)d.setDate(d.getDate()+1);v=d.toISOString().slice(0,10)}
  var r=document.createElement('tr');r.className='s';r.innerHTML='<td><b>'+(i+1)+'</b></td><td><input type="date" name="sd" value="'+v+'" data-hijri></td><td><input type="time" name="st" value="'+tm+'"></td>';tb.appendChild(r)}}
if(document.getElementById('pm'))document.getElementById('pm').onchange=price;
dates();
</script>
<button class="btn">إنشاء الخطة</button></form></div>
{{ new_client_box(request.path) }}{% endblock %}"""

TEMPLATES["plan_view.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}{{ p.title }}</h1>
<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">الزبون</div><div class="n" style="font-size:18px"><a href="{{ url_for('client_view', cid=p.client_id) }}">{{ p.client }}</a></div><div class="mut"><span dir="ltr">{{ p.phone or '' }}</span> · {{ p.branch }} · {{ VISIT_TARGETS.get(p.dept, DEPTS[p.dept]) }}{% if p.room %} · {{ p.room }}{% endif %}</div></div>
<div class="stat"><div class="l">الحصص المنجزة</div><div class="n">{{ st.done }} / {{ st.n }}</div><div class="mut">{{ PLAN_STATUS[p.status] }}</div></div>
<div class="stat"><div class="l">سعر الخطة</div><div class="n">{{ st.total|money }}</div><div class="mut">{{ 'سعر إجمالي' if p.price_mode=='total' else 'مجموع أسعار الحصص' }}{% if p.price_mode=='total' and (st.sum_price - st.total)|abs > 0.01 %} · <span style="color:#b3261e">مجموع الحصص {{ st.sum_price|money }}</span>{% endif %}</div></div>
<div class="stat"><div class="l">المدفوع / الباقي</div><div class="n" style="font-size:20px">{{ st.paid|money }} / <span style="color:{{ '#9a6200' if st.remaining>0 else 'inherit' }}">{{ st.remaining|money }}</span></div><div class="mut">{{ st.paid_n }} حصة مدفوعة من {{ st.n }}</div></div>
<div class="stat"><div class="l">التسبيق المتبقّي</div><div class="n" style="color:#2a6153">{{ st.credit|money }}</div><div class="mut">مجموع التسبيقات {{ st.adv|money }} — يُخصم تلقائيًا عند وصول الزبون</div></div></div>

<form method="post"><button name="action" value="save" style="display:none" aria-hidden="true"></button>
<div class="card"><h2>الحصص</h2>
<table><tr><th class="noprint"><input type="checkbox" onclick="document.querySelectorAll('.sel').forEach(c=>{if(!c.disabled)c.checked=this.checked})"></th><th>الحصة</th><th>التاريخ</th><th>الساعة</th><th>الغرفة</th><th>الحالة</th><th>سعر الحصة</th><th>الدفع</th><th class="noprint"></th></tr>
{% for x in sessions %}{% set k = x.id|string %}<tr>
<td class="noprint"><input type="checkbox" class="sel" name="sel" value="{{ x.id }}" {{ 'disabled' if x.paid }} data-p="{{ x.price or 0 }}" onchange="calc()"></td>
<td><b>{{ x.session_no }}</b></td>
<td><input type="date" name="d_{{ k }}" value="{{ (x.start_at or '')[:10] }}" data-hijri></td>
<td><input type="time" name="t_{{ k }}" value="{{ (x.start_at or '')[11:16] }}" style="width:105px"></td>
<td><select name="r_{{ k }}"><option value="">—</option>{% for r in posts %}<option value="{{ r.id }}" {{ 'selected' if x.post_id==r.id }}>{{ r.name }}</option>{% endfor %}</select></td>
<td><select name="s_{{ k }}">{% for kk,v in APPT_STATUS.items() %}<option value="{{ kk }}" {{ 'selected' if x.status==kk }}>{{ v }}</option>{% endfor %}</select></td>
<td>{% if x.paid %}{{ x.price|money }}<input type="hidden" name="p_{{ k }}" value="{{ x.price }}">{% else %}<input name="p_{{ k }}" {% if locked %}readonly title="السعر تحدده المديرة"{% endif %} value="{{ '%g'|format(x.price or 0) }}" style="width:90px">{% endif %}</td>
<td>{% if x.paid %}<span class="tag">مدفوعة</span> {% if x.credit_used %}<span class="mut">من التسبيق</span>{% elif x.payment_id %}<a class="mut" href="{{ url_for('receipt', pid=x.payment_id) }}">وصل {{ x.payment_id|rid }}</a>{% endif %}{% elif x.pending_charge %}<span class="tag amber">عند الاستقبال</span>{% else %}<span class="tag red">غير مدفوعة</span>{% endif %}</td>
<td class="noprint">{% if not x.paid %}<button class="btn red sm" formaction="{{ url_for('session_delete', aid=x.id) }}" onclick="return confirm('حذف الحصة {{ x.session_no }}؟')">حذف</button>{% endif %}</td></tr>
{% else %}<tr><td colspan="9" class="mut">لا توجد حصص</td></tr>{% endfor %}</table>
<div class="row noprint" style="margin-top:12px"><button class="btn" name="action" value="save">حفظ التعديلات (التواريخ، الحالات، الأسعار)</button></div></div>

<div class="card noprint"><h2>الدفع</h2>
<p class="mut">حدد الحصص التي يدفعها الزبون الآن (واحدة، عدة حصص، أو كلها) ثم سجّل الدفع. المبلغ يذهب إلى صندوق الفرع والصندوق المركزي.</p>
<div class="row">
<label>المحدد: <b id="selsum">0.00</b> {{ cur }}</label>
{% if can_collect %}
<label {{ 'hidden' if locked }}>المبلغ المستلم<input name="amount" id="payamt" style="width:110px" placeholder="تلقائي"></label>
<label>الدفع<select name="method">{% for kk,v in METHODS.items() %}<option value="{{ kk }}">{{ v }}</option>{% endfor %}</select></label>
<button class="btn gold" name="action" value="pay">تسجيل دفع الحصص المحددة</button>{% endif %}
{% if st.credit > 0 %}<button class="btn" name="action" value="pay_credit">دفع المحدد من التسبيق</button>{% endif %}
<button class="btn light" name="action" value="send">إرسال المحدد للاستقبال للتحصيل</button></div></div>
</form>
{% if can_collect %}<div class="card noprint"><h2>تسبيق على الحصص</h2>
<p class="mut">يدفع الزبون مبلغًا مسبقًا، ويُخصم منه ثمن كل حصة عند حضورها.</p>
<form method="post" class="row"><input type="hidden" name="action" value="advance">
<label>المبلغ ({{ cur }})<input name="amount" type="number" min="0" step="any" required style="width:120px"></label>
<label>طريقة الدفع<select name="method">{% for kk,v in METHODS.items() %}<option value="{{ kk }}">{{ v }}</option>{% endfor %}</select></label>
<button class="btn gold">تسجيل التسبيق وطباعة الوصل</button></form>
{% if st.advances %}<table style="margin-top:8px"><tr><th>الوصل</th><th>التاريخ</th><th>المبلغ</th></tr>{% for v in st.advances %}<tr><td><a href="{{ url_for('receipt', pid=v.id) }}">{{ v.id|rid }}</a></td><td>{{ v.created_at[:16] }}</td><td>{{ v.amount|money }}</td></tr>{% endfor %}</table>{% endif %}</div>{% endif %}

<div class="grid noprint">
<div class="card"><h2>إضافة حصص</h2><form method="post" class="row"><input type="hidden" name="action" value="add">
<label>العدد<input name="count" type="number" min="1" value="1" style="width:70px"></label>
<label>سعر الحصة<input name="price" {% if locked %}readonly title="السعر تحدده المديرة"{% endif %} value="{{ '%g'|format(sessions[-1].price or 0) if sessions else '' }}" style="width:90px"></label>
<button class="btn">إضافة</button></form></div>
{% if not locked %}<div class="card"><h2>السعر الإجمالي</h2><form method="post" class="row"><input type="hidden" name="action" value="distribute">
<label>السعر الإجمالي للخطة<input name="total_price" value="{{ '%g'|format(st.total) }}" style="width:110px"></label>
<button class="btn light">توزيعه على الحصص غير المدفوعة</button></form></div>{% endif %}
<div class="card"><h2>معلومات الخطة</h2><form method="post" class="row"><input type="hidden" name="action" value="plan">
<label>الاسم<input name="title" value="{{ p.title }}"></label>
<label>التسعير<select name="price_mode"><option value="session">مجموع أسعار الحصص</option><option value="total" {{ 'selected' if p.price_mode=='total' }}>سعر إجمالي ثابت</option></select></label>
<label>السعر الإجمالي<input name="total_price" {% if locked %}readonly title="السعر تحدده المديرة"{% endif %} value="{{ '%g'|format(p.total_price or 0) }}" style="width:100px"></label>
<label>الغرفة<select name="post_id"><option value="">—</option>{% for r in posts %}<option value="{{ r.id }}" {{ 'selected' if p.post_id==r.id }}>{{ r.name }}</option>{% endfor %}</select></label>
<label>الحالة<select name="status">{% for kk,v in PLAN_STATUS.items() %}<option value="{{ kk }}" {{ 'selected' if p.status==kk }}>{{ v }}</option>{% endfor %}</select></label>
<label>ملاحظات<input name="notes" value="{{ p.notes or '' }}"></label><button class="btn light">حفظ</button></form></div></div>
<p class="noprint"><button class="btn light" onclick="window.print()">طباعة بطاقة الخطة للزبون</button></p>
<script>function calc(){var s=0;document.querySelectorAll('.sel:checked').forEach(c=>s+=parseFloat(c.dataset.p)||0);
document.getElementById('selsum').textContent=s.toFixed(2);var a=document.getElementById('payamt');if(a)a.placeholder=s.toFixed(2)}</script>
{% endblock %}"""

TEMPLATES["visit_new.html"] = r"""{% extends "base.html" %}{% from "macros.html" import client_picker, new_client_box with context %}{% block body %}
<h1>{{ page_icon() }}استقبال زبون — زيارة جديدة</h1>
<div class="card"><form method="post">
<div class="row">{{ client_picker(sel_client, True) }}</div>
<h2 style="margin-top:14px">إلى أين يذهب الزبون؟</h2>
<style>.tgts{display:flex;gap:10px;flex-wrap:wrap}.tgts label{cursor:pointer}.tgts input{position:absolute;opacity:0}
.tgts span{display:flex;align-items:center;gap:8px;padding:12px 18px;border-radius:12px;border:2px solid #d9cbb3;background:#fff;font-weight:bold;font-size:16px;color:#0f4c45}
.tgts span .ic{width:24px;height:24px}.tgts input:checked+span{border-color:#0f4c45;background:#0f4c45;color:#f3d6a8;box-shadow:0 4px 12px rgba(15,76,69,.35)}
.tgts input:focus-visible+span{outline:3px solid #e4ab74}</style>
<div class="tgts" id="tgts">{% for k,v in targets.items() %}<label><input type="radio" name="target" value="{{ k }}" required{% if targets|length==1 %} checked{% endif %}>
<span>{{ ic({'director':'shield','reception':'hijama','laser':'laser','beauty':'face'}[k]) }}{{ v }}</span></label>{% endfor %}</div>
<div class="mut" style="margin-top:6px">عند اختيار خدمة أدناه، يُختار قسمها تلقائيًا. يمكنك تعديله.</div>
{% if sel_client %}<div class="row" style="margin-top:10px;gap:18px">
{% if sel_client.chronic %}<span class="tag red">أمراض مزمنة: {{ sel_client.chronic }}</span>{% endif %}
{% if sel_client.allergies %}<span class="tag red">حساسية: {{ sel_client.allergies }}</span>{% endif %}
{% if sel_client.medications %}<span class="tag amber">أدوية: {{ sel_client.medications }}</span>{% endif %}
<a class="btn light sm" href="{{ url_for('client_view', cid=sel_client.id) }}">تعديل معلومات الزبون</a></div>{% endif %}
<h2 style="margin-top:16px">ماذا يريد الزبون؟</h2>
<table style="max-width:640px"><tr><th>الخدمة</th><th>السعر ({{ cur }})</th></tr>
{% for i in range(3) %}<tr><td><select name="service_id" onchange="var o=this.selectedOptions[0];this.closest('tr').querySelector('input').value=o.dataset.p||'';
 var r=document.querySelector('#tgts input[value='+(o.dataset.d||'x')+']');if(r&&o.dataset.d!='reception')r.checked=true"><option value="">—</option>
{% for s in services %}<option value="{{ s.id }}" data-p="{{ '%g'|format(s.price) }}" data-d="{{ s.dept }}">{{ s.name }} ({{ DEPTS[s.dept] }})</option>{% endfor %}</select></td>
<td><input name="price" {% if locked %}readonly title="السعر تحدده المديرة"{% endif %} style="width:110px"></td></tr>{% endfor %}</table>
<p><label style="display:block">طلب الزبون / ملاحظة للمعالج<textarea name="request" rows="2" placeholder="مثلاً: حجامة للظهر، يشتكي من صداع..."></textarea></label></p>
<button class="btn gold">إرسال الزبون</button></form></div>
{{ new_client_box(request.path) }}{% endblock %}"""

TEMPLATES["visit_queue.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}{{ 'كل الأقسام الآن' if tgt=='all' else 'قائمة الانتظار' }}{% if br %} — {{ branch_name(br) }}{% endif %}</h1>
{% if request.args.get('old') %}<p class="noprint"><a class="btn light sm" href="{{ url_for('visit_queue') }}">الرجوع إلى اليوم فقط</a></p>{% endif %}
{% if not tgt %}<div class="card">لا توجد قائمة انتظار لهذا المستخدم.</div>{% else %}
<div class="card"><div class="mut noprint" style="margin-bottom:8px">تتحدث القائمة تلقائيًا كل 5 ثوانٍ.</div>
<div id="qrows">…</div></div>
<script>
var last=-1;
function load(){fetch('{{ url_for("visit_queue_rows", old=request.args.get("old")) }}',{cache:'no-store'}).then(r=>r.text()).then(function(h){
 var box=document.getElementById('qrows');box.innerHTML=h;var n=box.querySelectorAll('tr.v').length;
 if(last>=0&&n>last){document.title='('+n+') زبون جديد';try{new AudioContext().resume()}catch(e){}}
 last=n}).catch(function(){})}
load();setInterval(load,5000);
</script>{% endif %}{% endblock %}"""

TEMPLATES["visit_queue_rows.html"] = r"""<table><tr><th>#</th><th>الوصول</th>{% if all_rooms %}<th>الغرفة</th>{% endif %}<th>الزبون</th><th>السن</th><th>طلبه</th><th>تنبيه صحي</th><th>الحالة</th><th></th></tr>
{% for v in rows %}<tr class="v"><td>{{ v.id|rid }}</td><td>{{ v.created_at[11:16] }}</td>{% if all_rooms %}<td><b>{{ VISIT_TARGETS.get(v.target,'') }}</b><div class="mut">{{ v.branch }}</div></td>{% endif %}
<td><b>{{ v.client }}</b><div class="mut">{{ v.phone or '' }}{% if v.gender %} · {{ v.gender }}{% endif %}</div></td>
<td>{{ v.birth_date|age }}</td><td>{{ v.request or '' }}{% if v.n_items %} <span class="tag">{{ v.n_items }} بند</span>{% endif %}</td>
<td>{% if v.chronic %}<span class="tag red">{{ v.chronic }}</span>{% endif %}{% if v.allergies %} <span class="tag red">حساسية: {{ v.allergies }}</span>{% endif %}</td>
<td><span class="tag {{ 'amber' if v.status=='waiting' else '' }}">{{ VISIT_STATUS[v.status] }}</span></td>
<td><a class="btn sm" href="{{ url_for('visit_view', vid=v.id) }}">فتح الملف</a></td></tr>
{% else %}<tr><td colspan="9" class="mut">لا يوجد زبائن في الانتظار</td></tr>{% endfor %}</table>
{% if n_old and not show_old %}<p class="mut noprint" style="margin-top:8px">📅 يوجد {{ n_old }} زيارة من أيام سابقة لم تكتمل — <a href="{{ url_for('visit_queue', old=1) }}">عرضها</a></p>{% endif %}"""

TEMPLATES["visits.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}الزيارات</h1>
<div class="row" style="margin-bottom:14px"><a class="btn" href="{{ url_for('visit_new') }}">+ استقبال زبون (زيارة جديدة)</a></div>
<div class="card"><form class="row"><label>اليوم<input type="date" name="date" value="{{ d }}"></label>{{ branch_filter(br) }}<button class="btn light">عرض</button></form></div>
<div class="card"><table><tr><th>#</th><th>الوقت</th>{% if not br %}<th>الفرع</th>{% endif %}<th>الزبون</th><th>عند</th><th>الطلب</th><th>المجموع</th><th>الحالة</th></tr>
{% for v in rows %}<tr><td><a href="{{ url_for('visit_view', vid=v.id) }}">{{ v.id|rid }}</a></td><td>{{ v.created_at[11:16] }}</td>{% if not br %}<td>{{ v.branch }}</td>{% endif %}
<td>{{ v.client }}</td><td>{{ VISIT_TARGETS.get(v.target, '') }}</td><td>{{ v.request or '' }}</td><td>{{ v.total|money }}</td>
<td><span class="tag {{ 'amber' if v.status in ('waiting','treating','done') else 'red' if v.status=='cancelled' else '' }}">{{ VISIT_STATUS[v.status] }}</span></td></tr>
{% else %}<tr><td colspan="8" class="mut">لا توجد زيارات</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["visit_view.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}ملف الزيارة رقم {{ v.id|rid }} — {{ v.client }}</h1>
{% if v.plan_id %}<div class="card" style="border-inline-start:6px solid #e4ab74;display:flex;align-items:center;gap:14px;flex-wrap:wrap">
<span class="itm" style="width:44px;height:44px">{{ ic('plans') }}</span>
<div><div style="font-size:20px;font-weight:bold">الحصة {{ v.session_no }} من {{ v.plan_n }}</div><div class="mut">{{ v.plan_title }}</div></div>
<div style="flex:1;min-width:160px;background:#efe2cf;border-radius:8px;height:12px;overflow:hidden"><div style="height:100%;background:#0f4c45;width:{{ (100*(v.plan_done or 0)/(v.plan_n or 1))|round }}%"></div></div>
<span class="mut">{{ v.plan_done or 0 }} كملو</span>
{% if v.session_paid %}<span class="tag" style="background:#e2f5e9;color:#145c32">الحصة مدفوعة</span>{% endif %}
<a class="btn light sm" href="{{ url_for('plan_view', pid=v.plan_id) }}">الخطة كاملة</a></div>
<p class="mut" style="color:#f3e3c8;margin-top:-6px">إذا طلبت الزبونة شيئًا إضافيًا (خدمة أخرى أو منتج)، أضفها أدناه، وتُحصَّل في الاستقبال مع الحصة.</p>{% endif %}
<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">الزبون</div><div class="n" style="font-size:18px"><a href="{{ url_for('client_view', cid=v.client_id) }}">{{ v.client }}</a></div>
<div class="mut">{{ v.phone or '' }}{% if v.birth_date %} · {{ v.birth_date|age }} سنة{% endif %}{% if v.gender %} · {{ v.gender }}{% endif %}{% if v.address %} · {{ v.address }}{% endif %}</div></div>
<div class="stat" style="border-top-color:#c0392b"><div class="l">المعلومات الصحية</div>
<div>أمراض مزمنة: <b>{{ v.chronic or 'لا يوجد' }}</b></div><div>حساسية: <b>{{ v.allergies or 'لا يوجد' }}</b></div><div>أدوية: <b>{{ v.medications or 'لا يوجد' }}</b></div>
{% if v.cnotes %}<div class="mut">{{ v.cnotes }}</div>{% endif %}</div>
<div class="stat"><div class="l">طلب الزبون عند الاستقبال</div><div>{{ v.request or '-' }}</div>
<div class="mut">{{ v.created_at[11:16] }} · {{ v.by_name or '' }} · {{ v.branch }} · عند {{ VISIT_TARGETS.get(v.target,'') }}</div></div>
<div class="stat"><div class="l">المجموع</div><div class="n">{{ total|money }} {{ cur }}</div><div><span class="tag amber">{{ VISIT_STATUS[v.status] }}</span></div></div></div>

<div class="card"><h2>ما تم تقديمه للزبون</h2>
<table><tr><th>البند</th><th>النوع</th><th>الكمية</th><th>السعر</th><th>المجموع</th><th>أُضيف</th>{% if can_edit %}<th></th>{% endif %}</tr>
{% for i in items %}<tr><td>{{ i.description }}</td><td>{{ {'service':'خدمة','product':'منتج','other':'أخرى','discount':'تخفيض'}.get(i.kind,'') }}</td><td>{{ '%g'|format(i.qty) }}</td>
<td>{{ i.unit_price|money }}</td><td><b>{{ (i.qty*i.unit_price)|money }}</b></td>
<td>{% if i.stage=='reception' %}<span class="tag gray">طلب الاستقبال</span>{% else %}<span class="tag">إضافة أثناء العلاج</span>{% endif %} <span class="mut">{{ i.by_name or '' }}</span></td>
{% if can_edit %}<td><form method="post"><input type="hidden" name="action" value="remove"><input type="hidden" name="item_id" value="{{ i.id }}"><button class="btn red sm">حذف</button></form></td>{% endif %}</tr>
{% else %}<tr><td colspan="7" class="mut">لا شيء بعد</td></tr>{% endfor %}
<tr style="background:#efe2cf"><td colspan="4"><b>المجموع</b></td><td colspan="3"><b>{{ total|money }} {{ cur }}</b></td></tr></table></div>

{% if perm('medical') %}{% set cid = v.client_id %}{% include "skin_card.html" %}
<div class="card"><h2>{% if v.target in ('beauty','laser') %}{{ ic('face') }}تفاصيل الجلسة والملف{% else %}الملف الطبي للزبون{% endif %}</h2>
<form method="post" action="{{ url_for('client_note', cid=v.client_id) }}" class="row"><input type="hidden" name="visit_id" value="{{ v.id }}">
{% if v.target in ('beauty','laser') %}<div style="flex-basis:100%"><b>المنطقة المعالجة:</b>
<div class="chips">{% for x in TREAT_AREAS %}<label class="chip"><input type="checkbox" name="area" value="{{ x }}"> {{ x }}</label>{% endfor %}</div></div>
<label>رد فعل البشرة<select name="reaction"><option value="">—</option>{% for x in SKIN_REACTIONS %}<option>{{ x }}</option>{% endfor %}</select></label>
<label>الجهاز / الإعدادات<input name="settings" placeholder="مثلا: طاقة 18، 3 تمريرات" style="width:200px"></label>
<label style="flex:1">التوصية للجلسة القادمة<input name="advice" placeholder="مثلا: زيادة التركيز على الخدين"></label>{% endif %}
<label style="flex:1;flex-basis:100%">ملاحظة هذه الجلسة<textarea name="note" rows="2"></textarea></label><button class="btn">حفظ الملاحظة</button>
<a class="btn gold" href="{{ url_for('visit_aftercare', vid=v.id) }}" target="_blank">{{ ic('print') }} نصائح بعد الجلسة</a>
<a class="btn light" href="{{ url_for('client_view', cid=v.client_id) }}#">الملف الكامل والصور</a>
<a class="btn light" href="{{ url_for('consent', cid=v.client_id, procedure=v.request or '') }}">وثيقة الموافقة</a></form>
{% for n in vnotes %}<div style="margin-top:6px"><span class="mut">{{ n.created_at[:10] }} · {{ n.by_name or '' }}:</span> {{ n.note }}</div>{% endfor %}</div>{% endif %}
{% if (can_treat or cu.role=='admin') and v.status!='cancelled' %}<div class="card"><h2>{{ ic('cream') }}المواد المستعملة في هذه الحصة</h2>
<p class="mut">اختر المواد التي استعملتها (كريم، جل، إبر، قطن...). تُخصم من المخزون وتُحسب على الحصة.</p>
{% if eco.mats %}<table style="max-width:760px"><tr><th>المادة</th><th>الكمية</th>{% if cu.role=='admin' %}<th>سعر الشراء</th><th>التكلفة</th>{% endif %}<th>سجّلها</th><th></th></tr>
{% for m in eco.mats %}<tr><td>{{ item_ic(m.name,'product') }}{{ m.name }}</td><td>{{ '%g'|format(-m.qty) }}</td>
{% if cu.role=='admin' %}<td class="mut">{{ m.unit|money }}</td><td>{{ m.cost|money }}</td>{% endif %}<td class="mut">{{ m.by_name or '' }}</td>
<td><form method="post" onsubmit="return confirm('حذف هذه المادة؟ ترجع للمخزون')"><input type="hidden" name="action" value="unuse_mat"><input type="hidden" name="move_id" value="{{ m.id }}"><button class="btn red sm">×</button></form></td></tr>{% endfor %}</table>{% endif %}
{% if mats_list %}<form method="post" style="margin-top:10px"><input type="hidden" name="action" value="use_mat">
{% if mats_default %}<p style="background:#eef7ee;border-radius:8px;padding:6px 10px">✅ مُلئت المواد المعتادة لهذه الخدمة تلقائيًا. تأكّد من الكمية (عدّلها أو امسحها إن لم تستعملها) واضغط «تسجيل المواد».</p>{% endif %}
<div id="matrows">{% for d in mats_default + [None] * (1 if mats_default else 2) %}<div class="row" style="margin-bottom:6px"><select name="mat_id" style="min-width:260px"><option value="">— اختر مادة —</option>
{% for m in mats_list %}<option value="{{ m.id }}" {{ 'selected' if d and d.id==m.id }}>{{ m.name }} (الموجود {{ '%g'|format(m.qty) }})</option>{% endfor %}</select>
<input name="mat_qty" type="number" min="0" step="any" placeholder="الكمية" value="{{ '%g'|format(d.qty) if d else '' }}" style="width:90px"></div>{% endfor %}</div>
<button type="button" class="btn light sm" onclick="var r=document.querySelector('#matrows .row').cloneNode(true);r.querySelectorAll('input').forEach(x=>x.value='');r.querySelector('select').value='';document.getElementById('matrows').appendChild(r)">+ مادة أخرى</button>
<button class="btn">تسجيل المواد</button></form>
{% else %}<p class="mut">لا توجد أي مادة من نوع «مواد العمل». تغيّر المديرة أو الاستقبال نوع المواد في صفحة المنتجات.</p>{% endif %}</div>{% endif %}
{% if cu.role=='admin' %}<div class="card" style="border-inline-start:6px solid {{ '#2a8a57' if eco.profit>=0 else '#b3261e' }}"><h2>{{ ic('reports') }}فائدة هذه الحصة</h2>
<table style="max-width:520px">
<tr><td>سعر الحصة كاملة{% if eco.prepaid %} <span class="mut">(منها {{ eco.prepaid|money }} حصة من باقة مدفوعة)</span>{% endif %}</td><td><b>{{ eco.income|money }}</b></td></tr>
<tr><td>المواد المستعملة</td><td style="color:#b3261e">− {{ eco.mat_cost|money }}</td></tr>
{% if eco.sold_cost %}<tr><td>سعر شراء المنتجات المبيعة</td><td style="color:#b3261e">− {{ eco.sold_cost|money }}</td></tr>{% endif %}
<tr style="background:#efe2cf"><td><b>فائدة الحصة الصافية</b></td><td><b style="font-size:18px;color:{{ '#145c32' if eco.profit>=0 else '#b3261e' }}">{{ eco.profit|money }} {{ cur }}</b></td></tr></table>
<p class="mut">تُحسب المواد بسعر الشراء المسجّل في المنتجات. <a href="{{ url_for('sessions_profit') }}">فائدة كل الحصص</a></p></div>{% endif %}
{% if can_edit %}<div class="card"><h2>إضافة شيء قمت به</h2>
<form method="post" class="row"><input type="hidden" name="action" value="add">
<label>النوع<select name="kind" id="kind" onchange="sw()"><option value="service">خدمة</option><option value="product">منتج من المخزون</option>{% if not locked %}<option value="other">شيء آخر (أكتبه)</option><option value="discount">تخفيض (اكتب المبلغ في السعر)</option>{% endif %}</select></label>
<label id="k_service">الخدمة<select name="service_id" onchange="var o=this.selectedOptions[0];document.getElementById('pr').value=o.dataset.p||''"><option value="">—</option>{% for s in services %}<option value="{{ s.id }}" data-p="{{ '%g'|format(s.price) }}">{{ s.name }}</option>{% endfor %}</select></label>
<label id="k_product" style="display:none">المنتج<select name="product_id" onchange="var o=this.selectedOptions[0];document.getElementById('pr').value=o.dataset.p||''"><option value="">—</option>{% for p in prods %}<option value="{{ p.id }}" data-p="{{ '%g'|format(p.price) }}">{{ p.name }} (متوفر {{ '%g'|format(p.qty) }})</option>{% endfor %}</select></label>
<label>الوصف<input name="description" placeholder="مثلاً: 4 كؤوس إضافية" style="width:220px"></label>
<label>الكمية<input name="qty" value="1" style="width:60px"></label>
<label>سعر الوحدة ({{ cur }})<input name="price" id="pr" {% if locked %}readonly title="السعر تحدده المديرة"{% endif %} style="width:100px"></label>
<button class="btn">إضافة</button></form>
<p class="mut">اختر من قائمة الأسعار أو اكتب السعر بيدك. المنتجات تُخصم من مخزون الفرع تلقائيًا.</p></div>
<div class="row" style="margin-bottom:16px">
{% if can_treat and v.status=='waiting' %}<form method="post"><input type="hidden" name="action" value="start"><button class="btn light">بدء العلاج</button></form>{% endif %}
{% if can_treat %}<form method="post" onsubmit="return confirm('إنهاء العلاج وإرسال المجموع ({{ total|money|striptags }}) إلى الاستقبال؟')"><input type="hidden" name="action" value="finish"><button class="btn gold">إنهاء العلاج وإرسال المبلغ إلى الاستقبال</button></form>
{% if can_collect %}<form method="post" class="row" onsubmit="return confirm('إنهاء العلاج وتحصيل {{ total|money|striptags }} هنا؟')"><input type="hidden" name="action" value="finish"><input type="hidden" name="collect" value="1">
<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select><button class="btn">إنهاء العلاج وتحصيل المبلغ هنا</button></form>{% endif %}{% endif %}
{% if (cu.role=='admin' or perm('reception_visits')) and v.status=='waiting' %}<form method="post" class="row" style="gap:6px"><input type="hidden" name="action" value="move">
<label style="flex-direction:row;align-items:center;gap:6px">أُرسل خطأً؟ انقله إلى<select name="target">{% for k in ('reception','beauty','laser') %}<option value="{{ k }}" {{ 'selected' if v.target==k }}>{{ VISIT_TARGETS[k] }}</option>{% endfor %}</select></label><button class="btn light">نقل</button></form>{% endif %}
{% if cu.role=='admin' or perm('reception_visits') %}<form method="post" onsubmit="return confirm('إلغاء الزيارة؟')"><input type="hidden" name="action" value="cancel"><button class="btn red">إلغاء الزيارة</button></form>{% endif %}
</div>
<script>function sw(){var k=document.getElementById('kind').value;document.getElementById('k_service').style.display=k=='service'?'':'none';document.getElementById('k_product').style.display=k=='product'?'':'none'}</script>
{% endif %}{% endblock %}"""

TEMPLATES["courses.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}الدورات التكوينية</h1>
{% if not locked %}<div class="card"><h2>دورة جديدة</h2>
<form method="post" class="row">
<label>اسم الدورة<input name="name" required style="width:260px" placeholder="مثلاً: دورة الحجامة العلاجية"></label>
<label>الاسم بالإنجليزية (للشهادة)<input name="name_en" dir="ltr" style="width:200px" placeholder="CUPPING THERAPY"></label>
{% if cu.role=='admin' %}<label>الفرع<select name="branch_id">{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if (br or 1)==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>{% endif %}
<label>السعر ({{ cur }})<input name="price" style="width:110px"></label>
<label>عدد الأيام<input name="days" value="1" style="width:70px"></label>
<label>من<input type="date" name="start_date"></label><label>إلى<input type="date" name="end_date"></label>
<label>عدد الساعات<input name="hours" style="width:80px"></label>
<label>المكوّن(ة)<input name="trainer"></label>
<label>ملاحظات<input name="notes"></label>
<button class="btn">إنشاء الدورة</button></form></div>
{% else %}<div class="card mut">الدورات الجديدة وأسعارها تُنشئها المديرة. يمكنك تسجيل المتكونين وتحصيل المبالغ وطباعة الشهادات.</div>{% endif %}
<div class="card">{% if cu.role=='admin' %}<form class="row" style="margin-bottom:10px">{{ branch_filter(br) }}<button class="btn light">عرض</button></form>{% endif %}
<h2>الدورات</h2><table><tr><th>الدورة</th>{% if not br %}<th>الفرع</th>{% endif %}<th>من</th><th>إلى</th><th>الأيام</th><th>الساعات</th><th>المكوّن</th><th>المتكونون</th><th>السعر</th><th>الحالة</th></tr>
{% for c in rows %}<tr class="{{ 'cx' if c.status=='cancelled' }}"><td><a href="{{ url_for('course_view', cid=c.id) }}">{{ item_ic('دورة') }}<b>{{ c.name }}</b></a></td>{% if not br %}<td>{{ c.branch }}</td>{% endif %}
<td>{{ c.start_date or '' }}</td><td>{{ c.end_date or '' }}</td><td>{{ c.days or 1 }}</td><td>{{ '%g'|format(c.hours) if c.hours else '' }}</td><td>{{ c.trainer or '' }}</td>
<td>{{ c.n }}</td><td>{{ c.price|money }}</td><td><span class="tag {{ 'amber' if c.status=='open' else '' }}">{{ COURSE_STATUS[c.status] }}</span></td></tr>
{% else %}<tr><td colspan="10" class="mut">لا توجد دورات بعد</td></tr>{% endfor %}</table></div>
<div class="card"><h2>ملفات المتكونين</h2>
<p class="mut">كل متكوّن له ملف واحد: دوراته (مثلاً حجامة ثم ليزر)، أيامه، تسبيقاته ودفعاته، وشهادة واحدة لكل ما أكمله.</p>
<form class="row" action="{{ url_for('trainee_open') }}"><label>فتح ملف متكوّن (الاسم أو الهاتف)<input name="q" required></label><button class="btn light">بحث</button></form>
<table style="margin-top:8px"><tr><th>المتكوّن</th><th>الهاتف</th><th>الدورات</th><th>المجموع</th><th>المدفوع</th><th>الباقي</th></tr>
{% for f in files %}<tr><td><a href="{{ url_for('trainee_file', client_id=f.cid) }}"><b>{{ f.name }}</b></a></td><td dir="ltr">{{ f.phone or '' }}</td>
<td>{% for c in f.courses %}<span class="tag {{ '' if c.status=='completed' else 'amber' }}">{{ c.name }}</span> {% endfor %}</td>
<td>{{ f.due|money }}</td><td>{{ f.paid|money }}</td><td>{% if f.due - f.paid > 0.001 %}<span class="tag amber">{{ (f.due - f.paid)|money }}</span>{% else %}<span class="tag">خالص</span>{% endif %}</td></tr>
{% else %}<tr><td colspan="6" class="mut">لا يوجد متكونون بعد</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["trainee_file.html"] = r"""{% extends "base.html" %}{% block body %}
<style>.tday{display:inline-flex;flex-direction:column;gap:4px;border:1px solid #eadcc6;border-radius:10px;padding:8px;margin:4px;min-width:150px;background:#fff}
.tday.p{border-color:#2a6153;background:#eef6f2}.tday.a{border-color:#f3c1bc;background:#fff6f5}.tday b{color:#173f36}
.money3{display:flex;gap:10px;flex-wrap:wrap}.money3>div{flex:1;min-width:120px;background:#fff;border:1px solid #eadcc6;border-radius:12px;padding:10px;text-align:center}
.money3 .n{font-size:22px;font-weight:bold}</style>
<h1>{{ page_icon() }}ملف المتكوّن: {{ cl.name }}</h1>
<div class="card">
<div class="row" style="justify-content:space-between"><div class="mut">{% if cl.phone %}<span dir="ltr">{{ cl.phone }}</span> · {% endif %}{{ ens|rejectattr('status','equalto','withdrawn')|list|length }} دورة · {{ total_days }} أيام</div>
<div class="row">{% if done %}<a class="btn gold" href="{{ url_for('trainee_certificate', client_id=cl.id) }}">🎓 الشهادة ({{ done|map(attribute='cname')|join(' + ') }})</a>{% endif %}
<a class="btn light sm" href="{{ url_for('client_view', cid=cl.id) }}">ملف الزبون</a></div></div>
<form method="post" class="row" style="margin-top:8px"><input type="hidden" name="action" value="latin">
<label>الاسم بالحروف اللاتينية (للشهادة)<input name="name_latin" value="{{ cl.name_latin or '' }}" dir="ltr" placeholder="Zerouk Sara" style="width:220px"></label><button class="btn light sm">حفظ</button></form>
<div class="money3" style="margin-top:12px"><div><div class="mut">المجموع</div><div class="n">{{ due|money }}</div></div>
<div><div class="mut">المدفوع</div><div class="n" style="color:#2a6153">{{ paid|money }}</div></div>
<div style="{{ 'border-color:#e4ab74' if due-paid>0.001 }}"><div class="mut">الباقي</div><div class="n" style="color:{{ '#b3261e' if due-paid>0.001 else '#2a6153' }}">{{ (due-paid)|money }}</div></div></div>
{% if due - paid > 0.001 %}<form method="post" class="row" style="margin-top:12px"><input type="hidden" name="action" value="pay">
<label>دفعة / تسبيق ({{ cur }})<input name="amount" required style="width:120px"></label>
<label>طريقة الدفع<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select></label>
<label>البيان (اختياري)<input name="note" placeholder="مثلاً: دفعة اليوم 2" style="width:200px"></label><button class="btn gold">تسجيل الدفعة وطباعة الوصل</button></form>{% endif %}</div>

{% for t in ens %}<div class="card {{ 'cx' if t.status=='withdrawn' }}">
<div class="row" style="justify-content:space-between"><h2 style="margin:0">{{ loop.index }}. {{ t.cname }}</h2>
<div class="row"><span class="mut">{{ t.branch }}</span>
<form method="post"><input type="hidden" name="action" value="status"><input type="hidden" name="tid" value="{{ t.id }}">
<select name="status" onchange="this.form.submit()">{% for k,v in TRAINEE_STATUS.items() %}<option value="{{ k }}" {{ 'selected' if t.status==k }}>{{ v }}</option>{% endfor %}</select></form></div></div>
<div class="mut" style="margin:6px 0">السعر: {% if not locked %}<form method="post" style="display:inline-flex;gap:3px"><input type="hidden" name="action" value="price"><input type="hidden" name="tid" value="{{ t.id }}"><input name="price" value="{{ '%g'|format(t.price) }}" style="width:90px"><button class="btn light sm">✓</button></form>{% else %}<b>{{ t.price|money }}</b>{% endif %} {{ cur }}
· المدفوع منه: <b>{{ t.paid|money }}</b>{% if t.price - t.paid > 0.001 and t.status!='withdrawn' %} · الباقي: <span class="tag amber">{{ (t.price - t.paid)|money }}</span>{% endif %}
· سُجّل في {{ (t.enrolled_at or '')[:10]|dmy }}</div>
<div>{% for d in t.daylist %}<form method="post" class="tday {{ 'p' if d.status=='present' else ('a' if d.status=='absent' else '') }}">
<input type="hidden" name="action" value="day"><input type="hidden" name="tid" value="{{ t.id }}"><input type="hidden" name="did" value="{{ d.id }}">
<b>اليوم {{ d.day_no }}</b><input type="date" name="day_date" value="{{ d.day_date or '' }}">
<select name="status"><option value="">—</option><option value="present" {{ 'selected' if d.status=='present' }}>حضر</option><option value="absent" {{ 'selected' if d.status=='absent' }}>غاب</option></select>
<input name="note" value="{{ d.note or '' }}" placeholder="ملاحظة"><button class="btn sm">حفظ</button></form>{% endfor %}
{% if t.status!='withdrawn' %}<form method="post" style="display:inline"><input type="hidden" name="action" value="add_day"><input type="hidden" name="tid" value="{{ t.id }}"><button class="btn light sm">＋ يوم</button></form>{% endif %}</div>
</div>{% else %}<div class="card mut">لم يُسجَّل في أي دورة بعد.</div>{% endfor %}

<div class="card"><h2>＋ إضافة دورة</h2>
<p class="mut">مثلاً: أكمل الحجامة (يومان) ويريد الليزر (يوم): تُضاف هنا بسعرها، ويصبح المجموع والأيام محسوبين معًا.</p>
<form method="post" class="row"><input type="hidden" name="action" value="enroll">
<label>الدورة<select name="course_id" required><option value="">— اختاري —</option>{% for co in open_courses %}<option value="{{ co.id }}">{{ co.name }} — {{ co.days or 1 }} يوم — {{ co.price|money }} {{ cur }} ({{ co.branch }})</option>{% endfor %}</select></label>
{% if not locked %}<label>السعر لهذا المتكوّن (اختياري)<input name="price" style="width:110px"></label>{% endif %}
<label>تسبيق الآن ({{ cur }})<input name="advance" style="width:110px" placeholder="0"></label>
<label>طريقة الدفع<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select></label>
<button class="btn">تسجيل</button></form></div>

<div class="card"><h2>الدفعات والتسبيقات</h2><table><tr><th>الوصل</th><th>التاريخ</th><th>البيان</th><th>المبلغ</th><th>قبضها</th></tr>
{% for p in pays %}<tr><td><a href="{{ url_for('receipt', pid=p.id) }}">{{ p.id|rid }}</a></td><td>{{ p.created_at[:16] }}</td><td>{{ p.description }}</td><td><b>{{ p.amount|money }}</b></td><td>{{ p.by_name or '' }}</td></tr>
{% else %}<tr><td colspan="5" class="mut">لا توجد دفعات بعد</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["course_view.html"] = r"""{% extends "base.html" %}{% from "macros.html" import client_picker, new_client_box with context %}{% block body %}
<h1>{{ page_icon() }}{{ c.name }}</h1>
<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">الدورة</div><div>{{ c.branch }}</div><div class="mut">من {{ c.start_date or '...' }} إلى {{ c.end_date or '...' }}{% if c.hours %} · {{ '%g'|format(c.hours) }} ساعة{% endif %}{% if c.trainer %} · {{ c.trainer }}{% endif %}</div>
<div><span class="tag amber">{{ COURSE_STATUS[c.status] }}</span></div></div>
<div class="stat"><div class="l">سعر الدورة</div><div class="n">{{ c.price|money }} {{ cur }}</div></div>
<div class="stat"><div class="l">المتكونون</div><div class="n">{{ rows|rejectattr('status','equalto','withdrawn')|list|length }}</div><div class="mut">أكملوا: {{ rows|selectattr('status','equalto','completed')|list|length }}</div></div>
<div class="stat"><div class="l">المحصّل</div><div class="n" style="color:#1d7a3a">{{ tot.paid|money }} {{ cur }}</div><div class="mut">من أصل {{ tot.price|money }}</div></div>
<div class="stat"><div class="l">الباقي على المتكونين</div><div class="n" style="color:{{ '#b5541c' if tot.price - tot.paid > 0.001 else '#1d7a3a' }}">{{ (tot.price - tot.paid)|money }} {{ cur }}</div></div></div>

<div class="card"><h2>تسجيل متكوّن</h2>
<form method="post" id="enf"><input type="hidden" name="action" value="enroll"><div class="row">{{ client_picker(sel_client, True) }}</div>
<p style="margin:12px 0 6px"><b>ماذا سيتكوّن؟</b> <span class="mut">اختر تكوينًا واحدًا أو أكثر، ولكل تكوين سعره.</span></p>
<table class="enc"><tr><th></th><th>التكوين</th><th>المدة</th><th>السعر</th></tr>
{% for k in choices %}<tr><td><input type="checkbox" name="course_ids" value="{{ k.id }}" {{ 'checked' if k.id==c.id }} style="width:auto" onchange="enTot()"></td>
<td><b>{{ k.name }}</b>{% if k.id==c.id %} <span class="mut">(هذه الدورة)</span>{% endif %}</td>
<td class="mut">{{ k.days or 1 }} يوم{% if k.start_date %} · من {{ k.start_date }}{% endif %}</td>
<td>{% if not locked %}<input name="price_{{ k.id }}" value="{{ '%g'|format(k.price) }}" style="width:100px" oninput="enTot()">{% else %}<span data-p="{{ k.price }}">{{ k.price|money }}</span>{% endif %}</td></tr>{% endfor %}
<tr><td></td><td><b>المجموع</b></td><td></td><td><b id="entot">0</b> {{ cur }}</td></tr></table>
<div class="row" style="margin-top:10px"><label>تسبيق الآن (اختياري)<input name="advance" placeholder="0" style="width:110px"></label>
<label>طريقة الدفع<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select></label>
<button class="btn">تسجيل</button></div></form>
<script>function enTot(){let t=0;document.querySelectorAll('#enf .enc tr').forEach(r=>{const cb=r.querySelector('input[type=checkbox]');if(!cb||!cb.checked)return;const i=r.querySelector('input[name^=price_]'),sp=r.querySelector('[data-p]');t+=parseFloat(((i&&i.value)||(sp&&sp.dataset.p)||'0').replace(',','.'))||0});document.getElementById('entot').textContent=t.toLocaleString('fr-FR')}enTot()</script></div>
{{ new_client_box(request.path) }}

<div class="card"><h2>المتكونون</h2>
<table><tr><th>الاسم</th><th>الهاتف</th><th>السعر</th><th>المدفوع</th><th>الباقي</th><th>دفع</th><th>الحالة</th><th>الشهادة</th></tr>
{% for t in rows %}{% set rest = t.price - t.paid %}<tr class="{{ 'cx' if t.status=='withdrawn' }}">
<td><a href="{{ url_for('trainee_file', client_id=t.client_id) }}"><b>{{ t.name }}</b></a></td><td>{{ t.phone or '' }}</td>
<td>{% if not locked %}<form method="post" style="display:inline-flex;gap:3px"><input type="hidden" name="action" value="price"><input type="hidden" name="tid" value="{{ t.id }}"><input name="price" value="{{ '%g'|format(t.price) }}" style="width:80px"><button class="btn light sm" title="حفظ السعر الجديد">حفظ</button></form>{% else %}{{ t.price|money }}{% endif %}</td>
<td>{{ t.paid|money }}</td><td>{% if rest > 0 %}<span class="tag amber">{{ rest|money }}</span>{% else %}<span class="tag">خالص</span>{% endif %}</td>
<td>{% if rest > 0 and t.status!='withdrawn' %}<form method="post" style="display:inline-flex;gap:3px"><input type="hidden" name="action" value="pay"><input type="hidden" name="tid" value="{{ t.id }}">
<input name="amount" value="{{ '%g'|format(rest) }}" style="width:85px"><select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select><button class="btn sm">دفع</button></form>{% endif %}</td>
<td><form method="post"><input type="hidden" name="action" value="status"><input type="hidden" name="tid" value="{{ t.id }}">
<select name="status" onchange="this.form.submit()">{% for k,v in TRAINEE_STATUS.items() %}<option value="{{ k }}" {{ 'selected' if t.status==k }}>{{ v }}</option>{% endfor %}</select></form></td>
<td>{% if t.status=='completed' %}<a class="btn gold sm" href="{{ url_for('trainee_certificate', client_id=t.client_id) }}">الشهادة</a>{% if t.cert_printed_at %} <span class="mut">طُبعت</span>{% endif %}{% else %}<span class="mut">بعد إكمال الدورة</span>{% endif %}</td></tr>
{% else %}<tr><td colspan="8" class="mut">لا يوجد متكونون بعد</td></tr>{% endfor %}</table>
<p class="mut">يمكن الدفع على عدة أقساط: اكتب المبلغ المدفوع الآن. كل دفعة تدخل الصندوق بوصل.</p>
{% if c.status=='open' %}<form method="post" onsubmit="return confirm('إنهاء الدورة؟ كل المسجّلين يصبحون «أكمل الدورة»')"><input type="hidden" name="action" value="finish"><button class="btn gold">إنهاء الدورة (كل المسجّلين أكملوا)</button></form>{% endif %}</div>

{% if not locked %}<div class="card"><h2>تعديل الدورة</h2><form method="post" class="row"><input type="hidden" name="action" value="edit">
<label>الاسم<input name="name" value="{{ c.name }}" style="width:240px"></label><label>بالإنجليزية<input name="name_en" value="{{ c.name_en or '' }}" dir="ltr" style="width:180px"></label><label>السعر<input name="price" value="{{ '%g'|format(c.price) }}" style="width:100px"></label>
<label>من<input type="date" name="start_date" value="{{ c.start_date or '' }}"></label><label>إلى<input type="date" name="end_date" value="{{ c.end_date or '' }}"></label>
<label>الأيام<input name="days" value="{{ c.days or 1 }}" style="width:60px"></label>
<label>الساعات<input name="hours" value="{{ '%g'|format(c.hours) if c.hours else '' }}" style="width:70px"></label><label>المكوّن<input name="trainer" value="{{ c.trainer or '' }}"></label>
<label>الحالة<select name="status">{% for k,v in COURSE_STATUS.items() %}<option value="{{ k }}" {{ 'selected' if c.status==k }}>{{ v }}</option>{% endfor %}</select></label>
<label>ملاحظات<input name="notes" value="{{ c.notes or '' }}"></label><button class="btn light">حفظ</button></form></div>{% endif %}
{% endblock %}"""

TEMPLATES["certificate_en.html"] = r"""{% extends "base.html" %}{% block body %}
<style>
@font-face{font-family:"BilVibes";src:url("{{ url_for('static', filename='fonts/GreatVibes-Regular.ttf') }}")}
@font-face{font-family:"BilOswald";src:url("{{ url_for('static', filename='fonts/Oswald.ttf') }}");font-weight:200 700}
@font-face{font-family:"BilMont";src:url("{{ url_for('static', filename='fonts/Montserrat.ttf') }}");font-weight:100 900}
@page{size:A4 landscape;margin:0}
.ce{position:relative;width:100%;max-width:1123px;aspect-ratio:297/210;margin:0 auto;background:#fdfdfb;overflow:hidden;container-type:inline-size;direction:ltr;box-shadow:0 6px 30px rgba(0,0,0,.35)}
.ce svg.bg{position:absolute;inset:0;width:100%;height:100%}
.ce .t{position:absolute;white-space:nowrap}
.ce .ar{direction:rtl;font-family:"Cairo","Tahoma",sans-serif;font-weight:800;color:#0f6b2f;font-size:3.1cqw;right:9.5cqw;top:3.6cqw}
.ce .hex{position:absolute;right:1.6cqw;top:1.4cqw;width:7.2cqw;height:7.2cqw;clip-path:polygon(25% 3%,75% 3%,100% 50%,75% 97%,25% 97%,0 50%);background:#c99a3b;padding:.35cqw}
.ce .hex img{width:100%;height:100%;clip-path:polygon(25% 3%,75% 3%,100% 50%,75% 97%,25% 97%,0 50%);object-fit:cover}
.ce .ros{position:absolute;left:2.6cqw;top:2.2cqw;width:17cqw;height:17cqw}
.ce .ros img{position:absolute;left:12%;top:12%;width:76%;height:76%;border-radius:50%;object-fit:cover}
.ce .cert{right:2.8cqw;top:14.2cqw;font-family:"BilMont";font-weight:900;font-size:8.7cqw;letter-spacing:-.25cqw;line-height:1;
 background:linear-gradient(180deg,#0a4f22 0%,#1d8f3e 45%,#0b5a27 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.ce .att{right:5.2cqw;top:22.8cqw;font-family:"BilMont";font-weight:800;font-size:3.7cqw;line-height:1;
 background:linear-gradient(180deg,#f3c75a,#c98a1b 60%,#e9b84b);-webkit-background-clip:text;background-clip:text;color:transparent}
.ce .pill{position:absolute;left:2.7cqw;top:20.8cqw;width:51cqw;height:5.3cqw;border-radius:3cqw;background:linear-gradient(180deg,#e5b74e,#a8741a);padding:.45cqw;box-sizing:border-box}
.ce .pill div{width:100%;height:100%;border-radius:3cqw;background:linear-gradient(180deg,#1c8a3c,#0b5a27);color:#fff;display:flex;align-items:center;justify-content:center;
 font-family:"BilOswald";font-weight:600;font-size:2.35cqw;letter-spacing:.02cqw}
.ce .nm{left:5.6cqw;top:28cqw;font-family:"BilVibes";font-size:7.6cqw;color:#173f2a;line-height:1.3}
.ce .ln{position:absolute;left:3.8cqw;top:38.4cqw;width:52.5cqw;height:.28cqw;background:linear-gradient(90deg,#c98a1b,#f3c75a,#c98a1b)}
.ce .tx{left:3.8cqw;top:40.2cqw;width:84cqw;white-space:normal;font-family:"BilOswald";font-weight:500;font-size:2.42cqw;line-height:1.32}
.ce .l1{color:#e0a521}.ce .l2{color:#1a1a1a}
.ce .sl{position:absolute;left:3.8cqw;top:60.8cqw;width:38cqw;height:.28cqw;background:linear-gradient(90deg,#c98a1b,#f3c75a,#c98a1b)}
.ce .st{left:3.8cqw;top:61.6cqw;font-family:"BilOswald";font-weight:500;font-size:2.28cqw;color:#e0a521}
.ce .sn{left:3.8cqw;top:64.9cqw;width:38cqw;text-align:center;font-family:"BilMont";font-weight:500;font-size:2.05cqw;color:#1a1a1a}
.ce .stamp{position:absolute;left:44cqw;top:52cqw;height:15cqw;opacity:.9}.ce .sign{position:absolute;left:14cqw;top:52cqw;height:9cqw}
.ce .no{left:1.5cqw;bottom:1cqw;font-family:"BilMont";font-size:1.1cqw;color:#888}
.ced input{width:100%}
@media print{.ce text.gt1{fill:#137a36}.ce text.gt2{fill:#d79f2a}body,html{background:#fff!important}main{margin:0!important;padding:0!important;max-width:none!important}.ce{max-width:none;width:297mm;box-shadow:none}}
</style>
<div class="card noprint ced">
<div class="row" style="align-items:center"><b>شهادة {{ client.name }}</b>
{% if due - paid > 0.001 %}<span class="tag red">تنبيه: لم يُكمل الدفع (الباقي {{ (due - paid)|money }})</span>{% endif %}
{% if not client.name_latin %}<span class="tag amber">اكتبي الاسم بالحروف اللاتينية</span>{% endif %}
<a class="btn light sm" href="{{ url_for('trainee_certificate', client_id=client.id, model='ar') }}">النموذج العربي القديم</a></div>
<form method="post" class="row" style="margin-top:8px"><input type="hidden" name="action" value="save_en">
<label style="flex:1 1 220px">الاسم بالحروف اللاتينية<input name="name" value="{{ d.name }}" dir="ltr"></label>
<label style="flex:1 1 260px">اسم الدورة بالإنجليزية<input name="course" value="{{ d.course }}" dir="ltr" placeholder="CUPPING THERAPY"></label>
<label style="flex:1 1 200px">التاريخ<input name="dates" value="{{ d.dates }}" dir="ltr" placeholder="22,23 OCTOBER 2026"></label>
<label style="flex:1 1 140px">المكان<input name="place" value="{{ d.place }}" dir="ltr"></label>
<label style="flex:1 1 180px">اسم المركز<input name="center" value="{{ d.center }}" dir="ltr"></label>
<label style="flex:1 1 280px">صفة الموقّع<input name="signer_title" value="{{ d.signer_title }}" dir="ltr"></label>
<label style="flex:1 1 180px">اسم الموقّع<input name="signer" value="{{ d.signer }}" dir="ltr"></label>
<label style="flex-direction:row;align-items:center;gap:6px"><input type="checkbox" name="as_default" value="1" style="width:auto"> اعتماد الموقّع والمركز لكل الشهادات</label>
<button class="btn">حفظ</button>
<button type="button" class="btn gold" onclick="fetch('',{method:'POST',body:new URLSearchParams({action:'printed'})});window.print()">🖨 طباعة الشهادة</button></form>
<p class="mut">بعد الحفظ تظهر التعديلات في الشهادة. الطباعة على ورقة A4 بالعرض (أفقي)، مع تفعيل «رسومات الخلفية» في نافذة الطباعة.</p></div>
<div class="ce">
<svg class="bg" viewBox="0 0 1414 1000" preserveAspectRatio="none">
<defs><linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a4a20"/><stop offset=".55" stop-color="#14803a"/><stop offset="1" stop-color="#0b5a27"/></linearGradient>
<linearGradient id="g2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a8741a"/><stop offset=".5" stop-color="#f6d77a"/><stop offset="1" stop-color="#b98222"/></linearGradient>
<linearGradient id="g3" x1="1" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#0a4a20"/><stop offset=".6" stop-color="#14803a"/><stop offset="1" stop-color="#1e9a46"/></linearGradient></defs>
<path d="M0 0H820C700 40 560 60 420 110C290 160 170 230 0 300Z" fill="url(#g1)"/>
<path d="M820 0C700 40 560 60 420 110C290 160 170 230 0 300V318C175 246 300 176 430 128C570 78 712 46 860 0Z" fill="url(#g2)"/>
<path d="M0 0H600C480 30 360 60 240 110C150 150 70 200 0 240Z" fill="#0b5226" opacity=".55"/>
<path d="M860 0C712 46 570 78 430 128C300 176 175 246 0 318V330C178 262 304 192 436 145C580 94 730 56 910 0Z" fill="#fff" opacity=".9"/>
<path d="M1414 440C1380 570 1262 690 1082 780C902 868 642 936 400 1000H1414Z" fill="url(#g3)"/>
<path d="M1414 418C1378 553 1257 676 1076 766C894 856 632 928 372 1000H400C642 936 902 868 1082 780C1262 690 1380 570 1414 440Z" fill="url(#g2)"/>
<path d="M1414 575C1362 690 1244 800 1064 878C964 922 862 962 790 1000H1414Z" fill="#0a4a20" opacity=".45"/>
<path d="M1414 650C1352 758 1232 846 1102 900C1022 934 952 968 902 1000H916C966 970 1034 940 1112 908C1242 852 1360 768 1414 668Z" fill="url(#g2)"/>
<linearGradient id="g4" gradientUnits="userSpaceOnUse" x1="0" y1="180" x2="0" y2="290"><stop offset="0" stop-color="#0a4f22"/><stop offset=".45" stop-color="#1d8f3e"/><stop offset="1" stop-color="#0b5a27"/></linearGradient>
<linearGradient id="g5" gradientUnits="userSpaceOnUse" x1="0" y1="305" x2="0" y2="350"><stop offset="0" stop-color="#f3c75a"/><stop offset=".6" stop-color="#c98a1b"/><stop offset="1" stop-color="#e9b84b"/></linearGradient>
<text x="1376" y="284" text-anchor="end" font-family="BilMont" font-weight="900" font-size="124" letter-spacing="-3" fill="url(#g4)" class="gt1">Certificate</text>
<text x="1338" y="348" text-anchor="end" font-family="BilMont" font-weight="800" font-size="52" fill="url(#g5)" class="gt2">OF ATTENDANCE</text>
<circle cx="155" cy="160" r="112" fill="url(#g2)"/><circle cx="155" cy="160" r="100" fill="#0f6b2f"/><circle cx="155" cy="160" r="94" fill="url(#g2)"/>
</svg>
<div class="ros"><img src="{{ url_for('static', filename='logo_full.jpg') }}" alt=""></div>
<div class="hex"><img src="{{ url_for('static', filename='logo_full.jpg') }}" alt=""></div>
<div class="t ar">مركز بيلسان للطب البديل</div>

<div class="pill"><div>THIS CERTIFICATE IS PROUDLY PRESENTED TO</div></div>
<div class="t nm">{{ d.name }}</div><div class="ln"></div>
<div class="t tx"><div class="l1">IN RECOGNITION OF ATTENDANCE AT THE TRAINING COURSE ENTITLED: {{ d.course }}</div>
<div class="l2">THAT WAS ORGANIZED BY {{ d.center }}{% if d.dates %} ON {{ d.dates }}{% endif %}{% if d.place %} IN {{ d.place }}{% endif %}.</div></div>
{% if signature %}<img class="sign" src="{{ signature }}" alt="">{% endif %}{% if stamp %}<img class="stamp" src="{{ stamp }}" alt="">{% endif %}
<div class="sl"></div><div class="t st">{{ d.signer_title }}</div><div class="t sn">{{ d.signer }}</div>
<div class="t no">N° {{ cert_no }}</div>
</div>{% endblock %}"""

TEMPLATES["certificate.html"] = r"""{% extends "base.html" %}{% block body %}
<style>
@page{size:A4 landscape;margin:0}
.cert{width:297mm;height:210mm;margin:0 auto;background:#fffdf7;position:relative;box-sizing:border-box;padding:12mm;
font-family:"Amiri","Traditional Arabic","Times New Roman",serif;color:#1f3d34}
.cert .b1{position:absolute;inset:8mm;border:3px solid #2a6153;border-radius:4px}
.cert .b2{position:absolute;inset:11mm;border:1.5px solid #c99a5b}
.cert .in{position:relative;height:100%;display:flex;flex-direction:column;align-items:center;padding:6mm 18mm;box-sizing:border-box;text-align:center}
.cert img.lg{height:30mm}
.cert .ttl{font-size:34pt;color:#2a6153;margin:3mm 0 2mm;font-weight:bold;letter-spacing:1px}
.cert .bod{font-size:17pt;line-height:2;max-width:230mm;margin:4mm auto}
.cert .ftr{font-size:12.5pt;color:#555;margin-top:2mm}
.cert .bot{margin-top:auto;width:100%;display:flex;justify-content:space-between;align-items:flex-end;font-size:13pt}
.cert .sig{position:relative;width:75mm;height:38mm;text-align:center}
.cert .sig img.st{position:absolute;left:8mm;top:4mm;height:32mm;opacity:.9}
.cert .sig img.sg{position:absolute;left:22mm;top:9mm;height:22mm}
.cert .no{position:absolute;top:2mm;left:4mm;font-size:10pt;color:#777}
[contenteditable]{outline:1px dashed #c99a5b;outline-offset:3px;border-radius:3px}
@media print{[contenteditable]{outline:none}.cert{margin:0}main{margin:0!important;padding:0!important;max-width:none}body{background:#fff!important}}
</style>
<div class="card noprint">
<div class="row" style="align-items:center">
<b>شهادة {{ t.name }} — {{ c.name }}</b>
{% if t.price - t.paid > 0 %}<span class="tag red">تنبيه: لم يُكمل الدفع (الباقي {{ (t.price - t.paid)|money }})</span>{% endif %}
{% if not stamp or not signature %}<span class="tag amber">الختم أو الإمضاء غير موجود — تضعه المديرة من الإعدادات</span>{% endif %}</div>
<p class="mut">اضغط على أي نص في الشهادة لتعديله مباشرة، ثم احفظ أو اطبع. التعديل يخص هذه الشهادة فقط.</p>
<form method="post" id="sv" class="row"><input type="hidden" name="title"><input type="hidden" name="body"><input type="hidden" name="footer">
<button class="btn" onclick="grab()">حفظ التعديلات</button>
<button type="button" class="btn gold" onclick="grab();fetch('',{method:'POST',body:new URLSearchParams({action:'printed'})});window.print()">طباعة الشهادة</button>
<button type="button" class="btn light" onclick="fs(1)">تكبير النص</button><button type="button" class="btn light" onclick="fs(-1)">تصغير النص</button>
{% if txt.custom %}<button class="btn light" name="action" value="reset" onclick="return confirm('الرجوع للنص الافتراضي؟')">النص الافتراضي</button>{% endif %}
<a class="btn light" href="{{ url_for('course_view', cid=c.id) }}">رجوع</a></form></div>
<div class="cert"><div class="b1"></div><div class="b2"></div>
<div class="in"><div class="no">رقم: <bdi dir="ltr">{{ cert_no }}</bdi></div>
<img class="lg" src="{{ url_for('static', filename='logo_full.jpg') }}" alt="">
<div style="font-size:15pt;margin-top:2mm">{{ center }}</div>
<div class="ttl" id="e_title" contenteditable="true">{{ txt.title }}</div>
<div class="bod" id="e_body" contenteditable="true">{{ txt.body }}</div>
<div class="ftr" id="e_footer" contenteditable="true">{{ txt.footer }}</div>
<div class="bot"><div contenteditable="true">حُرّر بـ {{ txt.place_date }}</div>
<div class="sig"><div contenteditable="true">{{ signer }}</div>
{% if stamp %}<img class="st" src="{{ stamp }}" alt="">{% endif %}{% if signature %}<img class="sg" src="{{ signature }}" alt="">{% endif %}</div></div></div></div>
<script>
function grab(){var f=document.getElementById('sv');f.title.value=document.getElementById('e_title').innerText.trim();
f.body.value=document.getElementById('e_body').innerText.trim();f.footer.value=document.getElementById('e_footer').innerText.trim()}
var sz=17;function fs(d){sz=Math.max(11,Math.min(26,sz+d));document.getElementById('e_body').style.fontSize=sz+'pt'}
</script>{% endblock %}"""

TEMPLATES["expenses.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}المصاريف{% if br %} — {{ branch_name(br) }}{% endif %}</h1>
<div class="card"><h2>{{ 'إخراج مبلغ من صندوق اليوم' if worker else 'تسجيل مصروف' }}</h2><form method="post" class="row">
{% if not worker %}<label>الفرع<select name="branch_id">{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>
<label>التاريخ<input type="date" name="day" value="{{ today }}"></label>{% endif %}
<label>الفئة<select name="category">{% for c in EXPENSE_CATS %}<option>{{ c }}</option>{% endfor %}</select></label>
<label>البيان<input name="description" style="width:240px" placeholder="مثلاً: كراء شهر نوفمبر"></label>
<label>المبلغ ({{ cur }})<input name="amount" required style="width:110px"></label>
{% if not worker %}<label>الدفع<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select></label>
<label style="flex-direction:row;align-items:center;gap:4px"><input type="checkbox" name="from_cash" value="1"> خرج من صندوق</label>
<label><select name="role">{% for k,v in PLACES.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select></label>{% endif %}
<button class="btn">تسجيل</button></form>{% if worker %}<p class="mut">المبلغ يخرج من صندوق اليوم ويظهر عند المديرة مع السبب.</p>{% endif %}</div>
{% if worker %}<div class="card"><h2>ما أخرجته اليوم</h2><table>{% for e in rows %}<tr><td>{{ e.category }}</td><td>{{ e.description or '' }}</td><td>{{ e.amount|money }}</td>
<td><form method="post"><input type="hidden" name="action" value="delete"><input type="hidden" name="id" value="{{ e.id }}"><button class="btn red sm">حذف</button></form></td></tr>{% else %}<tr><td class="mut">لا شيء</td></tr>{% endfor %}</table></div>{% else %}
<div class="card"><form class="row"><label>الشهر<input type="month" name="month" value="{{ mm }}"></label>{{ branch_filter(br) }}
<label>الفئة<select name="cat"><option value="">الكل</option>{% for c in EXPENSE_CATS %}<option {{ 'selected' if cat==c }}>{{ c }}</option>{% endfor %}</select></label>
<button class="btn light">عرض</button></form></div>
<div class="grid" style="margin-bottom:16px"><div class="stat"><div class="l">مجموع المصاريف ({{ mm }})</div><div class="n">{{ total|money }} {{ cur }}</div></div>
<div class="stat"><div class="l">حسب الفئة</div>{% for k,v in by_cat %}<div>{{ k }}: <b>{{ v|money }}</b></div>{% else %}<div class="mut">لا شيء</div>{% endfor %}</div></div>
<div class="card"><table><tr><th>التاريخ</th>{% if not br %}<th>الفرع</th>{% endif %}<th>الفئة</th><th>البيان</th><th>الدفع</th><th>المبلغ</th><th></th></tr>
{% for e in rows %}<tr><td>{{ e.day }}</td>{% if not br %}<td>{{ e.branch }}</td>{% endif %}<td>{{ e.category }}</td><td>{{ e.description or '' }}</td><td>{{ METHODS.get(e.method, e.method or '') }}</td><td><b>{{ e.amount|money }}</b></td>
<td><form method="post" onsubmit="return confirm('حذف المصروف؟')"><input type="hidden" name="action" value="delete"><input type="hidden" name="id" value="{{ e.id }}"><button class="btn red sm">حذف</button></form></td></tr>
{% else %}<tr><td colspan="7" class="mut">لا توجد مصاريف</td></tr>{% endfor %}</table></div>{% endif %}{% endblock %}"""

TEMPLATES["bars.html"] = r"""{% set m = (items|map(attribute=1)|max) if items else 1 %}{% for k,v in items %}
<div style="display:flex;align-items:center;gap:8px;margin:5px 0"><div style="width:150px;font-size:13px">{{ k }}</div>
<div style="flex:1;background:#efe2cf;border-radius:4px;height:18px"><div style="width:{{ (v/(m or 1)*100)|round(1) }}%;background:{{ color or '#2a6153' }};height:18px;border-radius:4px"></div></div>
<div style="width:110px;text-align:left;font-size:13px"><b>{{ v|money }}</b></div></div>{% else %}<div class="mut">لا شيء</div>{% endfor %}"""

TEMPLATES["reports.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}التقارير{% if br %} — {{ branch_name(br) }}{% endif %}</h1>
<div class="card noprint"><form class="row"><label>الشهر<input type="month" name="month" value="{{ mm or '' }}"></label>
<span class="mut">أو</span><label>من<input type="date" name="from" value="{{ d1 if not mm else '' }}"></label><label>إلى<input type="date" name="to" value="{{ d2 if not mm else '' }}"></label>
{{ branch_filter(br) }}<button class="btn light">عرض</button><button type="button" class="btn gold" onclick="window.print()">طباعة</button>
<a class="btn" href="{{ url_for('day_report') }}">تقرير اليوم</a><a class="btn" href="{{ url_for('month_report', month=mm or d1[:7]) }}">تقرير الشهر في ورقة</a><a class="btn light" href="{{ url_for('services_profit', month=mm or None) }}">فائدة كل خدمة</a></form></div>
<p class="mut">الفترة: {{ d1 }} ← {{ d2 }}</p>
<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">المداخيل</div><div class="n">{{ r.income|money }}</div><div class="mut">{{ r.n_pay }} عملية</div></div>
<div class="stat"><div class="l">المصاريف</div><div class="n" style="color:#b3261e">{{ r.expense|money }}</div></div>
<div class="stat" style="border-top-color:#2a6153"><div class="l">الربح الصافي (المداخيل − المصاريف)</div><div class="n" style="color:{{ '#1f4d43' if r.profit>=0 else '#b3261e' }}">{{ r.profit|money }}</div></div>
<div class="stat"><div class="l">الزبائن</div><div class="n">{{ r.served }}</div><div class="mut">جدد: {{ r.new_clients }} · ديون الزبائن الحالية: {{ r.debts|money }}</div></div></div>
<div class="card"><h2>المداخيل اليومية</h2>
<div style="display:flex;align-items:flex-end;gap:2px;height:160px;border-bottom:1px solid #e2d3bd">
{% for d,v in r.days %}<div title="{{ d }}: {{ v|money|striptags }}" style="flex:1;background:#2a6153;height:{{ (v/r.max_day*100)|round(1) }}%;min-height:{{ 1 if v else 0 }}px;border-radius:2px 2px 0 0"></div>{% endfor %}</div>
<div class="mut" style="display:flex;justify-content:space-between"><span>{{ r.days[0][0] if r.days }}</span><span>{{ r.days[-1][0] if r.days }}</span></div></div>
<div class="card"><h2>آخر 6 أشهر: المداخيل والمصاريف</h2>
{% for k,a,b in months %}<div style="display:flex;align-items:center;gap:8px;margin:6px 0"><div style="width:80px">{{ k }}</div>
<div style="flex:1"><div style="width:{{ (a/mx*100)|round(1) }}%;background:#2a6153;height:12px;border-radius:3px"></div><div style="width:{{ (b/mx*100)|round(1) }}%;background:#c0392b;height:12px;border-radius:3px;margin-top:2px"></div></div>
<div style="width:220px;font-size:13px">{{ a|money }} / <span style="color:#b3261e">{{ b|money }}</span> = <b>{{ (a-b)|money }}</b></div></div>{% endfor %}
<p class="mut"><span style="color:#2a6153">■</span> المداخيل · <span style="color:#c0392b">■</span> المصاريف</p></div>
<div class="grid">
<div class="card"><h2>المداخيل حسب القسم</h2>{% with items=r.by_dept, color=None %}{% include "bars.html" %}{% endwith %}</div>
<div class="card"><h2>حسب النوع</h2>{% with items=r.by_kind, color='#c99a5b' %}{% include "bars.html" %}{% endwith %}</div>
{% if not br %}<div class="card"><h2>حسب الفرع</h2>{% with items=r.by_branch, color=None %}{% include "bars.html" %}{% endwith %}
<h2 style="margin-top:12px">مصاريف كل فرع</h2>{% with items=r.exp_branch, color='#c0392b' %}{% include "bars.html" %}{% endwith %}</div>{% endif %}
<div class="card"><h2>المصاريف حسب الفئة</h2>{% with items=r.exp_cat, color='#c0392b' %}{% include "bars.html" %}{% endwith %}</div>
<div class="card"><h2>طرق الدفع</h2>{% with items=r.by_method, color='#c99a5b' %}{% include "bars.html" %}{% endwith %}</div></div>
<div class="card"><h2>أكثر الخدمات طلبًا</h2><table><tr><th>الخدمة</th><th>العدد</th><th>المداخيل</th></tr>
{% for s in r.top_services %}<tr><td>{{ item_ic(s.name) }}{{ s.name }}</td><td>{{ '%g'|format(s.n or 0) }}</td><td>{{ s.rev|money }}</td></tr>{% else %}<tr><td colspan="3" class="mut">لا شيء</td></tr>{% endfor %}</table></div>
<div class="card"><h2>أكثر المنتجات مبيعًا</h2><table><tr><th>المنتج</th><th>الكمية</th><th>المبيعات</th><th>الربح (البيع − الشراء)</th></tr>
{% for p in r.top_products %}<tr><td>{{ item_ic(p.name, 'product') }}{{ p.name }}</td><td>{{ '%g'|format(p.q) }}</td><td>{{ p.rev|money }}</td><td>{{ p.margin|money }}</td></tr>{% else %}<tr><td colspan="4" class="mut">لا شيء</td></tr>{% endfor %}</table>
<p class="mut">تكلفة المنتجات المباعة في الفترة: {{ r.cogs|money }} {{ cur }} (حسب سعر الشراء المسجل).</p></div>{% endblock %}"""

TEMPLATES["debts.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}ديون الزبائن{% if br %} — {{ branch_name(br) }}{% endif %}</h1>
{% if cu.role=='admin' %}<div class="card"><form class="row">{{ branch_filter(br) }}<button class="btn light">عرض</button></form>
<div class="stat" style="margin-top:10px;max-width:320px"><div class="l">مجموع الديون</div><div class="n">{{ total|money }} {{ cur }}</div></div></div>{% endif %}
<div class="card"><p class="mut">عندما يدفع الزبون أقل من المستحق عند التحصيل، يُسجَّل الباقي هنا دينًا عليه حتى يسدده.</p>
<table><tr><th>الزبون</th><th>الهاتف</th>{% if not br %}<th>الفرع</th>{% endif %}<th>التاريخ</th><th>البيان</th><th>الدين</th><th>تسديد</th></tr>
{% for d in rows %}<tr><td><a href="{{ url_for('client_view', cid=d.client_id) }}">{{ d.client or '-' }}</a></td><td>{{ d.phone or '' }}</td>{% if not br %}<td>{{ d.branch }}</td>{% endif %}
<td>{{ d.created_at[:10] }}</td><td>{{ d.description }}</td><td><b>{{ d.amount|money }}</b></td>
<td><form method="post" style="display:inline-flex;gap:4px"><input type="hidden" name="id" value="{{ d.id }}"><input name="paid" value="{{ '%g'|format(d.amount) }}" style="width:85px">
<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select><button class="btn sm">تسديد</button></form></td></tr>
{% else %}<tr><td colspan="7" class="mut">لا توجد ديون</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["consent.html"] = r"""{% extends "base.html" %}{% block body %}
<style>@page{size:A4 portrait;margin:14mm}
.cs{max-width:190mm;margin:0 auto;background:#fff;padding:10mm;color:#1f2a26;font-size:12.5pt;line-height:1.9}
.cs h2{text-align:center;color:#1f4d43;font-size:17pt;margin:4mm 0}
.cs table td{border:1px solid #ddd;padding:5px 8px}
.cs .sg{display:flex;justify-content:space-between;margin-top:14mm}.cs .sg div{width:45%;border-top:1px solid #333;padding-top:4px;text-align:center}
[contenteditable]{outline:1px dashed #c99a5b;outline-offset:2px}
@media print{[contenteditable]{outline:none}body{background:#fff!important}.cs{padding:0}main{margin:0!important}}</style>
<div class="card noprint"><form class="row"><label>الإجراء<input name="procedure" value="{{ proc if proc[0]!='.' else '' }}" list="procs" style="width:280px"></label>
<datalist id="procs">{% for s in services %}<option value="{{ s.name }}">{% endfor %}</datalist><button class="btn light">تحديث</button>
<button type="button" class="btn gold" onclick="fetch('',{method:'POST',body:new URLSearchParams({procedure:'{{ proc }}'})});window.print()">طباعة</button>
<a class="btn light" href="{{ url_for('client_view', cid=c.id) }}">رجوع</a></form>
<p class="mut">اضغط على أي نص لتعديله قبل الطبع. النص الافتراضي تعدّله المديرة من الإعدادات. يُنصح بمراجعة النص مع مختص قانوني.</p></div>
<div class="cs">
<div style="display:flex;align-items:center;gap:12px;border-bottom:2px solid #c99a5b;padding-bottom:6px">
<img src="{{ url_for('static', filename='logo_full.jpg') }}" style="width:60px;border-radius:6px"><div><b>{{ center }}</b></div>
<div style="margin-inline-start:auto">التاريخ: {{ vals.date }}</div></div>
<h2 contenteditable="true">{{ title }}</h2>
<table style="width:100%;border-collapse:collapse;margin-bottom:5mm"><tr><td>الاسم واللقب: <b>{{ c.name }}</b></td><td>تاريخ الميلاد: {{ vals.birth_date }}</td><td>الهاتف: {{ c.phone or '' }}</td></tr>
<tr><td colspan="3" contenteditable="true">الإجراء: <b>{{ proc }}</b></td></tr>
<tr><td colspan="3">أمراض مزمنة: {{ c.chronic or 'لا يوجد' }} — حساسية: {{ c.allergies or 'لا يوجد' }} — أدوية: {{ c.medications or 'لا يوجد' }}</td></tr></table>
<div contenteditable="true">{% for l in lines %}<div>{{ l }}</div>{% endfor %}</div>
<div class="sg"><div>إمضاء الزبون(ة)<br>(مع عبارة «قرأت وفهمت ووافقت»)</div><div>إمضاء المعالج(ة) وختم المركز</div></div>
</div>{% endblock %}"""

TEMPLATES["calendar.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}جدول الغرف الأسبوعي — {{ branch_name(br) }}</h1>
<div class="row noprint" style="margin-bottom:12px"><a class="btn light" href="?week={{ prev }}&branch={{ br }}">→ الأسبوع السابق</a>
<a class="btn light" href="?branch={{ br }}">هذا الأسبوع</a><a class="btn light" href="?week={{ next }}&branch={{ br }}">الأسبوع القادم ←</a>
{% if cu.role=='admin' %}<form class="row"><select name="branch" onchange="this.form.submit()">{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select><input type="hidden" name="week" value="{{ days[0] }}"></form>{% endif %}
<button class="btn light" onclick="window.print()">طباعة</button></div>
<div class="card" style="overflow-x:auto"><table style="min-width:900px;table-layout:fixed"><tr><th style="width:120px">الغرفة</th>
{% set dn = ['الإثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت','الأحد'] %}
{% for d in days %}<th style="{{ 'background:#e4ab74' if d.isoformat()==today }}">{{ dn[d.weekday()] }}<div class="mut">{{ d.strftime('%d/%m') }}</div></th>{% endfor %}</tr>
{% for r in rooms %}<tr><td><b>{{ r.name }}</b></td>
{% for d in days %}<td style="vertical-align:top;padding:4px">{% for a in grid.get((r.id, d.isoformat()), []) %}
<a href="{{ url_for('plan_view', pid=a.plan_id) if a.plan_id else url_for('client_view', cid=a.client_id) }}" style="display:block;text-decoration:none;margin-bottom:4px;padding:4px 6px;border-radius:6px;font-size:12px;
background:{{ '#e3efe8' if a.status=='done' else '#fbeedd' if a.status=='scheduled' else '#eee' }};color:#1f2a26;border-inline-start:3px solid {{ '#2a6153' if a.status=='done' else '#c99a5b' }}">
<b>{{ a.start_at[11:16] }}</b> {{ a.client }}<div class="mut" style="font-size:11px">{{ a.plan_title or a.service or '' }}{% if a.plan_id %} · حصة {{ a.session_no }}{% endif %} · {{ a.dur }} د</div></a>
{% endfor %}</td>{% endfor %}</tr>{% endfor %}</table></div>
<p class="mut">المدة حسب الخدمة (تُحدد في «الخدمات والأسعار»). البرنامج يمنع حجز موعدين متداخلين في نفس الغرفة.</p>{% endblock %}"""

TEMPLATES["sms_campaign.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}إرسال رسالة</h1>
<form method="post" id="smsf">
<div class="card"><h2>1. الرسالة</h2>
<div class="row"><label>نص جاهز<select id="tpl" onchange="if(this.value){document.getElementById('msg').value=TPL[this.value];cnt()}">
<option value="">— اكتبي رسالتك —</option><option value="reminder">تذكير بموعد</option><option value="morning">تذكير صباح الموعد</option>
<option value="confirm">تأكيد الحجز</option><option value="birthday">تهنئة بعيد الميلاد</option></select></label></div>
<p><label>نص الرسالة<textarea id="msg" name="message" rows="3" oninput="cnt()" placeholder="مثلاً: {name}، تخفيض 20% على جلسات الليزر هذا الأسبوع في {center}">{{ msg }}</textarea></label></p>
<p class="mut">{name} اسم الزبون، {center} المركز، {branch} الفرع، {date} و{time} تاريخ الموعد وساعته (عند اختيار «موعدهم غدًا/اليوم»). <b id="len"></b></p></div>
<div class="card"><h2>2. اختاري الزبائن</h2>
<div class="row"><label>من<select name="kind">{% for k,v in SMS_FILTERS.items() %}<option value="{{ k }}" {{ 'selected' if kind==k }}>{{ v }}</option>{% endfor %}</select></label>
<label>الفرع<select name="branch"><option value="">كل الفروع</option>{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if f.get('branch')==b.id|string }}>{{ b.name }}</option>{% endfor %}</select></label>
<label>القسم<select name="dept"><option value="">الكل</option>{% for k,v in DEPTS.items() %}<option value="{{ k }}" {{ 'selected' if f.get('dept')==k }}>{{ v }}</option>{% endfor %}</select></label>
<label>الجنس<select name="gender"><option value="">الكل</option>{% for g in ('ذكر','أنثى') %}<option {{ 'selected' if f.get('gender')==g }}>{{ g }}</option>{% endfor %}</select></label>
<label>بحث بالاسم أو الهاتف<input name="q" value="{{ f.get('q','') }}"></label>
<button class="btn light" name="action" value="filter">عرض</button></div>
<div class="row" style="margin:10px 0"><button type="button" class="btn light sm" onclick="pk(true)">تحديد الكل</button>
<button type="button" class="btn light sm" onclick="pk(false)">إلغاء التحديد</button><b id="nsel"></b></div>
<table><tr><th style="width:40px"></th><th>الزبون</th><th>الهاتف</th><th>الفرع</th>{% if kind in ('tomorrow','today') %}<th>الموعد</th>{% endif %}</tr>
{% for r in rows %}<tr><td><input type="checkbox" name="pick" value="{{ r.id }}:{{ r.aid or '' }}" onchange="ns()" {{ 'checked' if (r.id|string ~ ':' ~ (r.aid or '')) in request.form.getlist('pick') }}></td>
<td>{{ r.name }}</td><td dir="ltr">{{ r.phone }}</td><td>{{ r.branch or '' }}</td>{% if kind in ('tomorrow','today') %}<td>{{ r.start_at[11:16] }}</td>{% endif %}</tr>
{% else %}<tr><td colspan="5" class="mut">لا يوجد زبائن بهذه الشروط</td></tr>{% endfor %}</table>
<p><label>أرقام أخرى (اختياري، افصلي بينها بفاصلة)<input name="extra" value="{{ f.get('extra','') }}" style="width:100%" dir="ltr" placeholder="0661..., 0770..."></label></p></div>
<div class="card">{% if sample %}<p>مثال: <i>{{ sample }}</i></p>{% endif %}
<button class="btn gold" name="action" value="send" onclick="return confirm('إرسال الرسالة إلى '+sel()+' شخص؟')">إرسال للمحددين</button></div></form>
<script>var TPL={{ tpls|tojson }};
function boxes(){return document.querySelectorAll('input[name=pick]')}
function sel(){var n=0;boxes().forEach(function(b){if(b.checked)n++});var e=document.querySelector('input[name=extra]').value.split(/[,\s،;]+/).filter(function(x){return x}).length;return n+e}
function ns(){document.getElementById('nsel').textContent='المحددون: '+sel()}
function pk(v){boxes().forEach(function(b){b.checked=v});ns()}
function cnt(){var t=document.getElementById('msg').value,ar=/[\u0600-\u06FF]/.test(t),per=ar?70:160,n=Math.max(1,Math.ceil(t.length/per));
document.getElementById('len').textContent=t.length+' حرفًا = '+n+' رسالة لكل زبون'}
document.querySelector('input[name=extra]').addEventListener('input',ns);ns();cnt();</script>{% endblock %}"""

TEMPLATES["suppliers.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}الموردون</h1>
<div class="row" style="margin-bottom:12px"><a class="btn" href="{{ url_for('purchase_new') }}">＋ مشتريات جديدة</a><a class="btn light" href="{{ url_for('purchases') }}">كل الطلبيات</a></div>
<div class="card"><h2>{{ 'تعديل مورد' if edit else 'مورد جديد' }}</h2><form method="post" class="row">{% if edit %}<input type="hidden" name="id" value="{{ edit.id }}">{% endif %}
<label>الاسم<input name="name" value="{{ edit.name if edit else '' }}" required></label><label>الهاتف<input name="phone" value="{{ edit.phone or '' if edit else '' }}"></label>
<label>العنوان<input name="address" value="{{ edit.address or '' if edit else '' }}"></label><label>ملاحظات (ماذا يبيع)<input name="notes" value="{{ edit.notes or '' if edit else '' }}" style="width:220px"></label>
{% if edit %}<label>الحالة<select name="active"><option value="1">نشط</option><option value="0" {{ 'selected' if not edit.active }}>موقوف</option></select></label>{% endif %}
<button class="btn">حفظ</button></form></div>
<div class="card"><table><tr><th>المورد</th><th>الهاتف</th><th>ملاحظات</th><th>مجموع المشتريات</th><th>المدفوع</th><th>الباقي له</th><th></th></tr>
{% for s in rows %}<tr class="{{ 'cx' if not s.active }}"><td><span class="itm">{{ ic('truck') }}</span><b>{{ s.name }}</b></td><td>{{ s.phone or '' }}</td><td class="mut">{{ s.notes or '' }}</td>
<td>{{ s.total|money }}</td><td>{{ s.paid|money }}</td><td>{% if s.rest>0 %}<span class="tag red">{{ s.rest|money }}</span>{% else %}<span class="tag">0</span>{% endif %}</td>
<td><a class="btn light sm" href="{{ url_for('purchases', supplier=s.id) }}">الطلبيات</a> <a class="btn light sm" href="?edit={{ s.id }}">تعديل</a></td></tr>
{% else %}<tr><td colspan="7" class="mut">لا يوجد موردون</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["purchases.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}طلبيات الشراء</h1>
<div class="row" style="margin-bottom:12px"><a class="btn" href="{{ url_for('purchase_new') }}">＋ مشتريات جديدة</a><a class="btn gold" href="{{ url_for('purchase_auto') }}">{{ ic('truck') }} طلبية أوتوماتيكية (المواد التي قاربت على النفاد)</a>{% if cu.role=='admin' %}<a class="btn light" href="{{ url_for('suppliers') }}">الموردون</a>{% endif %}</div>
<div class="card"><form class="row" style="margin-bottom:10px">{{ branch_filter(br) }}<button class="btn light">عرض</button></form>
<table><tr><th>#</th><th>التاريخ</th><th>المورد</th>{% if not br %}<th>الفرع</th>{% endif %}<th>أدخلها</th><th>المجموع</th><th>المدفوع</th><th>الحالة</th></tr>
{% for p in rows %}<tr class="{{ 'cx' if p.status=='cancelled' }}"><td><a href="{{ url_for('purchase_view', pid=p.id) }}">{{ p.id|rid }}</a></td><td>{{ p.day }}</td><td>{{ p.supplier or '-' }}</td>{% if not br %}<td>{{ p.branch }}</td>{% endif %}<td>{{ p.by_name or '' }}</td>
<td>{{ p.total|money }}</td><td>{{ p.paid|money }}</td><td><span class="tag {{ 'amber' if p.status=='ordered' else '' }}">{{ PURCHASE_STATUS[p.status] }}</span></td></tr>
{% else %}<tr><td colspan="8" class="mut">لا توجد طلبيات</td></tr>{% endfor %}</table></div>
{% if who %}<div class="card"><h2>{{ ic('key') }}من يستطيع إدخال المشتريات؟</h2>
<p class="mut">شغّل أو أوقف لكل مكان. يصل لحاسوبه في ثوانٍ. «الدفع من الصندوق» يسمح له بتسجيل المبلغ الذي دفعه للمورد كمصروف.</p>
<style>.sw{position:relative;display:inline-block;width:46px;height:24px}.sw input{opacity:0;width:0;height:0}
.sl{position:absolute;inset:0;background:#cfc6b8;border-radius:24px;cursor:pointer;transition:.2s}
.sl:before{content:"";position:absolute;width:18px;height:18px;right:3px;top:3px;background:#fff;border-radius:50%;transition:.2s}
.sw input:checked+.sl{background:#2a6153}.sw input:checked+.sl:before{transform:translateX(-22px)}</style>
<table><tr><th>الفرع</th><th>المكان</th><th style="text-align:center">إدخال واستلام المشتريات</th><th style="text-align:center">الدفع من الصندوق (مصاريف)</th></tr>
{% for w in who %}<tr><td>{{ w.branch }}</td><td>{{ w.place }}</td>
{% for k in ('purchases','expenses') %}<td style="text-align:center"><label class="sw"><input type="checkbox" {{ 'checked' if w[k] }}
 onchange="var c=this;fetch('{{ url_for('permissions') }}',{method:'POST',headers:{'X-Requested-With':'fetch','Content-Type':'application/x-www-form-urlencoded'},body:'branch_id={{ w.branch_id }}&role={{ w.role }}&perm={{ k }}&enabled='+(c.checked?1:0)}).then(function(r){if(!r.ok)throw 0}).catch(function(){c.checked=!c.checked;alert('تعذّر الحفظ')})"><span class="sl"></span></label></td>{% endfor %}</tr>{% endfor %}</table></div>{% endif %}
{% endblock %}"""

TEMPLATES["purchase_new.html"] = r"""{% extends "base.html" %}{% block body %}
{% set can_cost = cu.role=='admin' or perm('cost_prices') %}
<h1>{{ page_icon() }}مشتريات جديدة</h1>
<div class="card"><form method="post" id="pf">
<div class="row"><label style="font-size:17px;flex-direction:row;align-items:center;gap:6px"><input type="radio" name="received" value="1" checked onchange="md()"> <b>السلعة وصلت الآن</b> (تدخل المخزون مباشرة)</label>
<label style="font-size:17px;flex-direction:row;align-items:center;gap:6px"><input type="radio" name="received" value="0" onchange="md()"> طلبية للمورد (تصل لاحقًا)</label></div>
<div class="row" style="margin-top:8px"><label>المورد<select name="supplier_id"><option value="">—</option>{% for s in sups %}<option value="{{ s.id }}">{{ s.name }}</option>{% endfor %}</select></label>
{% if cu.role=='admin' %}<a class="btn light sm" href="{{ url_for('suppliers') }}">+ مورد جديد</a>
<label>للفرع<select name="branch_id">{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>{% endif %}
<label>التاريخ<input type="date" name="day" value="{{ today }}"></label><label>ملاحظة<input name="notes" placeholder="رقم الفاتورة..."></label></div>
<datalist id="pl">{% for p in prods %}<option value="{{ p.name }}">{% endfor %}</datalist>
{% set can_price = cu.role=='admin' or perm('sale_prices') %}
<table style="margin-top:12px" id="lines"><tr><th>المنتج (اكتبي أول حروف الاسم)</th><th>الكمية</th>{% if can_cost %}<th class="cc">سعر الشراء للوحدة</th><th class="cc">المجموع</th>{% endif %}{% if can_price %}<th>سعر البيع</th>{% endif %}<th></th></tr></table>
{% if can_price %}<p class="mut">سعر البيع يظهر كما هو الآن: إذا غلا سعر الشراء، غيّري سعر البيع هنا ويتغيّر في البرنامج كله.</p>{% endif %}
<p><button type="button" class="btn light sm" onclick="addLine()">＋ سطر</button>
<button type="button" class="btn gold sm" onclick="qpShow(true)">{{ ic('products') }} منتج جديد غير مسجّل</button></p>
{% if can_cost %}<p style="font-size:18px" class="cc">مجموع الفاتورة: <b id="gt">0</b> {{ cur }}</p>{% endif %}
<div class="row" id="paybox">{% if perm('expenses') %}<label>المدفوع للمورد الآن<input name="paid_now" style="width:110px" placeholder="0"></label>
<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select>{% endif %}</div>
<p><button class="btn gold" id="sb">💾 حفظ وإدخال المخزون</button></p></form></div>
{% include "quick_product.html" %}
<script>
var P={{ prods|tojson }}, PRE={{ pre|tojson }}, QP_NEED_PRICE=false, CC={{ 'true' if can_cost else 'false' }}, CP={{ 'true' if can_price else 'false' }};
function byName(n){n=(n||'').trim();return P.find(function(p){return p.name==n})}
function md(){var r=document.querySelector('input[name=received]:checked').value=='1';document.getElementById('paybox').style.display=r?'':'none';
 document.getElementById('sb').textContent=r?'💾 حفظ وإدخال المخزون':'💾 حفظ الطلبية'}
function tot(){var g=0;document.querySelectorAll('#lines tr.l').forEach(function(r){var q=parseFloat((r.querySelector('.q')||{}).value)||0,c=parseFloat((r.querySelector('.c')||{}).value)||0;
 if(CC){r.querySelector('.t').textContent=(q*c).toLocaleString('fr-FR');g+=q*c}
 var s=r.querySelector('.s');if(s){var low=c>0&&parseFloat(s.value)>0&&parseFloat(s.value)<c;s.style.borderColor=low?'#b3261e':'';s.style.background=low?'#fdecea':'';s.title=low?'سعر البيع أقل من سعر الشراء':''}});
 if(CC)document.getElementById('gt').textContent=g.toLocaleString('fr-FR')}
function addLine(pid,q){var t=document.getElementById('lines'),r=t.insertRow();r.className='l';var p=P.find(function(x){return x.id==pid});
 r.innerHTML='<td><input class="pn" list="pl" style="min-width:260px" placeholder="اسم المنتج" value="'+(p?p.name.replace(/"/g,'&quot;'):'')+'"><input type="hidden" name="product_id" value="'+(p?p.id:'')+'"></td>'+
 '<td><input name="qty" class="q" type="number" min="0" step="any" style="width:80px" value="'+(q||'')+'"></td>'+
 (CC?'<td><input name="cost" class="c" type="number" min="0" step="any" style="width:100px" value="'+(p&&p.cost_price?p.cost_price:'')+'"></td><td class="t">0</td>':'')+
 (CP?'<td><input name="sale" class="s" type="number" min="0" step="any" style="width:100px" value="'+(p&&p.price?p.price:'')+'"></td>':'')+
 '<td><button type="button" class="btn red sm">×</button></td>';
 var pn=r.querySelector('.pn'),h=r.querySelector('input[type=hidden]');
 pn.onchange=function(){var x=byName(pn.value);h.value=x?x.id:'';pn.style.borderColor=x||!pn.value?'':'#b3261e';
  if(x&&CC){var c=r.querySelector('.c');if(!c.value&&x.cost_price)c.value=x.cost_price}
  if(x&&CP){var s=r.querySelector('.s');if(!s.value&&x.price)s.value=x.price}tot();
  if(x&&r===t.rows[t.rows.length-1])addLine()};
 r.querySelectorAll('input').forEach(function(i){i.addEventListener('input',tot)});
 r.querySelector('button').onclick=function(){r.remove();tot()}}
function qpDone(p,existed){if(!P.find(function(x){return x.id==p.id}))P.push(p);
 var o=document.createElement('option');o.value=p.name;document.getElementById('pl').appendChild(o);
 var empty=[].find.call(document.querySelectorAll('#lines tr.l'),function(r){return !r.querySelector('input[type=hidden]').value});
 if(empty){var pn=empty.querySelector('.pn');pn.value=p.name;pn.onchange()}else addLine(p.id)}
document.getElementById('pf').onsubmit=function(){var bad=[].some.call(document.querySelectorAll('#lines tr.l'),function(r){return r.querySelector('.pn').value.trim()&&!r.querySelector('input[type=hidden]').value});
 if(bad){alert('منتج غير موجود في القائمة (بالأحمر). اختاريه من الاقتراحات أو أضيفيه كمنتج جديد');return false}return true};
if(PRE.length){PRE.forEach(function(x){addLine(x[0],x[1])})}addLine();addLine();md();
</script>{% endblock %}"""
TEMPLATES["purchase_view.html"] = r"""{% extends "base.html" %}{% block body %}
<div class="row noprint" style="margin-bottom:12px"><a class="btn light" href="{{ url_for('purchases') }}">رجوع</a><button class="btn gold" onclick="window.print()">طباعة الطلبية للمورد</button></div>
<div class="card">
<div style="display:flex;align-items:center;gap:12px;border-bottom:2px solid #c99a5b;padding-bottom:8px;margin-bottom:10px">
<img src="{{ url_for('static', filename='logo_full.jpg') }}" style="width:64px;border-radius:6px"><div><b>{{ center }}</b><div class="mut">{{ p.branch }}</div></div>
<div style="margin-inline-start:auto;text-align:left"><b>طلبية شراء رقم {{ p.id|rid }}</b><div>{{ p.day }}</div></div></div>
<p>المورد: <b>{{ p.supplier or '-' }}</b> {{ p.sphone or '' }} {{ p.saddress or '' }} — الحالة: <span class="tag amber">{{ PURCHASE_STATUS[p.status] }}</span>{% if p.notes %} — {{ p.notes }}{% endif %}</p>
<form method="post">
{% set can_price = cu.role=='admin' or perm('sale_prices') %}{% set can_cost = cu.role=='admin' or perm('cost_prices') %}
<table><tr><th>المنتج</th><th>الكمية المطلوبة</th>{% if p.status=='ordered' %}<th class="noprint">الكمية التي وصلت</th>{% if can_price %}<th class="noprint">سعر البيع</th>{% endif %}{% if can_cost %}<th class="noprint">سعر الشراء للوحدة</th>{% endif %}
{% elif can_cost %}<th>سعر الشراء</th><th>المجموع</th>{% endif %}</tr>
{% for i in items %}<tr><td>{{ i.name }}</td>
<td>{% if p.status=='ordered' %}<input name="q_{{ i.id }}" value="{{ '%g'|format(i.qty) }}" style="width:70px">{% else %}{{ '%g'|format(i.qty) }}{% endif %}</td>
{% if p.status=='ordered' %}<td class="noprint"><input name="rq_{{ i.id }}" value="{{ '%g'|format(i.qty) }}" style="width:70px" title="إذا وصلت أقل، اكتب الكمية الحقيقية"></td>
{% if can_price %}<td class="noprint"><input name="sp_{{ i.id }}" value="{{ '%g'|format(i.price or 0) }}" style="width:90px" title="سعر البيع الحالي: عدّله إن تغيّر"></td>{% endif %}
{% if can_cost %}<td class="noprint"><input name="rc_{{ i.id }}" value="{{ '%g'|format(i.unit_cost or i.cost_price or 0) if (i.unit_cost or i.cost_price) else '' }}" placeholder="من فاتورة المورد" style="width:110px" title="سعر الشراء للوحدة من فاتورة المورد"></td>{% endif %}
{% elif can_cost %}<td>{{ i.unit_cost|money }}</td><td>{{ (i.qty*i.unit_cost)|money }}</td>{% endif %}</tr>{% endfor %}
{% if can_cost and p.status!='ordered' and total %}<tr style="background:#efe2cf"><td colspan="3"><b>المجموع</b></td><td><b>{{ total|money }} {{ cur }}</b></td></tr>{% endif %}</table>
{% if p.status=='ordered' %}<div class="row noprint" style="margin-top:12px"><button class="btn light" name="action" value="edit">حفظ تعديل الطلبية</button>
{% if perm('expenses') %}<label>المدفوع للمورد الآن (من الصندوق)<input name="paid_now" style="width:100px" placeholder="0"></label>{% endif %}
<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select>
<button class="btn gold" name="action" value="receive" onclick="return confirm('تأكيد استلام السلعة؟ تُضاف الكميات إلى مخزون الفرع')">استلام السلعة</button>
<button class="btn red" name="action" value="cancel" onclick="return confirm('إلغاء الطلبية؟')">إلغاء</button></div>
<p class="mut noprint">عند الاستلام: اكتب الكمية التي وصلت فعلًا (قد تكون أقل من المطلوبة)، و{% if can_cost %}سعر الشراء من فاتورة المورد، و{% endif %}عدّل سعر البيع إن تغيّر. تُضاف الكميات إلى المخزون، وأي تغيير في السعر يظهر للمديرة.</p>{% endif %}
</form>
{% if p.status=='received' and total %}<p>المدفوع للمورد: <b>{{ paid|money }}</b> — الباقي: <b style="color:{{ '#b3261e' if total-paid>0 else 'inherit' }}">{{ (total-paid)|money }}</b></p>
{% if total-paid > 0 and cu.role=='admin' %}<form method="post" class="row noprint"><input type="hidden" name="action" value="pay"><label>دفع للمورد<input name="amount" value="{{ '%g'|format(total-paid) }}" style="width:100px"></label>
<select name="method">{% for k,v in METHODS.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select><button class="btn">تسجيل الدفع</button></form>{% endif %}{% endif %}
<div class="mut" style="margin-top:20px">{{ now }}</div></div>{% endblock %}"""

TEMPLATES["permissions.html"] = r"""{% extends "base.html" %}{% block body %}
<style>.sw{position:relative;display:inline-block;width:46px;height:24px}.sw input{opacity:0;width:0;height:0}
.sl{position:absolute;inset:0;background:#cfc6b8;border-radius:24px;cursor:pointer;transition:.2s}
.sl:before{content:"";position:absolute;width:18px;height:18px;right:3px;top:3px;background:#fff;border-radius:50%;transition:.2s}
.sw input:checked+.sl{background:#2a6153}.sw input:checked+.sl:before{transform:translateX(-22px)}
td.c{text-align:center}</style>
<h1>{{ page_icon() }}صلاحيات العمال</h1>
<div class="card mut">كل مكان (استقبال، غرفة ليزر، غرفة تجميل) في كل فرع له صلاحياته. كل من يعمل في ذلك المكان يأخذها.
المهمة المغلقة تختفي من شاشة العامل ولا يستطيع فتحها. التغيير يظهر في حاسوب العامل خلال ثوانٍ (إذا كان متصلًا)، وتتحدث شاشته تلقائيًا.
<b>الصندوق والمجاميع والتقارير والرواتب والأسعار والإعدادات للمديرة وحدها دائمًا.</b></div>
{% for d in data %}<div class="card" id="b{{ d.b.id }}"><h2>{{ d.b.name }}</h2>
<table><tr><th>المهمة</th>{% for p in d.places %}<th class="c">{{ PLACES[p] }}<div class="mut">{{ d.staff.get(p,0) }} عامل</div>
{% for dv in d.devices.get(p, []) %}<div style="font-size:12px;font-weight:normal" title="آخر اتصال: {{ dv.last_seen or 'لم يتصل بعد' }}">{{ '🟢' if dv.online else '🔴' }} {{ dv.full_name }}{% if not dv.online %} <span class="mut">(غير متصل: يأخذ التغيير عند اتصاله)</span>{% endif %}</div>{% endfor %}</th>{% endfor %}</tr>
{% for k,label,_ in PERMS %}<tr><td>{{ label }}</td>{% for p in d.places %}<td class="c">
<label class="sw"><input type="checkbox" {{ 'checked' if d.perms[p][k] }} onchange="tg(this,{{ d.b.id }},'{{ p }}','{{ k }}')"><span class="sl"></span></label></td>{% endfor %}</tr>{% endfor %}</table></div>{% endfor %}
<script>function tg(el,b,r,k){var fd=new URLSearchParams({branch_id:b,role:r,perm:k,enabled:el.checked?'1':'0'});
fetch('{{ url_for("permissions") }}',{method:'POST',body:fd,headers:{'X-Requested-With':'fetch'}}).then(r=>r.json()).then(function(d){el.checked=d.enabled==1})
.catch(function(){el.checked=!el.checked;alert('تعذر الحفظ')})}</script>{% endblock %}"""

TEMPLATES["cash_close.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}إغلاق صندوق اليوم — {{ PLACES.get(cu.role,'') }}</h1>
<div class="card" style="max-width:520px">
{% if ex %}<div class="flash ok">أُغلق الصندوق اليوم على الساعة {{ ex.closed_at[11:16] }}. يمكنك تصحيح المبلغ إن أخطأت في العدّ.</div>{% endif %}
<p>عُدّ النقود الموجودة في الصندوق الآن واكتب المبلغ. البرنامج يقارنه بما سُجّل، والمديرة ترى النتيجة.</p>
<form method="post" class="row"><label>المبلغ الموجود نقدًا ({{ cur }})<input name="counted" required style="width:150px" inputmode="decimal"></label>
<label>ملاحظة<input name="note" placeholder="اختياري"></label><button class="btn gold" onclick="return confirm('تأكيد المبلغ المعدود؟')">إغلاق الصندوق</button></form>
<p class="mut">غدًا يبدأ صندوق جديد من صفر. المدفوعات بالبطاقة أو CCP لا تُعدّ هنا.</p></div>{% endblock %}"""

TEMPLATES["cash_daily.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}الصندوق اليومي</h1>
<div class="card noprint"><form class="row"><label>من<input type="date" name="from" value="{{ d1 }}"></label><label>إلى<input type="date" name="to" value="{{ d2 }}"></label>
{{ branch_filter(br) }}<button class="btn light">عرض</button>
<a class="btn light" href="?from={{ today }}&to={{ today }}">اليوم</a><button type="button" class="btn gold" onclick="window.print()">طباعة</button></form>
<p class="mut">كل يوم صندوق جديد يبدأ من صفر لكل مكان. «المتوقع» = النقد المحصّل − ما خرج من الصندوق. «المعدود» = ما كتبه العامل عند الإغلاق دون أن يرى المتوقع.</p></div>
<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">مجموع المداخيل</div><div class="n">{{ tot.total|money }}</div><div class="mut">نقدًا {{ tot.cash|money }} · بطاقة {{ tot.card|money }} · CCP {{ tot.ccp|money }}</div></div>
<div class="stat"><div class="l">خرج من الصناديق</div><div class="n" style="color:#b3261e">{{ tot.out|money }}</div></div>
<div class="stat"><div class="l">فرق العدّ في الفترة</div><div class="n" style="color:{{ '#b3261e' if tot.diff < 0 else '#1f4d43' }}">{{ tot.diff|money }}</div></div>
{% if admin_pay %}<div class="stat"><div class="l">حصّلته المديرة بنفسها</div><div class="n">{{ admin_pay|money }}</div></div>{% endif %}</div>
<div class="card"><table><tr><th>اليوم</th>{% if not br %}<th>الفرع</th>{% endif %}<th>المكان</th><th>العمليات</th><th>نقدًا</th><th>بطاقة/CCP</th><th>خرج</th><th>المتوقع في الصندوق</th><th>المعدود</th><th>الفرق</th><th>الإغلاق</th><th class="noprint"></th></tr>
{% for r in rows %}<tr><td>{{ r.day }}</td>{% if not br %}<td>{{ r.branch }}</td>{% endif %}<td>{{ PLACES.get(r.role,'') }}</td><td>{{ r.c.n }}</td>
<td>{{ r.c.cash|money }}</td><td>{{ (r.c.card + r.c.ccp)|money }}</td><td>{{ r.c.out|money }}</td><td><b>{{ r.c.expected|money }}</b></td>
<td>{% if r.cd %}{{ r.cd.counted|money }}{% else %}<span class="tag gray">لم يُعدّ</span>{% endif %}</td>
<td>{% if r.diff is not none %}{% if r.diff|abs < 0.01 %}<span class="tag">مطابق</span>{% else %}<span class="tag {{ 'red' if r.diff < 0 else 'amber' }}">{{ r.diff|money }}</span>{% endif %}{% endif %}</td>
<td class="mut">{% if r.cd %}{{ r.cd.by_name or '' }} {{ r.cd.closed_at[11:16] }}{% if r.cd.note %}<div>{{ r.cd.note }}</div>{% endif %}{% endif %}</td>
<td class="noprint"><a class="btn light sm" href="{{ url_for('cashbox', **{'from': r.day, 'to': r.day, 'branch': r.bid}) }}">التفاصيل</a></td></tr>
{% else %}<tr><td colspan="12" class="mut">لا توجد عمليات في هذه الفترة</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["audit.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}سجل العمليات</h1>
<div class="card"><form class="row"><label>من<input type="date" name="from" value="{{ d1 }}"></label><label>إلى<input type="date" name="to" value="{{ d2 }}"></label>
{{ branch_filter(br) }}<label>بحث<input name="q" value="{{ qq }}" placeholder="إلغاء، سعر، صندوق..."></label><button class="btn light">عرض</button></form></div>
<div class="card"><table><tr><th>الوقت</th><th>العامل</th><th>الفرع</th><th>العملية</th><th>التفاصيل</th></tr>
{% for a in rows %}<tr><td>{{ a.created_at[:16] }}</td><td>{{ a.full_name or a.username or '' }}<div class="mut">{{ ROLES.get(a.role,'') }}</div></td><td>{{ a.branch or '' }}</td>
<td><span class="tag {{ 'red' if 'إلغاء' in a.action or 'حذف' in a.action else 'amber' if 'سعر' in a.action or 'تخفيض' in a.action else '' }}">{{ a.action }}</span></td><td>{{ a.details }}</td></tr>
{% else %}<tr><td colspan="5" class="mut">لا شيء</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["backup.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}النسخ الاحتياطي</h1>
<div class="grid" style="margin-bottom:16px">
<div class="stat" style="border-top-color:{{ '#c0392b' if st.warn else '#2a6153' }}"><div class="l">آخر نسخة</div><div class="n" style="font-size:20px">{{ st.last or 'لم تُصنع بعد' }}</div>
<div class="mut">{% if st.age is not none %}منذ {{ '%.0f'|format(st.age) }} ساعة{% endif %} · تلقائيًا كل {{ st.every }} ساعات</div></div>
<div class="stat"><div class="l">حجم البيانات</div><div class="n" style="font-size:20px">{{ '%.1f'|format(dbsize/1048576) }} ميغا</div><div class="mut">النسخة المضغوطة: {{ '%.1f'|format((st.size|int if st.size else 0)/1048576) }} ميغا</div></div>
<div class="stat"><div class="l">النسخ المحفوظة</div><div class="n">{{ files|length }}</div><div class="mut">{{ '%.1f'|format(total/1048576) }} ميغا في {{ st.dir }}</div></div></div>
{% if st.err %}<div class="flash err">{{ st.err }}</div>{% endif %}
{% if pending %}<div class="flash err">يوجد استرجاع في الانتظار: أعد تشغيل البرنامج لتطبيقه.</div>{% endif %}
<div class="card"><form method="post"><input type="hidden" name="action" value="now"><button class="btn gold">صنع نسخة احتياطية الآن</button></form>
<p class="mut">كل عملية في البرنامج تُحفظ فورًا. النسخة الاحتياطية نسخة كاملة إضافية في مكان آخر، تحمي من عطب الحاسوب أو القرص أو الفيروسات.
الاحتفاظ: كل النسخ لآخر 30 يومًا، ثم نسخة لكل شهر (أي نسخة لكل سنة إلى الأبد).</p></div>
<div class="card"><h2>{{ ic('backup') }}أين تُحفظ النسخ التلقائية</h2>
<p class="mut" style="margin-top:-4px">اختر بنفسك المجلد الذي تُحفظ فيه النسخ: اضغط «اختيار…» وتنقّل بين الأقراص والمجلدات (القرص D، أو فلاشة، أو مجلد Google Drive).</p>
<form method="post"><input type="hidden" name="action" value="settings">
<div class="row"><label>المجلد الرئيسي<input name="backup_dir" id="bd1" value="{{ st.dir }}" dir="ltr" style="width:340px"></label>
<button type="button" class="btn gold" onclick="bkOpen('bd1')">📁 اختيار…</button></div>
<div class="row" style="margin-top:10px"><label>مجلد ثانٍ (اختياري)<input name="backup_dir2" id="bd2" value="{{ st.dir2 or '' }}" dir="ltr" style="width:340px" placeholder="D:\Bilsan_Backup"></label>
<button type="button" class="btn gold" onclick="bkOpen('bd2')">📁 اختيار…</button>
<button type="button" class="btn light" onclick="document.getElementById('bd2').value=''">بدون مجلد ثانٍ</button></div>
<div class="row" style="margin-top:10px"><label>نسخة تلقائية كل كم ساعة<input name="backup_every_hours" value="{{ st.every }}" style="width:90px"></label>
<button class="btn">حفظ المكان</button></div></form>
<div id="bkm" style="display:none;position:fixed;inset:0;background:rgba(0,0,0,.4);z-index:60;align-items:center;justify-content:center">
<div class="card" style="width:min(620px,94vw);max-height:84vh;display:flex;flex-direction:column;margin:0">
<h2>اختيار مجلد الحفظ</h2><div class="row" id="bkdrives" style="margin-bottom:8px"></div>
<div dir="ltr" id="bkpath" style="font-weight:bold;padding:6px 10px;background:#f7f2ea;border-radius:8px;margin-bottom:8px;word-break:break-all"></div>
<div id="bklist" style="overflow:auto;flex:1;border:1px solid var(--line);border-radius:10px;min-height:200px"></div>
<div class="row" style="margin-top:10px"><input id="bknew" placeholder="اسم مجلد جديد"><button type="button" class="btn light" onclick="bkMk()">إنشاء مجلد هنا</button>
<span style="margin-inline-start:auto"></span><button type="button" class="btn light" onclick="bkClose()">إلغاء</button><button type="button" class="btn" onclick="bkPick()">اختيار هذا المجلد</button></div></div></div>
<script>
var bkT=null,bkP='';
function bkOpen(id){bkT=id;document.getElementById('bkm').style.display='flex';var v=document.getElementById(id).value;bkGo(v||'')}
function bkClose(){document.getElementById('bkm').style.display='none'}
function bkItem(box,label,path){var el=document.createElement(box==='bkdrives'?'button':'div');
 if(box==='bkdrives'){el.type='button';el.className='btn light sm'}else{el.className='hjd';el.style.cursor='pointer'}
 el.textContent=label;el.onclick=function(){bkGo(path)};document.getElementById(box).appendChild(el)}
function bkGo(p){fetch('{{ url_for("backup_browse") }}?p='+encodeURIComponent(p)).then(function(r){return r.json()}).then(function(j){
 bkP=j.path;document.getElementById('bkpath').textContent=j.path||'اختر قرصًا';
 document.getElementById('bkdrives').innerHTML='';j.drives.forEach(function(d){bkItem('bkdrives','💽 '+d,d)});
 var L=document.getElementById('bklist');L.innerHTML='';if(j.parent)bkItem('bklist','⬆ ..',j.parent);
 var sep=j.path.indexOf('/')===0?'/':'\\';
 j.dirs.forEach(function(n){bkItem('bklist','📁 '+n,j.path.replace(/[\\\/]$/,'')+sep+n)});
 if(!j.dirs.length&&!j.parent){L.innerHTML='<p class="mut" style="padding:10px">اختر قرصًا من الأعلى</p>'}})}
function bkPick(){if(!bkP){alert('اختر قرصًا أو مجلدًا أولًا');return}document.getElementById(bkT).value=bkP;bkClose()}
function bkMk(){var n=document.getElementById('bknew').value.trim();if(!n||!bkP)return;var f=new FormData();f.append('p',bkP);f.append('name',n);
 fetch('{{ url_for("backup_mkdir") }}',{method:'POST',body:f}).then(function(r){return r.json()}).then(function(j){if(j.ok){document.getElementById('bknew').value='';bkGo(j.path)}else alert('تعذّر إنشاء المجلد')})}
</script>
<p class="mut">أنصح بمجلد ثانٍ داخل Google Drive للحاسوب: هكذا تبقى نسخة خارج المحل حتى لو ضاع الحاسوب.</p></div>
<div class="card"><h2>النسخ</h2><table><tr><th>التاريخ</th><th>الحجم</th><th></th></tr>
{% for f in files %}<tr><td>{{ f.dt.strftime('%Y-%m-%d %H:%M') }}</td><td>{{ '%.1f'|format(f.size/1048576) }} ميغا</td>
<td><a class="btn light sm" href="{{ url_for('backup_download', name=f.name) }}">تحميل</a>
<form method="post" style="display:inline" onsubmit="return confirm('استرجاع البيانات كما كانت في {{ f.dt.strftime('%Y-%m-%d %H:%M') }}؟ كل ما سُجّل بعدها سيُلغى (البيانات الحالية تُحفظ نسخة قبل الاسترجاع).')">
<input type="hidden" name="action" value="restore"><input type="hidden" name="name" value="{{ f.name }}"><button class="btn red sm">استرجاع</button></form></td></tr>
{% else %}<tr><td colspan="3" class="mut">لا توجد نسخ بعد</td></tr>{% endfor %}</table></div>
{% if central %}<div class="card" style="border:2px solid #f3c1bc"><h2 style="color:var(--red)">⚠ مسح جميع البيانات والبدء من الصفر</h2>
<p>يمسح كل الزبائن والمواعيد والزيارات والوصولات والمصاريف والمشتريات والسجلات، ويُصفّر كميات المخزون، في كل الفروع وكل الحواسيب.
تبقى الفروع والمستخدمون وكلمات السر والصلاحيات والإعدادات. <b>تُصنع نسخة احتياطية تلقائيًا قبل المسح</b> لاسترجاع البيانات عند الخطأ.</p>
<form method="post" action="{{ url_for('factory_reset') }}" onsubmit="return confirm('هل أنت متأكدة؟ ستُمسح كل البيانات في كل الحواسيب.')">
<div class="chips"><label class="chip"><input type="checkbox" name="staff" value="1"> مسح العمال وحضورهم أيضًا</label>
<label class="chip"><input type="checkbox" name="catalog" value="1"> مسح المنتجات والخدمات والموردين أيضًا</label></div>
<div class="row"><label>كلمة مرور المديرة<input type="password" name="password" required autocomplete="new-password"></label>
<label>اكتبي كلمة «مسح» للتأكيد<input name="confirm" required style="width:140px"></label>
<button class="btn red">مسح جميع البيانات</button></div></form></div>{% endif %}{% endblock %}"""

TEMPLATES["leave.html"] = r"""{% extends "base.html" %}{% block body %}
<h1 class="noprint">مغادرة العمل وتصفية الحساب — {{ e.name }}</h1>
{% if not done and e.active %}<div class="card noprint"><form class="row"><label>آخر يوم عمل<input type="date" name="last_day" value="{{ last }}"></label><button class="btn light">حساب</button></form>
<p class="mut">البرنامج يحسب أجرة الأيام من بداية فترته الحالية إلى آخر يوم عمل (مع الغيابات والمنح)، ويقتطع كل التسبيقات التي لم تُقتطع بعد.
بعد التأكيد: يُسجَّل المبلغ في المصاريف مرة واحدة، ويُوقف العامل فلا تُحسب له أجرة بعدها.</p></div>{% endif %}
<div class="card" style="max-width:760px;margin:auto">
<div style="display:flex;align-items:center;gap:14px;border-bottom:2px solid #e4ab74;padding-bottom:10px;margin-bottom:10px">
<img src="{{ url_for('static', filename='logo_full.jpg') }}" style="width:70px;border-radius:8px"><div><h2 style="margin:0">{{ center }}</h2><div class="mut">{{ e.branch }}</div></div>
<div style="margin-inline-start:auto;text-align:left"><b>تصفية حساب نهائية</b><div>{{ now[:10] }}</div></div></div>
<table><tr><td>العامل: <b>{{ e.name }}</b>{% if e.post %} — {{ e.post }}{% endif %}</td><td>بداية العمل: {{ e.hire_date or '-' }}</td><td>آخر يوم عمل: <b>{{ e.end_date or last }}</b></td></tr></table>
{% if prev %}<h2 style="margin-top:12px">أجرة الفترة السابقة (لم تُدفع): {{ prev.d1 }} ← {{ prev.d2 }}</h2>
<table><tr><td>{{ '%g'|format(prev.days) }} يوم{% if prev.ptype=='daily' %} × {{ prev.rate|money }}{% endif %}</td><td class="right">{{ prev.gross|money }}</td></tr>
{% if prev.plus %}<tr><td>منح</td><td class="right">+{{ prev.plus|money }}</td></tr>{% endif %}{% if prev.advance %}<tr><td>تسبيقات</td><td class="right">−{{ prev.advance|money }}</td></tr>{% endif %}
<tr><td><b>صافي الفترة السابقة</b></td><td class="right"><b>{{ prev.net|money }}</b></td></tr></table>{% endif %}
<h2 style="margin-top:12px">الفترة الأخيرة: {{ s.d1 }} ← {{ last }}</h2>
<table><tr><td>أيام العمل: {{ s.wdays }} − غياب {{ '%g'|format(s.lost) }}{% if s.extra %} + {{ '%g'|format(s.extra) }}{% endif %} = {{ '%g'|format(s.days) }} يوم{% if s.ptype=='daily' %} × {{ s.rate|money }}{% endif %}</td><td class="right">{{ s.gross|money }}</td></tr>
{% for g in s.grants %}<tr><td>{{ GRANT_KINDS[g.kind] }} ({{ g.day }})</td><td class="right"><bdi dir="ltr">+{{ g.amount|money|striptags }}</bdi></td></tr>{% endfor %}
{% for g in s.advances %}<tr><td>تسبيق يوم {{ g.day }}{% if g.note %} — {{ g.note }}{% endif %}</td><td class="right" style="color:#b3261e"><bdi dir="ltr">−{{ g.amount|money|striptags }}</bdi></td></tr>{% endfor %}
<tr style="background:#efe2cf"><td><b>المبلغ النهائي المستحق للعامل</b></td><td class="right"><b style="font-size:18px">{{ total|money }} {{ cur }}</b></td></tr></table>
{% if total < 0 %}<p style="color:#b3261e">التسبيقات أكبر من الأجرة: العامل مدين للمركز بـ {{ (-total)|money }}.</p>{% endif %}
{% if not done and e.active %}<form method="post" class="row noprint" style="margin-top:14px" onsubmit="return confirm('تأكيد تصفية الحساب وإيقاف العامل نهائيًا؟')">
<input type="hidden" name="last_day" value="{{ last }}"><label>المبلغ المسلَّم<input name="amount" value="{{ '%g'|format(total) }}" style="width:110px"></label>
<label>سبب المغادرة<input name="reason" placeholder="استقالة، نهاية العقد..."></label><button class="btn red">تأكيد المغادرة وتسليم الأجرة</button></form>
{% else %}<p class="tag">تمت التصفية — العامل موقوف{% if e.end_reason %} ({{ e.end_reason }}){% endif %}</p>
<div style="display:flex;justify-content:space-between;margin-top:34px"><div>إمضاء المسؤول</div><div>إمضاء العامل (استلمت كل حقوقي)</div></div>
<p class="noprint"><button class="btn gold" onclick="window.print()">طباعة</button> <a class="btn light" href="{{ url_for('staff') }}">رجوع</a></p>{% endif %}</div>{% endblock %}"""


TEMPLATES["devices.html"] = r"""{% extends "base.html" %}{% block body %}
<div class="card" style="border-color:#c99a5b"><h2>{{ ic('phone') }}تطبيق الهاتف للمديرة</h2>
<p>ثبّتي تطبيق «بيلسان — المديرة» على هاتفك، واربطي الهاتف بنفس شبكة الويفي التي فيها هذا الحاسوب، ثم اضغطي «بحث تلقائي» في التطبيق أو اكتبي هذا العنوان:</p>
{% for u in phone_urls %}<p style="font-size:22px;font-weight:bold" dir="ltr">{{ u }}</p>{% else %}<p class="mut">لم يُعرف عنوان هذا الحاسوب في الشبكة.</p>{% endfor %}
<p class="mut">تدخلين بنفس اسم المستخدم وكلمة المرور، وتجدين كل شيء كما في الحاسوب المركزي. الهاتف يعمل فقط عندما يكون الحاسوب المركزي شغالًا.</p></div>
<div class="card"><h1>{{ page_icon() }} الحواسيب وكلمات السر</h1>
<p class="mut">كل حاسوب مربوط بفرع ومكان، ويدخل بكلمة سر خاصة به. تغيير كلمة السر أو الإيقاف يصل للحاسوب عند اتصاله بالإنترنت.
الحاسوب الموقوف لا يستطيع الدخول ولا إرسال أي شيء.</p>
<p>نسخة البرنامج في هذا الحاسوب: <b dir="ltr">{{ version }}</b>. تتحدث الحواسيب الأخرى تلقائيًا إلى هذه النسخة عند تشغيلها أو بعد 5 دقائق دون استعمال.</p>
<table><tr><th>الحاسوب</th><th>الفرع</th><th>المكان</th><th>آخر اتصال</th><th>النسخة</th><th>الحالة</th><th>كلمة سر جديدة</th><th></th></tr>
{% for d in rows %}<tr{% if not d.active %} style="opacity:.55"{% endif %}>
<td><b>{{ d.full_name }}</b><div class="mut">رقم {{ d.slot }}</div></td><td>{{ d.branch }}</td>
<td><form method="post" style="display:flex;gap:4px;align-items:center"><input type="hidden" name="act" value="place"><input type="hidden" name="id" value="{{ d.id }}">
<select name="role" onchange="if(confirm('تغيير مكان «{{ d.full_name }}»؟ يتغيّر ما يظهر فيه عند اتصاله.'))this.form.submit();else this.value='{{ d.role }}'">{% for k,v in PLACES.items() %}<option value="{{ k }}" {{ 'selected' if k==d.role }}>{{ v }}</option>{% endfor %}</select></form></td>
<td>{% if d.last_seen %}{{ d.last_seen[:16] }}{% else %}<span class="mut">لم يتصل بعد</span>{% endif %}</td>
<td dir="ltr">{% if d.app_version %}{{ d.app_version }}{% if d.app_version != version %} <span title="سيتحدث قريبًا">⏳</span>{% else %} ✅{% endif %}{% else %}<span class="mut">—</span>{% endif %}</td>
<td>{% if not d.active %}<span style="color:#a12">⛔ موقوف</span>{% elif d.online %}<span style="color:#1a7a40;font-weight:bold">🟢 متصل الآن</span>{% elif d.last_seen %}<span style="color:#b06a00;font-weight:bold">🟠 غير متصل</span>{% else %}<span class="mut">⚪ لم يتصل بعد</span>{% endif %}
{% if codes.get(d.id) %}<div class="mut">رمز الربط: <b dir="ltr" style="font-size:16px;letter-spacing:2px">{{ codes[d.id].code }}</b></div>{% endif %}</td>
<td><form method="post" style="display:flex;gap:4px"><input type="hidden" name="act" value="password"><input type="hidden" name="id" value="{{ d.id }}">
<input name="password" placeholder="كلمة السر" minlength="4" required style="width:120px"><button class="btn sm">حفظ</button></form></td>
<td style="white-space:nowrap"><form method="post" style="display:inline"><input type="hidden" name="act" value="toggle"><input type="hidden" name="id" value="{{ d.id }}">
<button class="btn sm {{ 'red' if d.active else '' }}" onclick="return confirm('{{ 'إيقاف' if d.active else 'تشغيل' }} {{ d.full_name }}؟')">{{ 'إيقاف' if d.active else 'تشغيل' }}</button></form>
<form method="post" style="display:inline"><input type="hidden" name="act" value="code"><input type="hidden" name="id" value="{{ d.id }}">
<button class="btn sm ghost" title="لإعادة تثبيت البرنامج على حاسوب جديد مكان هذا">رمز ربط</button></form></td></tr>
{% else %}<tr><td colspan="8" class="mut">لا توجد حواسيب بعد</td></tr>{% endfor %}</table></div>
<div class="card"><h2>➕ إضافة حاسوب جديد</h2>
<p class="mut">بعد الإضافة يظهر <b>رمز ربط من 6 أرقام</b>. ثبّت البرنامج العام (Bilsan-Setup) على الحاسوب الجديد واكتب الرمز. الرمز صالح يومين ولمرة واحدة.</p>
<form method="post" class="grid" style="grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px;align-items:end">
<input type="hidden" name="act" value="add">
<label>اسم الحاسوب<input name="full_name" placeholder="مثلًا: تجميل الحروش 2" required></label>
<label>الفرع<select name="branch_id">{% for b in branches %}<option value="{{ b.id }}">{{ b.name }}</option>{% endfor %}</select></label>
<label>المكان<select name="role">{% for k, v in PLACES.items() %}<option value="{{ k }}">{{ v }}</option>{% endfor %}</select></label>
<label>كلمة السر<input name="password" minlength="4" required></label>
<button class="btn">إضافة</button></form></div>
{% endblock %}"""


TEMPLATES["hijama_card.html"] = r"""<div class="card noprint"><h2>🌙 أيام الحجامة المسنونة القادمة</h2>
<p class="mut" style="margin-top:-6px">17 و19 و21 من الشهر الهجري (الأيام القمرية)</p><div id="hijama-days"><span class="mut">…</span></div></div>"""

TEMPLATES["tiles.html"] = r"""<div class="tiles noprint">
{% if perm('appointments') %}<a class="tile" href="{{ url_for('appointments', new=1) }}">{{ ic('calendar') }}＋ موعد جديد</a>{% endif %}
{% if perm('reception_visits') %}<a class="tile" href="{{ url_for('visit_new') }}">{{ ic('reception') }}استقبال زبون</a>{% endif %}
{% if perm('collect') %}<a class="tile" href="{{ url_for('reception') }}">{{ ic('cash') }}التحصيل</a>{% endif %}
{% if perm('pos') %}<a class="tile" href="{{ url_for('pos') }}">{{ ic('cart') }}بيع المنتجات</a>{% endif %}
{% if perm('pos') %}<a class="tile" href="{{ url_for('sales_today') }}">{{ ic('reports') }}مبيعات اليوم</a>{% endif %}
<a class="tile" href="{{ url_for('appointments') }}">{{ ic('calendar') }}المواعيد</a>
<a class="tile" href="{{ url_for('clients') }}">{{ ic('clients') }}الزبائن</a>
<a class="tile" href="{{ url_for('plans') }}">{{ ic('plans') }}الحصص</a>
{% if cu.role=='admin' %}
<a class="tile" href="{{ url_for('approvals') }}">{{ ic('key') }}طلبات الموافقة</a>
<a class="tile" href="{{ url_for('cash_daily') }}">{{ ic('safe') }}الصندوق اليومي</a>
<a class="tile" href="{{ url_for('day_report') }}">{{ ic('reports') }}تقرير اليوم</a>
<a class="tile" href="{{ url_for('reports') }}">{{ ic('reports') }}التقارير والأرباح</a>
<a class="tile" href="{{ url_for('products') }}">{{ ic('products') }}المنتجات والمخزون</a>
<a class="tile" href="{{ url_for('services') }}">{{ ic('services') }}الخدمات والأسعار</a>
<a class="tile" href="{{ url_for('purchases') }}">{{ ic('truck') }}المشتريات</a>
<a class="tile" href="{{ url_for('stock_opening') }}">{{ ic('products') }}إدخال المخزون الموجود</a>
<a class="tile" href="{{ url_for('courses') }}">{{ ic('course') }}الدورات</a>
<a class="tile" href="{{ url_for('staff') }}">{{ ic('staff') }}العمال والحضور</a>
<a class="tile" href="{{ url_for('permissions') }}">{{ ic('key') }}الصلاحيات</a>
{% if not NODE %}<a class="tile" href="{{ url_for('devices') }}">{{ ic('monitor') }}الحواسيب</a>{% endif %}
{% else %}
{% if room or cu.role=='reception' %}<a class="tile" href="{{ url_for('visit_queue') }}">{{ ic('face' if cu.role=='beauty' else 'laser' if cu.role=='laser' else 'hijama') }}{{ 'زبوناتي الآن' if cu.role in ('laser','beauty') else 'قسم العلاج الآن' }}</a>
<a class="tile" href="{{ url_for('appts_missed') }}">{{ ic('calendar') }}الحصص الفائتة</a>{% endif %}
{% if perm('stock_use') and room %}<a class="tile" href="{{ url_for('stock_use') }}">{{ ic('cream') }}المواد المستعملة</a>{% endif %}
{% if perm('purchases') %}<a class="tile" href="{{ url_for('purchases') }}">{{ ic('truck') }}المشتريات</a>{% endif %}
{% if perm('products_edit') %}<a class="tile" href="{{ url_for('stock_manage') }}">{{ ic('products') }}إدارة المخزون</a><a class="tile" href="{{ url_for('stock_opening') }}">{{ ic('products') }}إدخال المخزون الموجود</a>{% endif %}
{% if perm('cancel_ops') %}<a class="tile" href="{{ url_for('operations') }}">{{ ic('audit') }}إلغاء العمليات</a>{% endif %}
{% if perm('attendance') %}<a class="tile" href="{{ url_for('staff') }}">{{ ic('staff') }}العمال والحضور</a>{% endif %}
{% if perm('courses') %}<a class="tile" href="{{ url_for('courses') }}">{{ ic('course') }}الدورات</a>{% endif %}
{% if perm('cash_close') %}<a class="tile" href="{{ url_for('cash_close') }}">{{ ic('lock') }}إغلاق الصندوق</a>{% endif %}
{% endif %}</div>"""


TEMPLATES["stock_use.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}استهلاك مواد العمل — {{ branch_name(br) }}</h1>
{% if admin %}<div class="card noprint"><form class="row"><label>الفرع<select name="branch" onchange="this.form.submit()">{% for b in branches %}<option value="{{ b.id }}" {{ 'selected' if b.id==br }}>{{ b.name }}</option>{% endfor %}</select></label></form></div>{% endif %}
<div class="card"><h2>{{ ic('cream') }}تسجيل ما استُعمل</h2>
<p class="mut">المواد التي تستعملها الغرف في العلاج (كؤوس الحجامة، الجل، الكريمات، الإبر...). تُخصم من المخزون وتُحسب على الغرفة.
لكي يظهر المنتج هنا، يجب أن يكون نوعه «للاستعمال» أو «للبيع وللاستعمال» في صفحة المنتجات.</p>
{% if not mats %}<p class="flash">لا يوجد بعدُ أي منتج من نوع «مواد العمل». اذهب إلى <a href="{{ url_for('products', usage='use') }}">المنتجات والمخزون</a> وغيّر نوع المواد.</p>{% else %}
<form method="post"><input type="hidden" name="branch" value="{{ br }}">
<h2 style="margin-top:6px">في أي غرفة؟</h2>
<style>.tgts{display:flex;gap:10px;flex-wrap:wrap}.tgts label{cursor:pointer}.tgts input{position:absolute;opacity:0}
.tgts span{display:flex;align-items:center;gap:8px;padding:10px 16px;border-radius:12px;border:2px solid #d9cbb3;background:#fff;font-weight:bold;color:#0f4c45}
.tgts input:checked+span{border-color:#0f4c45;background:#0f4c45;color:#f3d6a8}</style>
<div class="tgts">{% for k,v in rooms.items() %}<label><input type="radio" name="room" value="{{ k }}" {{ 'checked' if k==default_room }}><span>{{ ic({'hijama':'hijama','laser':'laser','beauty':'face','director':'shield','reception':'reception'}[k]) }}{{ v }}</span></label>{% endfor %}</div>
<table style="margin-top:12px;max-width:720px" id="ul"><tr><th>المادة</th><th>الموجود</th><th>الكمية المستعملة</th></tr>
{% for i in range(4) %}<tr><td><select name="product_id" style="min-width:300px" onchange="var o=this.selectedOptions[0];this.closest('tr').querySelector('.have').textContent=o.dataset.q||''"><option value="">—</option>
{% for m in mats %}<option value="{{ m.id }}" data-q="{{ '%g'|format(m.qty) }}">{{ m.name }}{% if m.category %} ({{ m.category }}){% endif %}</option>{% endfor %}</select></td>
<td class="have mut"></td><td><input name="qty" type="number" min="0" step="any" style="width:90px"></td></tr>{% endfor %}</table>
<p class="row"><label>ملاحظة<input name="note" placeholder="اختياري: مثلًا اسم الزبونة" style="min-width:240px"></label>
<button class="btn gold">تسجيل الاستهلاك</button></p></form>{% endif %}</div>
<div class="card"><form class="row"><input type="hidden" name="branch" value="{{ br }}"><label>من<input type="date" name="from" value="{{ d1 }}"></label><label>إلى<input type="date" name="to" value="{{ d2 }}"></label><button class="btn light">عرض</button></form>
{% if summary %}<h2>{{ ic('reports') }}المجموع حسب الغرفة</h2><table><tr><th>الغرفة</th><th>المادة</th><th>الكمية</th>{% if admin %}<th>التكلفة</th>{% endif %}</tr>
{% for s in summary %}<tr><td>{{ USE_ROOMS.get(s.dept, s.dept) }}</td><td>{{ s.name }}</td><td>{{ '%g'|format(s.qty) }}</td>{% if admin %}<td>{{ s.cost|money }}</td>{% endif %}</tr>{% endfor %}</table>{% endif %}
<h2>آخر العمليات</h2><table><tr><th>التاريخ</th><th>المادة</th><th>الكمية</th><th>البيان</th><th>سجّلها</th>{% if admin %}<th>التكلفة</th>{% endif %}</tr>
{% for h in hist %}<tr><td>{{ h.created_at[:16] }}</td><td>{{ h.name }}</td><td>{{ '%g'|format(-h.qty) }}</td><td>{{ h.reason }}</td><td>{{ h.by_name or '' }}</td>{% if admin %}<td>{{ h.cost|money }}</td>{% endif %}</tr>
{% else %}<tr><td colspan="6" class="mut">لا يوجد استهلاك في هذه الفترة</td></tr>{% endfor %}</table></div>
{% endblock %}"""


TEMPLATES["approvals.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}طلبات الموافقة</h1>
<p class="mut" style="color:#f3e3c8">لا يستطيع العامل منح تخفيض أو إلغاء مبلغ أو وصل بمفرده: يرسل طلبًا، وأنتِ توافقين أو ترفضين. يصل القرار إلى حاسوبه خلال ثوانٍ.</p>
<div class="card"><table><tr><th>الوقت</th><th>الفرع</th><th>الطلب</th><th>المبلغ</th><th>التفاصيل</th><th>السبب</th><th>من</th><th>القرار</th></tr>
{% for r in rows %}<tr{% if r.status!='pending' %} style="opacity:.6"{% endif %}><td>{{ r.requested_at[5:16] }}</td><td>{{ r.branch }}</td>
<td><b>{{ {'discount':'تخفيض','cancel_charge':'إلغاء مبلغ','cancel_payment':'إلغاء وصل'}[r.kind] }}</b></td><td><b>{{ r.amount|money }}</b></td>
<td>{{ r.info }}</td><td>{{ r.reason or '' }}</td><td>{{ r.by_name or '' }}</td>
<td>{% if r.status=='pending' %}<form method="post" style="display:flex;gap:6px"><input type="hidden" name="id" value="{{ r.id }}">
<button class="btn sm" name="decision" value="approved">✓ موافقة</button><button class="btn red sm" name="decision" value="rejected">✗ رفض</button></form>
{% elif r.status=='approved' %}<span class="tag" style="background:#e2f5e9;color:#145c32">موافق</span>{% else %}<span class="tag red">مرفوض</span>{% if r.note %} <span class="mut">{{ r.note }}</span>{% endif %}{% endif %}</td></tr>
{% else %}<tr><td colspan="8" class="mut">لا توجد طلبات</td></tr>{% endfor %}</table></div>{% endblock %}"""


TEMPLATES["sessions_profit.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}فائدة كل حصة</h1>
<div class="card"><form class="row"><label>من<input type="date" name="from" value="{{ d1 }}"></label><label>إلى<input type="date" name="to" value="{{ d2 }}"></label>
{{ branch_filter(br) }}<label>الغرفة<select name="room"><option value="">الكل</option>{% for k,v in USE_ROOMS.items() if k!='reception' %}<option value="{{ k }}" {{ 'selected' if room==k }}>{{ v }}</option>{% endfor %}</select></label>
<button class="btn">عرض</button></form></div>
<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">الحصص</div><div class="n">{{ grand.n }}</div></div>
<div class="stat"><div class="l">سعر الحصص</div><div class="n">{{ grand.income|money }}</div></div>
<div class="stat"><div class="l">المواد المستعملة</div><div class="n" style="color:#b3261e">{{ grand.cost|money }}</div></div>
<div class="stat"><div class="l">الفائدة الصافية</div><div class="n" style="color:#145c32">{{ grand.profit|money }}</div></div></div>
{% if tot %}<div class="card"><h2>حسب الغرفة</h2><table><tr><th>الغرفة</th><th>الحصص</th><th>سعر الحصص</th><th>المواد</th><th>الفائدة</th><th>متوسط فائدة الحصة</th></tr>
{% for k,t in tot.items() %}<tr><td>{{ USE_ROOMS.get(k,k) }}</td><td>{{ t.n }}</td><td>{{ t.income|money }}</td><td>{{ t.cost|money }}</td><td><b>{{ t.profit|money }}</b></td><td>{{ (t.profit/(t.n or 1))|money }}</td></tr>{% endfor %}</table></div>{% endif %}
<div class="card"><table><tr><th>الحصة</th><th>التاريخ</th><th>الزبون</th><th>الغرفة</th><th>الخدمة</th><th>سعر الحصة</th><th>المواد</th><th>الفائدة</th></tr>
{% for r in rows %}<tr><td><a href="{{ url_for('visit_view', vid=r.v.id) }}">{{ r.v.id|rid }}</a></td><td>{{ r.v.created_at[:16] }}</td><td>{{ r.v.client }}</td>
<td>{{ USE_ROOMS.get(r.room, r.room) }}</td><td>{{ r.label }}</td><td>{{ r.e.income|money }}</td>
<td style="color:#b3261e">{% if r.e.cost %}− {{ r.e.cost|money }}{% else %}<span class="mut">—</span>{% endif %}</td>
<td><b style="color:{{ '#145c32' if r.e.profit>=0 else '#b3261e' }}">{{ r.e.profit|money }}</b></td></tr>
{% else %}<tr><td colspan="8" class="mut">لا توجد حصص منتهية في هذه الفترة</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["services_profit.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}فائدة كل خدمة</h1>
<div class="card noprint"><form class="row"><label>الشهر<input type="month" name="month" value="{{ mm or '' }}"></label>
<span class="mut">أو</span><label>من<input type="date" name="from" value="{{ d1 if not mm else '' }}"></label><label>إلى<input type="date" name="to" value="{{ d2 if not mm else '' }}"></label>
{{ branch_filter(br) }}<button class="btn light">عرض</button><button type="button" class="btn gold" onclick="window.print()">طباعة</button></form></div>
<p class="mut">الفترة: {{ d1 }} ← {{ d2 }}. الفائدة = سعر الخدمة − المواد المستعملة فيها (بسعر الشراء). مرتّبة من الأكثر فائدة.</p>
<div class="grid" style="margin-bottom:16px">
<div class="stat"><div class="l">الحصص</div><div class="n">{{ grand.n }}</div></div>
<div class="stat"><div class="l">الدخل</div><div class="n">{{ grand.income|money }}</div></div>
<div class="stat"><div class="l">المواد</div><div class="n" style="color:#b3261e">{{ grand.cost|money }}</div></div>
<div class="stat" style="border-top-color:#2a6153"><div class="l">الفائدة الصافية</div><div class="n" style="color:#145c32">{{ grand.profit|money }}</div></div></div>
<div class="card"><table><tr><th>الخدمة</th><th>الغرفة</th><th>الحصص</th><th>الدخل</th><th>المواد</th><th>الفائدة الصافية</th><th>فائدة الحصة الواحدة</th><th>نسبة الفائدة</th></tr>
{% for s in rows %}<tr><td>{{ item_ic(s.name) }}{{ s.name }}</td><td class="mut">{{ USE_ROOMS.get(s.room) or DEPTS.get(s.room) or '' }}</td><td>{{ s.n }}</td>
<td>{{ s.income|money }}</td><td style="color:#b3261e">{{ s.cost|money }}</td><td><b style="color:{{ '#145c32' if s.profit>=0 else '#b3261e' }}">{{ s.profit|money }}</b></td><td>{{ s.avg|money }}</td>
<td><div style="display:flex;align-items:center;gap:6px"><div style="width:80px;background:#eee;border-radius:3px;height:10px"><div style="width:{{ [[s.margin,0]|max,100]|min }}%;height:10px;border-radius:3px;background:{{ '#2a8a57' if s.margin>=50 else '#c99a5b' if s.margin>=30 else '#b3261e' }}"></div></div>{{ s.margin }}%</div></td></tr>
{% else %}<tr><td colspan="8" class="mut">لا توجد حصص في هذه الفترة</td></tr>{% endfor %}</table>
<p class="mut">🟢 فوق 50% مليحة · 🟡 بين 30 و50% · 🔴 تحت 30%: راجعي سعرها أو المواد المستعملة فيها. لتكون الأرقام صحيحة: سجّلي «المواد المعتادة» لكل خدمة في صفحة الخدمات، وسعر الشراء لكل مادة.</p></div>{% endblock %}"""

TEMPLATES["month_report.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}تقرير الشهر{% if br %} — {{ branch_name(br) }}{% endif %}</h1>
<div class="card noprint"><form class="row"><label>الشهر<input type="month" name="month" value="{{ s.mm }}"></label>
{{ branch_filter(br) }}<button class="btn light">عرض</button><button type="button" class="btn gold" onclick="window.print()">طباعة</button>
<a class="btn light" href="{{ url_for('reports', month=s.mm) }}">التفاصيل الكاملة</a></form></div>
<div class="card">
<div style="display:flex;align-items:center;gap:12px;border-bottom:2px solid #c99a5b;padding-bottom:8px;margin-bottom:10px">
<img src="{{ url_for('static', filename='logo_full.jpg') }}" style="width:60px;border-radius:6px"><div><b>{{ center }}</b><div class="mut">{{ branch_name(br) if br else 'كل الفروع' }}</div></div>
<div style="margin-inline-start:auto;text-align:left"><b>تقرير شهر {{ s.mm }}</b><div class="mut">مقارنة مع {{ s.pm }}</div></div></div>
{% if s.tips %}<div style="background:#f6efe3;border-radius:8px;padding:8px 12px;margin-bottom:12px">{% for t in s.tips %}<div>• {{ t }}</div>{% endfor %}</div>{% endif %}
<table><tr><th></th><th>هذا الشهر</th><th>الشهر الماضي</th><th>الفرق</th></tr>
{% for l in s.lines %}<tr{% if l.key=='profit' %} style="background:#efe2cf;font-weight:bold"{% endif %}><td>{{ l.label }}</td>
<td>{{ l.cur|money if l.money else l.cur }}</td><td class="mut">{{ l.prev|money if l.money else l.prev }}</td>
<td>{% if l.pct is not none %}<span class="tag {{ '' if l.good else 'red' }}" style="{{ 'background:#dff3e6;color:#145c32' if l.good and l.pct }}">{{ '▲' if l.pct>0 else '▼' if l.pct<0 else '=' }} {{ l.pct|abs }}%</span>{% else %}<span class="mut">—</span>{% endif %}</td></tr>{% endfor %}</table>
<p class="mut">الربح الصافي = المداخيل − المصاريف (المواد المستعملة محسوبة في المصاريف عند شرائها).</p></div>
<div class="grid">
<div class="card"><h2>{{ ic('services') }}أحسن الخدمات (الفائدة الصافية)</h2><table><tr><th>الخدمة</th><th>الحصص</th><th>الفائدة</th></tr>
{% for x in s.svc %}<tr><td>{{ x.name }}</td><td>{{ x.n }}</td><td><b>{{ x.profit|money }}</b> <span class="mut">{{ x.margin }}%</span></td></tr>{% else %}<tr><td colspan="3" class="mut">لا شيء</td></tr>{% endfor %}</table>
<p class="noprint"><a href="{{ url_for('services_profit', month=s.mm, branch=br or None) }}">كل الخدمات ←</a></p></div>
<div class="card"><h2>{{ ic('staff') }}العاملات (الحصص المكتملة)</h2><table><tr><th>العاملة</th><th>الحصص</th><th>المداخيل</th></tr>
{% for w in s.workers %}<tr><td>{{ '🥇 ' if loop.first }}{{ w.name }}</td><td>{{ w.n }}</td><td>{{ w.rev|money }}</td></tr>{% else %}<tr><td colspan="3" class="mut">لا شيء</td></tr>{% endfor %}</table></div>
<div class="card"><h2>{{ ic('reports') }}أرقام أخرى</h2>
{% if s.best_day %}<p>أحسن يوم: <b>{{ s.best_day[0] }}</b> — {{ s.best_day[1]|money }}</p>{% endif %}
<p>تكلفة المنتجات المبيعة: {{ s.cur.cogs|money }}</p>
<p>ديون الزبائن الحالية: <b>{{ s.cur.debts|money }}</b></p>
{% for k,v in s.cur.by_method %}<div class="mut">{{ k }}: {{ v|money }}</div>{% endfor %}</div></div>{% endblock %}"""

TEMPLATES["purchase_auto.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}طلبية أوتوماتيكية — {{ branch_name(br) }}</h1>
{% if branches %}<div class="row noprint" style="margin-bottom:10px">{% for b in branches %}<a class="btn {{ '' if b.id==br else 'light' }}" href="{{ url_for('purchase_auto', branch=b.id) }}">{{ b.name }}</a>{% endfor %}</div>{% endif %}
<div class="card"><p class="mut">جمع البرنامج المواد التي بلغت حد التنبيه، أو التي لا تكفي أسبوعًا حسب استهلاك آخر 30 يوم.
الكمية المقترحة تكفي شهرًا تقريبًا (مطروحًا منها ما طُلب سابقًا). عدّلي الكمية أو المورد إن شئتِ، ثم اضغطي «إنشاء الطلبيات» — تخرج طلبية لكل مورد.</p>
{% if rows %}<form method="post"><input type="hidden" name="branch" value="{{ br }}">
<table><tr><th><input type="checkbox" checked onclick="document.querySelectorAll('input[name=pick]').forEach(x=>x.checked=this.checked)"></th><th>المادة</th><th>الموجود</th><th>حد التنبيه</th><th>الاستهلاك (30 يوم)</th><th>يكفي</th><th>مطلوب من قبل</th><th>الكمية للطلب</th><th>المورد</th></tr>
{% for r in rows %}<tr><td><input type="checkbox" name="pick" value="{{ r.id }}" {{ 'checked' if r.suggest>0 }}></td>
<td>{{ item_ic(r.name,'product') }}{{ r.name }}{% if r.usage=='use' %} <span class="tag" style="background:#e3eefc;color:#1d4f91">مواد العمل</span>{% endif %}</td>
<td><span class="tag {{ 'red' if r.qty<=0 else 'amber' }}">{{ '%g'|format(r.qty) }}</span></td><td class="mut">{{ '%g'|format(r.min_qty) }}</td>
<td class="mut">{{ '%g'|format(r.used30) }}</td><td>{% if r.days_left is not none %}<b style="color:{{ '#b3261e' if r.days_left<3 else '#9a6b16' }}">{{ r.days_left }} يوم</b>{% else %}<span class="mut">—</span>{% endif %}</td>
<td class="mut">{{ '%g'|format(r.ordered) if r.ordered else '' }}</td>
<td><input name="q_{{ r.id }}" type="number" min="0" step="any" value="{{ r.suggest }}" style="width:80px"></td>
<td><select name="s_{{ r.id }}"><option value="">— دون مورد —</option>{% for s in sups %}<option value="{{ s.id }}" {{ 'selected' if r.last_sup==s.id }}>{{ s.name }}</option>{% endfor %}</select></td></tr>{% endfor %}</table>
<p class="row" style="margin-top:12px"><button class="btn gold">{{ ic('truck') }} إنشاء الطلبيات</button><a class="btn light" href="{{ url_for('purchases') }}">رجوع</a></p></form>
{% else %}<p>✅ كل شيء متوفر، لا توجد مادة يجب شراؤها الآن.</p>{% endif %}</div>{% endblock %}"""


TEMPLATES["appt_reschedule.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}موعد جديد — {{ a.client }}</h1>
<div class="card"><p>{% if a.plan_id %}<b>{{ a.plan_title }}</b> — حصة {{ a.session_no }} من {{ a.plan_n }}{% else %}<b>{{ a.service or 'موعد' }}</b>{% endif %}
{% if a.room %} · الغرفة: {{ a.room }}{% endif %} · الهاتف: <a href="tel:{{ a.phone }}">{{ a.phone }}</a></p>
<p class="mut">الموعد الفائت: {{ a.start_at or '-' }}{% if a.missed %} · <span class="tag red">غابت {{ a.missed }} مرة في هذه الحصة</span>{% endif %}</p>
<form method="post"><div class="row">
<label>التاريخ الجديد<input type="date" name="date" value="{{ at[:10] }}" required data-hijri></label>
<label>الساعة<input type="time" name="time" value="{{ at[11:16] }}" required></label>
<label style="flex-direction:row;align-items:center;gap:4px"><input type="checkbox" name="force" value="1"> حجز رغم التعارض</label></div>
<p style="background:#eef7ee;border-radius:8px;padding:6px 10px">✅ البرنامج اختار أقرب يوم الغرفة فيه فارغة في نفس الساعة. غيّريه إذا رغبت الزبونة في وقت آخر.</p>
{% if preview %}<p><label><input type="checkbox" name="shift" value="1" checked> أخّر الحصص التالية بنفس الفارق (لتبقى المدة بين الحصص كما هي)</label></p>
<table style="max-width:520px"><tr><th>الحصة</th><th>كانت</th><th>تصبح</th></tr>
{% for r, nat in preview %}<tr><td>{{ r.session_no }}</td><td class="mut">{{ r.start_at }}</td><td><b>{{ nat }}</b></td></tr>{% endfor %}</table>
<p class="mut">(هذه التواريخ حسب الاقتراح؛ إذا غيّرتِ التاريخ تُعاد حسابها عند الحفظ.)</p>{% endif %}
<p class="row"><button class="btn gold">حفظ الموعد الجديد</button><a class="btn light" href="{{ url_for('appts_missed') }}">رجوع</a></p></form>
<p class="mut">يُعاد إرسال التذكير تلقائيًا للموعد الجديد (قبل يوم وفي الصباح).</p></div>{% endblock %}"""

TEMPLATES["appts_missed.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}الحصص الفائتة (لم يحضروا)</h1>
<div class="card"><p class="mut">مواعيد فات وقتها ولم تحضر الزبونة (آخر 60 يوم)، ولم تأخذ موعدًا جديدًا بعد. اضغطي «موعد جديد» والبرنامج يقترح أقرب وقت فارغ.</p>
<table><tr><th>الموعد الفائت</th>{% if not br %}<th>الفرع</th>{% endif %}<th>الزبونة</th><th>الهاتف</th><th>الخدمة / الحصة</th><th>غابت</th><th></th></tr>
{% for a in rows %}<tr><td>{{ a.start_at }}</td>{% if not br %}<td>{{ a.branch }}</td>{% endif %}
<td><a href="{{ url_for('client_view', cid=a.client_id) }}">{{ a.client }}</a></td><td><a href="tel:{{ a.phone }}">{{ a.phone }}</a></td>
<td>{% if a.plan_id %}{{ a.plan_title }} <span class="tag">حصة {{ a.session_no }} من {{ a.plan_n }}</span>{% else %}{{ a.service or '-' }}{% endif %}</td>
<td>{% if a.missed %}<span class="tag red">{{ a.missed }}</span>{% endif %}</td>
<td><a class="btn gold sm" href="{{ url_for('appt_reschedule', aid=a.id) }}">{{ ic('calendar') }} موعد جديد</a>
<form method="post" action="{{ url_for('appt_status', aid=a.id) }}" style="display:inline" onsubmit="return confirm('إلغاء هذا الموعد نهائيًا؟')"><input type="hidden" name="status" value="cancelled"><button class="btn light sm">إلغاء</button></form></td></tr>
{% else %}<tr><td colspan="7" class="mut">✅ لا توجد حصة فائتة بدون موعد جديد</td></tr>{% endfor %}</table></div>{% endblock %}"""


TEMPLATES["skin_card.html"] = r"""<div class="card" style="border-inline-start:6px solid {{ '#b3261e' if skin and skin.contra else '#c99a5b' }}">
<h2>{{ ic('face') }}بطاقة البشرة</h2>
{% if skin %}<div class="row" style="gap:18px">
<div>نوع البشرة: <b>{{ skin.skin_type or '—' }}</b></div><div>الفوتوتايب: <b>{{ skin.phototype or '—' }}</b></div>
{% if skin.concerns %}<div>المشاكل: {% for x in skin.concerns.split('، ') %}<span class="tag">{{ x }}</span> {% endfor %}</div>{% endif %}</div>
{% if skin.contra %}<div style="background:#fdecea;color:#8a1c1c;border-radius:8px;padding:6px 10px;margin-top:8px;font-weight:bold">⚠ انتبهي قبل العلاج: {{ skin.contra }}</div>{% endif %}
{% if skin.sensitivities %}<div style="margin-top:6px">حساسية من: <b>{{ skin.sensitivities }}</b></div>{% endif %}
{% if skin.routine %}<div class="mut">روتين العناية: {{ skin.routine }}</div>{% endif %}
{% if skin.notes %}<div class="mut">{{ skin.notes }}</div>{% endif %}
<div class="mut" style="font-size:12px">آخر تعديل: {{ skin.updated_at[:16] }}</div>
{% else %}<p class="mut">لا توجد بطاقة بشرة لهذه الزبونة. املئيها في أول جلسة (تبقى في ملفها للجلسات القادمة).</p>{% endif %}
<details{% if not skin %} open{% endif %} style="margin-top:8px"><summary class="btn light sm" style="display:inline-block">{{ 'تعديل البطاقة' if skin else 'ملء البطاقة' }}</summary>
<form method="post" action="{{ url_for('client_skin', cid=cid) }}" style="margin-top:10px">
<div class="row"><label>نوع البشرة<select name="skin_type"><option value="">—</option>{% for x in SKIN_TYPES %}<option {{ 'selected' if skin and skin.skin_type==x }}>{{ x }}</option>{% endfor %}</select></label>
<label>الفوتوتايب (لون البشرة)<select name="phototype"><option value="">—</option>{% for x in PHOTOTYPES %}<option {{ 'selected' if skin and skin.phototype==x }}>{{ x }}</option>{% endfor %}</select></label></div>
<p><b>مشاكل البشرة:</b></p><div class="chips">{% for x in SKIN_CONCERNS %}<label class="chip"><input type="checkbox" name="concerns" value="{{ x }}" {{ 'checked' if skin and skin.concerns and x in skin.concerns.split('، ') }}> {{ x }}</label>{% endfor %}</div>
<p><b style="color:#b3261e">موانع / انتباه:</b></p><div class="chips">{% for x in SKIN_CONTRA %}<label class="chip"><input type="checkbox" name="contra" value="{{ x }}" {{ 'checked' if skin and skin.contra and x in skin.contra.split('، ') }}> {{ x }}</label>{% endfor %}</div>
<div class="row"><label style="flex:1">حساسية من مواد معيّنة<input name="sensitivities" value="{{ skin.sensitivities or '' if skin else '' }}"></label>
<label style="flex:1">روتين العناية الحالي (المنتجات التي تستعملها)<input name="routine" value="{{ skin.routine or '' if skin else '' }}"></label></div>
<label>ملاحظات<textarea name="notes" rows="2">{{ skin.notes or '' if skin else '' }}</textarea></label>
<button class="btn">حفظ البطاقة</button></form></details></div>"""

TEMPLATES["aftercare.html"] = r"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>نصائح بعد الجلسة</title>
<style>body{font-family:Tahoma,Arial;max-width:680px;margin:20px auto;color:#3b2a1a}h1{color:#8a5a2b;font-size:22px;margin:4px 0}
.hd{display:flex;align-items:center;gap:12px;border-bottom:2px solid #c99a5b;padding-bottom:10px;margin-bottom:14px}
h2{font-size:17px;background:#f6efe3;padding:6px 10px;border-radius:8px}li{margin:6px 0;line-height:1.7}.mut{color:#7a6a58}
@media print{button{display:none}}</style></head><body>
<div class="hd"><img src="{{ url_for('static', filename='logo_full.jpg') }}" style="width:70px;border-radius:8px">
<div><b>{{ center }}</b><div class="mut">{{ v.branch }}</div></div><div style="margin-inline-start:auto;text-align:left" class="mut">{{ v.created_at[:10] }}</div></div>
<h1>نصائح بعد الجلسة</h1><p>السيدة: <b>{{ v.client }}</b></p>
{% for name, lines in tips %}<h2>{{ name }}</h2><ul>{% for l in lines if l.strip() %}<li>{{ l }}</li>{% endfor %}</ul>{% else %}
<p class="mut">لا توجد نصائح مكتوبة لهذه الخدمة. يمكن للمديرة كتابتها في صفحة «الخدمات».</p>{% endfor %}
{% if nxt %}<p style="border:1px dashed #c99a5b;border-radius:8px;padding:8px 12px">📅 موعدك القادم: <b>{{ nxt.start_at[:10] }}</b> على الساعة <b>{{ nxt.start_at[11:16] }}</b></p>{% endif %}
<p class="mut">لأي سؤال أو إذا شعرتِ بأي شيء غير عادي، اتصلي بالمركز.</p>
<button onclick="window.print()">طباعة</button><script>setTimeout(function(){window.print()},400)</script></body></html>"""


TEMPLATES["operations.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}إلغاء العمليات — {{ branch_name(br) }}</h1>
{% if branches %}<div class="row noprint" style="margin-bottom:10px">{% for b in branches %}<a class="btn {{ '' if b.id==br else 'light' }}" href="{{ url_for('operations', branch=b.id, day=day) }}">{{ b.name }}</a>{% endfor %}</div>{% endif %}
<div class="card"><form class="row"><input type="hidden" name="branch" value="{{ br }}"><label>اليوم<input type="date" name="day" value="{{ day }}"{% if not admin %}{% endif %}></label><button class="btn light">عرض</button></form>
<p class="mut">العملية الملغاة <b>تبقى محفوظة</b> في «العمليات الملغاة»، لكنها لا تدخل في الصندوق ولا في تقرير الشهر ولا في المخزون (السلعة ترجع للمخزون).
{% if not admin %}{% if direct %}عمليات <b>اليوم</b> تُلغى أو تُصحَّح مباشرة، والمديرة تطّلع عليها. عمليات الأمس تُرسل طلبًا إلى المديرة.{% else %}يُرسل الإلغاء طلبًا إلى المديرة، وعند موافقتها يُنفَّذ تلقائيًا.{% endif %}{% endif %}</p></div>
<div class="card"><h2>عمليات يوم {{ day }} ({{ ops|length }})</h2>
<table><tr><th>الوقت</th><th>العملية</th><th>الزبون</th><th>المبلغ</th><th>بواسطة</th><th class="noprint">إلغاء</th></tr>
{% for o in ops %}<tr><td>{{ (o.at or '')[11:16] }}</td><td>{{ o.label }}</td><td>{{ o.client or '' }}</td><td>{{ o.amount|money if o.amount is not none else '' }}</td><td class="mut">{{ o.by or '' }}</td>
<td class="noprint">{% if (o.kind, o.id) in pend %}<span class="tag amber">في انتظار المديرة</span>{% else %}
<form method="post" class="row" style="gap:4px" onsubmit="return confirm('إلغاء هذه العملية؟')"><input type="hidden" name="kind" value="{{ o.kind }}"><input type="hidden" name="id" value="{{ o.id }}"><input type="hidden" name="day" value="{{ day }}"><input type="hidden" name="branch" value="{{ br }}">
<input name="reason" placeholder="السبب" required style="width:140px"><button class="btn red sm">{{ 'إلغاء' if (admin or direct) else 'طلب إلغاء' }}</button>
{% if o.kind=='payment' and (admin or direct) %}<a class="btn light sm" href="{{ url_for('payment_fix', pid=o.id) }}">✎ تصحيح</a>{% endif %}
{% if o.kind=='visit' %}<a class="btn light sm" href="{{ url_for('visit_view', vid=o.id) }}">فتح</a>{% endif %}</form>{% endif %}</td></tr>
{% else %}<tr><td colspan="6" class="mut">لا توجد عمليات في هذا اليوم</td></tr>{% endfor %}</table>
{% if ops %}<form method="post" class="row noprint" style="margin-top:14px;border-top:1px dashed #e0d2bb;padding-top:12px" onsubmit="return confirm('إلغاء كل عمليات يوم {{ day }}؟ (تبقى محفوظة في «العمليات الملغاة»)')">
<input type="hidden" name="kind" value="day"><input type="hidden" name="day" value="{{ day }}"><input type="hidden" name="branch" value="{{ br }}">
<b style="color:#b3261e">⚠ إلغاء كل عمليات هذا اليوم ({{ ops|length }}):</b><input name="reason" placeholder="السبب (مثلا: يوم تجريبي)" required style="width:220px">
<button class="btn red">{{ 'إلغاء الكل' if admin else 'طلب إلغاء الكل' }}</button></form>{% endif %}</div>
{% if done %}<div class="card"><h2>أُلغيت في هذا اليوم ({{ done|length }})</h2><table><tr><th>العملية</th><th>المبلغ</th><th>السبب</th><th>طلبها</th><th>نفّذها</th><th>وقت الإلغاء</th></tr>
{% for d in done %}<tr style="color:#7a6a58"><td><s>{{ d.summary }}</s></td><td>{{ d.amount|money }}</td><td>{{ d.reason }}</td><td>{{ d.req_name or '' }}</td><td>{{ d.by_name or '' }}</td><td>{{ d.created_at[:16] }}</td></tr>{% endfor %}</table></div>{% endif %}
{% endblock %}"""

TEMPLATES["cancelled_ops.html"] = r"""{% extends "base.html" %}{% from "macros.html" import branch_filter with context %}{% block body %}
<h1>{{ page_icon() }}العمليات الملغاة</h1>
<div class="card noprint"><form class="row"><label>الشهر<input type="month" name="month" value="{{ mm }}"></label>{{ branch_filter(br) }}<button class="btn light">عرض</button><button type="button" class="btn gold" onclick="window.print()">طباعة</button></form>
<p class="mut">هذه عمليات ملغاة: محفوظة هنا فقط، ولا تدخل في الصندوق ولا في التقارير.</p></div>
<div class="card"><table><tr><th>يوم العملية</th>{% if not br %}<th>الفرع</th>{% endif %}<th>النوع</th><th>العملية</th><th>المبلغ</th><th>السبب</th><th>طلبها</th><th>نفّذها</th><th>وقت الإلغاء</th></tr>
{% for d in rows %}<tr><td>{{ d.day }}</td>{% if not br %}<td>{{ d.branch }}</td>{% endif %}<td>{{ {'payment':'وصل','visit':'زيارة','charge':'مبلغ في الانتظار','expense':'مصروف','stock':'حركة مخزون'}.get(d.kind, d.kind) }}</td>
<td>{{ d.summary }}</td><td>{{ d.amount|money }}</td><td>{{ d.reason }}</td><td>{{ d.req_name or '' }}</td><td>{{ d.by_name or '' }}</td><td class="mut">{{ d.created_at[:16] }}</td></tr>
{% else %}<tr><td colspan="9" class="mut">لا توجد عمليات ملغاة في هذا الشهر</td></tr>{% endfor %}</table></div>{% endblock %}"""

TEMPLATES["stock_opening.html"] = r"""{% extends "base.html" %}{% block body %}
<style>.og{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:10px}
.oi{background:#fff;border:1px solid #eadcc6;border-radius:12px;padding:10px 12px;display:flex;flex-direction:column;gap:6px}
.oi.ch{border-color:#2a6153;background:#eef6f2}.oi .nm{font-weight:bold}.oi .now{color:#6b6257;font-size:13px}
.qty{display:flex;align-items:center;gap:6px}.qty button{width:42px;height:42px;font-size:22px;border-radius:10px;border:1px solid #d9c7ad;background:#fbf7f0;cursor:pointer}
.qty input{width:90px;height:42px;font-size:20px;text-align:center;font-weight:bold}
.cath{grid-column:1/-1;margin:10px 0 0;color:#f3d6a8;border-bottom:2px solid #e4ab74;padding-bottom:4px}
.savebar{position:sticky;bottom:0;background:#173f36;color:#fff;padding:12px 16px;border-radius:12px;display:flex;gap:12px;align-items:center;justify-content:space-between;margin-top:14px;z-index:5}</style>
<h1>{{ page_icon() }}إدخال المخزون الموجود — {{ branch_name(br) }}</h1>
{% if branches %}<div class="row" style="margin-bottom:10px">{% for b in branches %}<a class="btn {{ '' if b.id==br else 'light' }}" href="{{ url_for('stock_opening', branch=b.id) }}">{{ b.name }}</a>{% endfor %}</div>{% endif %}
<div class="card"><p>عُدّي ما يوجد في هذا الفرع من كل منتج، واكتبي <b>الكمية الموجودة الآن</b> (أو استعملي − و ＋). المنتجات التي لا توجد عندكم اتركيها فارغة.
ثم اضغطي <b>حفظ</b> مرة واحدة في الأسفل. بعد ذلك كل ما يدخل يُسجَّل من «المشتريات».</p>
<div class="row"><input id="flt" placeholder="🔎 ابحثي عن منتج..." style="flex:1;font-size:18px">
<button type="button" class="btn light sm" onclick="qpShow(true)">＋ منتج غير موجود في القائمة</button></div></div>
{% include "quick_product.html" %}
<form method="post" id="of"><input type="hidden" name="branch" value="{{ br }}">
<div class="og" id="og">{% set ns = namespace(cat=None) %}
{% for r in rows %}{% set cat = ('مواد العمل' if r.usage=='use' else (r.category or 'أخرى')) %}{% if cat != ns.cat %}<h2 class="cath">{{ cat }}</h2>{% set ns.cat = cat %}{% endif %}
<div class="oi" data-n="{{ r.name }}"><div class="nm">{{ item_ic(r.name,'product') }}{{ r.name }}</div>
<div class="now">في البرنامج الآن: <b>{{ '%g'|format(r.qty) }}</b>{% if r.price %} · سعر البيع {{ r.price|money }}{% endif %}</div>
<div class="qty"><button type="button" onclick="st(this,-1)">−</button><input name="q_{{ r.id }}" type="number" min="0" step="any" inputmode="decimal" placeholder="{{ '%g'|format(r.qty) }}" oninput="mk(this)"><button type="button" onclick="st(this,1)">＋</button></div>
<div class="row" style="gap:8px">{% if can_cost %}<label class="now">سعر الشراء<input name="c_{{ r.id }}" type="number" min="0" step="any" value="{{ '%g'|format(r.cost) if r.cost else '' }}" style="width:105px" oninput="mk(this)"></label>{% endif %}
{% if can_price %}<label class="now">سعر البيع<input name="s_{{ r.id }}" type="number" min="0" step="any" value="{{ '%g'|format(r.price) if r.price else '' }}" style="width:105px" oninput="mk(this)"></label>{% endif %}</div>
<div class="warn" style="display:none;color:#b3261e;font-size:13px">⚠ سعر البيع أقل من سعر الشراء</div></div>
{% endfor %}</div>
<div class="savebar"><span id="cnt">لم تُكتب أي كمية بعد</span><button class="btn gold" onclick="return confirm('حفظ المخزون لهذا الفرع؟')">💾 حفظ المخزون</button></div></form>
<script>var QP_NEED_PRICE=false;
function mk(i){var b=i.closest('.oi');var qi=b.querySelector('.qty input');b.classList.toggle('ch',qi.value!=='');
 var c=b.querySelector('input[name^=c_]'),s=b.querySelector('input[name^=s_]');if(c&&s){var w=parseFloat(c.value)>0&&parseFloat(s.value)>0&&parseFloat(s.value)<parseFloat(c.value);b.querySelector('.warn').style.display=w?'':'none'}var n=document.querySelectorAll('.oi.ch').length;document.getElementById('cnt').textContent=n?('كتبتِ الكمية لـ '+n+' منتج'):'لم تُكتب أي كمية بعد'}
function st(b,d){var i=b.parentNode.querySelector('input');var v=i.value===''?(parseFloat(i.placeholder)||0):parseFloat(i.value)||0;v=Math.max(0,v+d);i.value=v;mk(i)}
document.getElementById('flt').oninput=function(){var q=this.value.trim();document.querySelectorAll('.oi').forEach(function(e){e.style.display=!q||e.dataset.n.indexOf(q)>=0?'':'none'});
 document.querySelectorAll('.cath').forEach(function(h){h.style.display=q?'none':''})};
document.querySelectorAll('.qty input').forEach(function(i,k,all){i.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();var n=all[k+1];if(n){n.focus();n.select()}}})});
function qpDone(p){location.reload()}</script>{% endblock %}"""

TEMPLATES["day_report.html"] = r"""{% extends "base.html" %}{% block body %}
<style>.dr{background:#fff;padding:18px;border-radius:10px;max-width:900px;margin:auto}.dr table{width:100%;border-collapse:collapse}
.dr th,.dr td{border:1px solid #9a8c78;padding:4px 6px;font-size:14px}.dr th{background:#efe2cf}
.dr .two{display:grid;grid-template-columns:1fr 1fr;gap:10px}.dr h3{text-align:center;margin:12px 0 6px}
@media print{.dr{padding:0;max-width:none}.dr th,.dr td{font-size:12px;padding:3px 5px}}</style>
<form class="row noprint" style="margin-bottom:10px"><label>اليوم<input type="date" name="d" value="{{ d }}"></label>
<label>الفرع<select name="branch"><option value="0">كل الفروع</option>{% for b in all_branches %}<option value="{{ b.id }}" {{ 'selected' if br==b.id }}>{{ b.name }}</option>{% endfor %}</select></label>
<button class="btn light">عرض</button><button type="button" class="btn gold" onclick="window.print()">🖨 طباعة</button></form>
<div class="dr">
<div style="display:flex;align-items:center;justify-content:space-between;border-bottom:2px solid #c99a5b;padding-bottom:8px">
<img src="{{ url_for('static', filename='logo_full.jpg') }}" style="width:70px;border-radius:6px">
<div style="text-align:center"><div style="font-size:22px;font-weight:bold">تقرير اليوم</div><div>{{ branch_name(br) if br else 'كل الفروع' }}</div></div>
<div style="text-align:left"><div>التاريخ: <b>{{ d|dmy }}</b></div><div style="font-size:18px">المجموع: <b>{{ total|money }}</b></div></div></div>
<h3>أوقات دخول وخروج الموظفين</h3>
<table><tr><th style="width:40px">الرقم</th><th>الاسم</th><th>الدخول</th><th>الخروج</th></tr>
{% for a in att %}<tr><td>{{ loop.index }}</td><td>{{ a.name }}</td><td>{{ a.check_in or ('غائب' if a.status=='absent' else '') }}</td><td>{{ a.check_out or '' }}</td></tr>
{% else %}{% for i in range(1,5) %}<tr><td>{{ i }}</td><td></td><td></td><td></td></tr>{% endfor %}{% endfor %}</table>
<h3>التقرير المالي</h3>
<div class="two">{% for part in [rows[:half], rows[half:]] %}{% set off = 0 if loop.first else half %}
<table><tr><th style="width:36px">الرقم</th><th>الاسم واللقب</th><th>الجلسة</th><th style="width:80px">السعر</th></tr>
{% for r in part %}<tr><td>{{ off + loop.index }}</td><td>{{ r.name }}</td><td>{{ r.what }}</td><td>{{ r.amount|money }}</td></tr>{% endfor %}
{% for i in range(part|length, half) %}<tr><td>{{ off + i + 1 }}</td><td>&nbsp;</td><td></td><td></td></tr>{% endfor %}</table>{% endfor %}</div>
<table style="margin-top:10px"><tr><th>عدد العمليات</th><td>{{ rows|length }}</td><th>المجموع</th><td><b>{{ total|money }} {{ cur }}</b></td>
<th>المصاريف</th><td>{{ exp|money }}</td><th>الصافي</th><td><b>{{ (total-exp)|money }}</b></td></tr></table>
</div>{% endblock %}"""

TEMPLATES["stock_manage.html"] = r"""{% extends "base.html" %}{% block body %}
<h1>{{ page_icon() }}إدارة المخزون — {{ branch_name(br) }}</h1>
{% if branches and not printing %}<div class="row noprint" style="margin-bottom:10px">{% for b in branches %}<a class="btn {{ '' if b.id==br else 'light' }}" href="{{ url_for('stock_manage', branch=b.id) }}">{{ b.name }}</a>{% endfor %}</div>{% endif %}
{% if printing %}<p>ورقة الجرد — {{ now_hm()[:10] }} — اكتبوا الكمية الموجودة فعلًا.</p>
<table><tr><th>المنتج</th><th>الفئة</th><th>في البرنامج</th><th style="width:140px">الكمية الحقيقية</th></tr>
{% for r in rows %}<tr><td>{{ r.name }}</td><td>{{ r.category or '' }}</td><td>{{ '%g'|format(r.qty) }}</td><td></td></tr>{% endfor %}</table>
<script>setTimeout(function(){window.print()},400)</script>{% else %}
<div class="card noprint"><p class="mut">إذا كانت الكمية في البرنامج لا تطابق الواقع (خطأ، مواد استُعملت ولم تُسجَّل، تلف...): اكتب <b>الكمية الحقيقية التي وجدتها</b>، ويحسب البرنامج الفرق تلقائيًا ويسجّله مع السبب.
اترك الخانة فارغة للمنتجات الصحيحة.</p>
<form class="row"><input type="hidden" name="branch" value="{{ br }}"><input name="q" value="{{ q }}" placeholder="ابحث عن منتج"><button class="btn light">بحث</button>
<a class="btn gold" href="{{ url_for('stock_manage', branch=br, print=1) }}" target="_blank">{{ ic('print') }} طباعة ورقة الجرد</a>
<a class="btn" href="{{ url_for('stock_opening', branch=br) }}">📦 إدخال المخزون الموجود (سهل)</a></form></div>
<form method="post" class="card"><input type="hidden" name="branch" value="{{ br }}">
<table><tr><th>المنتج</th><th>النوع</th><th>في البرنامج</th><th>الكمية الحقيقية</th><th>الفرق</th></tr>
{% for r in rows %}<tr><td>{{ item_ic(r.name,'product') }}{{ r.name }}</td><td class="mut">{{ PRODUCT_USAGE.get(r.usage, '') }}</td><td><b>{{ '%g'|format(r.qty) }}</b></td>
<td><input name="real_{{ r.id }}" type="number" step="any" style="width:90px" data-cur="{{ r.qty }}" oninput="var d=this.value===''?'':(+this.value-+this.dataset.cur);var c=this.closest('tr').querySelector('.df');c.textContent=d===''?'':(d>0?'+':'')+Math.round(d*1000)/1000;c.style.color=d<0?'#b3261e':'#145c32'"></td><td class="df"></td></tr>{% endfor %}</table>
<div class="row" style="margin-top:12px"><label>السبب<select name="reason" required><option value="">— اختار —</option>{% for x in reasons %}<option>{{ x }}</option>{% endfor %}</select></label>
<label style="flex:1">ملاحظة<input name="note" placeholder="مثلا: جرد آخر الشهر"></label><button class="btn">حفظ التصحيح</button></div></form>
<div class="card"><h2>التصحيحات (آخر 60 يوم)</h2>{% if can_cost and loss %}<p>قيمة النقص بسعر الشراء: <b style="color:#b3261e">{{ loss|money }}</b></p>{% endif %}
<table><tr><th>الوقت</th><th>المنتج</th><th>الفرق</th><th>السبب</th><th>بواسطة</th></tr>
{% for m in log %}<tr{% if m.cancelled %} style="color:#999"{% endif %}><td>{{ m.created_at[:16] }}</td><td>{{ m.name }}</td><td><b style="color:{{ '#b3261e' if m.qty<0 else '#145c32' }}">{{ '%+g'|format(m.qty) }}</b></td><td>{{ m.reason }}{% if m.cancelled %} <span class="tag">ملغاة</span>{% endif %}</td><td class="mut">{{ m.by_name or '' }}</td></tr>
{% else %}<tr><td colspan="5" class="mut">لا توجد تصحيحات</td></tr>{% endfor %}</table></div>{% endif %}{% endblock %}"""
