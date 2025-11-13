from django.db import models
from django.contrib.auth.models import User

# -----------------------------
# Модель марки автомобиля
# -----------------------------
class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


# -----------------------------
# Модель конкретной модели (Camry, 3 Series, и т.д.)
# -----------------------------
class ModelCar(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='models')
    name = models.CharField(max_length=100)  # например, "Camry"
    generation = models.CharField(max_length=100, blank=True)  # поколение/платформа
    year_start = models.PositiveIntegerField(blank=True, null=True)
    year_end = models.PositiveIntegerField(blank=True, null=True)

    class Meta:
        unique_together = ('brand', 'name', 'generation')
        ordering = ['brand__name', 'name', 'generation']

    def __str__(self):
        if self.generation:
            return f"{self.brand.name} {self.name} ({self.generation})"
        return f"{self.brand.name} {self.name}"


# -----------------------------
# Модель конкретного автомобиля
# -----------------------------
class Car(models.Model):
    model = models.ForeignKey(ModelCar, on_delete=models.CASCADE, related_name='cars')
    body_type = models.CharField(max_length=50, verbose_name="Тип кузова")
    engine_type = models.CharField(max_length=50, verbose_name="Тип двигателя")
    engine_power = models.PositiveIntegerField(verbose_name="Мощность (л.с.)", null=True, blank=True)
    gearbox = models.CharField(max_length=50, verbose_name="Коробка передач")
    drive = models.CharField(max_length=50, verbose_name="Привод", null=True, blank=True)
    year = models.PositiveIntegerField(verbose_name="Год выпуска", default=2020)
    acceleration = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True, verbose_name="Разгон до 100 км/ч")
    fuel_consumption = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True, verbose_name="Расход топлива")
    price = models.DecimalField(max_digits=12, decimal_places=2)
    image = models.ImageField(upload_to='cars/', blank=True, null=True)
    mileage = models.PositiveIntegerField(null=True, blank=True)
    color = models.CharField(max_length=50, blank=True)

    class Meta:
        ordering = ['-year', 'model__brand__name', 'model__name']

    def __str__(self):
        return f"{self.model.brand.name} {self.model.name} ({self.year})"


# -----------------------------
# Модель профиля пользователя с избранным
# -----------------------------
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    favorites = models.ManyToManyField('Car', blank=True, related_name='favorited_by')

    def __str__(self):
        return self.user.username

from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Автоматически создаёт профиль при создании нового пользователя"""
    if created:
        Profile.objects.create(user=instance)


