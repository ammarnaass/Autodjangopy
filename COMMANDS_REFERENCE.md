# 📖 مرجع كامل لجميع الأوامر - Django Management Commands

## 🎯 الأوامر الأساسية

### 1. جلب المقالات (Fetch Feeds)

```bash
python manage.py fetch_feeds
```

**الوظيفة:**
- يجلب المقالات الجديدة من جميع المصادر المفعّلة
- يدعم RSS Feeds و Web Scraping
- يتجنب التكرار تلقائياً عبر hash الروابط
- يستخرج النص الكامل من المقالات

**مثال على النتيجة:**
```
📥 بدء جلب المقالات...

✅ تم بنجاح!
  ✓ تم جلب: 23 مقالة جديدة
  ⏭️  تم تخطي: 5 مقالات موجودة
```

**متى تستخدمه:**
- عند بدء المشروع لأول مرة
- للحصول على أحدث المقالات
- قبل تشغيل إعادة الصياغة

---

### 2. إعادة صياغة المقالات (Rewrite Articles)

```bash
python manage.py rewrite_articles [--limit N]
```

**المعاملات:**
- `--limit N` : عدد المقالات المراد إعادة صياغتها (افتراضي: 10)

**أمثلة:**
```bash
# إعادة صياغة 10 مقالات (افتراضي)
python manage.py rewrite_articles

# إعادة صياغة 5 مقالات فقط
python manage.py rewrite_articles --limit 5

# إعادة صياغة مقالة واحدة للتجربة
python manage.py rewrite_articles --limit 1
```

**الوظيفة:**
- يعيد صياغة المقالات بحالة "Fetched"
- يستخدم API المُعدّ في "إعدادات إعادة الصياغة"
- يحوّل النص إلى HTML منسق تلقائياً
- يحفظ النتيجة في قاعدة البيانات

**مثال على النتيجة:**
```
✍️  بدء إعادة صياغة 5 مقالات...

✅ تمت إعادة صياغة 5 مقالات بنجاح!
```

**ملاحظات:**
- يتوقف لمدة 2 ثانية بين كل مقالة (تجنب Rate Limiting)
- إذا فشلت مقالة، يستمر مع البقية
- تُسجّل جميع الأخطاء في ProcessLog

---

### 3. نشر المقالات (Publish Articles)

```bash
python manage.py publish_articles [--limit N]
```

**المعاملات:**
- `--limit N` : عدد المقالات المراد نشرها (افتراضي: 5)

**أمثلة:**
```bash
# نشر 5 مقالات (افتراضي)
python manage.py publish_articles

# نشر 3 مقالات فقط
python manage.py publish_articles --limit 3

# نشر مقالة واحدة للتجربة
python manage.py publish_articles --limit 1
```

**الوظيفة:**
- ينشر المقالات بحالة "Rewritten" على Blogger
- يستخدم OAuth2 للمصادقة
- يحدّث Tokens تلقائياً إذا انتهت صلاحيتها
- يحفظ رابط المنشور ومعرفه

**مثال على النتيجة:**
```
📤 بدء نشر 3 مقالات على Blogger...

✅ تم نشر 3 مقالات بنجاح!
```

**ملاحظات:**
- يتطلب إعداد Blogger API وربط الحساب
- يتوقف لمدة 3 ثوانٍ بين كل مقالة
- النشر التلقائي يعمل فقط إذا كان مفعّلاً في الإعدادات

---

### 4. تشغيل Pipeline كامل (Run Pipeline)

```bash
python manage.py run_pipeline [--rewrite-limit N] [--publish-limit M]
```

**المعاملات:**
- `--rewrite-limit N` : عدد المقالات المراد إعادة صياغتها (افتراضي: 10)
- `--publish-limit M` : عدد المقالات المراد نشرها (افتراضي: 5)

**أمثلة:**
```bash
# تشغيل Pipeline بالإعدادات الافتراضية
python manage.py run_pipeline

# إعادة صياغة 20 مقالة ونشر 10
python manage.py run_pipeline --rewrite-limit 20 --publish-limit 10

# إعادة صياغة 5 ونشر 2
python manage.py run_pipeline --rewrite-limit 5 --publish-limit 2

# جلب فقط بدون إعادة صياغة أو نشر
python manage.py run_pipeline --rewrite-limit 0 --publish-limit 0
```

**الوظيفة:**
يقوم بتشغيل العملية الكاملة تلقائياً:
1. ✅ جلب المقالات الجديدة من جميع المصادر
2. ✅ إعادة صياغة N مقالة
3. ✅ نشر M مقالة على Blogger

**مثال على النتيجة:**
```
🚀 بدء تشغيل Pipeline...

✅ النتائج:
  📥 تم جلب: 15 مقالة جديدة
  ⏭️  تم تخطي: 3 مقالات موجودة
  ✍️  تمت إعادة الصياغة: 10 مقالات
  📤 تم النشر: 5 مقالات

🎉 انتهى Pipeline بنجاح!
```

**متى تستخدمه:**
- للتشغيل الدوري (كل ساعة أو يومياً)
- للأتمتة الكاملة
- عند إعداد Cron Job أو Task Scheduler

---

## 🔧 أوامر Django الأساسية

### إنشاء Super User
```bash
python manage.py createsuperuser
```

### تشغيل السيرفر
```bash
# Development server
python manage.py runserver

# على port محدد
python manage.py runserver 8080

# على جميع الـ interfaces
python manage.py runserver 0.0.0.0:8000
```

### إدارة قاعدة البيانات
```bash
# إنشاء migrations
python manage.py makemigrations

# تطبيق migrations
python manage.py migrate

# إعادة تعيين قاعدة البيانات
python manage.py flush

# فتح shell للقاعدة
python manage.py dbshell
```

### Django Shell (Python Interactive)
```bash
python manage.py shell
```

**أمثلة على الاستخدام:**
```python
# عرض جميع المقالات
from news_aggregator.models import Article
articles = Article.objects.all()
for article in articles:
    print(f"{article.title} - {article.status}")

# عرض المقالات المنشورة
published = Article.objects.filter(status='published')
print(f"عدد المقالات المنشورة: {published.count()}")

# إعادة تعيين حالة مقالة
article = Article.objects.get(id=1)
article.status = 'fetched'
article.save()

# حذف جميع المقالات الفاشلة
Article.objects.filter(status='failed').delete()
```

### جمع Static Files
```bash
python manage.py collectstatic
```

---

## 🔥 أمثلة متقدمة

### 1. معالجة دفعة كبيرة
```bash
# جلب + إعادة صياغة + نشر دفعة كبيرة
python manage.py run_pipeline --rewrite-limit 50 --publish-limit 30
```

### 2. إعادة صياغة فقط (بدون نشر)
```bash
python manage.py fetch_feeds
python manage.py rewrite_articles --limit 20
# توقف هنا - راجع النتائج في Admin قبل النشر
```

### 3. نشر المقالات المعلقة فقط
```bash
# إذا كان لديك مقالات معاد صياغتها جاهزة
python manage.py publish_articles --limit 10
```

### 4. Pipeline سريع للتجربة
```bash
# جلب + إعادة صياغة مقالة واحدة + نشر
python manage.py run_pipeline --rewrite-limit 1 --publish-limit 1
```

---

## 🤖 الأتمتة

### باستخدام Cron (Linux/Mac)

```bash
# تحرير crontab
crontab -e

# أمثلة على الجدولة:

# تشغيل Pipeline كل ساعة
0 * * * * cd /path/to/project && /path/to/venv/bin/python manage.py run_pipeline

# تشغيل Pipeline كل 6 ساعات
0 */6 * * * cd /path/to/project && /path/to/venv/bin/python manage.py run_pipeline

# جلب المقالات كل 30 دقيقة
*/30 * * * * cd /path/to/project && /path/to/venv/bin/python manage.py fetch_feeds

# تشغيل يومياً في الساعة 8 صباحاً
0 8 * * * cd /path/to/project && /path/to/venv/bin/python manage.py run_pipeline

# حفظ النتائج في ملف log
0 * * * * cd /path/to/project && /path/to/venv/bin/python manage.py run_pipeline >> /tmp/pipeline.log 2>&1
```

### باستخدام Celery (متقدم)

```bash
# تشغيل Celery worker
celery -A tech_news_blogger worker --loglevel=info

# تشغيل Celery beat (للمهام المجدولة)
celery -A tech_news_blogger beat --loglevel=info

# تشغيل كلاهما معاً
celery -A tech_news_blogger worker --beat --loglevel=info
```

**المهام المُعرّفة:**
- `run_full_pipeline_task` - تشغيل Pipeline كامل
- `fetch_feeds_task` - جلب المقالات
- `rewrite_articles_task` - إعادة الصياغة
- `publish_articles_task` - النشر

---

## 📊 مراقبة وتتبع

### عرض السجلات في Shell
```bash
python manage.py shell
```

```python
from news_aggregator.models import ProcessLog

# آخر 10 سجلات
logs = ProcessLog.objects.all()[:10]
for log in logs:
    print(f"[{log.log_type}] {log.message} - {log.created_at}")

# سجلات الأخطاء فقط
errors = ProcessLog.objects.filter(is_error=True)[:20]
for error in errors:
    print(f"ERROR: {error.message}")

# إحصائيات
from news_aggregator.models import Article
print(f"إجمالي المقالات: {Article.objects.count()}")
print(f"في انتظار إعادة الصياغة: {Article.objects.filter(status='fetched').count()}")
print(f"جاهزة للنشر: {Article.objects.filter(status='rewritten').count()}")
print(f"منشورة: {Article.objects.filter(status='published').count()}")
```

### تصدير البيانات
```bash
# تصدير جميع المقالات إلى JSON
python manage.py dumpdata news_aggregator.Article > articles.json

# تصدير المصادر
python manage.py dumpdata news_aggregator.NewsSource > sources.json

# تصدير كل شيء
python manage.py dumpdata > full_backup.json
```

### استيراد البيانات
```bash
python manage.py loaddata articles.json
```

---

## ⚠️ ملاحظات هامة

### Rate Limiting
- **OpenAI**: لديه حد لعدد الطلبات في الدقيقة
- **Claude**: نفس الشيء
- **Blogger API**: محدود بعدد الطلبات في اليوم

**الحل:** استخدم `--limit` لتحديد عدد المقالات

### التعامل مع الأخطاء
- جميع الأخطاء تُسجّل في `ProcessLog`
- المقالات الفاشلة تأخذ حالة `failed`
- يمكنك إعادة المحاولة بتغيير الحالة إلى `fetched`

### الأداء
- Pipeline كامل قد يستغرق من 5-30 دقيقة حسب عدد المقالات
- إعادة صياغة 10 مقالات ≈ 2-5 دقائق
- جلب المقالات ≈ 10-30 ثانية

---

## 🎯 أفضل الممارسات

1. **ابدأ بعدد صغير:**
   ```bash
   python manage.py run_pipeline --rewrite-limit 3 --publish-limit 2
   ```

2. **راقب السجلات:**
   - تحقق من `ProcessLog` في Django Admin
   - استخدم `--verbosity 2` للمزيد من التفاصيل

3. **جدول بحكمة:**
   - لا تشغّل Pipeline كل دقيقة (Rate Limiting!)
   - كل ساعة أو كل 6 ساعات مناسب

4. **احفظ نسخة احتياطية:**
   ```bash
   python manage.py dumpdata > backup_$(date +%Y%m%d).json
   ```

---

**🎉 الآن لديك المرجع الكامل لجميع الأوامر!**

للمزيد: راجع `README.md` و `INSTALLATION_GUIDE.md`
