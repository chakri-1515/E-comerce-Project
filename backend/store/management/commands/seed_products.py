from decimal import Decimal
from django.core.management.base import BaseCommand
from store.models import Catogory, Product


SEED_DATA = [
    {
        "category": ("Fashion", "fashion"),
        "name": "Classic Coat",
        "price": Decimal("79.99"),
        "descriptions": "Warm, tailored coat for everyday and formal wear.",
        "image": "products/coat.jpg",
    },
    {
        "category": ("Fashion", "fashion"),
        "name": "Leather Handbag",
        "price": Decimal("59.99"),
        "descriptions": "Spacious everyday handbag with durable stitching.",
        "image": "products/handbag.jpg",
    },
    {
        "category": ("Fashion", "fashion"),
        "name": "Casual Shirt",
        "price": Decimal("29.99"),
        "descriptions": "Comfortable cotton shirt suitable for daily wear.",
        "image": "products/mysirt.jpg",
    },
    {
        "category": ("Fashion", "fashion"),
        "name": "Slim Fit Shirt",
        "price": Decimal("34.99"),
        "descriptions": "Crisp slim fit shirt for office or casual outings.",
        "image": "products/shirt-1.jpg",
    },
    {
        "category": ("Electronics", "electronics"),
        "name": "iPhone",
        "price": Decimal("799.00"),
        "descriptions": "Sleek smartphone with high-resolution camera and fast performance.",
        "image": "products/iphone.jpg",
    },
    {
        "category": ("Electronics", "electronics"),
        "name": "Ceiling Fan",
        "price": Decimal("64.99"),
        "descriptions": "Energy-efficient fan with quiet, steady airflow.",
        "image": "products/fan.jpg",
    },
    {
        "category": ("Electronics", "electronics"),
        "name": "LED Bulb",
        "price": Decimal("6.99"),
        "descriptions": "Bright, low-power LED bulb with long lifespan.",
        "image": "products/nbulb.jpg",
    },
    {
        "category": ("Home & Kitchen", "home-kitchen"),
        "name": "Electric Kettle",
        "price": Decimal("24.99"),
        "descriptions": "Fast-boiling stainless steel electric kettle.",
        "image": "products/kettle.jpg",
    },
    {
        "category": ("Home & Kitchen", "home-kitchen"),
        "name": "Wooden Table",
        "price": Decimal("149.99"),
        "descriptions": "Sturdy wooden table for dining, work, or study.",
        "image": "products/table.jpg",
    },
    {
        "category": ("Accessories", "accessories"),
        "name": "Rolex Watch",
        "price": Decimal("4999.00"),
        "descriptions": "Luxury analog wristwatch with classic stainless steel finish.",
        "image": "products/rolex.jpg",
    },
]


class Command(BaseCommand):
    help = "Seed initial categories and products if the catalog is empty."

    def handle(self, *args, **options):
        if Product.objects.exists():
            self.stdout.write(
                self.style.SUCCESS("Products already exist; skipping seed.")
            )
            return

        created_count = 0
        for item in SEED_DATA:
            cat_name, cat_slug = item["category"]
            category, _ = Catogory.objects.get_or_create(
                slug=cat_slug,
                defaults={"name": cat_name},
            )
            _, created = Product.objects.get_or_create(
                name=item["name"],
                defaults={
                    "catogory": category,
                    "price": item["price"],
                    "descriptions": item["descriptions"],
                    "image": item["image"],
                },
            )
            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(f"Seeded {created_count} products successfully.")
        )
