"""
Sample test file for TravelHub models
"""
from django.test import TestCase
from django.contrib.auth.models import User
from core.models import Destination, Vehicle, Booking, Wishlist


class DestinationTestCase(TestCase):
    def setUp(self):
        self.destination = Destination.objects.create(
            name="Test Destination",
            description="Test Description",
            duration="3 days",
            best_season="March to November",
            price=25000,
            highlights="Test1, Test2, Test3"
        )

    def test_destination_creation(self):
        self.assertEqual(self.destination.name, "Test Destination")
        self.assertEqual(self.destination.price, 25000)

    def test_destination_string(self):
        self.assertEqual(str(self.destination), "Test Destination")


class VehicleTestCase(TestCase):
    def setUp(self):
        self.vehicle = Vehicle.objects.create(
            name="Test Jeep",
            vehicle_type="jeep",
            capacity=4,
            price_per_day=5000,
            description="Test vehicle"
        )

    def test_vehicle_creation(self):
        self.assertEqual(self.vehicle.name, "Test Jeep")
        self.assertEqual(self.vehicle.capacity, 4)


class BookingTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@test.com'
        )
        self.destination = Destination.objects.create(
            name="Test Destination",
            description="Test",
            duration="3 days",
            best_season="March",
            price=25000,
            highlights="Test"
        )
        self.booking = Booking.objects.create(
            user=self.user,
            destination=self.destination,
            name="Test User",
            email="test@test.com",
            phone="9841234567",
            travelers=2,
            check_in_date="2025-02-15",
            total_price=25000,
            status='pending'
        )

    def test_booking_creation(self):
        self.assertEqual(self.booking.travelers, 2)
        self.assertEqual(self.booking.status, 'pending')
        self.assertEqual(self.booking.user.username, 'testuser')

    def test_booking_string(self):
        self.assertIn("Test Destination", str(self.booking))
