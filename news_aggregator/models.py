from django.db import models
from django.utils import timezone
from django.core.validators import URLValidator
import hashlib


class NewsSource(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name="اسم المصدر")
    url = models.URLField(max_length=500, unique=True, verbose_name="رابط RSS/الموقع")
    source_type = models.CharField(
        max_length=10,
        choices=[('rss', 'RSS Feed'), ('scrape', 'Web Scraping')],
        default='rss',
        verbose_name="نوع المصدر"
    )
    is_active = models.BooleanField(default=True, verbose_name="مفعّل")
    category = models.CharField(max_length=100, blank=True, null=True, verbose_name="التصنيف")
    fetch_interval_minutes = models.IntegerField(default=60, verbose_name="فترة الجلب (دقيقة)")
    last_fetch = models.DateTimeField(null=True, blank=True, verbose_name="آخر جلب")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإنشاء")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاريخ التحديث")

    class Meta:
        verbose_name = "مصدر أخبار"
        verbose_name_plural = "مصادر الأخبار"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({'مفعّل' if self.is_active else 'معطّل'})"


class Article(models.Model):
    STATUS_CHOICES = [
        ('fetched', 'تم الجلب'),
        ('processing', 'قيد المعالجة'),
        ('rewritten', 'تمت إعادة الصياغة'),
        ('published', 'تم النشر'),
        ('failed', 'فشل'),
    ]

    source = models.ForeignKey(NewsSource, on_delete=models.CASCADE, related_name='articles', verbose_name="المصدر")
    title = models.CharField(max_length=500, verbose_name="العنوان الأصلي")
    original_url = models.URLField(max_length=1000, unique=True, verbose_name="الرابط الأصلي")
    url_hash = models.CharField(max_length=64, unique=True, db_index=True, verbose_name="هاش الرابط")
    
    original_content = models.TextField(verbose_name="المحتوى الأصلي")
    original_summary = models.TextField(blank=True, null=True, verbose_name="الملخص الأصلي")
    
    rewritten_title = models.CharField(max_length=500, blank=True, null=True, verbose_name="العنوان المعاد صياغته")
    rewritten_content = models.TextField(blank=True, null=True, verbose_name="المحتوى المعاد صياغته")
    rewritten_html = models.TextField(blank=True, null=True, verbose_name="HTML المنسق")
    
    image_url = models.URLField(max_length=1000, blank=True, null=True, verbose_name="رابط الصورة")
    author = models.CharField(max_length=255, blank=True, null=True, verbose_name="الكاتب")
    published_date = models.DateTimeField(null=True, blank=True, verbose_name="تاريخ النشر الأصلي")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='fetched', verbose_name="الحالة")
    
    blogger_post_id = models.CharField(max_length=100, blank=True, null=True, unique=True, verbose_name="معرف منشور Blogger")
    blogger_post_url = models.URLField(max_length=1000, blank=True, null=True, verbose_name="رابط منشور Blogger")
    
    fetch_attempts = models.IntegerField(default=0, verbose_name="محاولات الجلب")
    rewrite_attempts = models.IntegerField(default=0, verbose_name="محاولات إعادة الصياغة")
    publish_attempts = models.IntegerField(default=0, verbose_name="محاولات النشر")
    
    error_message = models.TextField(blank=True, null=True, verbose_name="رسالة الخطأ")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإنشاء")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاريخ التحديث")

    class Meta:
        verbose_name = "مقالة"
        verbose_name_plural = "المقالات"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['status']),
            models.Index(fields=['url_hash']),
        ]

    def __str__(self):
        return f"{self.title[:50]}... ({self.get_status_display()})"

    def save(self, *args, **kwargs):
        if not self.url_hash:
            self.url_hash = hashlib.sha256(self.original_url.encode('utf-8')).hexdigest()
        super().save(*args, **kwargs)

    @property
    def is_published(self):
        return self.status == 'published' and self.blogger_post_id is not None


class ProcessLog(models.Model):
    LOG_TYPES = [
        ('fetch', 'جلب'),
        ('extract', 'استخراج'),
        ('rewrite', 'إعادة صياغة'),
        ('publish', 'نشر'),
        ('error', 'خطأ'),
    ]

    log_type = models.CharField(max_length=20, choices=LOG_TYPES, verbose_name="نوع السجل")
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='logs', null=True, blank=True, verbose_name="المقالة")
    source = models.ForeignKey(NewsSource, on_delete=models.CASCADE, related_name='logs', null=True, blank=True, verbose_name="المصدر")
    
    message = models.TextField(verbose_name="الرسالة")
    details = models.JSONField(blank=True, null=True, verbose_name="تفاصيل إضافية")
    
    is_error = models.BooleanField(default=False, verbose_name="خطأ؟")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="التاريخ")

    class Meta:
        verbose_name = "سجل العمليات"
        verbose_name_plural = "سجلات العمليات"
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.get_log_type_display()}] {self.message[:50]}... ({self.created_at})"


class BloggerConfig(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="اسم التكوين")
    blog_id = models.CharField(max_length=100, verbose_name="معرف المدونة")
    
    client_id = models.CharField(max_length=500, verbose_name="Client ID")
    client_secret = models.CharField(max_length=500, verbose_name="Client Secret")
    
    access_token = models.TextField(blank=True, null=True, verbose_name="Access Token")
    refresh_token = models.TextField(blank=True, null=True, verbose_name="Refresh Token")
    token_expiry = models.DateTimeField(null=True, blank=True, verbose_name="انتهاء صلاحية Token")
    
    is_active = models.BooleanField(default=True, verbose_name="مفعّل")
    auto_publish = models.BooleanField(default=False, verbose_name="نشر تلقائي")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإنشاء")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاريخ التحديث")

    class Meta:
        verbose_name = "إعدادات Blogger"
        verbose_name_plural = "إعدادات Blogger"

    def __str__(self):
        return f"{self.name} ({'مفعّل' if self.is_active else 'معطّل'})"

    @property
    def is_token_valid(self):
        if not self.access_token or not self.token_expiry:
            return False
        return timezone.now() < self.token_expiry


class RewriteConfig(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="اسم التكوين")
    
    api_provider = models.CharField(
        max_length=20,
        choices=[
            ('openai', 'OpenAI'),
            ('anthropic', 'Anthropic (Claude)'),
            ('custom', 'Custom API'),
        ],
        default='openai',
        verbose_name="مزود API"
    )
    
    api_key = models.CharField(max_length=500, verbose_name="مفتاح API")
    api_endpoint = models.URLField(max_length=500, blank=True, null=True, verbose_name="نقطة النهاية (للـ Custom)")
    
    model_name = models.CharField(max_length=100, default='gpt-3.5-turbo', verbose_name="اسم الموديل")
    
    system_prompt = models.TextField(
        default="أنت كاتب محتوى محترف. مهمتك هي إعادة صياغة المقالات التقنية بأسلوب احترافي وجذاب مع الحفاظ على المعلومات الأساسية.",
        verbose_name="System Prompt"
    )
    
    user_prompt_template = models.TextField(
        default="أعد صياغة المقالة التالية بشكل احترافي وجذاب:\n\nالعنوان: {title}\n\nالمحتوى:\n{content}",
        verbose_name="قالب User Prompt"
    )
    
    temperature = models.FloatField(default=0.7, verbose_name="Temperature")
    max_tokens = models.IntegerField(default=2000, verbose_name="Max Tokens")
    
    is_active = models.BooleanField(default=True, verbose_name="مفعّل")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإنشاء")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاريخ التحديث")

    class Meta:
        verbose_name = "إعدادات إعادة الصياغة"
        verbose_name_plural = "إعدادات إعادة الصياغة"

    def __str__(self):
        return f"{self.name} ({self.api_provider})"
