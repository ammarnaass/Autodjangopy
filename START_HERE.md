# 🚀 ابدأ من هنا - START HERE

## 👋 مرحباً بك في Tech News Blogger!

هذا مشروع **Django كامل ومتكامل** لجمع الأخبار التقنية تلقائياً، إعادة صياغتها بالذكاء الاصطناعي، ونشرها على Blogger.

---

## ⚡ البدء السريع (5 دقائق)

### 1. التثبيت
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

### 2. إعداد قاعدة البيانات
```bash
python manage.py migrate
python manage.py createsuperuser
```

### 3. تشغيل المشروع
```bash
python manage.py runserver
```

افتح: http://127.0.0.1:8000/admin/

### 4. أضف مصدر أخبار
في Admin ← مصادر الأخبار:
- الاسم: `TechCrunch`
- الرابط: `https://techcrunch.com/feed/`
- النوع: `RSS Feed`
- ✓ مفعّل

### 5. جرّب النظام!
```bash
python manage.py fetch_feeds
```

**🎉 تهانينا! جلبت أول مقالاتك!**

---

## 📚 اقرأ التوثيق

### للمبتدئين
1. **QUICK_START.md** - بدء سريع (5 دقائق)
2. **INSTALLATION_GUIDE.md** - دليل مفصل خطوة بخطوة

### للاستخدام اليومي
3. **COMMANDS_REFERENCE.md** - جميع الأوامر المتاحة
4. **README.md** - دليل شامل

### للمطورين
5. **API_DOCUMENTATION.md** - توثيق Services و APIs
6. **PROJECT_STRUCTURE.md** - هيكل المشروع
7. **FEATURES.md** - قائمة المميزات الكاملة

### للمساهمة
8. **CONTRIBUTING.md** - كيف تساهم في المشروع

---

## 🎯 ماذا يفعل المشروع؟

### 1️⃣ جلب المقالات
```bash
python manage.py fetch_feeds
```
يجلب أحدث المقالات من مصادر RSS والمواقع

### 2️⃣ إعادة الصياغة بالـ AI
```bash
python manage.py rewrite_articles --limit 5
```
يعيد صياغة المقالات باستخدام OpenAI أو Claude

### 3️⃣ النشر على Blogger
```bash
python manage.py publish_articles --limit 3
```
ينشر المقالات تلقائياً على مدونتك

### 4️⃣ كل شيء معاً!
```bash
python manage.py run_pipeline
```
جلب + إعادة صياغة + نشر في أمر واحد!

---

## 🔑 المتطلبات للعمل الكامل

### ✅ أساسي (مجاني)
- Python 3.8+
- حساب Google (للـ Blogger)

### ✅ لإعادة الصياغة (مدفوع)
اختر واحد:
- **OpenAI API Key** - من https://platform.openai.com/
  - GPT-3.5-turbo: ~$0.002 لكل 1000 كلمة
  - GPT-4: أغلى لكن أفضل
- **Anthropic Claude** - من https://console.anthropic.com/
  - Claude 3: بديل ممتاز

💡 **نصيحة**: ابدأ بـ GPT-3.5-turbo للتجربة!

### ✅ للنشر على Blogger (مجاني)
- حساب Blogger
- Google Cloud Project (مجاني)
- تفعيل Blogger API

---

## 📁 الملفات المهمة

```
tech_news_blogger/
├── README.md                 ← اقرأني أولاً
├── QUICK_START.md            ← بدء سريع
├── INSTALLATION_GUIDE.md     ← دليل التثبيت الشامل
├── requirements.txt          ← المكتبات المطلوبة
├── .env.example              ← قالب للمفاتيح السرية
├── manage.py                 ← نقطة الدخول
└── news_aggregator/
    ├── models.py             ← قاعدة البيانات
    ├── services.py           ← منطق الأعمال
    ├── admin.py              ← لوحة الإدارة
    ├── views.py              ← الواجهات
    └── management/commands/  ← الأوامر
```

---

## 🌟 الواجهات المتاحة

| الرابط | الوصف |
|--------|-------|
| `/` | قائمة جميع المقالات |
| `/published/` | المقالات المنشورة فقط |
| `/dashboard/` | لوحة تحكم تفاعلية |
| `/admin/` | Django Admin (الأهم!) |

---

## ❓ أسئلة شائعة

### Q: هل أحتاج API Key فوراً؟
**A:** لا! يمكنك البدء بجلب المقالات بدون API. للإعادة صياغة والنشر، ستحتاج API.

### Q: كم يكلف OpenAI؟
**A:** GPT-3.5-turbo رخيص جداً (~$0.002 لكل 1000 كلمة). يمكنك إعادة صياغة 500 مقالة بـ $1 تقريباً!

### Q: هل يعمل بدون Blogger؟
**A:** نعم! يمكنك استخدامه فقط لجمع وإعادة صياغة المقالات، ثم نشرها يدوياً.

### Q: هل أستطيع إضافة مصادر عربية؟
**A:** بالتأكيد! أضف أي مصدر RSS عربي من Admin.

### Q: كيف أجعله يعمل تلقائياً 24/7؟
**A:** استخدم Cron Job أو Celery Beat. راجع `COMMANDS_REFERENCE.md` → قسم الأتمتة.

---

## 🆘 هل تحتاج مساعدة؟

### 1. تحقق من التوثيق
- **README.md** للدليل الشامل
- **INSTALLATION_GUIDE.md** للتثبيت خطوة بخطوة

### 2. راجع الأخطاء
- افتح Django Admin ← سجلات العمليات
- ابحث عن الأخطاء الحمراء

### 3. حل المشاكل الشائعة
راجع قسم "استكشاف الأخطاء" في README.md

---

## 🎯 الخطوات التالية

بعد التثبيت الأساسي:

### ✅ الخطوة 1: أضف المزيد من المصادر
- TechCrunch
- The Verge
- Wired
- Ars Technica
- مصادر عربية

### ✅ الخطوة 2: احصل على OpenAI API Key
1. اذهب إلى https://platform.openai.com/
2. سجّل الدخول
3. API Keys ← Create new secret key
4. انسخه واحفظه

### ✅ الخطوة 3: أضف إعدادات إعادة الصياغة
في Admin ← إعدادات إعادة الصياغة

### ✅ الخطوة 4: إعداد Blogger (اختياري)
اتبع INSTALLATION_GUIDE.md ← قسم "إعداد Blogger API"

### ✅ الخطوة 5: جدول Pipeline للعمل التلقائي
استخدم Cron لتشغيل Pipeline كل ساعة

---

## 🚀 أمثلة سريعة

### مثال 1: جلب 10 مقالات وإعادة صياغة 3
```bash
python manage.py fetch_feeds
python manage.py rewrite_articles --limit 3
```

### مثال 2: Pipeline كامل
```bash
python manage.py run_pipeline --rewrite-limit 5 --publish-limit 2
```

### مثال 3: جدولة تلقائية (Cron)
```bash
# تحرير crontab
crontab -e

# تشغيل كل ساعة
0 * * * * cd /path/to/project && /path/to/venv/bin/python manage.py run_pipeline
```

---

## 📊 ماذا تتوقع؟

### بعد 5 دقائق:
✅ المشروع يعمل
✅ جلبت أول مقالات

### بعد 15 دقيقة:
✅ أضفت OpenAI API
✅ أعدت صياغة مقالاتك

### بعد 30 دقيقة:
✅ ربطت حساب Blogger
✅ نشرت أول مقالة

### بعد ساعة:
✅ جدولت Pipeline للعمل تلقائياً
✅ الموقع يعمل 24/7!

---

## 💪 ميزات رائعة

✨ **جلب تلقائي** من RSS ومواقع الويب
✨ **إعادة صياغة بالـ AI** (GPT/Claude)
✨ **نشر تلقائي** على Blogger
✨ **لوحة تحكم احترافية** ملونة ومنظمة
✨ **سجلات تفصيلية** لكل عملية
✨ **أوامر سهلة** للتشغيل
✨ **توثيق شامل** 8 ملفات!
✨ **مفتوح المصدر** MIT License

---

## 🎉 استعد لإطلاق موقعك!

```bash
# 1. ثبّت المشروع
pip install -r requirements.txt

# 2. أعد قاعدة البيانات
python manage.py migrate

# 3. أنشئ حساب admin
python manage.py createsuperuser

# 4. شغّل المشروع
python manage.py runserver

# 5. افتح Admin وابدأ!
# http://127.0.0.1:8000/admin/
```

---

## 📞 روابط مهمة

- **Documentation**: اقرأ `README.md`
- **Quick Start**: راجع `QUICK_START.md`
- **Installation**: اتبع `INSTALLATION_GUIDE.md`
- **Commands**: استخدم `COMMANDS_REFERENCE.md`
- **GitHub**: [رابط المشروع]
- **Issues**: [رابط Issues]

---

**🚀 الآن ابدأ رحلتك مع Tech News Blogger!**

**حظاً موفقاً! 🎯**

---

## 📝 ملاحظة أخيرة

هذا المشروع:
- ✅ **كامل ومتكامل** - جاهز للاستخدام الفوري
- ✅ **موثق بالكامل** - كل شيء مشروح
- ✅ **احترافي** - كود نظيف ومنظم
- ✅ **قابل للتخصيص** - عدّل كل شيء
- ✅ **مفتوح المصدر** - استخدمه كما تشاء

**لا تنسَ ⭐ المشروع على GitHub!**
