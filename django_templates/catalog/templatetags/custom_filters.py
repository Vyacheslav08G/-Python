from django import template

register = template.Library()


@register.filter
def format_currency(value):
    price = f'{value:,.2f}'.replace(',', ' ').replace('.', ',')
    return f'{price} ₽'
