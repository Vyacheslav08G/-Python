from unittest.mock import patch

import requests
from django.test import SimpleTestCase


class DogTests(SimpleTestCase):
    @patch('dogs.views.get_breeds', return_value=['african', 'chow', 'dingo'])
    @patch('dogs.views.get_photo', return_value='https://example.com/dog.jpg')
    def test_photos(self, get_photo, get_breeds):
        response = self.client.get('/dogs/', {'breeds': 'Chow, dingo, chow'})
        self.assertContains(response, '<li>', count=3)
        self.assertContains(response, '<img', count=2)
        self.assertEqual(get_photo.call_count, 2)

    @patch('dogs.views.get_breeds', return_value=['chow'])
    def test_unknown_breed(self, get_breeds):
        response = self.client.get('/dogs/', {'breeds': 'cat'})
        self.assertContains(response, 'Породы «cat» нет в списке.')

    @patch('dogs.views.get_breeds', side_effect=requests.Timeout)
    def test_timeout(self, get_breeds):
        response = self.client.get('/dogs/')
        self.assertContains(response, 'Не удалось загрузить список пород.')
