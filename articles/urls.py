from django.urls import path
from . import views

urlpatterns = [
    path('categories/', views.category_list_view, name='category_list'),
    path('categories/<int:pk>/', views.category_detail_view, name='category_detail'),
    path('articles/', views.article_list_view, name='article_list'),   # ← NOWY ADRES
]