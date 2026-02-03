from django.db import models
from django.contrib.auth.models import User

class Destination(models.Model):
    """Travel Destination Model"""
    name = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.CharField(max_length=50)
    best_season = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    highlights = models.TextField(help_text="Comma-separated list of highlights")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-created_at']


class Vehicle(models.Model):
    """Vehicle Model"""
    VEHICLE_TYPES = [
        ('jeep', 'Jeep'),
        ('van', 'Van'),
        ('bus', 'Bus'),
    ]
    
    name = models.CharField(max_length=200)
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPES)
    capacity = models.IntegerField()
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['vehicle_type']


class Booking(models.Model):
    """Booking Model"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    destination = models.ForeignKey(Destination, on_delete=models.SET_NULL, null=True)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL, null=True, blank=True)
    
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    
    travelers = models.IntegerField(default=1)
    check_in_date = models.DateField()
    special_requests = models.TextField(blank=True)
    
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Booking by {self.name} - {self.destination}"
    
    class Meta:
        ordering = ['-created_at']


class Wishlist(models.Model):
    """User Wishlist/Favorites Model"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlist')
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('user', 'destination')
        ordering = ['-added_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.destination.name}"
