from django.shortcuts import render
from .models import Article, Category

# Widok listy wszystkich kategorii
def category_list_view(request):
    all_categories = Category.objects.all()
    context = {
        'categories': all_categories,
    }
    return render(request, 'articles/category_list.html', context)

# Widok szczegółów jednej kategorii
def category_detail_view(request, pk):
    category = Category.objects.get(pk=pk)
    context = {
        'category': category,
    }
    return render(request, 'articles/category_detail.html', context)


def article_list_view(request):
    # Pobieramy zapytanie wyszukiwania z paska adresu (parametr q)
    q = request.GET.get('q')
    
    # Zaczynamy od wszystkich opublikowanych artykułów
    articles = Article.objects.filter(is_published=True)
    
    # Jeśli ktoś coś wpisał w wyszukiwarkę...
    if q:
        # ...filtrujemy artykuły, których tytuł zawiera szukaną frazę
        articles = articles.filter(title__icontains=q)
    
    context = {
        'articles': articles,
    }
    
    return render(request, 'articles/article_list.html', context)