import requests

from pokemon import get_pokemon, show_pokemon


def get_stats(pokemon):
    stats = {}
    for item in pokemon['stats']:
        stats[item['stat']['name']] = item['base_stat']
    return stats


def show_member(pokemon):
    show_pokemon(pokemon)
    stats = get_stats(pokemon)
    print('Здоровье:', stats['hp'])
    print('Атака:', stats['attack'])
    print('Защита:', stats['defense'])
    print()


def battle(first, second):
    a = get_stats(first)
    b = get_stats(second)
    hp1, hp2 = a['hp'], b['hp']
    damage1 = max(1, a['attack'] - b['defense'] // 2)
    damage2 = max(1, b['attack'] - a['defense'] // 2)

    # В каждом раунде оба наносят удар одновременно.
    while hp1 > 0 and hp2 > 0:
        hp1 = max(0, hp1 - damage2)
        hp2 = max(0, hp2 - damage1)
        print(f"{first['name']}: {hp1} HP, {second['name']}: {hp2} HP")

    if hp1 == hp2:
        print('Ничья!')
    elif hp1 > hp2:
        print('Победил', first['name'])
    else:
        print('Победил', second['name'])


def main():
    team = {}
    while True:
        print('\n1 — Добавить   2 — Удалить   3 — Вся команда')
        print('4 — Найти      5 — Бой       0 — Выход')
        choice = input('Выбор: ').strip()

        if choice == '0':
            break

        if choice in ('1', '2', '4'):
            name = input('Имя покемона: ').strip().lower()

        if choice == '1':
            if name in team:
                print('Уже в команде.')
                continue
            try:
                pokemon = get_pokemon(name)
            except requests.RequestException:
                print('Не удалось подключиться к PokéAPI.')
                continue

            if not pokemon:
                print('Такой покемон не найден.')
            elif pokemon['name'] in team:
                print('Уже в команде.')
            else:
                team[pokemon['name']] = pokemon
                print('Добавлен', pokemon['name'])

        elif choice == '2':
            if name in team:
                del team[name]
                print('Удалён', name)
            else:
                print('В команде такого покемона нет.')

        elif choice == '3':
            if not team:
                print('Команда пуста.')
            for pokemon in team.values():
                show_member(pokemon)

        elif choice == '4':
            if name in team:
                show_member(team[name])
            else:
                print('В команде такого покемона нет.')

        elif choice == '5':
            if len(team) < 2:
                print('Для боя нужны два покемона.')
                continue
            print('В команде:', ', '.join(team))
            first = input('Первый: ').strip().lower()
            second = input('Второй: ').strip().lower()
            if first == second or first not in team or second not in team:
                print('Выбери двух разных покемонов из команды.')
            else:
                battle(team[first], team[second])

        else:
            print('Выбери пункт из меню.')


if __name__ == '__main__':
    main()
