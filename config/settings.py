import os
from dotenv import load_dotenv

load_dotenv(dotenv_path='env_vars')

# Основные настройки
BASE_URL = "https://riaauto.ru"
DEFAULT_CATEGORY_URL = "https://riaauto.ru/used/"

# Задержки и ограничения
REQUEST_DELAY = 1  # секунды между запросами
MAX_PAGES = 3      # максимальное количество страниц для парсинга
MAX_RETRIES = 3    # количество попыток при ошибке

# User-Agent
DEFAULT_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
    'Accept-Encoding': 'gzip, deflate',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
}

# Пути
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
LOGS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')

# Категории автомобилей
CAR_CATEGORIES = {
    'all': 'Все автомобили',
    'audi': 'Audi',
    'bmw': 'BMW',
    'mercedes': 'Mercedes-Benz',
    'toyota': 'Toyota',
    'volkswagen': 'Volkswagen',
    'nissan': 'Nissan',
    'honda': 'Honda',
    'ford': 'Ford',
    'hyundai': 'Hyundai',
    'kia': 'Kia',
    'renault': 'Renault',
    'chevrolet': 'Chevrolet',
    'mitsubishi': 'Mitsubishi',
    'mazda': 'Mazda',
    'subaru': 'Subaru',
    'opel': 'Opel',
    'skoda': 'Skoda',
    'volvo': 'Volvo',
    'peugeot': 'Peugeot'
}

# URL для категорий
CATEGORY_URLS = {
    'all': 'https://riaauto.ru/used/',
    'audi': 'https://riaauto.ru/used/audi',
    'bmw': 'https://riaauto.ru/used/bmw',
    'mercedes': 'https://riaauto.ru/used/mercedes-benz',
    'toyota': 'https://riaauto.ru/used/toyota',
    'volkswagen': 'https://riaauto.ru/used/volkswagen',
    'nissan': 'https://riaauto.ru/used/nissan',
    'honda': 'https://riaauto.ru/used/honda',
    'ford': 'https://riaauto.ru/used/ford',
    'hyundai': 'https://riaauto.ru/used/hyundai',
    'kia': 'https://riaauto.ru/used/kia',
    'renault': 'https://riaauto.ru/used/renault',
    'chevrolet': 'https://riaauto.ru/used/chevrolet',
    'mitsubishi': 'https://riaauto.ru/used/mitsubishi',
    'mazda': 'https://riaauto.ru/used/mazda',
    'subaru': 'https://riaauto.ru/used/subaru',
    'opel': 'https://riaauto.ru/used/opel',
    'skoda': 'https://riaauto.ru/used/skoda',
    'volvo': 'https://riaauto.ru/used/volvo',
    'peugeot': 'https://riaauto.ru/used/peugeot'
}