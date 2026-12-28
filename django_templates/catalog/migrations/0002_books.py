from django.db import migrations


def add_books(apps, schema_editor):
    Book = apps.get_model('catalog', 'Book')
    Book.objects.get_or_create(
        title='Капитанская дочка', author='Александр Пушкин',
        year=1836, price='450.00',
        description='Пётр Гринёв отправляется служить в Белогорскую крепость. '
                    'Там он знакомится с Машей Мироновой и оказывается в центре '
                    'восстания Пугачёва.',
    )
    Book.objects.get_or_create(
        title='Белые ночи', author='Фёдор Достоевский',
        year=1848, price='389.90',
        description='Во время ночной прогулки по Петербургу мечтатель '
                    'встречает Настеньку. За четыре вечера они успевают '
                    'рассказать друг другу о самых важных вещах.',
    )
    Book.objects.get_or_create(
        title='Мёртвые души', author='Николай Гоголь',
        year=1842, price='1250.50',
        description='Чичиков приезжает в губернский город и объезжает '
                    'помещиков. У каждого из них он пытается купить крестьян, '
                    'которые умерли, но по документам ещё числятся живыми.',
    )
    Book.objects.get_or_create(
        title='Отцы и дети', author='Иван Тургенев',
        year=1862, price='520.00',
        description='Аркадий Кирсанов возвращается домой после университета '
                    'вместе со своим другом Базаровым. В семье начинаются '
                    'споры о науке, искусстве и любви.',
    )


class Migration(migrations.Migration):
    dependencies = [('catalog', '0001_initial')]
    operations = [migrations.RunPython(add_books, migrations.RunPython.noop)]
