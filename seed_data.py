from store.models import Category, Product, Tag
from django.db.models import Q, F
from decimal import Decimal

# Создание категорий
electronics = Category.objects.create(
    name="Электроника",
    description="Смартфоны, ноутбуки, планшеты"
)

clothing = Category.objects.create(
    name="Одежда",
    description="Мужская и женская одежда"
)

books = Category.objects.create(
    name="Книги",
    description="Художественная и учебная литература"
)

# Создание товаров
product1 = Product.objects.create(
    name="iPhone 15",
    description="Смартфон Apple iPhone 15 128GB",
    price=Decimal('89999.00'),
    is_published=True,
    category=electronics
)

product2 = Product.objects.create(
    name="MacBook Pro",
    description="Ноутбук Apple MacBook Pro 14 M3",
    price=Decimal('199999.00'),
    is_published=True,
    category=electronics
)

product3 = Product.objects.create(
    name="Футболка Nike",
    description="Мужская футболка Nike Dri-FIT",
    price=Decimal('2999.00'),
    is_published=True,
    category=clothing
)

product4 = Product.objects.create(
    name="Джинсы Levi's",
    description="Мужские джинсы Levi's 501",
    price=Decimal('7999.00'),
    is_published=False,  # Не опубликовано
    category=clothing
)

product5 = Product.objects.create(
    name="Python для профессионалов",
    description="Книга по продвинутому программированию на Python",
    price=Decimal('1500.00'),
    is_published=True,
    category=books
)

print("Категории и товары созданы!")