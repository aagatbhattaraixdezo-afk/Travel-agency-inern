from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Main pages
    path('', views.home, name='home'),
    path('destinations/', views.destinations, name='destinations'),
    path('vehicles/', views.vehicles, name='vehicles'),
    path('booking/', views.booking, name='booking'),
    path('booking-history/', views.booking_history, name='booking_history'),
    path('contact/', views.contact, name='contact'),
    
    # Wishlist
    path('wishlist/', views.wishlist, name='wishlist'),
    path('wishlist/toggle/<int:destination_id>/', views.toggle_wishlist, name='toggle_wishlist'),
]
