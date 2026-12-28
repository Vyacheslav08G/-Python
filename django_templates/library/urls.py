from django.contrib import admin
from django.urls import path

from catalog.views import book_detail, book_list
from dogs.views import dogs

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', book_list, name='book_list'),
    path('books/<int:pk>/', book_detail, name='book_detail'),
    path('dogs/', dogs, name='dogs'),
]
