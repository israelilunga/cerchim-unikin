from django.urls import path
from . import views

app_name = 'posts_app'

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('creer/', views.post_create, name='post_create'),
]