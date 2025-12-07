from django.core.management.base import BaseCommand
from global_trend.integration import services

class Command(BaseCommand):
    help = 'Fetch external API data and populate cache (use --force to bypass cache)'

    def add_arguments(self, parser):
        parser.add_argument('--force', action='store_true', help='Force refresh')

    def handle(self, *args, **options):
        force = options.get('force', False)
        try:
            data = services.fetch_all(force=force)
            self.stdout.write(self.style.SUCCESS(f"Fetched posts={len(data.get('posts', []))}, users={len(data.get('users', []))}"))
        except Exception as e:
            self.stderr.write(str(e))
