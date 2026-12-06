from django.contrib import admin
from .models import Category, Product, Tag

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # Какие поля показывать в списке
    list_display = ('name', 'description')
    # Поле, по которому можно искать через строку поиска
    search_fields = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Показываем информацию в списке
    list_display = ('name', 'category', 'price', 'is_published', 'created_at')
    # Добавляем фильтры справа
    list_filter = ('is_published', 'category')
    # Поиск по названию и описанию
    search_fields = ('name', 'description')
    # Позволяет менять эти поля прямо из общего списка, не заходя внутрь
    list_editable = ('is_published', 'price')

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    filter_horizontal = ('products',)