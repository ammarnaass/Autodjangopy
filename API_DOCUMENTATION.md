# 📚 توثيق Services & APIs - Tech News Aggregator

## 🎯 نظرة عامة على الـ Services

المشروع يحتوي على 6 Services رئيسية في `news_aggregator/services.py`:

1. **LogService** - إدارة السجلات
2. **FeedFetcherService** - جلب المقالات
3. **ContentExtractorService** - استخراج المحتوى
4. **RewriteService** - إعادة الصياغة
5. **BloggerService** - النشر على Blogger
6. **AutomationService** - تشغيل Pipeline

---

## 1️⃣ LogService

### الوظيفة
تسجيل جميع العمليات والأخطاء في قاعدة البيانات

### الاستخدام

```python
from news_aggregator.services import LogService

# تسجيل عملية عادية
LogService.log(
    log_type='fetch',
    message='تم جلب 10 مقالات',
    source=news_source_instance,
    details={'count': 10}
)

# تسجيل خطأ
LogService.log(
    log_type='error',
    message='فشل الاتصال بالمصدر',
    source=news_source_instance,
    is_error=True
)

# تسجيل مع مقالة
LogService.log(
    log_type='rewrite',
    message='تمت إعادة الصياغة بنجاح',
    article=article_instance
)
```

### أنواع السجلات
- `fetch` - عمليات الجلب
- `extract` - استخراج المحتوى
- `rewrite` - إعادة الصياغة
- `publish` - النشر
- `error` - الأخطاء

---

## 2️⃣ FeedFetcherService

### الوظيفة
جلب المقالات من مصادر RSS أو عبر Web Scraping

### Methods

#### `fetch_from_source(source: NewsSource)`
جلب المقالات من مصدر محدد

```python
from news_aggregator.services import FeedFetcherService
from news_aggregator.models import NewsSource

source = NewsSource.objects.get(id=1)
fetched, skipped = FeedFetcherService.fetch_from_source(source)
print(f"تم جلب {fetched} مقالات، تم تخطي {skipped}")
```

**Returns:** `Tuple[int, int]` - (عدد المجلوبة، عدد المتخطاة)

#### `fetch_all_active_sources()`
جلب من جميع المصادر المفعّلة

```python
total_fetched, total_skipped = FeedFetcherService.fetch_all_active_sources()
```

### كيف يعمل

1. يتحقق من نوع المصدر (RSS أو Scraping)
2. يجلب المقالات
3. يحسب hash للرابط للتحقق من التكرار
4. يستخرج النص الكامل
5. يحفظ في قاعدة البيانات

---

## 3️⃣ ContentExtractorService

### الوظيفة
استخراج النص الكامل من صفحات الويب

### Methods

#### `extract_full_text(url: str)`
استخراج النص من رابط

```python
from news_aggregator.services import ContentExtractorService

url = "https://techcrunch.com/2024/01/15/some-article/"
text = ContentExtractorService.extract_full_text(url)

if text:
    print(f"تم استخراج {len(text)} حرف")
else:
    print("فشل الاستخراج")
```

**Returns:** `Optional[str]` - النص أو None

### التقنيات المستخدمة
1. **newspaper3k** - محاولة أولى (الأفضل)
2. **BeautifulSoup** - احتياطي إذا فشل newspaper

---

## 4️⃣ RewriteService

### الوظيفة
إعادة صياغة المقالات باستخدام AI

### Methods

#### `rewrite_article(article: Article)`
إعادة صياغة مقالة واحدة

```python
from news_aggregator.services import RewriteService
from news_aggregator.models import Article

article = Article.objects.get(id=1)
success = RewriteService.rewrite_article(article)

if success:
    print(f"تمت إعادة الصياغة: {article.rewritten_title}")
    print(f"المحتوى: {article.rewritten_content[:100]}...")
else:
    print(f"فشلت إعادة الصياغة: {article.error_message}")
```

**Returns:** `bool` - نجح أم لا

#### `rewrite_pending_articles(limit: int = 10)`
إعادة صياغة عدة مقالات

```python
success_count = RewriteService.rewrite_pending_articles(limit=5)
print(f"تمت إعادة صياغة {success_count} من 5 مقالات")
```

### مزودو API المدعومين

#### OpenAI
```python
# في RewriteConfig
api_provider = 'openai'
api_key = 'sk-proj-...'
model_name = 'gpt-3.5-turbo'  # أو gpt-4
```

#### Anthropic Claude
```python
api_provider = 'anthropic'
api_key = 'sk-ant-...'
model_name = 'claude-3-sonnet-20240229'
```

#### Custom API
```python
api_provider = 'custom'
api_key = 'your-key'
api_endpoint = 'https://your-api.com/v1/chat'
```

### تخصيص Prompts

```python
# System Prompt
system_prompt = """
أنت كاتب محتوى تقني محترف.
قم بإعادة صياغة المقالات بأسلوب احترافي وجذاب.
"""

# User Prompt Template
user_prompt_template = """
أعد صياغة المقالة التالية:

العنوان: {title}
المحتوى: {content}

اكتب مقالة جديدة تماماً بأسلوبك.
"""
```

---

## 5️⃣ BloggerService

### الوظيفة
النشر التلقائي على Blogger باستخدام Google API

### Methods

#### `publish_article(article: Article, config: BloggerConfig = None)`
نشر مقالة واحدة

```python
from news_aggregator.services import BloggerService
from news_aggregator.models import Article, BloggerConfig

article = Article.objects.get(id=1)
config = BloggerConfig.objects.filter(is_active=True).first()

success = BloggerService.publish_article(article, config)

if success:
    print(f"تم النشر: {article.blogger_post_url}")
else:
    print(f"فشل النشر: {article.error_message}")
```

**Returns:** `bool` - نجح أم لا

#### `publish_ready_articles(limit: int = 5)`
نشر عدة مقالات جاهزة

```python
published_count = BloggerService.publish_ready_articles(limit=3)
print(f"تم نشر {published_count} مقالات")
```

#### `generate_auth_url(config: BloggerConfig, redirect_uri: str)`
توليد رابط OAuth2

```python
config = BloggerConfig.objects.get(id=1)
redirect_uri = 'http://localhost:8000/blogger/callback/1/'

auth_url = BloggerService.generate_auth_url(config, redirect_uri)
print(f"افتح هذا الرابط: {auth_url}")
```

#### `handle_oauth_callback(config: BloggerConfig, code: str, redirect_uri: str)`
معالجة callback من Google

```python
success = BloggerService.handle_oauth_callback(config, code, redirect_uri)
```

### OAuth2 Flow

```python
# 1. توليد رابط التفويض
auth_url = BloggerService.generate_auth_url(config, redirect_uri)

# 2. المستخدم يفتح الرابط ويوافق

# 3. Google يعيد توجيه إلى redirect_uri مع code

# 4. معالجة الـ code
success = BloggerService.handle_oauth_callback(config, code, redirect_uri)

# 5. Tokens محفوظة تلقائياً في config
print(f"Access Token: {config.access_token}")
print(f"Refresh Token: {config.refresh_token}")
```

### تحديث Tokens تلقائياً

```python
# الـ Service يتحقق من صلاحية Token تلقائياً
creds = BloggerService.get_credentials(config)

# إذا كان منتهي الصلاحية، يحدّثه تلقائياً
if not config.is_token_valid:
    # سيتم التحديث هنا
    pass
```

---

## 6️⃣ AutomationService

### الوظيفة
تشغيل Pipeline كامل بشكل تلقائي

### Methods

#### `run_full_pipeline(fetch_limit, rewrite_limit, publish_limit)`
تشغيل جلب + إعادة صياغة + نشر

```python
from news_aggregator.services import AutomationService

result = AutomationService.run_full_pipeline(
    rewrite_limit=10,
    publish_limit=5
)

print(f"جلب: {result['fetched']}")
print(f"تخطي: {result['skipped']}")
print(f"إعادة صياغة: {result['rewritten']}")
print(f"نشر: {result['published']}")
```

**Returns:** `Dict` - إحصائيات النتائج

---

## 🔧 أمثلة عملية متقدمة

### مثال 1: Pipeline مخصص

```python
from news_aggregator.services import (
    FeedFetcherService,
    RewriteService,
    BloggerService
)
from news_aggregator.models import Article

# 1. جلب من مصدر محدد فقط
from news_aggregator.models import NewsSource
source = NewsSource.objects.get(name='TechCrunch')
fetched, skipped = FeedFetcherService.fetch_from_source(source)

# 2. إعادة صياغة المقالات الجديدة فقط
new_articles = Article.objects.filter(
    source=source,
    status='fetched'
).order_by('-created_at')[:5]

for article in new_articles:
    success = RewriteService.rewrite_article(article)
    if success:
        print(f"✓ {article.title}")

# 3. نشر الناجحة فقط
ready_articles = Article.objects.filter(
    source=source,
    status='rewritten'
)

for article in ready_articles:
    BloggerService.publish_article(article)
```

### مثال 2: معالجة الأخطاء

```python
from news_aggregator.models import Article, ProcessLog

# إيجاد المقالات الفاشلة
failed_articles = Article.objects.filter(status='failed')

for article in failed_articles:
    print(f"مقالة فاشلة: {article.title}")
    
    # عرض سبب الفشل
    error_logs = ProcessLog.objects.filter(
        article=article,
        is_error=True
    ).order_by('-created_at')[:3]
    
    for log in error_logs:
        print(f"  - {log.message}")
    
    # إعادة المحاولة
    article.status = 'fetched'
    article.error_message = None
    article.save()

# إعادة معالجة
RewriteService.rewrite_pending_articles(limit=len(failed_articles))
```

### مثال 3: مراقبة Pipeline

```python
from news_aggregator.models import Article, ProcessLog
from django.utils import timezone
from datetime import timedelta

# إحصائيات آخر 24 ساعة
yesterday = timezone.now() - timedelta(days=1)

stats = {
    'fetched': Article.objects.filter(created_at__gte=yesterday).count(),
    'rewritten': ProcessLog.objects.filter(
        log_type='rewrite',
        created_at__gte=yesterday,
        is_error=False
    ).count(),
    'published': ProcessLog.objects.filter(
        log_type='publish',
        created_at__gte=yesterday,
        is_error=False
    ).count(),
    'errors': ProcessLog.objects.filter(
        created_at__gte=yesterday,
        is_error=True
    ).count()
}

print(f"إحصائيات آخر 24 ساعة:")
print(f"  جلب: {stats['fetched']}")
print(f"  إعادة صياغة: {stats['rewritten']}")
print(f"  نشر: {stats['published']}")
print(f"  أخطاء: {stats['errors']}")
```

---

## 🔌 Celery Tasks API

إذا كنت تستخدم Celery للأتمتة:

```python
from news_aggregator.tasks import (
    run_full_pipeline_task,
    fetch_feeds_task,
    rewrite_articles_task,
    publish_articles_task
)

# تشغيل Pipeline بشكل غير متزامن
result = run_full_pipeline_task.delay(rewrite_limit=10, publish_limit=5)

# انتظار النتيجة
print(result.get())

# تشغيل مهمة محددة
fetch_result = fetch_feeds_task.delay()
```

---

## 📊 Database Queries المفيدة

```python
from news_aggregator.models import Article, NewsSource, ProcessLog
from django.db.models import Count, Q

# عدد المقالات لكل مصدر
stats = NewsSource.objects.annotate(
    article_count=Count('articles')
).values('name', 'article_count')

for stat in stats:
    print(f"{stat['name']}: {stat['article_count']} مقالة")

# المقالات الجاهزة للنشر
ready = Article.objects.filter(
    status='rewritten',
    rewritten_content__isnull=False
).count()
print(f"جاهزة للنشر: {ready}")

# معدل النجاح
total = Article.objects.count()
published = Article.objects.filter(status='published').count()
success_rate = (published / total * 100) if total > 0 else 0
print(f"معدل النجاح: {success_rate:.1f}%")

# أكثر المصادر نشاطاً
top_sources = Article.objects.values(
    'source__name'
).annotate(
    count=Count('id')
).order_by('-count')[:5]

for source in top_sources:
    print(f"{source['source__name']}: {source['count']}")
```

---

## 🛠️ تخصيص Services

### إنشاء Service مخصص

```python
# في news_aggregator/custom_services.py

from .services import RewriteService
from .models import Article

class CustomRewriteService(RewriteService):
    
    @staticmethod
    def rewrite_with_translation(article: Article, target_lang='ar'):
        """
        إعادة صياغة مع ترجمة
        """
        # منطق مخصص هنا
        pass
    
    @staticmethod
    def rewrite_with_seo_optimization(article: Article, keywords):
        """
        إعادة صياغة محسنة لـ SEO
        """
        # منطق مخصص
        pass
```

---

## 📝 ملاحظات مهمة

### Rate Limiting
```python
import time

# تجنب Rate Limiting
for article in articles:
    RewriteService.rewrite_article(article)
    time.sleep(2)  # انتظر ثانيتين
```

### معالجة الأخطاء
```python
try:
    result = AutomationService.run_full_pipeline()
except Exception as e:
    LogService.log(
        'error',
        f'فشل Pipeline: {str(e)}',
        is_error=True
    )
```

### تحسين الأداء
```python
# استخدم select_related لتقليل الـ queries
articles = Article.objects.select_related('source').filter(
    status='fetched'
)

# استخدم bulk operations
Article.objects.filter(status='failed').update(status='fetched')
```

---

**🎉 الآن لديك الفهم الكامل لجميع الـ Services!**

للمزيد: راجع الكود المصدري في `news_aggregator/services.py`
