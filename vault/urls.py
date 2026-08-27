from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('watchlist/add/<int:mal_id>/', views.add_to_watchlist, name='add_to_watchlist'),
    path('watchlist/', views.my_watchlist, name='my_watchlist'),
    path('watchlist/remove/<int:entry_id>/', views.remove_from_watchlist, name='remove_from_watchlist'),
]