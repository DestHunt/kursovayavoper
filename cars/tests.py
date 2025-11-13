from django.test import TestCase

# Create your tests here.

# cars/tests.py
from django.test import TestCase
from django.urls import reverse
from .models import Brand, ModelCar, Car

class CarFilterTest(TestCase):
    def setUp(self):
        bmw = Brand.objects.create(name="BMW")
        audi = Brand.objects.create(name="Audi")

        model_bmw = ModelCar.objects.create(name="X5", brand=bmw)
        model_audi = ModelCar.objects.create(name="A6", brand=audi)

        Car.objects.create(model=model_bmw, year=2021, price=3500000)
        Car.objects.create(model=model_audi, year=2020, price=3000000)

    def test_filter_by_brand(self):
        """Проверка, что фильтр по бренду показывает только нужные автомобили"""
        url = reverse("car_list")
        response = self.client.get(url, {"brand": "BMW"})

        # Проверяем, что BMW X5 есть на странице
        self.assertContains(response, "BMW X5")
        # Проверяем, что Audi A6 нет среди карточек
        self.assertNotIn("A6", response.content.decode())
