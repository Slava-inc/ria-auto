#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import argparse
import inquirer
from parser.list_scraper import RiaAutoListScraper
from exporter.to_excel import save_to_excel
from parser.utils import setup_logging
from config.settings import DATA_DIR
from parser.categories import get_available_categories

def choose_category_interactive():
    """Интерактивный выбор категории"""
    categories = {
        'all': 'Все автомобили',
        'audi': 'Audi',
        'bmw': 'BMW',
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
    
    questions = [
        inquirer.List('category',
                     message="Выберите категорию автомобилей для парсинга",
                     choices=[(name, key) for key, name in categories.items()])
    ]
    
    answers = inquirer.prompt(questions)
    return answers['category'] if answers else 'all'

def main():
    # Настройка логирования
    logger = setup_logging()
    
    # Создание директорий если их нет
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs('logs', exist_ok=True)
    
    # Парсинг аргументов командной строки
    parser = argparse.ArgumentParser(description='Парсер автомобилей с riaauto.ru')
    parser.add_argument('--category', type=str, 
                       help='Категория автомобилей (audi, bmw, toyota и т.д.)')
    parser.add_argument('--url', type=str, 
                       help='Прямой URL категории для парсинга')
    parser.add_argument('--output', type=str, 
                       help='Путь к выходному файлу Excel')
    
    args = parser.parse_args()
    
    # Выбор категории
    if args.url:
        category_url = args.url
        category_name = "Пользовательская категория"
    elif args.category:
        category_url = f"https://riaauto.ru/used/{args.category}"
        category_name = get_available_categories().get(args.category, args.category)
    else:
        # Интерактивный выбор
        category_key = choose_category_interactive()
        category_url = f"https://riaauto.ru/used/{category_key}"
        category_name = get_available_categories().get(category_key, category_key)
    
    # Определение имени файла
    if args.output:
        output_file = args.output
    else:
        category_safe_name = category_name.replace(' ', '_').replace('-', '_').lower()
        output_file = os.path.join(DATA_DIR, f'{category_safe_name}_cars.xlsx')
    
    logger.info("Запуск парсера RiaAuto")
    logger.info(f"Категория: {category_name}")
    logger.info(f"URL: {category_url}")
    logger.info(f"Выходной файл: {output_file}")
    
    try:
        # Создание парсера списка
        list_scraper = RiaAutoListScraper()
        
        # Парсинг данных
        cars = list_scraper.scrape_category(category_url)
        
        if not cars:
            logger.warning("Не найдено автомобилей для парсинга")
            print("❌ Не найдено автомобилей для парсинга")
            sys.exit(1)
        
        # Сохранение в Excel
        success = save_to_excel(cars, output_file)
        
        if success:
            logger.info("Парсинг завершен успешно!")
            print(f"✅ Данные сохранены в файл: {output_file}")
            print(f"📊 Количество автомобилей: {len(cars)}")
        else:
            logger.error("Ошибка при сохранении данных")
            print("❌ Ошибка при сохранении данных")
            sys.exit(1)
            
    except KeyboardInterrupt:
        logger.info("Парсинг прерван пользователем")
        print("\n⚠️ Парсинг прерван пользователем")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}")
        print(f"❌ Критическая ошибка: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()