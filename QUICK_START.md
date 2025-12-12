# ⚡ دليل البدء السريع - 5 دقائق فقط!

## 🚀 الخطوات السريعة

### 1. التثبيت (دقيقة واحدة)
```bash
# إنشاء Virtual Environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate    # Windows

# تثبيت المكتبات
pip install -r requirements.txt
```

### 2. إعداد قاعدة البيانات (30 ثانية)
```bash
python manage.py migrate
python manage.py createsuperuser
# Username: admin
# Password: (اختر كلمة مرور)
```

### 3. تشغيل المشروع (10 ثوانٍ)
```bash
python manage.py runserver
```

افتح: **http://127.0.0.1:8000/admin/**

---

## 🎯 إعداد سريع من Admin (3 دقائق)

### ✅ الخطوة 1: أضف مصدر أخبار (30 ثانية)
- اذهب إلى **"مصادر الأخبار"** ← **"إضافة"**
- الاسم: `TechCrunch`
- الرابط: `https://techcrunch.com/feed/`
- النوع: `RSS Feed`
- ✓ مفعّل
- احفظ

### ✅ الخطوة 2: أضف إعدادات إعادة الصياغة (دقيقة)
- اذهب إلى **"إعدادات إعادة الصياغة"** ← **"إضافة"**
- الاسم: `OpenAI`
- المزود: `OpenAI`
- مفتاح API: `sk-proj-YOUR_OPENAI_KEY_HERE`
- الموديل: `gpt-3.5-turbo`
- ✓ مفعّل
- احفظ

*لا تملك مفتاح OpenAI؟ احصل عليه من: https://platform.openai.com/api-keys*

### ✅ الخطوة 3: جرّب النظام! (دقيقة)
```bash
# 1. جلب المقالات
python manage.py fetch_feeds

# 2. إعادة صياغة مقالة واحدة للتجربة
python manage.py rewrite_articles --limit 1

# 3. شاهد النتيجة في Admin!
```

افتح **المقالات** في Admin وشاهد المقالة المعاد صياغتها! 🎉

---

## 🔗 (اختياري) إعداد Blogger للنشر (دقيقتان)

### الطريقة السريعة:
1. اذهب إلى: https://console.cloud.google.com/
2. أنشئ مشروع جديد
3. فعّل **Blogger API v3**
4. أنشئ **OAuth Client ID** (Web application)
5. Redirect URI: `http://localhost:8000/blogger/callback/1/`
6. انسخ **Client ID** و **Client Secret**

### في Django Admin:
- اذهب إلى **"إعدادات Blogger"** ← **"إضافة"**
- الاسم: `My Blog`
- معرف المدونة: `YOUR_BLOG_ID` (من رابط Blogger)
- Client ID: (الصق من Google)
- Client Secret: (الصق من Google)
- ✓ مفعّل
- احفظ

### ربط الحساب:
افتح في المتصفح:
```
http://127.0.0.1:8000/blogger/auth/1/
```
وافق على الصلاحيات ← تم! ✅

### جرّب النشر:
```bash
python manage.py publish_articles --limit 1
```

---

## 🎉 تشغيل Pipeline كامل

```bash
python manage.py run_pipeline
```

هذا الأمر سيقوم بـ:
✅ جلب المقالات الجديدة
✅ إعادة صياغة 10 مقالات
✅ نشر 5 مقالات على Blogger

---

## 📊 الواجهات المتاحة

| الرابط | الوصف |
|--------|-------|
| http://127.0.0.1:8000/ | قائمة المقالات |
| http://127.0.0.1:8000/published/ | المقالات المنشورة |
| http://127.0.0.1:8000/dashboard/ | لوحة التحكم |
| http://127.0.0.1:8000/admin/ | Django Admin |

---

## 🔧 الأوامر المتاحة

```bash
# جلب المقالات فقط
python manage.py fetch_feeds

# إعادة صياغة 5 مقالات
python manage.py rewrite_articles --limit 5

# نشر 3 مقالات
python manage.py publish_articles --limit 3

# تشغيل Pipeline كامل
python manage.py run_pipeline --rewrite-limit 10 --publish-limit 5
```

---

## ❓ مشاكل شائعة

### ❌ "No module named 'xxx'"
```bash
# تأكد من تفعيل venv
source venv/bin/activate
pip install -r requirements.txt
```

### ❌ خطأ في OpenAI API
- تحقق من صحة API Key
- تأكد من وجود رصيد في حسابك

### ❌ خطأ في Blogger
- تحقق من Client ID/Secret
- تأكد من صحة Redirect URI في Google Console
- جرّب إعادة الربط

---

## 📚 المزيد من التفاصيل؟

- راجع `README.md` للشرح الكامل
- راجع `INSTALLATION_GUIDE.md` للدليل الشامل خطوة بخطوة

---

**🎉 الآن لديك موقع كامل لجمع ونشر الأخبار التقنية!**

استمتع! 🚀
