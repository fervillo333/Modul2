import os
from pathlib import Path
import environ  # Імпортуємо встановлену бібліотеку

# Визначення базової директорії проєкту (Path(__file__).resolve().parent.parent)
BASE_DIR = Path(__file__).resolve().parent.parent

# Ініціалізуємо environ
env = environ.Env(
    # Тут можна вказати значення за замовчуванням та їхні типи даних
    DEBUG=(bool, False)
)

# Вказуємо шлях до файлу .env і зчитуємо його
# (Файл .env має лежати в тій самій папці, що й manage.py)
environ.Env.read_env(os.path.join(BASE_DIR, '.env'))
SECRET_KEY = env('SECRET_KEY')

# Замість DEBUG = True пишемо:
DEBUG = env('DEBUG')

# Список дозволених хостів зчитуємо як список (розділений комами в .env)
# Якщо в .env нічого немає, за замовчуванням залишаємо localhost
ALLOWED_HOSTS = env.list('ALLOWED_HOSTS', default=['127.0.0.1', 'localhost'])
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Ваш додаток:
    'recipe', 
]
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
STATIC_URL = 'static/'

# Папка, куди Django збиратиме статику під час команди python manage.py collectstatic
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Додаткові папки зі статикою, якщо вони є
STATICFILES_DIRS = [
    # BASE_DIR / "static",
]