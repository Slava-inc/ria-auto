from dataclasses import dataclass
from typing import Optional

@dataclass
class Car:
    """Модель автомобиля"""
    brand: str
    model: str
    year: str
    price: str
    mileage: Optional[str]
    engine: Optional[str]
    transmission: Optional[str]
    drive: Optional[str]
    color: Optional[str]
    vin: Optional[str]
    seller_phone: Optional[str]
    url: Optional[str]
    location: Optional[str]
    
    def to_dict(self):
        return {
            'Марка': self.brand,
            'Модель': self.model,
            'Год': self.year,
            'Цена': self.price,
            'Пробег': self.mileage or 'N/A',
            'Двигатель': self.engine or 'N/A',
            'КПП': self.transmission or 'N/A',
            'Привод': self.drive or 'N/A',
            'Цвет': self.color or 'N/A',
            'VIN': self.vin or 'N/A',
            'Номер продавца': self.seller_phone or 'N/A',
            'Местоположение': self.location or 'N/A',
            'URL': self.url or 'N/A'
        }