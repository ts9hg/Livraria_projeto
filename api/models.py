from django.db import models
# Consegue inserir o tamanho máximo e mínimo de uma Váriavel
from django.core.validators import MaxValueValidator, MinValueValidator
 
class Autor (models.Model):
    name = models.CharField(max_length=100)
    s_name = models.CharField(max_length=100)
    birthday = models.DateField(null= True, blank=True)
    nacionality = models.CharField(max_length=50, null= True, blank= True)
    biography = models.TextField(null= True, blank=True)
    def __str__(self):
        return f'{self.name} {self.s_name}'
    
class Publisher (models.Model):
    name = models.CharField(max_length=100)
    bt_id = models.CharField(max_length=18, unique=True, null=True, blank=True)
    address = models.CharField(max_length=200, null=True, blank=True)
    cel = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(null= True, blank= True)
    site = models.URLField(null=True, blank=True)
    def __str__(self):
        return self.name
class Book (models.Model):
    class  Category_id (models.TextChoices):
        UNDEFINED = "Undefined"
        ROMANCE = "Romance"
        ACTION = "Action"
        FANTASY = "Fantasy"
        HORROR = "Horror"
        FICTION ="Fiction"
        NON_FICTION = "Non-Fiction"
        POETRY = "Poetry"
        BIOGRAPHY = "Biography"
        AUTO_BIOGRAPHY = "Auto Biography"
        MYSTERY = "Mystery"
        TALES = "Tales"
        ADVENTURE = "Adventure"
        THRILLER = "Thriller"
    Category_choices = models.CharField(
        null=True,
        max_length=255,
        choices=Category_id.choices,
        default=Category_id.UNDEFINED
    )
    title = models.CharField(max_length=50)
    subtitle = models.CharField(max_length=255, null=True)
    author = models.ForeignKey(Autor, on_delete=models.CASCADE)
    publisher_entity = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    isbn = models.CharField(max_length=255, null=False)
    desc = models.TextField()
    language = models.CharField(max_length=255, default="Portuguese")
    year_of_publish = models.PositiveIntegerField()
    pages = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    storage = models.IntegerField()
    descount = models.DecimalField(max_digits=10, decimal_places=2)
    disp = models.BooleanField(default=True)
    dimension = models.CharField(max_length=255)
    weight = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.title