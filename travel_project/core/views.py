from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Destination, Vehicle, Booking, Wishlist

# Authentication Views
def register(request):
    """User Registration"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        if password != password_confirm:
            messages.error(request, 'Passwords do not match!')
            return redirect('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return redirect('register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return redirect('register')
        
        user = User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, 'Account created successfully! Please login.')
        return redirect('login')
    
    return render(request, 'core/register.html')


def login_view(request):
    """User Login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password!')
    
    return render(request, 'core/login.html')


def logout_view(request):
    """User Logout"""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')


# Main Pages
def home(request):
    """Home Page"""
    destinations = Destination.objects.all()[:6]
    context = {
        'destinations': destinations,
        'is_authenticated': request.user.is_authenticated,
    }
    return render(request, 'core/home.html', context)


def destinations(request):
    """Destinations Listing"""
    search_query = request.GET.get('search', '')
    destinations_list = Destination.objects.all()
    
    if search_query:
        destinations_list = destinations_list.filter(
            Q(name__icontains=search_query) | Q(description__icontains=search_query)
        )
    
    # Get user wishlist if authenticated
    wishlist_ids = []
    if request.user.is_authenticated:
        wishlist_ids = Wishlist.objects.filter(user=request.user).values_list('destination_id', flat=True)
    
    context = {
        'destinations': destinations_list,
        'search_query': search_query,
        'wishlist_ids': list(wishlist_ids),
    }
    return render(request, 'core/destinations.html', context)


def vehicles(request):
    """Vehicles Listing"""
    vehicles_list = Vehicle.objects.all()
    context = {
        'vehicles': vehicles_list,
    }
    return render(request, 'core/vehicles.html', context)


@login_required(login_url='login')
def booking(request):
    """Booking Page"""
    destinations_list = Destination.objects.all()
    vehicles_list = Vehicle.objects.all()
    
    if request.method == 'POST':
        destination_id = request.POST.get('destination')
        vehicle_id = request.POST.get('vehicle')
        travelers = request.POST.get('travelers', 1)
        check_in_date = request.POST.get('check_in_date')
        special_requests = request.POST.get('special_requests')
        
        try:
            destination = Destination.objects.get(id=destination_id) if destination_id else None
            vehicle = Vehicle.objects.get(id=vehicle_id) if vehicle_id else None
            
            # Calculate total price
            total_price = float(destination.price) if destination else 0
            if vehicle:
                # Add 3 days vehicle rental cost (example)
                total_price += float(vehicle.price_per_day) * 3
            
            booking = Booking.objects.create(
                user=request.user,
                destination=destination,
                vehicle=vehicle,
                name=request.user.first_name or request.user.username,
                email=request.user.email,
                phone=request.POST.get('phone', ''),
                travelers=int(travelers),
                check_in_date=check_in_date,
                special_requests=special_requests,
                total_price=total_price,
                status='pending'
            )
            
            messages.success(request, 'Booking created successfully! You will receive confirmation email soon.')
            return redirect('booking_history')
        
        except Exception as e:
            messages.error(request, f'Error creating booking: {str(e)}')
    
    context = {
        'destinations': destinations_list,
        'vehicles': vehicles_list,
    }
    return render(request, 'core/booking.html', context)


@login_required(login_url='login')
def booking_history(request):
    """User Booking History"""
    bookings = Booking.objects.filter(user=request.user)
    context = {
        'bookings': bookings,
    }
    return render(request, 'core/booking_history.html', context)


@login_required(login_url='login')
def toggle_wishlist(request, destination_id):
    """Add/Remove from Wishlist"""
    destination = get_object_or_404(Destination, id=destination_id)
    
    wishlist_item = Wishlist.objects.filter(user=request.user, destination=destination).first()
    
    if wishlist_item:
        wishlist_item.delete()
        messages.success(request, f'Removed {destination.name} from wishlist.')
    else:
        Wishlist.objects.create(user=request.user, destination=destination)
        messages.success(request, f'Added {destination.name} to wishlist!')
    
    return redirect(request.META.get('HTTP_REFERER', 'destinations'))


@login_required(login_url='login')
def wishlist(request):
    """User Wishlist"""
    wishlist_items = Wishlist.objects.filter(user=request.user)
    context = {
        'wishlist_items': wishlist_items,
    }
    return render(request, 'core/wishlist.html', context)


def contact(request):
    """Contact Page"""
    if request.method == 'POST':
        messages.success(request, 'Thank you for contacting us! We will get back to you soon.')
        return redirect('home')
    
    return render(request, 'core/contact.html')
