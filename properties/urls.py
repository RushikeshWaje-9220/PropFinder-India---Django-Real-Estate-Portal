from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('properties/', views.property_list, name='property_list'),
    path('properties/<int:pk>/', views.property_detail, name='property_detail'),
    path('properties/create/', views.property_create, name='property_create'),
    path('properties/<int:pk>/edit/', views.property_edit, name='property_edit'),
    path('properties/<int:pk>/delete/', views.property_delete, name='property_delete'),
    path('properties/<int:pk>/save/', views.save_property, name='save_property'),
    path('properties/<int:pk>/review/', views.add_review, name='add_review'),
    path('saved/', views.saved_properties, name='saved_properties'),
    path('my-properties/', views.my_properties, name='my_properties'),
    path('price-predictor/', views.price_predictor, name='price_predictor'),
    path('investment-calculator/', views.investment_calculator, name='investment_calculator'),
    path('neighbourhood/', views.neighbourhood_analytics, name='neighbourhood_analytics'),
]
