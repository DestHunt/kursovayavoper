# cars/admin.py
from django.contrib import admin
from .models import Brand, ModelCar, Car

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(ModelCar)
class ModelCarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'name', 'generation', 'year_start', 'year_end')
    list_filter = ('brand',)

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('model', 'year', 'price', 'engine_power', 'gearbox', 'drive')
    list_filter = ('model__brand', 'year', 'engine_type', 'gearbox', 'drive')
    search_fields = ('model__name', 'model__brand__name')

from django.contrib import admin
from .models import Brand, ModelCar, Car, Profile

