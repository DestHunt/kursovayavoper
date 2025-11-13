# cars/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Car, Brand, ModelCar
from django.db.models import Q
from django.contrib.auth.decorators import login_required

def car_list(request):
    """
    Главная страница с каталогом, поиском и фильтрами.
    Принимает GET-параметры:
      q - текстовый поиск по модели/марке
      brand - имя бренда
      model - имя модели
      year_min, year_max - годовые границы
      engine_type, gearbox, drive - фильтры
      price_min, price_max - бюджет
    """
    qs = Car.objects.select_related('model__brand').all()

    # текстовый поиск
    q = request.GET.get('q', '').strip()
    if q:
        qs = qs.filter(
            Q(model__name__icontains=q) |
            Q(model__brand__name__icontains=q)
        )

    # фильтры точного соответствия
    brand = request.GET.get('brand')
    if brand:
        qs = qs.filter(model__brand__name=brand)

    model_name = request.GET.get('model')
    if model_name:
        qs = qs.filter(model__name=model_name)

    engine_type = request.GET.get('engine_type')
    if engine_type:
        qs = qs.filter(engine_type__iexact=engine_type)

    gearbox = request.GET.get('gearbox')
    if gearbox:
        qs = qs.filter(gearbox__iexact=gearbox)

    drive = request.GET.get('drive')
    if drive:
        qs = qs.filter(drive__iexact=drive)

    # год
    year_min = request.GET.get('year_min')
    year_max = request.GET.get('year_max')
    if year_min:
        try:
            qs = qs.filter(year__gte=int(year_min))
        except ValueError:
            pass
    if year_max:
        try:
            qs = qs.filter(year__lte=int(year_max))
        except ValueError:
            pass

    # цена
    price_min = request.GET.get('price_min')
    price_max = request.GET.get('price_max')
    if price_min:
        try:
            qs = qs.filter(price__gte=float(price_min))
        except ValueError:
            pass
    if price_max:
        try:
            qs = qs.filter(price__lte=float(price_max))
        except ValueError:
            pass

    # сортировка (по умолчанию по новизне)
    order = request.GET.get('order', '-year')
    qs = qs.order_by(order)

    # Передадим список брендов и моделей для выпадающих списков
    brands = Brand.objects.order_by('name').values_list('name', flat=True).distinct()
    models = []
    if brand:
        models = ModelCar.objects.filter(brand__name=brand).order_by('name').values_list('name', flat=True).distinct()

    context = {
        'cars': qs,
        'brands': brands,
        'models': models,
        'request': request,
    }
    return render(request, 'cars/car_list.html', context)

def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    is_fav = False
    if request.user.is_authenticated:
        is_fav = request.user.favorite_cars.filter(car=car).exists() if hasattr(request.user, 'favorite_cars') else False
    return render(request, 'cars/car_detail.html', {'car': car, 'is_fav': is_fav})

def compare(request):
    """
    Сравнение: принимает GET-параметр ids (несколько id: ?ids=1&ids=2)
    Ограничим до 4 авто.
    """
    ids = request.GET.getlist('ids')
    if not ids:
        return redirect('car_list')
    ids = ids[:4]  # максимум 4
    cars = Car.objects.filter(id__in=ids).select_related('model__brand')
    # Хотим сохранить порядок как в ids:
    cars_sorted = sorted(cars, key=lambda c: ids.index(str(c.id)))
    return render(request, 'cars/compare.html', {'cars': cars_sorted})

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Car

# ---------- Избранное ----------
from .models import Profile

@login_required
def favorites_list(request):
    """Список избранных машин пользователя"""
    profile, created = Profile.objects.get_or_create(user=request.user)
    favorites = profile.favorites.all()
    return render(request, 'cars/favorites_list.html', {'favorites': favorites})


@login_required
def add_to_favorites(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    request.user.profile.favorites.add(car)
    return redirect('favorites_list')

@login_required
def remove_from_favorites(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    request.user.profile.favorites.remove(car)
    return redirect('favorites_list')

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def signup(request):
    """Регистрация нового пользователя"""
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('car_list')  # после регистрации — на главную
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django import forms

# --- Красивая русская форма регистрации ---
class RussianUserCreationForm(UserCreationForm):
    username = forms.CharField(label="Имя пользователя")
    password1 = forms.CharField(label="Пароль", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Подтверждение пароля", widget=forms.PasswordInput)

    class Meta(UserCreationForm.Meta):
        fields = ("username",)

# --- Представление регистрации ---
def signup(request):
    """Регистрация нового пользователя (на русском)"""
    if request.method == "POST":
        form = RussianUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('car_list')
    else:
        form = RussianUserCreationForm()
    return render(request, "registration/signup.html", {"form": form})

from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login

def login_view(request):
    """Авторизация пользователя"""
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('car_list')
    else:
        form = AuthenticationForm()
    return render(request, "registration/login.html", {"form": form})

