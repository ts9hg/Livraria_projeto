from rest_framework import serializers
from .models import *

class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = '__all__'

class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = '__all__'

class BookSerializer(serializers.ModelSerializer):
    # name = PublisherSerializer(read_only=True)
    # author = serializers.PrimaryKeyRelatedField(
    #     queryset = Publisher.objects.all(), source = 'name', write_only=True
    # )
    class Meta:
        model = Book
        fields = '__all__'
