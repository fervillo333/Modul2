from django.shortcuts import render, get_object_or_404 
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
def recipe_detail(request, id):
    # get_object_or_404 автоматично викине помилку 404, якщо рецепт з таким id не існує
    recipe = get_object_or_404(Recipe, id=id)
    
    context = {
        'recipe': recipe
    }
    
    return render(request, 'recipe/recipe_detail.html', context)