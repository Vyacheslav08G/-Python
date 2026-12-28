import requests

URL = 'https://pokeapi.co/api/v2/pokemon'


def get_pokemon(name):
    name = name.strip().lower()
    if not name.replace('-', '').isalnum():
        return None

    response = requests.get(f'{URL}/{name}', timeout=10)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()


def show_pokemon(pokemon):
    types = [item['type']['name'] for item in pokemon['types']]
    abilities = [item['ability']['name'] for item in pokemon['abilities']]

    print('Имя:', pokemon['name'])
    print('Тип:', ', '.join(types))
    print('Вес:', pokemon['weight'] / 10, 'кг')
    print('Рост:', pokemon['height'] / 10, 'м')
    print('Способности:', ', '.join(abilities))


def main():
    response = requests.get(URL, params={'limit': 20}, timeout=10)
    response.raise_for_status()
    for item in response.json()['results']:
        print(item['name'])

    name = input('Имя покемона: ')
    pokemon = get_pokemon(name)
    if pokemon:
        show_pokemon(pokemon)
    else:
        print('Такой покемон не найден.')


if __name__ == '__main__':
    try:
        main()
    except requests.RequestException:
        print('Не удалось получить данные из PokéAPI.')
