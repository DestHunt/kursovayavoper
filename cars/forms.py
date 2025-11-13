from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    username = forms.CharField(label='Имя пользователя', help_text='Обязательно. Только буквы, цифры и символы @/./+/-/_.')
    password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput, help_text='Минимум 8 символов, не слишком простой.')
    password2 = forms.CharField(label='Подтверждение пароля', widget=forms.PasswordInput, help_text='Введите пароль ещё раз.')

    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')
