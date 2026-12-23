import csv
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from catalog.models import Phone


class Command(BaseCommand):
    help = 'Импорт телефонов из CSV-файла'

    def handle(self, *args, **options):
        csv_file = 'phones.csv'

        with open(csv_file, encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')

            for row in reader:
                Phone.objects.update_or_create(
                    id=row['id'],
                    defaults={
                        'name': row['name'],
                        'price': row['price'],
                        'image': row['image'],
                        'release_date': row['release_date'],
                        'lte_exists': row['lte_exists'] == 'True',
                        'slug': slugify(row['name']),
                    }
                )

        self.stdout.write(self.style.SUCCESS('Импорт завершён'))