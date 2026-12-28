import requests
from django.shortcuts import render

API = 'https://dog.ceo/api'


def get_breeds():
    response = requests.get(f'{API}/breeds/list/all', timeout=8)
    response.raise_for_status()
    return sorted(response.json()['message'])


def get_photo(breed):
    response = requests.get(f'{API}/breed/{breed}/images/random', timeout=8)
    response.raise_for_status()
    return response.json()['message']


def dogs(request):
    names = request.GET.get('breeds', '')
    photos = {}
    errors = []

    try:
        breeds = get_breeds()
    except requests.RequestException:
        breeds = []
        errors.append('Не удалось загрузить список пород. Попробуй ещё раз.')

    if breeds:
        for name in names.lower().split(','):
            breed = name.strip()
            if not breed or breed in photos:
                continue
            if breed not in breeds:
                errors.append(f'Породы «{breed}» нет в списке.')
                continue
            try:
                photos[breed] = get_photo(breed)
            except requests.RequestException:
                errors.append(f'Не получилось загрузить фото для {breed}.')

    context = {
        'breeds': breeds,
        'names': names,
        'photos': photos,
        'errors': errors,
    }
    return render(request, 'dogs/dogs.html', context)
