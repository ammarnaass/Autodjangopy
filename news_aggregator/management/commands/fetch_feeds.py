from django.core.management.base import BaseCommand
from news_aggregator.services import FeedFetcherService


class Command(BaseCommand):
    help = 'جلب المقالات من جميع المصادر المفعّلة'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('📥 بدء جلب المقالات...'))
        
        fetched, skipped = FeedFetcherService.fetch_all_active_sources()
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ تم بنجاح!'))
        self.stdout.write(f'  ✓ تم جلب: {fetched} مقالة جديدة')
        self.stdout.write(f'  ⏭️  تم تخطي: {skipped} مقالة موجودة')
