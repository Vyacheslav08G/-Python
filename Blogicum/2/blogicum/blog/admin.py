"""Административная панель блога."""
from django.contrib import admin

from .models import Category, Location, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Управление категориями."""

    # Столбцы, которые видны в списке записей админки.
    list_display = ('title', 'slug', 'is_published', 'created_at')
    # Фильтры справа от списка записей.
    list_filter = ('is_published',)
    # Поля, по которым работает поиск в админке.
    search_fields = ('title', 'description', 'slug')
    # Идентификатор для URL заполняется на основе заголовка.
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    """Управление местоположениями."""

    # Столбцы, которые видны в списке записей админки.
    list_display = ('name', 'is_published', 'created_at')
    # Фильтры справа от списка записей.
    list_filter = ('is_published',)
    # Поля, по которым работает поиск в админке.
    search_fields = ('name',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Управление публикациями."""

    # Столбцы, которые видны в списке записей админки.
    list_display = ('title', 'author', 'category', 'pub_date', 'is_published')
    # Фильтры справа от списка записей.
    list_filter = ('is_published', 'category', 'pub_date')
    # Поля, по которым работает поиск в админке.
    search_fields = ('title', 'text', 'author__username')
    # Получаем связанные объекты вместе с постами.
    list_select_related = ('author', 'category', 'location')
