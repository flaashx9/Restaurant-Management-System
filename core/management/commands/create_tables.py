from django.core.management.base import BaseCommand, CommandError
from core.models import Table

class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument('-n', '--number', type=int, required=True)

    def handle(self, *args, **options):
        number = options['number']
        if number <= 0:
            raise CommandError("Number must be greater than 0.")

        created_count = 0
        for i in range(1, number + 1):
            _, created = Table.objects.get_or_create(name=f"Table {i}")
            if created:
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f"Successfully created {created_count} new tables."))
