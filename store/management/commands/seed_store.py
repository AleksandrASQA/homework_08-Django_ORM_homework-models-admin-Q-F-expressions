from decimal import Decimal
from django.core.management.base import BaseCommand
from django.db.models import F, Q
from store.models import Category, Product, Tag


class Command(BaseCommand):
    help = "Наполняет БД тестовыми категориями, товарами и тегами"

    def handle(self, *args, **options):
        # --- СОЗДАНИЕ ДАННЫХ ---
        electronics, _ = Category.objects.get_or_create(
            name="Электроника",
            defaults={"description": "Смартфоны, ноутбуки, планшеты"},
        )
        clothing, _ = Category.objects.get_or_create(
            name="Одежда",
            defaults={"description": "Мужская и женская одежда"},
        )
        books, _ = Category.objects.get_or_create(
            name="Книги",
            defaults={"description": "Художественная и учебная литература"},
        )

        products_data = [
            ("iPhone 15", "95000.00", True, electronics),
            ("MacBook Pro", "209000.00", True, electronics),
            ("Футболка Nike", "3000.00", True, clothing),
            ("Джинсы Levi's", "8000.00", False, clothing),
            ("Python для профессионалов", "1500.00", True, books),
        ]
        for name, price, published, category in products_data:
            Product.objects.get_or_create(
                name=name,
                defaults={
                    "description": f"Описание: {name}",
                    "price": Decimal(price),
                    "is_published": published,
                    "category": category,
                },
            )

        # --- СВЯЗИ МНОГИЕ-КО-МНОГИМ ---
        tag_new, _ = Tag.objects.get_or_create(name="Новинка")
        iphone = Product.objects.get(name="iPhone 15")
        tag_new.products.add(iphone)

        # --- ЧТЕНИЕ / ФИЛЬТРАЦИЯ / СОРТИРОВКА ---
        self.stdout.write(self.style.SUCCESS("\n=== Опубликованные, " \
        "по цене ==="))
        qs = Product.objects.filter(is_published=True).order_by("price")
        for p in qs:
            self.stdout.write(f"{p.name:<30} {p.price:>12} руб.")

        # --- ИСПОЛЬЗОВАНИЕ Q-ВЫРАЖЕНИЙ ---
        count = Product.objects.filter(
            Q(price__gt=5000) | Q(category=electronics)
        ).count()
        self.stdout.write(f"\nQ: дороже 5000 ИЛИ электроника -> {count}")

        # --- ИСПОЛЬЗОВАНИЕ F-ВЫРАЖЕНИЙ ---
        updated = Product.objects.filter(category=electronics).update(
            price=F("price") * Decimal("1.10")
        )
        self.stdout.write(f"F: обновлено строк в БД -> {updated}")

        self.stdout.write(self.style.SUCCESS("\nГотово ✅"))