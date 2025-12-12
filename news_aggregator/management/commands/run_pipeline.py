from django.core.management.base import BaseCommand
from news_aggregator.services import AutomationService


class Command(BaseCommand):
    help = 'تشغيل Pipeline الكامل: جلب، إعادة صياغة، ونشر المقالات'

    def add_arguments(self, parser):
        parser.add_argument(
            '--rewrite-limit',
            type=int,
            default=10,
            help='عدد المقالات المراد إعادة صياغتها'
        )
        parser.add_argument(
            '--publish-limit',
            type=int,
            default=5,
            help='عدد المقالات المراد نشرها'
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🚀 بدء تشغيل Pipeline...'))
        
        result = AutomationService.run_full_pipeline(
            rewrite_limit=options['rewrite_limit'],
            publish_limit=options['publish_limit']
        )
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ النتائج:'))
        self.stdout.write(f'  📥 تم جلب: {result["fetched"]} مقالة جديدة')
        self.stdout.write(f'  ⏭️  تم تخطي: {result["skipped"]} مقالة موجودة')
        self.stdout.write(f'  ✍️  تمت إعادة الصياغة: {result["rewritten"]} مقالة')
        self.stdout.write(f'  📤 تم النشر: {result["published"]} مقالة')
        self.stdout.write(self.style.SUCCESS('\n🎉 انتهى Pipeline بنجاح!'))
