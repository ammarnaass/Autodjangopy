import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tech_news_blogger.settings')

app = Celery('tech_news_blogger')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'run-pipeline-every-hour': {
        'task': 'news_aggregator.tasks.run_full_pipeline_task',
        'schedule': crontab(minute=0, hour='*/1'),
    },
    'fetch-feeds-every-30-minutes': {
        'task': 'news_aggregator.tasks.fetch_feeds_task',
        'schedule': crontab(minute='*/30'),
    },
}

@app.task(bind=True, ignore_result=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
