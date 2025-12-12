from celery import shared_task
from .services import AutomationService, FeedFetcherService, RewriteService, BloggerService


@shared_task
def run_full_pipeline_task(rewrite_limit=10, publish_limit=5):
    result = AutomationService.run_full_pipeline(
        rewrite_limit=rewrite_limit,
        publish_limit=publish_limit
    )
    return result


@shared_task
def fetch_feeds_task():
    fetched, skipped = FeedFetcherService.fetch_all_active_sources()
    return {'fetched': fetched, 'skipped': skipped}


@shared_task
def rewrite_articles_task(limit=10):
    count = RewriteService.rewrite_pending_articles(limit=limit)
    return {'rewritten': count}


@shared_task
def publish_articles_task(limit=5):
    count = BloggerService.publish_ready_articles(limit=limit)
    return {'published': count}
