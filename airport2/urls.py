from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    
    path('flights/', views.flight_list, name='flight_list'),
    path('flights/add/', views.flight_create, name='flight_create'),
    path('flights/<int:pk>/edit/', views.flight_edit, name='flight_edit'),
    path('flights/<int:pk>/delete/', views.flight_delete, name='flight_delete'),
    
    path('checkin/', views.checkin_create, name='checkin_create'),
    path('checkins/', views.checkin_list, name='checkin_list'),
    path('flights/<int:flight_id>/passengers/', views.passenger_list_per_flight, name='flight_passenger_list'),
    path('flights/upcoming/', views.upcoming_flights, name='upcoming_flights'),
    
    path('passengers/', views.passenger_list, name='passenger_list'),
    path('passengers/add/', views.passenger_add, name='passenger_add'),
    path('passengers/edit/<int:pk>/', views.passenger_edit, name='passenger_edit'),
    path('passengers/delete/<int:pk>/', views.passenger_delete, name='passenger_delete'),
]
