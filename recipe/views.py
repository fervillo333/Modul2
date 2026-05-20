from django.shortcuts import render
from .models import Recipe

def main(request):
    # Використовуємо Lookups-фільтр Django (__year), щоб дістати рецепти суто за 2023 рік
    recipes_2023 = Recipe.objects.filter(created_at__year=2023)
    
    # Контекст — це словник, дані з якого будуть доступні всередині HTML-шаблону
    context = {
        'recipes': recipes_2023
    }
    
    # Повертаємо згенеровану сторінку
    return render(request, 'recipe/main.html', context)