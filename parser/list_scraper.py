import logging
from typing import List, Optional
from bs4 import BeautifulSoup
from parser.scraper import RiaAutoDetailScraper
from parser.utils import make_request, get_random_user_agent
from config.settings import MAX_PAGES, DEFAULT_HEADERS
from parser.models import Car

logger = logging.getLogger(__name__)

class RiaAutoListScraper:
    """Парсер для списка объявлений (главная страница категории)"""
    
    def __init__(self):
        self.detail_scraper = RiaAutoDetailScraper()
    
    def get_page_content(self, url: str) -> Optional[BeautifulSoup]:
        """Получение содержимого страницы списка"""
        headers = DEFAULT_HEADERS.copy()
        headers['User-Agent'] = get_random_user_agent()
        
        try:
            response = make_request(url, headers)
            return BeautifulSoup(response.text, 'html.parser')
        except Exception as e:
            logger.error(f"Ошибка при получении страницы списка {url}: {e}")
            return None
    
    def get_listing_urls(self, soup: BeautifulSoup) -> List[str]:
        """Получение URL всех объявлений на странице списка"""
        urls = []
        
        # Ищем контейнер с карточками автомобилей
        car_list = soup.select_one('div.front_car_items')
        if not car_list:
            logger.warning("Контейнер с карточками автомобилей не найден")
            return urls
        
        # Ищем все ссылки на автомобили внутри этого контейнера
        listing_links = car_list.select('a.fclr_column.shadowed')
        if not listing_links:
            logger.warning("Ссылки на автомобили не найдены")
            return urls
        
        logger.info(f"Найдено {len(listing_links)} потенциальных ссылок на объявления")
        
        for link in listing_links:
            href = link.get('href')
            if href and href.startswith('/used/'):
                full_url = f"https://riaauto.ru{href}"
                if full_url not in urls:
                    urls.append(full_url)
                    logger.debug(f"Добавлена ссылка: {full_url}")
        
        logger.info(f"Из них выделено {len(urls)} уникальных ссылок на объявления")
        return urls
    
    def scrape_list_page(self, url: str) -> List[str]:
        """Парсинг одной страницы списка и получение URL деталей"""
        logger.info(f"Парсинг страницы списка: {url}")
        
        soup = self.get_page_content(url)
        if not soup:
            return []
        
        return self.get_listing_urls(soup)
    
    # В parser/list_scraper.py в методе scrape_category
    def scrape_category(self, category_url: str) -> List[Car]:
        """Основной метод парсинга категории"""
        logger.info(f"Начинаем парсинг категории: {category_url}")
        print(f"DEBUG: Начинаем парсинг категории: {category_url}")  # Добавлено для отладки
        
        all_cars = []
        page_urls = self.get_pagination_urls(category_url)
        print(f"DEBUG: Полученные URL страниц: {page_urls}")  # Добавлено для отладки
        
        for i, url in enumerate(page_urls, 1):
            logger.info(f"Парсинг страницы {i}/{len(page_urls)}: {url}")
            print(f"DEBUG: Парсинг страницы {i}/{len(page_urls)}: {url}")  # Добавлено для отладки
            
            listing_urls = self.scrape_list_page(url)
            logger.info(f"Найдено {len(listing_urls)} объявлений на странице")
            print(f"DEBUG: Найдено {len(listing_urls)} объявлений на странице")  # Добавлено для отладки
            
            for j, car_url in enumerate(listing_urls, 1):
                logger.debug(f"Парсинг объявления {j}/{len(listing_urls)}: {car_url}")
                print(f"DEBUG: Парсинг объявления {j}/{len(listing_urls)}: {car_url}")  # Добавлено для отладки
                car = self.detail_scraper.scrape_car_detail(car_url)
                if car:
                    all_cars.append(car)
                else:
                    logger.warning(f"Не удалось спарсить объявление: {car_url}")
                    print(f"DEBUG: Не удалось спарсить объявление: {car_url}")  # Добавлено для отладки
        
        logger.info(f"Всего собрано автомобилей: {len(all_cars)}")
        print(f"DEBUG: Всего собрано автомобилей: {len(all_cars)}")  # Добавлено для отладки
        return all_cars
    
    def scrape_car_detail(self, url: str) -> Optional[Car]:
        """Основной метод парсинга одной страницы деталей"""
        logger.info(f"Парсинг страницы деталей: {url}")
        
        soup = self.get_page_content(url)
        if not soup:
            return None
        
        return self.parse_car_detail(soup)

    def get_pagination_urls(self, base_url: str) -> List[str]:
        """Получение URL всех страниц пагинации"""
        urls = [base_url] # Начинаем с первой страницы
        
        # Получаем содержимое первой страницы для анализа пагинации
        soup = self.get_page_content(base_url)
        if not soup:
            logger.warning(f"Не удалось получить содержимое первой страницы {base_url} для определения пагинации")
            return urls
            
        # Ищем контейнер пагинации
        nav_line = soup.select_one('div.navLine')
        if not nav_line:
            logger.info("Элемент пагинации не найден, будет обработана только первая страница")
            return urls
            
        # Ищем все ссылки на страницы
        page_links = nav_line.select('a.navBtn')
        if not page_links:
            logger.info("Ссылки на страницы не найдены, будет обработана только первая страница")
            return urls
            
        # Определяем максимальную страницу
        max_page_num = 1
        for link in page_links:
            text = link.get_text(strip=True)
            try:
                page_num = int(text)
                if page_num > max_page_num:
                    max_page_num = page_num
            except ValueError:
                continue
                
        # Ограничиваем максимальное количество страниц
        final_max_page = min(max_page_num, MAX_PAGES)
        logger.info(f"Будет обработано до {final_max_page} страниц")
        
        # Генерируем URL для каждой страницы
        # Формат URL: /used/?page=N
        base_part = base_url.split('?')[0] # Убираем существующие параметры
        for i in range(2, final_max_page + 1):
            urls.append(f"{base_part}?page={i}")
            
        logger.debug(f"Сгенерированные URL страниц: {urls}")
        return urls