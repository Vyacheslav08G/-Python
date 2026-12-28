from django.test import TestCase

from .models import Book


class BookTests(TestCase):
    def setUp(self):
        self.book = Book.objects.create(
            title='Дубровский', author='Александр Пушкин',
            year=1841, price='1050.50', description='Роман о дворянине.',
        )

    def test_book_list(self):
        response = self.client.get('/')
        self.assertTemplateUsed(response, 'base.html')
        self.assertContains(response, self.book.title)
        self.assertContains(response, f'/books/{self.book.pk}/')

    def test_book_detail(self):
        response = self.client.get(f'/books/{self.book.pk}/')
        self.assertContains(response, self.book.description)
        self.assertContains(response, '1 050,50 ₽')

    def test_missing_book(self):
        response = self.client.get('/books/99999/')
        self.assertEqual(response.status_code, 404)
