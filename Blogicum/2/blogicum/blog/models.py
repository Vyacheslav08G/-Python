"""Модели блога."""
from django.conf import settings
from django.db import models


class PublishedModel(models.Model):
    """Общие поля публикуемых объектов."""

    # Если снять галочку, объект считается скрытым.
    is_published = models.BooleanField(
        'Опубликовано',
        default=True,
        help_text='Снимите галочку, чтобы скрыть публикацию.',
    )
    # Django сам записывает дату при создании объекта.
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        # У базовой модели не будет отдельной таблицы в базе.
        abstract = True


class Category(PublishedModel):
    """Тематическая категория публикаций."""

    title = models.CharField('Заголовок', max_length=256)
    description = models.TextField('Описание')
    # Уникальная часть адреса страницы категории, например travel.
    slug = models.SlugField(
        'Идентификатор',
        unique=True,
        help_text=(
            'Идентификатор страницы для URL; разрешены символы '
            'латиницы, цифры, дефис и подчёркивание.'
        ),
    )

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        """Вернуть название категории."""
        return self.title


class Location(PublishedModel):
    """Географическая метка публикации."""

    name = models.CharField('Название места', max_length=256)

    class Meta:
        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'

    def __str__(self):
        """Вернуть название местоположения."""
        return self.name


class Post(PublishedModel):
    """Публикация пользователя."""

    title = models.CharField('Заголовок', max_length=256)
    text = models.TextField('Текст')
    # Дата публикации может отличаться от даты создания записи.
    pub_date = models.DateTimeField(
        'Дата и время публикации',
        help_text=(
            'Если установить дату и время в будущем — '
            'можно делать отложенные публикации.'
        ),
    )
    # При удалении пользователя удаляются и его посты (CASCADE).
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posts',
        verbose_name='Автор публикации',
    )
    # Место можно не указывать. При удалении места пост останется.
    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='posts',
        verbose_name='Местоположение',
    )
    # При создании поста категория обязательна (blank=False).
    # При удалении категории пост останется, но будет без категории.
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='posts',
        verbose_name='Категория',
    )

    class Meta:
        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'
        # Минус означает сортировку от новых постов к старым.
        ordering = ('-pub_date',)

    def __str__(self):
        """Вернуть заголовок публикации."""
        return self.title
