from django.core.management.base import BaseCommand
from news_aggregator.services import RewriteService


class Command(BaseCommand):
    help = 'إعادة صياغة المقالات المعلقة'

    def add_arguments(self, parser):
        parser.add_argument(
            '--limit',
            type=int,
            default=10,
            help='عدد المقالات المراد إعادة صياغتها'
        )

    def handle(self, *args, **options):
        limit = options['limit']
        
        self.stdout.write(self.style.SUCCESS(f'✍️  بدء إعادة صياغة {limit} مقالة...'))
        
        count = RewriteService.rewrite_pending_articles(limit=limit)
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ تمت إعادة صياغة {count} مقالة بنجاح!'))
