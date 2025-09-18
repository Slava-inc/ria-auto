import logging
import re
from typing import List, Optional
from bs4 import BeautifulSoup
from parser.models import Car
from parser.utils import make_request, get_random_user_agent
from config.settings import DEFAULT_HEADERS
import requests

logger = logging.getLogger(__name__)

class RiaAutoDetailScraper:
    """Парсер для страницы деталей автомобиля"""
    
    def __init__(self):
        self.base_headers = DEFAULT_HEADERS.copy()
        self.session = requests.Session()
    
    def get_page_content(self, url: str) -> Optional[BeautifulSoup]:
        """Получение содержимого страницы"""
        headers = self.base_headers.copy()
        headers['User-Agent'] = get_random_user_agent()
        
        try:
            response = make_request(url, headers)
            return BeautifulSoup(response.text, 'html.parser')
        except Exception as e:
            logger.error(f"Ошибка при получении страницы {url}: {e}")
            return None
    
    def parse_car_detail(self, url: str) -> Optional[Car]:
        """Парсинг детальной страницы автомобиля"""
        logger.info(f"Парсинг страницы деталей: {url}")

        soup = self.get_page_content(url)
        if not soup:
            return None

        try:
            # --- Извлечение данных из заголовка ---
            title_elem = soup.select_one('h1.h_title')
            if not title_elem:
                logger.warning(f"Заголовок (h1.h_title) не найден на странице {url}")
                # Попробуем найти h1 без класса
                title_elem = soup.select_one('h1')
                if not title_elem:
                    return None
                logger.debug(f"Используем h1 без класса: {title_elem.get_text(strip=True)}")

            title_text = title_elem.get_text(strip=True)
            logger.debug(f"Заголовок: {title_text}")

            # Марка и модель: Первые два слова до года
            title_parts = title_text.split(' ')
            brand = title_parts[0] if len(title_parts) > 0 else 'N/A'
            model = title_parts[1] if len(title_parts) > 1 else 'N/A'

            # Год: Ищем 4-значное число после "г."
            year_match = re.search(r'(\d{4})\s*г\.', title_text)
            year = year_match.group(1) if year_match else 'N/A'

            # Пробег: Ищем число с "км"
            mileage_match = re.search(r'(\d[\d\s]*)\s*км', title_text)
            mileage = mileage_match.group(1).replace(' ', '') if mileage_match else 'N/A'

            # Цена (основная)
            price_elem = soup.find(string=re.compile(r'\d[\d\s]*\s*₽'))
            price_text = price_elem.strip() if price_elem else 'N/A'
            price_clean = re.sub(r'[^\d]', '', price_text.split('₽')[0]) if '₽' in price_text else re.sub(r'[^\d]', '', price_text)
            price = f"{price_clean} ₽" if price_clean else 'N/A'

            # --- Извлечение данных из блоков ---
            # Пробег (повторно, более точно)
            mileage_label = soup.find(string="Пробег:")
            if mileage_label and mileage_label.parent:
                mileage_detail_elem = mileage_label.parent.find_next_sibling()
                if mileage_detail_elem:
                    mileage_detail_text = mileage_detail_elem.get_text(strip=True)
                    mileage_match_detail = re.search(r'(\d[\d\s]*)\s*км', mileage_detail_text)
                    mileage = mileage_match_detail.group(1).replace(' ', '') if mileage_match_detail else mileage

            # Год (повторно)
            year_label = soup.find(string="Год выпуска:")
            if year_label and year_label.parent:
                year_detail_elem = year_label.parent.find_next_sibling()
                if year_detail_elem:
                    year_detail_text = year_detail_elem.get_text(strip=True)
                    year_match_detail = re.search(r'\d{4}', year_detail_text)
                    year = year_match_detail.group(0) if year_match_detail else year

            # Двигатель
            engine = 'N/A'
            engine_label = soup.find(string="Двигатель:")
            if engine_label and engine_label.parent:
                engine_elem = engine_label.parent.find_next_sibling()
                engine = engine_elem.get_text(strip=True) if engine_elem else 'N/A'

            # Цвет
            color = 'N/A'
            color_label = soup.find(string="Цвет:")
            if color_label and color_label.parent:
                color_elem = color_label.parent.find_next_sibling()
                color = color_elem.get_text(strip=True) if color_elem else 'N/A'

            # Коробка передач (КПП)
            transmission = 'N/A'
            trans_label = soup.find(string="Коробка")
            if trans_label and trans_label.parent:
                trans_elem = trans_label.parent.find_next_sibling()
                transmission = trans_elem.get_text(strip=True) if trans_elem else 'N/A'

            # Привод
            drive = 'N/A'
            drive_label = soup.find(string="Привод")
            if drive_label and drive_label.parent:
                drive_elem = drive_label.parent.find_next_sibling()
                drive = drive_elem.get_text(strip=True) if drive_elem else 'N/A'

            car = Car(
                brand=brand,
                model=model,
                year=year,
                price=price,
                mileage=mileage,
                engine=engine,
                transmission=transmission,
                drive=drive,
                color=color,
                vin=None,
                seller_phone=None,
                url=url,
                location=None
            )

            logger.info(f"Успешно спаршены данные для {brand} {model} ({year})")
            return car

        except Exception as e:
            logger.error(f"Ошибка при парсинге деталей автомобиля на {url}: {e}", exc_info=True)
            return None
    
    def scrape_car_detail(self, url: str) -> Optional[Car]:
        """Основной метод парсинга одной страницы деталей"""
        logger.info(f"Парсинг страницы деталей: {url}")
        
        car = self.parse_car_detail(url)
        if car:
            logger.info(f"Парсинг завершен успешно для: {url}")
        else:
            logger.warning(f"Не удалось спарсить данные с: {url}")
        return car