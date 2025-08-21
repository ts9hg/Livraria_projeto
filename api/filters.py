from django_filters import rest_framework as filters
from .models import Book

class BookFilter(filters.FilterSet):
    # Filtros de preço
    min_price = filters.NumberFilter(field_name="price", lookup_expr="gte")
    max_price = filters.NumberFilter(field_name="price", lookup_expr="lte")

    # Filtros por ano
    min_year = filters.NumberFilter(field_name="year_of_publish", lookup_expr="gte")
    max_year = filters.NumberFilter(field_name="year_of_publish", lookup_expr="lte")

    class Meta:
        model = Book
        fields = [
            'Category_choices',   # categoria
            'author',             # autor
            'publisher_entity',   # editora
            'disp',               # disponível
        ]  