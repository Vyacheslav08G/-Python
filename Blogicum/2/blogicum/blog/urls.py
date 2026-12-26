"""Маршруты приложения блога."""
from django.urls import path

from . import views

# Пространство имён для адресов, например blog:index.
app_name = 'blog'

urlpatterns = [
    # Главная страница.
    path('', views.index, name='index'),
    # Django передаёт целое число из адреса в post_id.
    path('posts/<int:post_id>/', views.post_detail, name='post_detail'),
    # Django передаёт идентификатор категории в category_slug.
    path(
        'category/<slug:category_slug>/',
        views.category_posts,
        name='category_posts',
    ),
]
