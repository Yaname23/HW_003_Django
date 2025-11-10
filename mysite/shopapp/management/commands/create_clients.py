from django.core.management import BaseCommand
from django.db import transaction

from shopapp.models import Client


class Command(BaseCommand):
    """Creates clients """
    def handle(self, *args, **options):
        self.stdout.write('Create clients')
        client, created = Client.objects.get_or_create(
                name="Славяна Мирославич",
                email="SMS@mail.com",
                phone="8977777999",
                address="г.Мира, ул.Майора Громова,777",

            )

        client.save()
        self.stdout.write(f'Create client - {client}')