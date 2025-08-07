import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'product_portal.settings')
django.setup()



from products.models import Product
import random

brands = ['Apple', 'Samsung', 'Sony', 'LG', 'OnePlus', 'Xiaomi']
names = ['Phone', 'Laptop', 'Tablet', 'Headphones', 'Camera', 'Watch']

for i in range(100):
    Product.objects.create(
        name=f"{random.choice(names)} {i}",
        price=random.randint(1000, 100000),
        brand=random.choice(brands),
        is_available=random.choice([True, False])
    )
