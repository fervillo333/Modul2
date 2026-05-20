from django.urls import path
from . import views  # Імпортуємо наші views з поточного додатка

urlpatterns = [
    # Головна сторінка додатка (відобразить рецепти за 2023 рік)
    path('', views.main, name='main'),
    
    # Сторінка деталей рецепту. <int:id> означає, що Django очікує ціле число 
    # і передасть його у view як змінну під назвою id
    path('<int:id>/', views.recipe_detail, name='recipe_detail'),
]