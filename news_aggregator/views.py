from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from .models import Article, NewsSource, ProcessLog, BloggerConfig
from .services import BloggerService, AutomationService
import json


def article_list(request):
    status_filter = request.GET.get('status', 'all')
    
    if status_filter == 'all':
        articles = Article.objects.all()
    else:
        articles = Article.objects.filter(status=status_filter)
    
    articles = articles.select_related('source').order_by('-created_at')[:50]
    
    context = {
        'articles': articles,
        'current_status': status_filter,
        'statuses': Article.STATUS_CHOICES
    }
    
    return render(request, 'news_aggregator/article_list.html', context)


def article_detail(request, pk):
    article = get_object_or_404(Article.objects.select_related('source'), pk=pk)
    logs = article.logs.order_by('-created_at')[:20]
    
    context = {
        'article': article,
        'logs': logs
    }
    
    return render(request, 'news_aggregator/article_detail.html', context)


def published_articles(request):
    articles = Article.objects.filter(
        status='published',
        blogger_post_id__isnull=False
    ).select_related('source').order_by('-created_at')[:30]
    
    context = {
        'articles': articles
    }
    
    return render(request, 'news_aggregator/published_articles.html', context)


@login_required
def dashboard(request):
    stats = {
        'total_articles': Article.objects.count(),
        'fetched': Article.objects.filter(status='fetched').count(),
        'rewritten': Article.objects.filter(status='rewritten').count(),
        'published': Article.objects.filter(status='published').count(),
        'failed': Article.objects.filter(status='failed').count(),
        'total_sources': NewsSource.objects.count(),
        'active_sources': NewsSource.objects.filter(is_active=True).count(),
    }
    
    recent_articles = Article.objects.select_related('source').order_by('-created_at')[:10]
    recent_logs = ProcessLog.objects.select_related('article', 'source').order_by('-created_at')[:20]
    
    context = {
        'stats': stats,
        'recent_articles': recent_articles,
        'recent_logs': recent_logs
    }
    
    return render(request, 'news_aggregator/dashboard.html', context)


@login_required
@require_http_methods(["POST"])
def run_pipeline_ajax(request):
    try:
        data = json.loads(request.body)
        rewrite_limit = data.get('rewrite_limit', 10)
        publish_limit = data.get('publish_limit', 5)
        
        result = AutomationService.run_full_pipeline(
            rewrite_limit=rewrite_limit,
            publish_limit=publish_limit
        )
        
        return JsonResponse({
            'success': True,
            'message': 'تم تشغيل Pipeline بنجاح',
            'result': result
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': f'حدث خطأ: {str(e)}'
        }, status=500)


@login_required
def blogger_auth_start(request, config_id):
    config = get_object_or_404(BloggerConfig, pk=config_id)
    
    redirect_uri = request.build_absolute_uri(reverse('blogger_auth_callback', args=[config_id]))
    auth_url = BloggerService.generate_auth_url(config, redirect_uri)
    
    return redirect(auth_url)


@login_required
def blogger_auth_callback(request, config_id):
    config = get_object_or_404(BloggerConfig, pk=config_id)
    code = request.GET.get('code')
    
    if not code:
        return HttpResponse('خطأ: لم يتم استلام كود التفويض', status=400)
    
    redirect_uri = request.build_absolute_uri(reverse('blogger_auth_callback', args=[config_id]))
    success = BloggerService.handle_oauth_callback(config, code, redirect_uri)
    
    if success:
        return HttpResponse('''
            <html>
                <body style="font-family: Arial; text-align: center; padding: 50px;">
                    <h1 style="color: green;">✅ تم الربط بنجاح!</h1>
                    <p>يمكنك الآن إغلاق هذه النافذة والعودة إلى لوحة التحكم.</p>
                    <script>
                        setTimeout(function() {
                            window.close();
                        }, 3000);
                    </script>
                </body>
            </html>
        ''')
    else:
        return HttpResponse('''
            <html>
                <body style="font-family: Arial; text-align: center; padding: 50px;">
                    <h1 style="color: red;">❌ فشل الربط!</h1>
                    <p>حدث خطأ أثناء الربط مع Blogger. يرجى المحاولة مرة أخرى.</p>
                </body>
            </html>
        ''', status=500)
