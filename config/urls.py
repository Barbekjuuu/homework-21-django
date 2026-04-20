from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('articles.urls')),
]

# Zadanie 9 - Zmiana tytułu panelu admina
admin.site.site_header = "Panel Administratora Mojej Strony"