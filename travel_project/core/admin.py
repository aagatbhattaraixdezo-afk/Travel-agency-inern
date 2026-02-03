from django.contrib import admin
from .models import Destination, Vehicle, Booking, Wishlist

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['name', 'vehicle_type', 'capacity', 'price_per_day']
    list_filter = ['vehicle_type']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'destination', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'email']

@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ['user', 'destination', 'added_at']
    list_filter = ['added_at']
