import time
import random
import logging
import requests
from fake_useragent import UserAgent
from config.settings import REQUEST_DELAY, DEFAULT_HEADERS

def setup_logging():
    """Настройка логирования"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('logs/parser.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

def get_random_delay(min_delay: float = 0.5, max_delay: float = 2.0) -> float:
    """Генерация случайной задержки"""
    return random.uniform(min_delay, max_delay)

def make_request(url: str, headers: dict = None) -> requests.Response:
    """Выполнение HTTP-запроса с обработкой ошибок"""
    if headers is None:
        headers = DEFAULT_HEADERS.copy()
    
    try:
        # Добавляем случайную задержку
        time.sleep(REQUEST_DELAY + get_random_delay())
        
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        return response
    except requests.RequestException as e:
        logging.error(f"Ошибка при запросе {url}: {e}")
        raise

def get_random_user_agent() -> str:
    """Получение случайного User-Agent"""
    try:
        ua = UserAgent()
        return ua.random
    except:
        return DEFAULT_HEADERS['User-Agent']