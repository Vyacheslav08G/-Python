"""Конфигурация приложения блога."""
from django.apps import AppConfig


class BlogConfig(AppConfig):
    """Настройки приложения блога."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'blog'
    # Название приложения, которое отображается в админке.
    verbose_name = 'Блог'
