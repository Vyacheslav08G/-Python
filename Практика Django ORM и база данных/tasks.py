"""Практика по БД. student_43, вариант 32411."""
import argparse
import json
import os
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def save_results(results, path=ROOT / 'results.sqlite3'):
    """Сохраняем пять результатов и проверяем их после открытия файла."""
    with closing(sqlite3.connect(path)) as db, db:
        db.execute('''CREATE TABLE IF NOT EXISTS results (
            task_no INTEGER PRIMARY KEY, result_json TEXT NOT NULL
        )''')
        for number, result in enumerate(results, 1):
            db.execute('''INSERT INTO results(task_no, result_json) VALUES (?, ?)
                ON CONFLICT(task_no) DO UPDATE SET result_json = excluded.result_json''',
                (number, json.dumps(result, ensure_ascii=False)))
    with closing(sqlite3.connect(path)) as db:
        rows = db.execute('SELECT task_no, result_json FROM results ORDER BY task_no').fetchall()
    expected = [(i, result) for i, result in enumerate(results, 1)]
    if [(i, json.loads(value)) for i, value in rows] != expected:
        raise RuntimeError('Локальные результаты не совпали.')
    for number, value in rows:
        print(f'SQLite, пункт {number}: {value}')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true', help='Подключение и каталог (без записи)')
    mode.add_argument('--books', nargs='+', type=int, help='Минимум три разных ID любимых книг')
    args = parser.parse_args()
    if args.books is not None and (len(args.books) < 3 or len(set(args.books)) != len(args.books) or min(args.books) < 1):
        parser.error('Нужны минимум три разных положительных ID книг.')

    import django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    django.setup()
    from django.db import connection, transaction
    from django.db.models.functions import Coalesce
    from library.models import AvailableTable, Book, BookCopy, BookSelection

    with connection.cursor() as cursor:
        cursor.execute('SELECT current_user, current_database()')
        login, database = cursor.fetchone()
        if (login, database) != ('student_43', 'sql_practice'):
            raise RuntimeError('Ожидается подключение student_43 к sql_practice.')
        print(f'Подключение: {login}, {database}')
        sslmode = connection.connection.info.get_parameters().get('sslmode')
        if sslmode != 'require':
            raise RuntimeError('Ожидается sslmode=require.')
        print('SSL: require, подключение успешно')
        cursor.execute("""SELECT table_name, column_name, data_type
            FROM information_schema.columns WHERE table_schema = 'library'
            AND table_name IN ('books', 'copies') ORDER BY table_name, ordinal_position""")
        print('Поля таблиц:', *cursor.fetchall(), sep='\n')
    print('Таблицы:', *AvailableTable.objects.exclude(table_schema__in=['pg_catalog', 'information_schema']).order_by('table_schema', 'table_name').values_list('table_schema', 'table_name'), sep='\n')
    print('Книг в общем каталоге:', Book.objects.count())
    print('Первые пять книг:', list(Book.objects.order_by('id').values()[:5]))
    print('Первые пять остатков:', list(BookCopy.objects.order_by('book_id').values()[:5]))
    print('Связь id и book_id:', BookCopy.objects.order_by('book_id').values('book_id', 'book__title').first())
    if args.check:
        print('Каталог книг для выбора:')
        for book in Book.objects.order_by('id').values_list('id', 'title', 'author'):
            print(*book, sep=' | ')
        print('Авторы:', list(Book.objects.values_list('author', flat=True).order_by('author').distinct()))
        print('Жанры:', list(Book.objects.values_list('genre', flat=True).order_by('genre').distinct()))
        return

    # 1. Фильтрация по автору.
    r1 = list(Book.objects.filter(author='Горький').order_by('id').values_list('id', 'title'))
    # 2. Пять поздних книг, при равном годе меньший ID первым.
    r2 = list(Book.objects.order_by('-publication_year', 'id').values_list('id', 'title', 'publication_year')[:5])
    # 3. Связь OneToOne, включая нулевые остатки.
    r3 = list(Book.objects.filter(genre='поэма').annotate(
        available=Coalesce('bookcopy__available_copies', 0)
    ).order_by('id').values_list('id', 'title', 'available'))
    # 4. Книги строго до 1850 года.
    r4 = Book.objects.filter(publication_year__lt=1850).count()
    orm = [r1, r2, r3, r4]
    for number, result in enumerate(orm, 1):
        print(f'ORM, пункт {number}: {result}')

    sql = (ROOT / 'queries.txt').read_text(encoding='utf-8')
    queries = [query.strip() for query in sql.split(';') if query.strip()]
    if len(queries) != 4:
        raise RuntimeError('В queries.txt должно быть четыре запроса.')
    with connection.cursor() as cursor:
        for i, query in enumerate(queries):
            cursor.execute(query)
            rows = cursor.fetchall()
            result = rows[0][0] if i == 3 else rows
            if result != orm[i]:
                raise RuntimeError(f'SQL и ORM не совпали в пункте {i + 1}.')
            print(f'SQL {i + 1}: совпадает с ORM')

    # 5. Запись только в личную таблицу.
    ids = sorted(args.books)
    actual = set(Book.objects.filter(id__in=ids).values_list('id', flat=True))
    if actual != set(ids):
        raise ValueError(f'В каталоге отсутствуют ID: {sorted(set(ids) - actual)}')
    insert = ('INSERT INTO book_selection (book_id) VALUES '
              + ', '.join(f'({i})' for i in ids)
              + ' ON CONFLICT (book_id) DO NOTHING;')
    with transaction.atomic():
        with connection.cursor() as cursor:
            cursor.execute(insert)
        r5 = list(BookSelection.objects.order_by('book_id').values_list('book_id', flat=True))
        if not set(ids).issubset(r5):
            raise RuntimeError('Не все книги сохранены.')
    (ROOT / 'task5.txt').write_text('-- Любимые книги, вариант 32411\n' + insert
        + '\nSELECT book_id FROM book_selection ORDER BY book_id;\n', encoding='utf-8')
    print('Личная подборка:', r5)
    save_results(json.loads(json.dumps([*orm, r5], ensure_ascii=False)))
    print('Готово: ORM и SQL совпали, SQLite проверена.')

if __name__ == '__main__':
    main()
