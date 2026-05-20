from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Recipe
from datetime import datetime

class RecipeViewsTestCase(TestCase):
    
    def setUp(self):
        """
        Метод setUp запускається АВТОМАТИЧНО перед кожним окремим тестом.
        Django створює для цього чисту тимчасову базу даних у пам'яті.
        """
        # 1. Створюємо правильний рецепт за 2023 рік
        self.recipe_2023 = Recipe.objects.create(
            title="Борщ 2023",
            description="Справжній український борщ",
            created_at=datetime(2023, 7, 10, tzinfo=timezone.utc)
        )
        
        # 2. Створюємо рецепт за інший рік (2025), щоб перевірити фільтрацію
        self.recipe_2025 = Recipe.objects.create(
            title="Суп 2025",
            description="Майбутній суп",
            created_at=datetime(2025, 1, 1, tzinfo=timezone.utc)
        )

    def test_main_view_status_and_template(self):
        """1. Тест: перевірка статусу відповіді та шаблону для main view"""
        # reverse('main') автоматично знаходить URL-шлях за іменем маршруту
        response = self.client.get(reverse('main'))
        
        # Перевіряємо, що сервер відповів успішно (код 200)
        self.assertEqual(response.status_code, 200)
        # Перевіряємо, чи використався правильний файл шаблону
        self.assertTemplateUsed(response, 'recipe/main.html')

    def test_main_view_context_filtering(self):
        """2. Тест: перевірка, що відображаються ЛИШЕ рецепти за 2023 рік"""
        response = self.client.get(reverse('main'))
        
        # Перевіряємо, що рецепт 2023 року є у списку, який view передала в шаблон
        self.assertIn(self.recipe_2023, response.context['recipes'])
        # Перевіряємо, що рецепта 2025 року там НЕМАЄ
        self.assertNotIn(self.recipe_2025, response.context['recipes'])

    def test_recipe_detail_view_success(self):
        """3. Тест: успішне відображення детальної сторінки рецепту"""
        # Передаємо в reverse ім'я маршруту та аргумент id
        response = self.client.get(reverse('recipe_detail', kwargs={'id': self.recipe_2023.id}))
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'recipe/recipe_detail.html')
        # Перевіряємо, що в шаблон передався саме той рецепт, який ми запитували
        self.assertEqual(response.context['recipe'], self.recipe_2023)

    def test_recipe_detail_view_404(self):
        """4. Тест: повернення помилки 404, якщо рецепта не існує"""
        non_existing_id = 99999
        response = self.client.get(reverse('recipe_detail', kwargs={'id': non_existing_id}))
        
        # Перевіряємо, що код відповіді саме 404 (а не 500 помилка сервера)
        self.assertEqual(response.status_code, 404)