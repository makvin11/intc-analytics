from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='dashboard/itk_app.html'), name='login'),
    path('api/overview/', views.api_overview, name='api_overview'),
    path('api/positive/', views.api_positive, name='api_positive'),
    path('api/negative/', views.api_negative, name='api_negative'),
    path('api/compare/', views.api_compare, name='api_compare'),
    path('api/instagram/', views.api_instagram, name='api_instagram'),
]