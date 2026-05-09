from django import views
from django.urls import path
from . import views 

urlpatterns = [
    
    path('get_all_players/', views.get_all_players, name='get_all_players'),
    path('insert_one_player/', views.insert_one_player, name='insert_player'),
    path('insert_team/', views.insert_team, name='insert_team'),
    path('get_players_by_team/<str:t_name>/', views.get_players_by_team, name='get_players_by_team'),
    path('get_players_by_specialization/', views.get_players_by_specialization, name='get_players_by_specialization'),


    path('update_player/<str:p_id>/', views.update_player, name='update_player'),
    path('delete_player/<str:p_id>/', views.delete_player, name='delete_player'),
]
    
