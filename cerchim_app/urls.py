from django.urls import path
from . import views
from users_app import views as users_views # Importe les vues des utilisateurs

app_name = 'cerchim_app'

urlpatterns = [
    path('welcome/', views.home_gate, name='welcome'),
    path('register/', users_views.register, name='register'), 
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]

