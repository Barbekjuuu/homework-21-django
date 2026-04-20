from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_date = models.DateTimeField(auto_now_add=True)

    # NOWE POLE – relacja do kategorii
    category = models.ForeignKey(
        'Category', 
        on_delete=models.CASCADE,
        null=True,      # na razie ustawiam na puste, bo stare artykuły nie mają kategorii
        blank=True
    )

    # NOWE POLE – Zadanie 8
    is_published = models.BooleanField(default=True)
    
    def __str__(self):
        return self.title