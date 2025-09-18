import requests
from bs4 import BeautifulSoup
from config.settings import CATEGORY_URLS, CAR_CATEGORIES
from parser.utils import make_request

def get_available_categories():
    """Получение списка доступных категорий"""
    return CAR_CATEGORIES

def get_category_url(category_key):
    """Получение URL для категории"""
    return CATEGORY_URLS.get(category_key, CATEGORY_URLS['all'])

def validate_category_url(url):
    """Проверка доступности URL категории"""
    try:
        response = make_request(url)
        if response and response.status_code == 200:
            return True
        return False
    except:
        return False

def discover_categories():
    """Автоматическое обнаружение категорий (если нужно)"""
    # В данном случае мы используем предопределенные категории
    # Но можно реализовать автоматическое обнаружение
    return CATEGORY_URLS