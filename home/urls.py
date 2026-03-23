from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='home.index'),
    path('heretics', views.heretics, name='home.heretics'),
    path('grifters', views.grifters, name='home.grifters'),
    path('punks', views.punks, name='home.punks'),
    path('nerds', views.nerds, name='home.nerds'),
    path('pedos', views.pedos, name='home.pedos'),
    path('fascists', views.fascists, name='home.fascists'),
    path('moneychangers', views.moneychangers, name='home.moneychangers'),
]