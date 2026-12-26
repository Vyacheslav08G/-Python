"""Функции, которые показывают страницы блога."""
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post


# На главной странице показываем не больше пяти постов.
POSTS_LIMIT = 5


def get_published_posts(queryset=None):
    """Получить посты, которые можно показывать посетителям."""
    # Если набор постов не передан, берём все записи из базы.
    if queryset is None:
        queryset = Post.objects.all()

    # Время получаем заново при каждом вызове функции.
    current_time = timezone.now()

    # Все три условия должны выполняться одновременно:
    # пост опубликован, его дата наступила, категория опубликована.
    posts = queryset.filter(
        is_published=True,
        pub_date__lte=current_time,
        category__is_published=True,
    )

    # Загружаем автора, место и категорию одним SQL-запросом
    # при чтении постов, чтобы не делать запрос для каждого поста.
    return posts.select_related('author', 'location', 'category')


def index(request):
    """Главная страница с пятью последними публикациями."""
    posts = get_published_posts()[:POSTS_LIMIT]
    context = {
        'post_list': posts,
    }
    return render(request, 'blog/index.html', context)


def post_detail(request, post_id):
    """Страница одного поста по его номеру в базе данных."""
    posts = get_published_posts()

    # Если среди доступных постов нет нужного, Django вернёт 404.
    post = get_object_or_404(posts, pk=post_id)
    context = {
        'post': post,
    }
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    """Страница категории со всеми её доступными постами."""
    # Сначала ищем саму категорию. Скрытая категория тоже даёт 404.
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )

    # related_name='posts' позволяет получить посты этой категории.
    # Если постов нет, список будет пустым: это не ошибка.
    posts = get_published_posts(category.posts.all())
    context = {
        'category': category,
        'post_list': posts,
    }
    return render(request, 'blog/category.html', context)
