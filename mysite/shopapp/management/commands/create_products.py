from django.core.management import BaseCommand

from shopapp.models import Product


class Command(BaseCommand):
    """Creates products """
    def handle(self, *args, **options):
        self.stdout.write('Create products')

        product, created = Product.objects.get_or_create(
            name="Торт Алёнка",
            description="500 гр",
            price=777,
            quantity=3,

        )

        product.save()
        self.stdout.write(self.style.SUCCESS('Products created'))