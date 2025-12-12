from django.core.management.base import BaseCommand
from news_aggregator.services import BloggerService


class Command(BaseCommand):
    help = 'نشر المقالات الجاهزة على Blogger'

    def add_arguments(self, parser):
        parser.add_argument(
            '--limit',
            type=int,
            default=5,
            help='عدد المقالات المراد نشرها'
        )

    def handle(self, *args, **options):
        limit = options['limit']
        
        self.stdout.write(self.style.SUCCESS(f'📤 بدء نشر {limit} مقالة على Blogger...'))
        
        count = BloggerService.publish_ready_articles(limit=limit)
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ تم نشر {count} مقالة بنجاح!'))
