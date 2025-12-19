import sys
import os

from django.core.management.base import BaseCommand


sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..'))

class Command(BaseCommand):
    help = 'Загружает начальные данные в базу данных'

    def handle(self, *args, **options):
        try:
            from load_data import main
            main()
            self.stdout.write(
                self.style.SUCCESS('Данные успешно загружены!')
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Ошибка при загрузке данных: {e}')
            )
            raise
