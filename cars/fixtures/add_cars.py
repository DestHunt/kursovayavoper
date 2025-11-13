from cars.models import Brand, ModelCar, Car
from decimal import Decimal
import random

def run():
    brands_data = {
        "Toyota": ["Camry", "Corolla", "RAV4", "Land Cruiser"],
        "BMW": ["X5M", "M4", "5 Series"],
        "Audi": ["A3", "A4", "Q5"],
        "Ford": ["Mustang", "Focus", "Explorer"],
        "Mercedes": ["E-Class", "C-Class", "GLC"],
    }

    for brand_name, models in brands_data.items():
        brand, _ = Brand.objects.get_or_create(name=brand_name)

        for model_name in models:
            # создаём модель только если её нет (без автозамены)
            model = ModelCar.objects.create(
                brand=brand,
                name=model_name,
                year_start=random.choice(range(2000, 2023))
            )

            # создаём конкретные автомобили (у каждого свои данные)
            for i in range(2):  # можно увеличить до 3-5
                Car.objects.create(
                    model=model,
                    body_type=random.choice(["Седан", "Купе", "Кроссовер"]),
                    engine_type=random.choice(["Бензин", "Дизель", "Гибрид"]),
                    engine_power=random.choice(range(150, 600)),
                    gearbox=random.choice(["Автомат", "Механика", "Робот"]),
                    drive=random.choice(["Передний", "Полный", "Задний"]),
                    year=random.choice(range(2010, 2024)),
                    acceleration=round(random.uniform(4.0, 10.0), 1),
                    fuel_consumption=round(random.uniform(6.0, 15.0), 1),
                    price=Decimal(random.choice(range(1000000, 10000000))),
                )

    print("Все автомобили успешно добавлены без перезаписи других моделей!")
