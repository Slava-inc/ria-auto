import pandas as pd
import logging
from typing import List
from parser.models import Car

logger = logging.getLogger(__name__)

def save_to_excel(cars: List[Car], filename: str) -> bool:
    """Сохранение данных в Excel файл"""
    try:
        # Преобразуем автомобили в словари
        data = [car.to_dict() for car in cars]
        
        # Создаем DataFrame
        df = pd.DataFrame(data)
        
        # Сохраняем в Excel
        df.to_excel(filename, index=False, engine='openpyxl')
        
        logger.info(f"Данные успешно сохранены в {filename}")
        logger.info(f"Количество записей: {len(data)}")
        
        return True
        
    except Exception as e:
        logger.error(f"Ошибка при сохранении в Excel: {e}")
        return False

def save_to_csv(cars: List[Car], filename: str) -> bool:
    """Сохранение данных в CSV файл (альтернатива)"""
    try:
        data = [car.to_dict() for car in cars]
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        logger.info(f"Данные успешно сохранены в {filename}")
        return True
    except Exception as e:
        logger.error(f"Ошибка при сохранении в CSV: {e}")
        return False