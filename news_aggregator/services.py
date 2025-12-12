import feedparser
import hashlib
import requests
from bs4 import BeautifulSoup
from newspaper import Article as NewspaperArticle
from datetime import datetime, timedelta
from django.utils import timezone
from django.db import transaction
import openai
from anthropic import Anthropic
import json
import time
from typing import Optional, Dict, List, Tuple

from .models import NewsSource, Article, ProcessLog, BloggerConfig, RewriteConfig
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build


class LogService:
    @staticmethod
    def log(log_type: str, message: str, article=None, source=None, details=None, is_error=False):
        ProcessLog.objects.create(
            log_type=log_type,
            message=message,
            article=article,
            source=source,
            details=details,
            is_error=is_error
        )
        print(f"[{log_type.upper()}] {message}")


class FeedFetcherService:
    @staticmethod
    def fetch_from_source(source: NewsSource) -> Tuple[int, int]:
        LogService.log('fetch', f'بدء جلب المقالات من: {source.name}', source=source)
        
        try:
            if source.source_type == 'rss':
                fetched, skipped = FeedFetcherService._fetch_rss(source)
            else:
                fetched, skipped = FeedFetcherService._fetch_scrape(source)
            
            source.last_fetch = timezone.now()
            source.save()
            
            LogService.log(
                'fetch',
                f'تم جلب {fetched} مقالة جديدة، تم تخطي {skipped} مقالة موجودة من {source.name}',
                source=source,
                details={'fetched': fetched, 'skipped': skipped}
            )
            
            return fetched, skipped
            
        except Exception as e:
            error_msg = f'فشل جلب المقالات من {source.name}: {str(e)}'
            LogService.log('error', error_msg, source=source, is_error=True)
            raise
    
    @staticmethod
    def _fetch_rss(source: NewsSource) -> Tuple[int, int]:
        feed = feedparser.parse(source.url)
        fetched = 0
        skipped = 0
        
        for entry in feed.entries[:20]:
            url = entry.get('link', '')
            if not url:
                continue
            
            url_hash = hashlib.sha256(url.encode('utf-8')).hexdigest()
            
            if Article.objects.filter(url_hash=url_hash).exists():
                skipped += 1
                continue
            
            title = entry.get('title', 'بدون عنوان')
            summary = entry.get('summary', '')
            author = entry.get('author', '')
            
            published = entry.get('published_parsed', None)
            published_date = None
            if published:
                try:
                    published_date = timezone.make_aware(datetime(*published[:6]))
                except:
                    pass
            
            image_url = ''
            if 'media_content' in entry:
                image_url = entry.media_content[0].get('url', '')
            elif 'media_thumbnail' in entry:
                image_url = entry.media_thumbnail[0].get('url', '')
            
            content = summary
            
            try:
                full_content = ContentExtractorService.extract_full_text(url)
                if full_content:
                    content = full_content
            except:
                pass
            
            if content.strip():
                Article.objects.create(
                    source=source,
                    title=title,
                    original_url=url,
                    url_hash=url_hash,
                    original_content=content,
                    original_summary=summary,
                    author=author,
                    published_date=published_date,
                    image_url=image_url,
                    status='fetched'
                )
                fetched += 1
        
        return fetched, skipped
    
    @staticmethod
    def _fetch_scrape(source: NewsSource) -> Tuple[int, int]:
        response = requests.get(source.url, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        fetched = 0
        skipped = 0
        
        articles = soup.find_all('article')[:10]
        if not articles:
            articles = soup.find_all('div', class_=['post', 'article', 'entry'])[:10]
        
        for article_elem in articles:
            link = article_elem.find('a')
            if not link or not link.get('href'):
                continue
            
            url = link['href']
            if not url.startswith('http'):
                from urllib.parse import urljoin
                url = urljoin(source.url, url)
            
            url_hash = hashlib.sha256(url.encode('utf-8')).hexdigest()
            
            if Article.objects.filter(url_hash=url_hash).exists():
                skipped += 1
                continue
            
            title = link.get_text(strip=True)
            if not title:
                title = 'بدون عنوان'
            
            try:
                content = ContentExtractorService.extract_full_text(url)
                if content:
                    Article.objects.create(
                        source=source,
                        title=title,
                        original_url=url,
                        url_hash=url_hash,
                        original_content=content,
                        status='fetched'
                    )
                    fetched += 1
            except:
                continue
        
        return fetched, skipped
    
    @staticmethod
    def fetch_all_active_sources():
        sources = NewsSource.objects.filter(is_active=True)
        total_fetched = 0
        total_skipped = 0
        
        for source in sources:
            try:
                fetched, skipped = FeedFetcherService.fetch_from_source(source)
                total_fetched += fetched
                total_skipped += skipped
            except Exception as e:
                LogService.log('error', f'خطأ في معالجة المصدر {source.name}: {str(e)}', source=source, is_error=True)
                continue
        
        return total_fetched, total_skipped


class ContentExtractorService:
    @staticmethod
    def extract_full_text(url: str) -> Optional[str]:
        try:
            article = NewspaperArticle(url)
            article.download()
            article.parse()
            
            if article.text:
                return article.text
            
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            for tag in soup(['script', 'style', 'nav', 'header', 'footer', 'aside']):
                tag.decompose()
            
            content_areas = soup.find_all(['article', 'main', 'div'], class_=['content', 'article', 'post', 'entry'])
            
            if content_areas:
                text = ' '.join([area.get_text(separator=' ', strip=True) for area in content_areas])
            else:
                text = soup.get_text(separator=' ', strip=True)
            
            return text if len(text) > 100 else None
            
        except Exception as e:
            LogService.log('error', f'فشل استخراج المحتوى من {url}: {str(e)}', is_error=True)
            return None


class RewriteService:
    @staticmethod
    def rewrite_article(article: Article) -> bool:
        config = RewriteConfig.objects.filter(is_active=True).first()
        
        if not config:
            LogService.log('error', 'لا يوجد إعداد فعّال لإعادة الصياغة', article=article, is_error=True)
            return False
        
        LogService.log('rewrite', f'بدء إعادة صياغة: {article.title}', article=article)
        
        try:
            article.status = 'processing'
            article.rewrite_attempts += 1
            article.save()
            
            if config.api_provider == 'openai':
                rewritten = RewriteService._rewrite_with_openai(article, config)
            elif config.api_provider == 'anthropic':
                rewritten = RewriteService._rewrite_with_anthropic(article, config)
            else:
                rewritten = RewriteService._rewrite_with_custom_api(article, config)
            
            if rewritten:
                article.rewritten_title = rewritten.get('title', article.title)
                article.rewritten_content = rewritten.get('content', '')
                article.rewritten_html = RewriteService._format_as_html(rewritten.get('content', ''))
                article.status = 'rewritten'
                article.error_message = None
                article.save()
                
                LogService.log('rewrite', f'تمت إعادة الصياغة بنجاح: {article.title}', article=article)
                return True
            else:
                raise Exception("فشلت إعادة الصياغة - لم يتم إرجاع محتوى")
                
        except Exception as e:
            error_msg = f'فشلت إعادة الصياغة: {str(e)}'
            article.status = 'failed'
            article.error_message = error_msg
            article.save()
            
            LogService.log('error', error_msg, article=article, is_error=True)
            return False
    
    @staticmethod
    def _rewrite_with_openai(article: Article, config: RewriteConfig) -> Optional[Dict]:
        openai.api_key = config.api_key
        
        user_prompt = config.user_prompt_template.format(
            title=article.title,
            content=article.original_content[:3000]
        )
        
        response = openai.ChatCompletion.create(
            model=config.model_name,
            messages=[
                {"role": "system", "content": config.system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=config.temperature,
            max_tokens=config.max_tokens
        )
        
        rewritten_text = response.choices[0].message.content
        
        return {
            'title': article.title,
            'content': rewritten_text
        }
    
    @staticmethod
    def _rewrite_with_anthropic(article: Article, config: RewriteConfig) -> Optional[Dict]:
        client = Anthropic(api_key=config.api_key)
        
        user_prompt = config.user_prompt_template.format(
            title=article.title,
            content=article.original_content[:3000]
        )
        
        message = client.messages.create(
            model=config.model_name if config.model_name.startswith('claude') else 'claude-3-sonnet-20240229',
            max_tokens=config.max_tokens,
            temperature=config.temperature,
            system=config.system_prompt,
            messages=[
                {"role": "user", "content": user_prompt}
            ]
        )
        
        rewritten_text = message.content[0].text
        
        return {
            'title': article.title,
            'content': rewritten_text
        }
    
    @staticmethod
    def _rewrite_with_custom_api(article: Article, config: RewriteConfig) -> Optional[Dict]:
        if not config.api_endpoint:
            raise Exception("لم يتم تعيين نقطة نهاية للـ Custom API")
        
        user_prompt = config.user_prompt_template.format(
            title=article.title,
            content=article.original_content[:3000]
        )
        
        headers = {
            'Authorization': f'Bearer {config.api_key}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            'model': config.model_name,
            'messages': [
                {'role': 'system', 'content': config.system_prompt},
                {'role': 'user', 'content': user_prompt}
            ],
            'temperature': config.temperature,
            'max_tokens': config.max_tokens
        }
        
        response = requests.post(config.api_endpoint, json=payload, headers=headers, timeout=60)
        response.raise_for_status()
        
        data = response.json()
        rewritten_text = data.get('choices', [{}])[0].get('message', {}).get('content', '')
        
        return {
            'title': article.title,
            'content': rewritten_text
        }
    
    @staticmethod
    def _format_as_html(content: str) -> str:
        paragraphs = content.split('\n\n')
        html_parts = []
        
        for para in paragraphs:
            para = para.strip()
            if para:
                if para.startswith('#'):
                    level = len(para) - len(para.lstrip('#'))
                    text = para.lstrip('#').strip()
                    html_parts.append(f'<h{level}>{text}</h{level}>')
                elif para.startswith('-') or para.startswith('*'):
                    items = para.split('\n')
                    html_parts.append('<ul>')
                    for item in items:
                        item = item.lstrip('-*').strip()
                        if item:
                            html_parts.append(f'<li>{item}</li>')
                    html_parts.append('</ul>')
                else:
                    html_parts.append(f'<p>{para}</p>')
        
        return '\n'.join(html_parts)
    
    @staticmethod
    def rewrite_pending_articles(limit: int = 10) -> int:
        articles = Article.objects.filter(status='fetched').order_by('-created_at')[:limit]
        
        success_count = 0
        for article in articles:
            if RewriteService.rewrite_article(article):
                success_count += 1
            time.sleep(2)
        
        return success_count


class BloggerService:
    @staticmethod
    def get_credentials(config: BloggerConfig) -> Optional[Credentials]:
        if not config.access_token:
            return None
        
        creds = Credentials(
            token=config.access_token,
            refresh_token=config.refresh_token,
            token_uri='https://oauth2.googleapis.com/token',
            client_id=config.client_id,
            client_secret=config.client_secret
        )
        
        if not config.is_token_valid:
            if creds.refresh_token:
                try:
                    creds.refresh(Request())
                    config.access_token = creds.token
                    config.token_expiry = timezone.make_aware(creds.expiry)
                    config.save()
                    LogService.log('publish', f'تم تحديث Token لـ {config.name}')
                except Exception as e:
                    LogService.log('error', f'فشل تحديث Token: {str(e)}', is_error=True)
                    return None
            else:
                return None
        
        return creds
    
    @staticmethod
    def publish_article(article: Article, config: BloggerConfig = None) -> bool:
        if not config:
            config = BloggerConfig.objects.filter(is_active=True).first()
        
        if not config:
            LogService.log('error', 'لا يوجد إعداد فعّال لـ Blogger', article=article, is_error=True)
            return False
        
        LogService.log('publish', f'بدء نشر المقالة: {article.rewritten_title or article.title}', article=article)
        
        try:
            article.publish_attempts += 1
            article.save()
            
            creds = BloggerService.get_credentials(config)
            if not creds:
                raise Exception("بيانات الاعتماد غير صالحة")
            
            service = build('blogger', 'v3', credentials=creds)
            
            post_body = {
                'title': article.rewritten_title or article.title,
                'content': article.rewritten_html or article.rewritten_content or article.original_content
            }
            
            if article.image_url:
                post_body['content'] = f'<img src="{article.image_url}" style="max-width: 100%; height: auto;" /><br><br>' + post_body['content']
            
            result = service.posts().insert(blogId=config.blog_id, body=post_body).execute()
            
            article.blogger_post_id = result['id']
            article.blogger_post_url = result['url']
            article.status = 'published'
            article.error_message = None
            article.save()
            
            LogService.log('publish', f'تم النشر بنجاح: {result["url"]}', article=article)
            return True
            
        except Exception as e:
            error_msg = f'فشل النشر: {str(e)}'
            article.error_message = error_msg
            article.save()
            
            LogService.log('error', error_msg, article=article, is_error=True)
            return False
    
    @staticmethod
    def publish_ready_articles(limit: int = 5) -> int:
        config = BloggerConfig.objects.filter(is_active=True, auto_publish=True).first()
        
        if not config:
            LogService.log('error', 'لا يوجد إعداد مفعّل للنشر التلقائي', is_error=True)
            return 0
        
        articles = Article.objects.filter(status='rewritten').order_by('-created_at')[:limit]
        
        success_count = 0
        for article in articles:
            if BloggerService.publish_article(article, config):
                success_count += 1
            time.sleep(3)
        
        return success_count
    
    @staticmethod
    def generate_auth_url(config: BloggerConfig, redirect_uri: str) -> str:
        flow = Flow.from_client_config(
            {
                "web": {
                    "client_id": config.client_id,
                    "client_secret": config.client_secret,
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                }
            },
            scopes=['https://www.googleapis.com/auth/blogger'],
            redirect_uri=redirect_uri
        )
        
        auth_url, state = flow.authorization_url(
            access_type='offline',
            include_granted_scopes='true',
            prompt='consent'
        )
        
        return auth_url
    
    @staticmethod
    def handle_oauth_callback(config: BloggerConfig, code: str, redirect_uri: str) -> bool:
        try:
            flow = Flow.from_client_config(
                {
                    "web": {
                        "client_id": config.client_id,
                        "client_secret": config.client_secret,
                        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                        "token_uri": "https://oauth2.googleapis.com/token",
                    }
                },
                scopes=['https://www.googleapis.com/auth/blogger'],
                redirect_uri=redirect_uri
            )
            
            flow.fetch_token(code=code)
            creds = flow.credentials
            
            config.access_token = creds.token
            config.refresh_token = creds.refresh_token
            config.token_expiry = timezone.make_aware(creds.expiry)
            config.save()
            
            LogService.log('publish', f'تم الربط بنجاح مع Blogger لـ {config.name}')
            return True
            
        except Exception as e:
            LogService.log('error', f'فشل الربط مع Blogger: {str(e)}', is_error=True)
            return False


class AutomationService:
    @staticmethod
    def run_full_pipeline(fetch_limit: int = None, rewrite_limit: int = 10, publish_limit: int = 5):
        LogService.log('fetch', '🚀 بدء تشغيل Pipeline الكامل')
        
        total_fetched, total_skipped = FeedFetcherService.fetch_all_active_sources()
        LogService.log('fetch', f'✅ إجمالي المقالات المجلوبة: {total_fetched}، المتخطاة: {total_skipped}')
        
        rewritten_count = RewriteService.rewrite_pending_articles(limit=rewrite_limit)
        LogService.log('rewrite', f'✅ تمت إعادة صياغة {rewritten_count} مقالة')
        
        published_count = BloggerService.publish_ready_articles(limit=publish_limit)
        LogService.log('publish', f'✅ تم نشر {published_count} مقالة على Blogger')
        
        LogService.log('fetch', f'🎉 انتهى Pipeline - جلب: {total_fetched}، إعادة صياغة: {rewritten_count}، نشر: {published_count}')
        
        return {
            'fetched': total_fetched,
            'skipped': total_skipped,
            'rewritten': rewritten_count,
            'published': published_count
        }
