from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views # Не забудь импорт!

urlpatterns = [
    path('admin/', admin.site.urls),
    # Путь для выхода (logout) ОБЯЗАТЕЛЬНО с именем name='logout'
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # Подключаем твое приложение dashboard
    path('', include('dashboard.urls')), 
]