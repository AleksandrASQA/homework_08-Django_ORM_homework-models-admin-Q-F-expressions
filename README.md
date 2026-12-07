# Домашнее задание №8 — Django ORM

Сквозной кейс курса **«Путь Степана: от прототипа к проекту»**.

Проект интернет-магазина с моделями, связями, миграциями и демонстрацией работы ORM (CRUD, `Q`, `F`, `select_related`, `prefetch_related`).

---

## 📦 Технологии

- Python 3.12
- Django 5.x
- SQLite (для разработки)

## 🚀 Быстрый старт

```bash
# 1. Клонировать репозиторий
git clone https://github.com/AleksandrASQA/homework_08-Django_ORM_homework-models-admin-Q-F-expressions.git
cd homework_08-Django_ORM_homework-models-admin-Q-F-expressions

# 2. Создать виртуальное окружение
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Установить зависимости
pip install django

# 4. Применить миграции
python manage.py migrate

# 5. Наполнить БД тестовыми данными
Проект включает два способа наполнения базы тестовыми данными:
1) seed_store.py — management-команда Django (рекомендуемый способ):
   python manage.py seed_store
Использует get_or_create для идемпотентности (можно запускать многократно без дублирования).

2) seed_data.py — простой скрипт для быстрого запуска через shell:
  python manage.py shell < seed_data.py
Демонстрирует базовый CRUD и работу с ORM (Q, F, фильтрация, сортировка).

# 6. Создать суперпользователя
python manage.py createsuperuser

# 7. Запустить сервер
python manage.py runserver
```
Админка: http://127.0.0.1:8000/admin/

🗂 Структура проекта
```bash
Homework_8/
├── ecommerce_project/      # настройки проекта
│   ├── settings.py
│   └── urls.py
├── store/                  # приложение магазина
│   ├── models.py           # Category, Product, Tag
│   ├── admin.py            # регистрация моделей в админке
│   ├── migrations/         # файлы миграций
│   └── management/
│       └── commands/
│           └── seed_store.py   # команда наполнения БД
├── docs/                   # скриншоты для отчёта
├── seed_data.py            # скрипт наполнения БД (альтернативный способ)
├── manage.py
└── README.md
```
Связи
```bash
Many-to-One: Product.category → Category
Many-to-Many: Tag.products ↔ Product
related_name: category.products, product.tags
```

📜 Миграции
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py showmigrations
python manage.py sqlmigrate store 0001_initial
```

💻 Демонстрация ORM
```bash
from store.models import Category, Product, Tag
from django.db.models import Q, F
from decimal import Decimal

# CREATE
electronics = Category.objects.create(name="Электроника", description="Гаджеты")
product = Product.objects.create(
    name="iPhone 15", price=Decimal("89999.00"),
    is_published=True, category=electronics
)

# READ
Product.objects.filter(is_published=True).order_by("price")

# UPDATE
product.price = Decimal("95000.00")
product.save()

# DELETE
product.delete()
```

Q-выражения (сложная фильтрация)
```bash
# Товары дороже 5000 ИЛИ из категории «Электроника»
Product.objects.filter(Q(price__gt=5000) | Q(category=electronics))
```

F-выражения (атомарное обновление в БД)
```bash
# Поднять цену всей электроники на 10% без выгрузки в Python
Product.objects.filter(category=electronics).update(
    price=F("price") * Decimal("1.10")
)
```
