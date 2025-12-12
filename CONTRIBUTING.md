# 🤝 المساهمة في المشروع

شكراً لاهتمامك بالمساهمة في **Tech News Blogger**! 🎉

## 🌟 كيف يمكنك المساهمة

### 1. الإبلاغ عن مشاكل (Issues)
- ابحث أولاً للتأكد من عدم وجود issue مشابه
- استخدم قالب issue واضح
- أضف screenshots إن أمكن
- ذكر نظام التشغيل ونسخة Python

### 2. اقتراح ميزات جديدة
- اشرح الفائدة من الميزة
- أعط أمثلة على الاستخدام
- ناقش مع المجتمع أولاً

### 3. تحسين الكود
- اتبع نمط الكود الموجود
- أضف tests للميزات الجديدة
- حدّث documentation عند الحاجة

## 🔧 إعداد بيئة التطوير

```bash
# Clone المشروع
git clone https://github.com/your-username/tech-news-blogger.git
cd tech-news-blogger

# إنشاء branch جديد
git checkout -b feature/your-feature-name

# إعداد البيئة
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# تشغيل migrations
python manage.py migrate

# تشغيل المشروع
python manage.py runserver
```

## 📝 معايير الكود

### Python Style Guide
- اتبع **PEP 8**
- استخدم أسماء واضحة ومعبرة
- أضف docstrings للـ functions

### Django Best Practices
- استخدم Django ORM بشكل صحيح
- تجنب N+1 queries (استخدم select_related/prefetch_related)
- استخدم validators مناسبة

### Git Commit Messages
```
✨ feat: إضافة ميزة جديدة
🐛 fix: إصلاح مشكلة
📝 docs: تحديث التوثيق
🎨 style: تحسينات التنسيق
♻️ refactor: إعادة هيكلة الكود
✅ test: إضافة اختبارات
```

## 🚀 عملية Pull Request

1. **Fork المشروع**
2. **أنشئ branch جديد**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **اعمل التغييرات**
4. **Commit التغييرات**
   ```bash
   git commit -m "✨ feat: إضافة ميزة رائعة"
   ```
5. **Push إلى branch**
   ```bash
   git push origin feature/amazing-feature
   ```
6. **افتح Pull Request**

### PR Checklist
- [ ] الكود يعمل بدون أخطاء
- [ ] اتبعت معايير الكود
- [ ] أضفت tests إن لزم
- [ ] حدّثت documentation
- [ ] لا توجد console.log أو print غير ضرورية

## 🧪 الاختبارات

```bash
# تشغيل جميع الاختبارات
python manage.py test

# تشغيل اختبارات app معين
python manage.py test news_aggregator

# مع coverage
coverage run --source='.' manage.py test
coverage report
```

## 📚 مناطق تحتاج مساهمة

### 🔥 أولوية عالية
- [ ] إضافة tests شاملة
- [ ] تحسين معالجة الأخطاء
- [ ] دعم المزيد من مصادر الأخبار
- [ ] تحسين SEO للمقالات المنشورة

### 💡 أفكار للميزات
- [ ] دعم WordPress API
- [ ] نظام scheduling متقدم
- [ ] Dashboard تفاعلي
- [ ] دعم لغات إضافية
- [ ] Analytics و Reports
- [ ] Image optimization
- [ ] Social media sharing

### 🐛 مشاكل معروفة
- راجع Issues في GitHub

## 💬 التواصل

- **Issues**: للمشاكل والاقتراحات
- **Discussions**: للنقاشات العامة
- **Email**: [your-email@example.com]

## 📜 رخصة المساهمة

بمساهمتك، توافق على أن تكون مساهمتك تحت نفس رخصة المشروع (MIT License).

---

**شكراً لمساهمتك! 🙏**
