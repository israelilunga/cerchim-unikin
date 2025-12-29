from django.urls import path
from django.contrib.auth import views as auth_views
from django.views.generic import RedirectView 
from . import views

app_name = 'users_app'

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='users_app:login', permanent=False)),
    path('membres/', views.membre_list, name='membre_list'),
    path('dirigeants/', views.leaders_list, name='leaders_list'),
    
    # Authentification
    path('login/', auth_views.LoginView.as_view(template_name='users_app/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('register/', views.register, name='register'),
    
    # Profil et Dashboard
    path('profil/', views.profil_view, name='profil'),
    path('cartes/telecharger/', views.telecharger_carte, name='telecharger_carte'),
    path('dashboard/', views.dashboard_stats, name='dashboard_stats'),
]