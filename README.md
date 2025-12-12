# 🚀 موقع جمع الأخبار التقنية - Django Tech News Aggregator & Blogger Bot

## 📋 نظرة عامة

مشروع Django كامل ومتكامل لجمع الأخبار التقنية تلقائياً من مصادر RSS ومواقع الويب، إعادة صياغتها باستخدام الذكاء الاصطناعي (OpenAI/Claude)، ونشرها تلقائياً على منصة Blogger.

## ✨ المميزات الرئيسية

### 🔍 جمع المحتوى
- جلب تلقائي من مصادر RSS
- Web Scraping للمواقع التي لا تدعم RSS
- استخراج النص الكامل من المقالات باستخدام newspaper3k
- تجنب التكرار عبر hash الروابط
- دعم مصادر متعددة مع إمكانية التفعيل/التعطيل

### ✍️ إعادة الصياغة الذكية
- دعم OpenAI GPT (3.5-turbo, GPT-4, etc.)
- دعم Anthropic Claude
- دعم Custom APIs
- Prompts قابلة للتخصيص بالكامل
- تحويل تلقائي للنص إلى HTML منسق

### 📤 النشر التلقائي
- تكامل كامل مع Blogger API
- OAuth2 Authentication
- تحديث تلقائي للـ Tokens
- نشر تلقائي أو يدوي
- تتبع حالة النشر

### 📊 لوحة تحكم احترافية
- إحصائيات شاملة
- تتبع العمليات في الوقت الفعلي
- سجلات تفصيلية لكل عملية
- واجهة Django Admin محسّنة وملونة
- تشغيل Pipeline من الواجهة

## 🏗️ هيكل المشروع

```
tech_news_blogger/
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── tech_news_blogger/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── news_aggregator/
    ├── models.py              # 5 Models: NewsSource, Article, ProcessLog, BloggerConfig, RewriteConfig
    ├── admin.py               # Admin Interface محسّن وملون
    ├── views.py               # Views للواجهة العامة
    ├── urls.py
    ├── services.py            # كل منطق الـ Business Logic
    ├── templates/
    │   └── news_aggregator/
    │       ├── base.html
    │       ├── article_list.html
    │       ├── article_detail.html
    │       ├── published_articles.html
    │       └── dashboard.html
    └── management/
        └── commands/
            ├── run_pipeline.py      # تشغيل Pipeline كامل
            ├── fetch_feeds.py       # جلب المقالات
            ├── rewrite_articles.py  # إعادة الصياغة
            └── publish_articles.py  # النشر
```

## 🛠️ التثبيت والإعداد

### 1. المتطلبات الأساسية

- Python 3.8+
- pip
- Virtual Environment (مُوصى به)

### 2. تثبيت المشروع

```bash
# Clone المشروع
git clone <repository-url>
cd tech_news_blogger

# إنشاء Virtual Environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# أو
venv\Scripts\activate  # Windows

# تثبيت المكتبات
pip install -r requirements.txt
```

### 3. إعداد قاعدة البيانات

```bash
# تشغيل Migrations
python manage.py makemigrations
python manage.py migrate

# إنشاء Super User
python manage.py createsuperuser
```

### 4. إعداد ملف البيئة (اختياري)

```bash
cp .env.example .env
# ثم قم بتعديل .env وإضافة مفاتيحك
```

### 5. تشغيل المشروع

```bash
python manage.py runserver
```

الموقع سيعمل على: http://127.0.0.1:8000/

## 🔑 الإعداد الأولي

### 1. إضافة مصادر الأخبار

1. افتح Django Admin: http://127.0.0.1:8000/admin/
2. اذهب إلى "مصادر الأخبار"
3. أضف مصادر RSS مثل:
   - **TechCrunch**: https://techcrunch.com/feed/
   - **The Verge**: https://www.theverge.com/rss/index.xml
   - **Wired**: https://www.wired.com/feed/rss
   - **Ars Technica**: https://feeds.arstechnica.com/arstechnica/index

### 2. إعداد API إعادة الصياغة

1. اذهب إلى "إعدادات إعادة الصياغة"
2. أضف تكوين جديد:
   - **الاسم**: OpenAI GPT
   - **المزود**: OpenAI
   - **API Key**: أدخل مفتاح OpenAI الخاص بك
   - **الموديل**: gpt-3.5-turbo (أو gpt-4)
3. فعّل التكوين

### 3. إعداد Blogger API

#### الخطوة الأولى: إنشاء مشروع في Google Cloud

1. اذهب إلى [Google Cloud Console](https://console.cloud.google.com/)
2. أنشئ مشروع جديد
3. فعّل Blogger API v3
4. انتقل إلى "Credentials"
5. أنشئ OAuth 2.0 Client ID:
   - Application type: Web application
   - Authorized redirect URIs: `http://localhost:8000/blogger/callback/1/`
6. احفظ Client ID و Client Secret

#### الخطوة الثانية: إضافة التكوين في Django Admin

1. اذهب إلى "إعدادات Blogger"
2. أضف تكوين جديد:
   - **الاسم**: My Blogger
   - **Blog ID**: معرف مدونتك (من رابط Blogger)
   - **Client ID**: الـ Client ID من Google
   - **Client Secret**: الـ Client Secret من Google
3. احفظ

#### الخطوة الثالثة: ربط الحساب

1. في صفحة "إعدادات Blogger"، اضغط على التكوين
2. في المتصفح، اذهب إلى:
   ```
   http://localhost:8000/blogger/auth/1/
   ```
3. سيتم توجيهك إلى Google للتفويض
4. اقبل الصلاحيات
5. سيتم الربط تلقائياً وحفظ الـ Tokens

## 🚀 الاستخدام

### 1. باستخدام Management Commands

#### جلب المقالات فقط
```bash
python manage.py fetch_feeds
```

#### إعادة صياغة المقالات المعلقة
```bash
python manage.py rewrite_articles --limit 10
```

#### نشر المقالات الجاهزة
```bash
python manage.py publish_articles --limit 5
```

#### تشغيل Pipeline كامل (جلب + إعادة صياغة + نشر)
```bash
python manage.py run_pipeline --rewrite-limit 10 --publish-limit 5
```

### 2. من لوحة التحكم (Dashboard)

1. اذهب إلى: http://127.0.0.1:8000/dashboard/
2. اضغط على "تشغيل Pipeline الآن"
3. شاهد النتائج في الوقت الفعلي

### 3. جدولة تلقائية باستخدام Cron (Linux/Mac)

```bash
# تحرير crontab
crontab -e

# تشغيل كل ساعة
0 * * * * cd /path/to/project && /path/to/venv/bin/python manage.py run_pipeline

# تشغيل كل 6 ساعات
0 */6 * * * cd /path/to/project && /path/to/venv/bin/python manage.py run_pipeline
```

### 4. جدولة باستخدام Celery (متقدم)

```bash
# تشغيل Celery Worker
celery -A tech_news_blogger worker --loglevel=info

# تشغيل Celery Beat (للمهام المجدولة)
celery -A tech_news_blogger beat --loglevel=info
```

## 📱 الواجهات المتاحة

### الواجهات العامة
- `/` - قائمة المقالات
- `/published/` - المقالات المنشورة
- `/dashboard/` - لوحة التحكم (تحتاج تسجيل دخول)
- `/articles/<id>/` - تفاصيل مقالة

### Django Admin
- `/admin/` - لوحة الإدارة الكاملة

## 🎨 تخصيص إعادة الصياغة

يمكنك تخصيص Prompts من Django Admin:

### System Prompt (مثال):
```
أنت كاتب محتوى تقني محترف متخصص في الأخبار التقنية.
مهمتك هي إعادة صياغة المقالات بأسلوب احترافي وجذاب مع:
1. الحفاظ على المعلومات الأساسية
2. استخدام لغة واضحة وسلسة
3. إضافة عناوين فرعية مناسبة
4. تجنب النسخ الحرفي
5. الكتابة باللغة العربية الفصحى
```

### User Prompt Template (مثال):
```
أعد صياغة المقالة التالية بشكل احترافي:

العنوان: {title}

المحتوى:
{content}

اكتب مقالة جديدة تماماً بأسلوبك الخاص، مع الحفاظ على المعلومات الأساسية.
```

## 📊 قاعدة البيانات

### Models الرئيسية:

1. **NewsSource** - مصادر الأخبار
2. **Article** - المقالات (أصلية ومعاد صياغتها)
3. **ProcessLog** - سجلات العمليات
4. **BloggerConfig** - إعدادات Blogger
5. **RewriteConfig** - إعدادات إعادة الصياغة

## 🔒 الأمان وأفضل الممارسات

### في التطوير:
- استخدم `.env` للمفاتيح السرية
- لا تشارك `SECRET_KEY` أو API Keys
- استخدم `DEBUG=False` في الإنتاج

### في الإنتاج:
```python
# settings.py
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECRET_KEY = os.environ.get('SECRET_KEY')

# استخدم قاعدة بيانات قوية
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        # ...
    }
}

# HTTPS فقط
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

## 🌐 النشر على VPS

### 1. إعداد السيرفر (Ubuntu)

```bash
# تحديث النظام
sudo apt update && sudo apt upgrade -y

# تثبيت المتطلبات
sudo apt install python3-pip python3-venv nginx postgresql redis-server -y

# إنشاء مستخدم
sudo adduser techblog
sudo usermod -aG sudo techblog

# الانتقال للمستخدم الجديد
su - techblog
```

### 2. رفع المشروع

```bash
# رفع الملفات
git clone <your-repo> tech_news_blogger
cd tech_news_blogger

# إعداد Virtual Environment
python3 -m venv venv
source venv/bin/activate

# تثبيت المكتبات
pip install -r requirements.txt
pip install gunicorn

# إعداد قاعدة البيانات
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic
```

### 3. إعداد Gunicorn

```bash
# إنشاء ملف Systemd
sudo nano /etc/systemd/system/techblog.service
```

```ini
[Unit]
Description=Tech News Blogger Gunicorn
After=network.target

[Service]
User=techblog
Group=www-data
WorkingDirectory=/home/techblog/tech_news_blogger
Environment="PATH=/home/techblog/tech_news_blogger/venv/bin"
ExecStart=/home/techblog/tech_news_blogger/venv/bin/gunicorn \
          --workers 3 \
          --bind unix:/home/techblog/tech_news_blogger/techblog.sock \
          tech_news_blogger.wsgi:application

[Install]
WantedBy=multi-user.target
```

```bash
# تشغيل الخدمة
sudo systemctl start techblog
sudo systemctl enable techblog
```

### 4. إعداد Nginx

```bash
sudo nano /etc/nginx/sites-available/techblog
```

```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        root /home/techblog/tech_news_blogger;
    }

    location /media/ {
        root /home/techblog/tech_news_blogger;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/home/techblog/tech_news_blogger/techblog.sock;
    }
}
```

```bash
# تفعيل الموقع
sudo ln -s /etc/nginx/sites-available/techblog /etc/nginx/sites-enabled
sudo nginx -t
sudo systemctl restart nginx
```

### 5. إعداد SSL (Let's Encrypt)

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

## 📈 التحسينات والـ SEO

### نصائح لتجنب مشاكل حقوق النشر:
1. استخدم إعادة صياغة قوية (GPT-4 أفضل من 3.5)
2. اطلب من الـ AI كتابة المحتوى بأسلوب جديد تماماً
3. أضف تحليلك ورأيك الخاص
4. استخدم الاقتباس للمعلومات المباشرة
5. أضف المصدر الأصلي كمرجع

### نصائح SEO:
1. استخدم عناوين جذابة ووصفية
2. أضف meta descriptions
3. استخدم الكلمات المفتاحية بشكل طبيعي
4. أضف صور محسّنة
5. استخدم روابط داخلية

## 🐛 استكشاف الأخطاء

### خطأ في جلب RSS:
```bash
# تحقق من الـ URL
# تأكد من وجود اتصال بالإنترنت
# تحقق من السجلات في ProcessLog
```

### خطأ في إعادة الصياغة:
```bash
# تحقق من API Key
# تحقق من حد الاستخدام (Rate Limit)
# تحقق من الـ Prompts
```

### خطأ في النشر على Blogger:
```bash
# تحقق من OAuth Tokens
# أعد ربط الحساب إذا انتهت الصلاحية
# تحقق من Blog ID
```

## 📞 الدعم والمساعدة

إذا واجهت أي مشكلة:
1. تحقق من السجلات: `ProcessLog` في Django Admin
2. راجع ملف الـ `logs/` إن وُجد
3. تحقق من الـ Console Output
4. راجع الـ Documentation أعلاه

## 📄 الترخيص

هذا المشروع مفتوح المصدر ومتاح للاستخدام الشخصي والتجاري.

## 🙏 شكر خاص

- Django Framework
- OpenAI / Anthropic
- Google Blogger API
- Newspaper3k
- BeautifulSoup

---

**تم التطوير بـ ❤️ باستخدام Django**

🚀 **ابدأ الآن وأنشئ موقع أخبار تقني احترافي في دقائق!**
