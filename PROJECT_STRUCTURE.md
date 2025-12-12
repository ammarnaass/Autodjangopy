# 📁 هيكل المشروع - Project Structure

## 🌳 شجرة الملفات الكاملة

```
tech_news_blogger/
│
├── 📄 manage.py                      # Django management script
├── 📄 requirements.txt               # المكتبات المطلوبة
├── 📄 .env.example                   # قالب متغيرات البيئة
├── 📄 .gitignore                     # ملفات Git المستثناة
├── 📄 LICENSE                        # رخصة المشروع (MIT)
│
├── 📚 Documentation/
│   ├── 📄 README.md                  # الدليل الرئيسي الشامل
│   ├── 📄 INSTALLATION_GUIDE.md     # دليل التثبيت خطوة بخطوة
│   ├── 📄 QUICK_START.md            # دليل البدء السريع (5 دقائق)
│   ├── 📄 COMMANDS_REFERENCE.md     # مرجع كامل للأوامر
│   ├── 📄 API_DOCUMENTATION.md      # توثيق Services و APIs
│   ├── 📄 PROJECT_STRUCTURE.md      # هذا الملف
│   ├── 📄 CONTRIBUTING.md           # دليل المساهمة
│   └── 📄 CHANGELOG.md              # سجل التغييرات
│
├── 🗄️ Database/
│   └── 📄 db.sqlite3                # قاعدة البيانات (SQLite)
│
├── ⚙️ tech_news_blogger/            # المشروع الرئيسي
│   ├── 📄 __init__.py               # Celery initialization
│   ├── 📄 settings.py               # إعدادات Django
│   ├── 📄 urls.py                   # URLs الرئيسية
│   ├── 📄 wsgi.py                   # WSGI configuration
│   ├── 📄 asgi.py                   # ASGI configuration
│   └── 📄 celery.py                 # Celery configuration
│
└── 📱 news_aggregator/              # التطبيق الرئيسي
    │
    ├── 📄 __init__.py
    ├── 📄 apps.py                   # App configuration
    │
    ├── 🗃️ Models/
    │   └── 📄 models.py             # 5 Models:
    │       ├── NewsSource           # مصادر الأخبار
    │       ├── Article              # المقالات
    │       ├── ProcessLog           # سجلات العمليات
    │       ├── BloggerConfig        # إعدادات Blogger
    │       └── RewriteConfig        # إعدادات إعادة الصياغة
    │
    ├── 🎨 Views & URLs/
    │   ├── 📄 views.py              # Views للواجهة
    │   │   ├── article_list()       # قائمة المقالات
    │   │   ├── article_detail()     # تفاصيل مقالة
    │   │   ├── published_articles() # المقالات المنشورة
    │   │   ├── dashboard()          # لوحة التحكم
    │   │   ├── run_pipeline_ajax()  # تشغيل Pipeline
    │   │   ├── blogger_auth_start() # OAuth بداية
    │   │   └── blogger_auth_callback() # OAuth callback
    │   └── 📄 urls.py               # URL patterns
    │
    ├── 🔧 Services/
    │   └── 📄 services.py           # منطق الأعمال الكامل:
    │       ├── LogService           # إدارة السجلات
    │       ├── FeedFetcherService   # جلب المقالات (RSS/Scraping)
    │       ├── ContentExtractorService # استخراج المحتوى
    │       ├── RewriteService       # إعادة الصياغة (AI)
    │       ├── BloggerService       # النشر على Blogger
    │       └── AutomationService    # Pipeline التلقائي
    │
    ├── 👨‍💼 Admin Interface/
    │   └── 📄 admin.py              # Django Admin محسّن:
    │       ├── NewsSourceAdmin      # إدارة المصادر
    │       ├── ArticleAdmin         # إدارة المقالات
    │       ├── ProcessLogAdmin      # عرض السجلات
    │       ├── BloggerConfigAdmin   # إعدادات Blogger
    │       └── RewriteConfigAdmin   # إعدادات AI
    │
    ├── ⚡ Management Commands/
    │   └── 📁 management/
    │       └── 📁 commands/
    │           ├── 📄 fetch_feeds.py        # جلب المقالات
    │           ├── 📄 rewrite_articles.py   # إعادة الصياغة
    │           ├── 📄 publish_articles.py   # النشر
    │           └── 📄 run_pipeline.py       # Pipeline كامل
    │
    ├── 🎯 Celery Tasks/
    │   └── 📄 tasks.py              # المهام غير المتزامنة:
    │       ├── run_full_pipeline_task
    │       ├── fetch_feeds_task
    │       ├── rewrite_articles_task
    │       └── publish_articles_task
    │
    ├── 🎨 Templates/
    │   └── 📁 templates/
    │       └── 📁 news_aggregator/
    │           ├── 📄 base.html              # القالب الأساسي
    │           ├── 📄 article_list.html      # قائمة المقالات
    │           ├── 📄 article_detail.html    # تفاصيل مقالة
    │           ├── 📄 published_articles.html # المقالات المنشورة
    │           └── 📄 dashboard.html         # لوحة التحكم
    │
    ├── 🗄️ Database/
    │   └── 📁 migrations/
    │       ├── 📄 __init__.py
    │       └── 📄 0001_initial.py   # Migration الأولى
    │
    └── 🧪 Tests/
        └── 📄 tests.py              # Unit tests (للتطوير)
```

---

## 📊 إحصائيات المشروع

### الملفات والأكواد

| النوع | العدد | الوصف |
|------|------|-------|
| **Python Files** | 20+ | ملفات Python |
| **HTML Templates** | 5 | قوالب الواجهة |
| **Models** | 5 | قاعدة البيانات |
| **Services** | 6 | منطق الأعمال |
| **Commands** | 4 | أوامر Management |
| **Views** | 7 | واجهات عرض |
| **Documentation** | 8 | ملفات التوثيق |

### إجمالي الأسطر (تقريبي)
- **Python Code**: ~2,500 سطر
- **HTML/CSS**: ~800 سطر
- **Documentation**: ~3,000 سطر
- **الإجمالي**: ~6,300 سطر

---

## 🔍 تفصيل الملفات الرئيسية

### 1. Models (`models.py`)

```python
NewsSource          # مصادر الأخبار
├── name            # اسم المصدر
├── url             # رابط RSS/الموقع
├── source_type     # RSS أو Scraping
├── is_active       # مفعّل أم لا
└── category        # التصنيف

Article             # المقالات
├── source          # المصدر
├── title           # العنوان الأصلي
├── original_content # المحتوى الأصلي
├── rewritten_content # المحتوى المعاد صياغته
├── status          # الحالة (fetched/rewritten/published)
├── blogger_post_id # معرف منشور Blogger
└── blogger_post_url # رابط المنشور

ProcessLog          # سجلات العمليات
├── log_type        # نوع العملية
├── message         # الرسالة
├── article         # المقالة المرتبطة
├── source          # المصدر المرتبط
└── is_error        # خطأ أم لا

BloggerConfig       # إعدادات Blogger
├── name            # اسم التكوين
├── blog_id         # معرف المدونة
├── client_id       # Google Client ID
├── client_secret   # Google Client Secret
├── access_token    # OAuth Access Token
├── refresh_token   # OAuth Refresh Token
└── auto_publish    # نشر تلقائي

RewriteConfig       # إعدادات إعادة الصياغة
├── name            # اسم التكوين
├── api_provider    # OpenAI/Anthropic/Custom
├── api_key         # مفتاح API
├── model_name      # اسم الموديل
├── system_prompt   # System Prompt
└── user_prompt_template # قالب User Prompt
```

### 2. Services (`services.py`)

```python
LogService
└── log()                    # تسجيل عملية

FeedFetcherService
├── fetch_from_source()      # جلب من مصدر واحد
├── fetch_all_active_sources() # جلب من الكل
├── _fetch_rss()             # جلب RSS
└── _fetch_scrape()          # Web scraping

ContentExtractorService
└── extract_full_text()      # استخراج النص

RewriteService
├── rewrite_article()        # إعادة صياغة مقالة
├── rewrite_pending_articles() # إعادة صياغة متعددة
├── _rewrite_with_openai()   # OpenAI
├── _rewrite_with_anthropic() # Claude
├── _rewrite_with_custom_api() # Custom
└── _format_as_html()        # تنسيق HTML

BloggerService
├── publish_article()        # نشر مقالة
├── publish_ready_articles() # نشر متعددة
├── get_credentials()        # الحصول على OAuth
├── generate_auth_url()      # توليد رابط OAuth
└── handle_oauth_callback()  # معالجة callback

AutomationService
└── run_full_pipeline()      # تشغيل Pipeline كامل
```

### 3. Views (`views.py`)

```python
article_list()          # GET /
article_detail()        # GET /articles/<id>/
published_articles()    # GET /published/
dashboard()             # GET /dashboard/
run_pipeline_ajax()     # POST /api/run-pipeline/
blogger_auth_start()    # GET /blogger/auth/<id>/
blogger_auth_callback() # GET /blogger/callback/<id>/
```

### 4. Admin Interface (`admin.py`)

```python
NewsSourceAdmin
├── list_display        # عرض في القائمة
├── list_filter         # فلاتر
├── search_fields       # بحث
└── fieldsets           # تنظيم الحقول

ArticleAdmin
├── custom displays     # عرض ملون
├── bulk actions        # إجراءات جماعية
└── readonly fields     # حقول للقراءة فقط

ProcessLogAdmin         # عرض السجلات
BloggerConfigAdmin      # إدارة Blogger
RewriteConfigAdmin      # إدارة AI
```

---

## 🔄 تدفق البيانات (Data Flow)

```
1. جلب المقالات
   └─→ FeedFetcherService.fetch_all_active_sources()
       └─→ ContentExtractorService.extract_full_text()
           └─→ Article (status='fetched')
               └─→ ProcessLog

2. إعادة الصياغة
   └─→ RewriteService.rewrite_article()
       └─→ OpenAI/Claude API
           └─→ Article (status='rewritten')
               └─→ ProcessLog

3. النشر
   └─→ BloggerService.publish_article()
       └─→ Google Blogger API (OAuth2)
           └─→ Article (status='published')
               └─→ ProcessLog
```

---

## 🎨 الواجهات (URLs)

### Public Routes
- `/` - قائمة المقالات
- `/published/` - المقالات المنشورة
- `/articles/<id>/` - تفاصيل مقالة

### Protected Routes (تحتاج تسجيل دخول)
- `/dashboard/` - لوحة التحكم
- `/api/run-pipeline/` - تشغيل Pipeline (AJAX)

### OAuth Routes
- `/blogger/auth/<id>/` - بداية OAuth
- `/blogger/callback/<id>/` - callback من Google

### Admin Routes
- `/admin/` - Django Admin

---

## 🔐 الأمان والصلاحيات

### Public
- عرض المقالات المنشورة
- قراءة المحتوى

### Authenticated Users
- الوصول للوحة التحكم
- تشغيل Pipeline
- ربط حسابات Blogger

### Admin/Staff
- إدارة كاملة عبر Django Admin
- إضافة/تعديل/حذف المصادر
- إدارة الإعدادات
- عرض السجلات التفصيلية

---

## 📦 المكتبات المستخدمة

### Core Django
- **Django 4.2+**: Framework الأساسي

### Data Processing
- **feedparser**: قراءة RSS feeds
- **newspaper3k**: استخراج المحتوى
- **beautifulsoup4**: Web scraping
- **lxml**: معالجة XML/HTML

### AI & APIs
- **openai**: OpenAI API
- **anthropic**: Anthropic Claude API
- **requests**: HTTP requests

### Google APIs
- **google-auth**: مصادقة Google
- **google-auth-oauthlib**: OAuth2
- **google-api-python-client**: Blogger API

### Automation (Optional)
- **celery**: مهام غير متزامنة
- **redis**: Celery broker

### Utilities
- **python-decouple**: متغيرات البيئة
- **Pillow**: معالجة الصور

---

## 🚀 نقاط الدخول (Entry Points)

### 1. Web Interface
```bash
python manage.py runserver
# http://127.0.0.1:8000/
```

### 2. Django Admin
```bash
# http://127.0.0.1:8000/admin/
```

### 3. Management Commands
```bash
python manage.py run_pipeline
```

### 4. Celery (اختياري)
```bash
celery -A tech_news_blogger worker --beat
```

### 5. Django Shell
```bash
python manage.py shell
```

---

## 📈 قابلية التوسع

### إضافة مصادر جديدة
1. أضف في `NewsSource` عبر Admin
2. سيتم جلبها تلقائياً

### إضافة مزود AI جديد
1. أضف في `RewriteService._rewrite_with_custom_api()`
2. أضف خيار في `RewriteConfig.api_provider`

### إضافة منصة نشر جديدة
1. أنشئ Service جديد مثل `WordPressService`
2. أضف Model `WordPressConfig`
3. أضف في Pipeline

---

**🎉 الآن لديك فهم كامل لهيكل المشروع!**
