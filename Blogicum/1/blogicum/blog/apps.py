"""Модуль apps приложения Django."""

from django.apps import AppConfig


class BlogConfig(AppConfig):
    """Конфигурация приложения."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'blog'
