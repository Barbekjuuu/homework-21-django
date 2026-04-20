from django.contrib import admin
from .models import Category, Article

# Rejestrujemy modele w panelu admina
admin.site.register(Category)
admin.site.register(Article)