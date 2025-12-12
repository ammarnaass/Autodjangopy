# 📖 دليل التثبيت والتشغيل الشامل

## 🎯 الخطوة 1: تثبيت المتطلبات الأساسية

### على Ubuntu/Debian:
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git -y
```

### على macOS:
```bash
# تثبيت Homebrew إذا لم يكن مثبتاً
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# تثبيت Python
brew install python3
```

### على Windows:
1. حمّل Python من: https://www.python.org/downloads/
2. تأكد من تحديد "Add Python to PATH" أثناء التثبيت
3. حمّل Git من: https://git-scm.com/download/win

---

## 🎯 الخطوة 2: إعداد المشروع

### 1. Clone المشروع أو تحميله
```bash
# إذا كان على GitHub
git clone https://github.com/your-username/tech-news-blogger.git
cd tech-news-blogger

# أو إذا كنت تستخدم الملفات المباشرة
cd /path/to/tech_news_blogger
```

### 2. إنشاء وتفعيل Virtual Environment
```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. تثبيت المكتبات المطلوبة
```bash
pip install -r requirements.txt
```

---

## 🎯 الخطوة 3: إعداد قاعدة البيانات

```bash
# إنشاء الـ Migrations
python manage.py makemigrations

# تطبيق الـ Migrations
python manage.py migrate

# إنشاء حساب Super User
python manage.py createsuperuser
```

اتبع التعليمات لإدخال:
- Username (مثلاً: admin)
- Email (اختياري)
- Password (اختر كلمة مرور قوية)

---

## 🎯 الخطوة 4: تشغيل المشروع

```bash
python manage.py runserver
```

افتح المتصفح على: **http://127.0.0.1:8000/**

---

## 🎯 الخطوة 5: الإعداد الأولي من Django Admin

### 1. تسجيل الدخول إلى Admin Panel
اذهب إلى: **http://127.0.0.1:8000/admin/**

أدخل بيانات Super User التي أنشأتها.

---

### 2. إضافة مصادر الأخبار (News Sources)

اذهب إلى **"مصادر الأخبار"** ← **"إضافة مصدر أخبار"**

**مصادر RSS مُقترحة:**

#### 🌍 عالمية - إنجليزي
```
الاسم: TechCrunch
الرابط: https://techcrunch.com/feed/
النوع: RSS Feed
الحالة: مفعّل ✓
التصنيف: Technology
```

```
الاسم: The Verge
الرابط: https://www.theverge.com/rss/index.xml
النوع: RSS Feed
الحالة: مفعّل ✓
التصنيف: Technology
```

```
الاسم: Wired
الرابط: https://www.wired.com/feed/rss
النوع: RSS Feed
الحالة: مفعّل ✓
التصنيف: Technology
```

```
الاسم: Ars Technica
الرابط: https://feeds.arstechnica.com/arstechnica/index
النوع: RSS Feed
الحالة: مفعّل ✓
التصنيف: Technology
```

```
الاسم: CNET
الرابط: https://www.cnet.com/rss/news/
النوع: RSS Feed
الحالة: مفعّل ✓
التصنيف: Technology
```

#### 🌍 عربية
```
الاسم: عالم التقنية
الرابط: https://www.tech-wd.com/feed/
النوع: RSS Feed
الحالة: مفعّل ✓
التصنيف: تقنية عربية
```

---

### 3. إعداد API إعادة الصياغة

#### 🔑 الحصول على OpenAI API Key

1. اذهب إلى: https://platform.openai.com/
2. سجّل الدخول أو أنشئ حساب
3. اذهب إلى: **API keys** → **Create new secret key**
4. انسخ المفتاح (لن تستطيع رؤيته مرة أخرى!)

#### ⚙️ إضافة التكوين في Django

اذهب إلى **"إعدادات إعادة الصياغة"** ← **"إضافة إعدادات إعادة الصياغة"**

```
الاسم: OpenAI GPT-3.5
مزود API: OpenAI
مفتاح API: sk-proj-xxxxxxxxxxxxxxxxxxxxxxxx (المفتاح الذي نسخته)
اسم الموديل: gpt-3.5-turbo
الحالة: مفعّل ✓

System Prompt:
أنت كاتب محتوى تقني محترف. مهمتك إعادة صياغة المقالات التقنية بأسلوب احترافي وجذاب مع الحفاظ على المعلومات الأساسية.

User Prompt Template:
أعد صياغة المقالة التالية بشكل احترافي وجذاب:

العنوان: {title}

المحتوى:
{content}

Temperature: 0.7
Max Tokens: 2000
```

---

### 4. إعداد Blogger API (للنشر التلقائي)

#### 🔑 الخطوة الأولى: إنشاء مشروع في Google Cloud

1. اذهب إلى: https://console.cloud.google.com/
2. اضغط **"Select a project"** ← **"New Project"**
3. اسم المشروع: **Tech News Blogger**
4. اضغط **"Create"**

#### 📚 الخطوة الثانية: تفعيل Blogger API

1. من القائمة الجانبية: **APIs & Services** ← **Library**
2. ابحث عن: **Blogger API v3**
3. اضغط عليها ثم اضغط **"Enable"**

#### 🔐 الخطوة الثالثة: إنشاء OAuth Credentials

1. اذهب إلى: **APIs & Services** ← **Credentials**
2. اضغط **"Create Credentials"** ← **"OAuth client ID"**
3. إذا طُلب منك، اضغط **"Configure consent screen"**:
   - User Type: **External**
   - App name: **Tech News Blogger**
   - User support email: بريدك
   - Developer contact: بريدك
   - اضغط **Save and Continue** حتى النهاية
4. عُد إلى **Credentials** ← **Create Credentials** ← **OAuth client ID**
5. Application type: **Web application**
6. Name: **Tech News Blogger Client**
7. Authorized redirect URIs:
   ```
   http://localhost:8000/blogger/callback/1/
   http://127.0.0.1:8000/blogger/callback/1/
   ```
8. اضغط **Create**
9. **انسخ:**
   - Client ID (مثل: 123456-abc.apps.googleusercontent.com)
   - Client Secret (مثل: GOCSPX-xxxxxxxxxxxxx)

#### 📝 الخطوة الرابعة: الحصول على Blog ID

1. اذهب إلى: https://www.blogger.com/
2. افتح مدونتك (أو أنشئ واحدة جديدة)
3. من لوحة التحكم، انظر إلى الرابط في المتصفح:
   ```
   https://www.blogger.com/blog/posts/1234567890123456789
                                   ^^^^^^^^^^^^^^^^^^^
                                   هذا هو Blog ID
   ```
4. انسخ الرقم الطويل

#### ⚙️ الخطوة الخامسة: إضافة التكوين في Django

اذهب إلى **"إعدادات Blogger"** ← **"إضافة إعدادات Blogger"**

```
الاسم: My Tech Blog
معرف المدونة: 1234567890123456789 (Blog ID من الخطوة السابقة)
Client ID: 123456-abc.apps.googleusercontent.com
Client Secret: GOCSPX-xxxxxxxxxxxxx
الحالة: مفعّل ✓
النشر التلقائي: مفعّل ✓ (إذا أردت النشر تلقائياً)
```

احفظ التكوين.

#### 🔗 الخطوة السادسة: ربط الحساب (OAuth)

1. في المتصفح، اذهب إلى:
   ```
   http://127.0.0.1:8000/blogger/auth/1/
   ```
   (الرقم 1 هو ID التكوين الذي أنشأته، تحقق منه في Django Admin)

2. سيتم توجيهك إلى صفحة Google
3. اختر حساب Google المرتبط بمدونتك
4. إذا ظهر تحذير "Google hasn't verified this app":
   - اضغط **"Advanced"**
   - اضغط **"Go to Tech News Blogger (unsafe)"**
5. اضغط **"Continue"** للسماح بالصلاحيات
6. سيتم إعادة توجيهك وسترى رسالة نجاح: **"✅ تم الربط بنجاح!"**

الآن تم ربط حسابك وحفظ الـ Tokens تلقائياً! 🎉

---

## 🎯 الخطوة 6: اختبار النظام

### 1. جلب المقالات
```bash
python manage.py fetch_feeds
```

توقع رؤية:
```
📥 بدء جلب المقالات...

✅ تم بنجاح!
  ✓ تم جلب: 15 مقالة جديدة
  ⏭️  تم تخطي: 0 مقالة موجودة
```

### 2. تحقق من المقالات في Admin
اذهب إلى: **المقالات** في Django Admin

يجب أن ترى المقالات مع حالة: **"تم الجلب"** (Fetched)

### 3. إعادة صياغة مقالة واحدة للتجربة
```bash
python manage.py rewrite_articles --limit 1
```

### 4. تحقق من النتيجة
افتح المقالة في Admin، يجب أن ترى:
- الحالة تغيرت إلى: **"تمت إعادة الصياغة"** (Rewritten)
- المحتوى المعاد صياغته موجود

### 5. نشر مقالة للتجربة
```bash
python manage.py publish_articles --limit 1
```

### 6. تحقق من Blogger
اذهب إلى مدونتك على Blogger، يجب أن ترى المقالة منشورة! 🎉

---

## 🎯 الخطوة 7: تشغيل Pipeline كامل

```bash
python manage.py run_pipeline --rewrite-limit 5 --publish-limit 3
```

هذا الأمر سيقوم بـ:
1. ✅ جلب جميع المقالات الجديدة
2. ✅ إعادة صياغة 5 مقالات
3. ✅ نشر 3 مقالات على Blogger

---

## 🎯 الخطوة 8: الأتمتة (اختياري)

### باستخدام Cron (Linux/Mac)

```bash
# تحرير crontab
crontab -e

# إضافة سطر لتشغيل Pipeline كل ساعة
0 * * * * cd /path/to/tech_news_blogger && /path/to/venv/bin/python manage.py run_pipeline >> /tmp/pipeline.log 2>&1
```

### باستخدام Task Scheduler (Windows)

1. افتح **Task Scheduler**
2. اضغط **Create Basic Task**
3. Name: Tech News Pipeline
4. Trigger: Daily (كل يوم)
5. Repeat every: 1 hour (كل ساعة)
6. Action: Start a program
7. Program: `C:\path\to\venv\Scripts\python.exe`
8. Arguments: `manage.py run_pipeline`
9. Start in: `C:\path\to\tech_news_blogger`

---

## 🎯 الخطوة 9: استكشاف الواجهات

### الواجهات المتاحة:
- **http://127.0.0.1:8000/** - قائمة المقالات
- **http://127.0.0.1:8000/published/** - المقالات المنشورة
- **http://127.0.0.1:8000/dashboard/** - لوحة التحكم (تحتاج تسجيل دخول)
- **http://127.0.0.1:8000/admin/** - Django Admin

---

## ❓ حل المشاكل الشائعة

### ❌ خطأ: "No module named 'xxx'"
```bash
# تأكد من تفعيل Virtual Environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate      # Windows

# أعد تثبيت المكتبات
pip install -r requirements.txt
```

### ❌ خطأ: "CSRF verification failed"
```bash
# في settings.py، أضف:
CSRF_TRUSTED_ORIGINS = ['http://localhost:8000', 'http://127.0.0.1:8000']
```

### ❌ خطأ في Blogger OAuth
1. تأكد من صحة Redirect URI في Google Console
2. تأكد من استخدام نفس الرابط (localhost أو 127.0.0.1)
3. جرّب حذف التكوين وإنشاءه من جديد

### ❌ خطأ: "Rate limit exceeded" من OpenAI
```bash
# قلل عدد المقالات المعاد صياغتها:
python manage.py rewrite_articles --limit 2

# أو انتظر قليلاً وجرّب مرة أخرى
```

---

## 🎉 تهانينا!

الآن لديك موقع كامل لجمع الأخبار التقنية، إعادة صياغتها، ونشرها تلقائياً على Blogger! 🚀

### الخطوات التالية:
1. ✅ أضف المزيد من مصادر الأخبار
2. ✅ خصّص Prompts إعادة الصياغة
3. ✅ جدول Pipeline للعمل تلقائياً
4. ✅ انشر المشروع على VPS للعمل 24/7

---

## 📞 هل تحتاج مساعدة؟

- راجع `README.md` للمزيد من التفاصيل
- تحقق من سجلات العمليات في Django Admin ← **سجلات العمليات**
- تحقق من Console Output عند تشغيل الأوامر

**حظاً موفقاً! 🚀**
