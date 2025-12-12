from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import NewsSource, Article, ProcessLog, BloggerConfig, RewriteConfig


@admin.register(NewsSource)
class NewsSourceAdmin(admin.ModelAdmin):
    list_display = ['name', 'source_type', 'is_active_display', 'category', 'fetch_interval_minutes', 'last_fetch', 'article_count']
    list_filter = ['is_active', 'source_type', 'category', 'created_at']
    search_fields = ['name', 'url']
    readonly_fields = ['created_at', 'updated_at', 'last_fetch']
    
    fieldsets = (
        ('معلومات أساسية', {
            'fields': ('name', 'url', 'source_type', 'category')
        }),
        ('إعدادات', {
            'fields': ('is_active', 'fetch_interval_minutes')
        }),
        ('معلومات النظام', {
            'fields': ('last_fetch', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def is_active_display(self, obj):
        if obj.is_active:
            return format_html('<span style="color: green;">✓ مفعّل</span>')
        return format_html('<span style="color: red;">✗ معطّل</span>')
    is_active_display.short_description = 'الحالة'
    
    def article_count(self, obj):
        count = obj.articles.count()
        url = reverse('admin:news_aggregator_article_changelist') + f'?source__id__exact={obj.id}'
        return format_html('<a href="{}">{} مقالة</a>', url, count)
    article_count.short_description = 'عدد المقالات'


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title_display', 'source', 'status_display', 'is_published_display', 'created_at', 'actions_column']
    list_filter = ['status', 'source', 'created_at']
    search_fields = ['title', 'rewritten_title', 'original_url']
    readonly_fields = ['url_hash', 'created_at', 'updated_at', 'original_content_display', 'rewritten_content_display']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('معلومات المصدر', {
            'fields': ('source', 'original_url', 'url_hash')
        }),
        ('المحتوى الأصلي', {
            'fields': ('title', 'original_content_display', 'original_summary', 'author', 'published_date', 'image_url')
        }),
        ('المحتوى المعاد صياغته', {
            'fields': ('rewritten_title', 'rewritten_content_display', 'rewritten_html'),
            'classes': ('collapse',)
        }),
        ('معلومات النشر', {
            'fields': ('status', 'blogger_post_id', 'blogger_post_url')
        }),
        ('الإحصائيات', {
            'fields': ('fetch_attempts', 'rewrite_attempts', 'publish_attempts', 'error_message'),
            'classes': ('collapse',)
        }),
        ('معلومات النظام', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['mark_for_rewrite', 'mark_for_publish', 'mark_as_failed']
    
    def title_display(self, obj):
        return obj.title[:60] + '...' if len(obj.title) > 60 else obj.title
    title_display.short_description = 'العنوان'
    
    def status_display(self, obj):
        colors = {
            'fetched': 'blue',
            'processing': 'orange',
            'rewritten': 'purple',
            'published': 'green',
            'failed': 'red',
        }
        color = colors.get(obj.status, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px;">{}</span>',
            color, obj.get_status_display()
        )
    status_display.short_description = 'الحالة'
    
    def is_published_display(self, obj):
        if obj.is_published:
            if obj.blogger_post_url:
                return format_html('<a href="{}" target="_blank" style="color: green;">✓ منشور</a>', obj.blogger_post_url)
            return format_html('<span style="color: green;">✓ منشور</span>')
        return format_html('<span style="color: gray;">✗ غير منشور</span>')
    is_published_display.short_description = 'النشر'
    
    def actions_column(self, obj):
        html = []
        if obj.status == 'fetched':
            html.append('<button style="background: blue; color: white; border: none; padding: 2px 6px; cursor: pointer;">إعادة صياغة</button>')
        if obj.status == 'rewritten':
            html.append('<button style="background: green; color: white; border: none; padding: 2px 6px; cursor: pointer;">نشر</button>')
        return mark_safe(' '.join(html)) if html else '-'
    actions_column.short_description = 'إجراءات'
    
    def original_content_display(self, obj):
        if obj.original_content:
            return format_html('<div style="max-height: 200px; overflow-y: auto; border: 1px solid #ccc; padding: 10px;">{}</div>', obj.original_content[:1000])
        return '-'
    original_content_display.short_description = 'المحتوى الأصلي'
    
    def rewritten_content_display(self, obj):
        if obj.rewritten_content:
            return format_html('<div style="max-height: 200px; overflow-y: auto; border: 1px solid #ccc; padding: 10px;">{}</div>', obj.rewritten_content[:1000])
        return '-'
    rewritten_content_display.short_description = 'المحتوى المعاد صياغته'
    
    def mark_for_rewrite(self, request, queryset):
        updated = queryset.update(status='fetched')
        self.message_user(request, f'تم تحديد {updated} مقالة لإعادة الصياغة')
    mark_for_rewrite.short_description = 'تحديد لإعادة الصياغة'
    
    def mark_for_publish(self, request, queryset):
        updated = queryset.filter(rewritten_content__isnull=False).update(status='rewritten')
        self.message_user(request, f'تم تحديد {updated} مقالة للنشر')
    mark_for_publish.short_description = 'تحديد للنشر'
    
    def mark_as_failed(self, request, queryset):
        updated = queryset.update(status='failed')
        self.message_user(request, f'تم تحديد {updated} مقالة كفاشلة')
    mark_as_failed.short_description = 'تحديد كفاشل'


@admin.register(ProcessLog)
class ProcessLogAdmin(admin.ModelAdmin):
    list_display = ['log_type_display', 'message_short', 'article_link', 'source_link', 'is_error_display', 'created_at']
    list_filter = ['log_type', 'is_error', 'created_at']
    search_fields = ['message', 'details']
    readonly_fields = ['log_type', 'article', 'source', 'message', 'details', 'is_error', 'created_at']
    date_hierarchy = 'created_at'
    
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
    
    def log_type_display(self, obj):
        colors = {
            'fetch': 'blue',
            'extract': 'cyan',
            'rewrite': 'purple',
            'publish': 'green',
            'error': 'red',
        }
        color = colors.get(obj.log_type, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            color, obj.get_log_type_display()
        )
    log_type_display.short_description = 'النوع'
    
    def message_short(self, obj):
        return obj.message[:80] + '...' if len(obj.message) > 80 else obj.message
    message_short.short_description = 'الرسالة'
    
    def article_link(self, obj):
        if obj.article:
            url = reverse('admin:news_aggregator_article_change', args=[obj.article.id])
            return format_html('<a href="{}">{}</a>', url, obj.article.title[:30] + '...')
        return '-'
    article_link.short_description = 'المقالة'
    
    def source_link(self, obj):
        if obj.source:
            url = reverse('admin:news_aggregator_newssource_change', args=[obj.source.id])
            return format_html('<a href="{}">{}</a>', url, obj.source.name)
        return '-'
    source_link.short_description = 'المصدر'
    
    def is_error_display(self, obj):
        if obj.is_error:
            return format_html('<span style="color: red; font-weight: bold;">✗ خطأ</span>')
        return format_html('<span style="color: green;">✓</span>')
    is_error_display.short_description = 'الحالة'


@admin.register(BloggerConfig)
class BloggerConfigAdmin(admin.ModelAdmin):
    list_display = ['name', 'blog_id', 'is_active_display', 'auto_publish_display', 'token_status', 'created_at']
    list_filter = ['is_active', 'auto_publish', 'created_at']
    search_fields = ['name', 'blog_id']
    readonly_fields = ['created_at', 'updated_at', 'token_expiry']
    
    fieldsets = (
        ('معلومات أساسية', {
            'fields': ('name', 'blog_id')
        }),
        ('بيانات اعتماد OAuth2', {
            'fields': ('client_id', 'client_secret')
        }),
        ('Tokens', {
            'fields': ('access_token', 'refresh_token', 'token_expiry'),
            'classes': ('collapse',)
        }),
        ('إعدادات', {
            'fields': ('is_active', 'auto_publish')
        }),
        ('معلومات النظام', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def is_active_display(self, obj):
        if obj.is_active:
            return format_html('<span style="color: green;">✓ مفعّل</span>')
        return format_html('<span style="color: red;">✗ معطّل</span>')
    is_active_display.short_description = 'الحالة'
    
    def auto_publish_display(self, obj):
        if obj.auto_publish:
            return format_html('<span style="color: green;">✓ مفعّل</span>')
        return format_html('<span style="color: gray;">✗ معطّل</span>')
    auto_publish_display.short_description = 'النشر التلقائي'
    
    def token_status(self, obj):
        if obj.is_token_valid:
            return format_html('<span style="color: green;">✓ صالح</span>')
        elif obj.access_token:
            return format_html('<span style="color: orange;">⚠ منتهي الصلاحية</span>')
        return format_html('<span style="color: red;">✗ غير موجود</span>')
    token_status.short_description = 'حالة Token'


@admin.register(RewriteConfig)
class RewriteConfigAdmin(admin.ModelAdmin):
    list_display = ['name', 'api_provider', 'model_name', 'is_active_display', 'created_at']
    list_filter = ['api_provider', 'is_active', 'created_at']
    search_fields = ['name', 'model_name']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('معلومات أساسية', {
            'fields': ('name', 'api_provider', 'is_active')
        }),
        ('إعدادات API', {
            'fields': ('api_key', 'api_endpoint', 'model_name')
        }),
        ('إعدادات Prompts', {
            'fields': ('system_prompt', 'user_prompt_template')
        }),
        ('معاملات الموديل', {
            'fields': ('temperature', 'max_tokens')
        }),
        ('معلومات النظام', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def is_active_display(self, obj):
        if obj.is_active:
            return format_html('<span style="color: green;">✓ مفعّل</span>')
        return format_html('<span style="color: red;">✗ معطّل</span>')
    is_active_display.short_description = 'الحالة'
