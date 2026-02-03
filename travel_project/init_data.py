"""
Django management command to load initial data
Run with: python manage.py shell < init_data.py
"""

from core.models import Destination, Vehicle

# Clear existing data (optional)
# Destination.objects.all().delete()
# Vehicle.objects.all().delete()

print("Creating sample destinations...")

destinations_data = [
    {
        'name': 'Mustang',
        'description': 'Ancient kingdom with beautiful mountains and monasteries. Experience the unique culture of Upper Mustang with its preserved traditions and stunning landscapes.',
        'duration': '7-10 days',
        'best_season': 'March to November',
        'price': 50000,
        'highlights': 'Jomsom, Kagbeni, Lo Manthang, Muktinath Temple, Tibetan Culture'
    },
    {
        'name': 'Pokhara',
        'description': 'Beautiful lakeside city surrounded by mountains. Enjoy paragliding, lakeside walks, and stunning views of the Annapurna range.',
        'duration': '3-5 days',
        'best_season': 'October to November',
        'price': 35000,
        'highlights': 'Phewa Lake, Sarangkot, Annapurna View, Paragliding, World Peace Pagoda'
    },
    {
        'name': 'Chitwan National Park',
        'description': 'Jungle safari and wildlife experience. One-horned rhino, tigers, and diverse bird species await you in this pristine national park.',
        'duration': '2-3 days',
        'best_season': 'November to February',
        'price': 30000,
        'highlights': 'Rhino Jungle Safari, Elephant Ride, Bird Watching, Wildlife, Tharu Village'
    },
    {
        'name': 'Langtang Valley',
        'description': 'Scenic trekking route with beautiful villages and mountain views. A peaceful alternative to crowded treks.',
        'duration': '5-7 days',
        'best_season': 'March to May',
        'price': 40000,
        'highlights': 'Langtang Lirung, Alpine Lakes, Rhododendron Forests, Local Culture'
    },
    {
        'name': 'Everest Base Camp',
        'description': 'Trek to the base camp of the world\'s highest mountain. An incredible adventure with breathtaking mountain views.',
        'duration': '12-14 days',
        'best_season': 'September to November',
        'price': 85000,
        'highlights': 'Mount Everest, Kala Patthar, Sherpa Culture, Namche Bazaar'
    },
    {
        'name': 'Annapurna Circuit',
        'description': 'World-renowned trekking circuit with diverse landscapes from subtropical to alpine zones.',
        'duration': '15-18 days',
        'best_season': 'April to November',
        'price': 95000,
        'highlights': 'Poon Hill Sunrise, Thorung La Pass, Manang, Marsyangdi Valley'
    },
    {
        'name': 'Kathmandu Valley',
        'description': 'Historic temples, ancient architecture, and vibrant culture. Explore UNESCO World Heritage Sites.',
        'duration': '2-3 days',
        'best_season': 'September to November',
        'price': 20000,
        'highlights': 'Pashupatinath Temple, Boudhanath Stupa, Swayambhunath, Durbar Square'
    },
    {
        'name': 'Rara Lake',
        'description': 'Nepal\'s largest lake surrounded by pristine forests. A hidden gem for nature lovers.',
        'duration': '4-6 days',
        'best_season': 'March to May',
        'price': 45000,
        'highlights': 'Pristine Lake, Forest Trekking, Local Culture, Starry Nights'
    },
]

for dest_data in destinations_data:
    dest, created = Destination.objects.get_or_create(
        name=dest_data['name'],
        defaults={
            'description': dest_data['description'],
            'duration': dest_data['duration'],
            'best_season': dest_data['best_season'],
            'price': dest_data['price'],
            'highlights': dest_data['highlights'],
        }
    )
    status = "Created" if created else "Already exists"
    print(f"  {dest.name} - {status}")

print("\nCreating sample vehicles...")

vehicles_data = [
    {
        'name': 'Jeep 4x4 Mahindra',
        'vehicle_type': 'jeep',
        'capacity': 4,
        'price_per_day': 5000,
        'description': 'Perfect for mountain terrain and off-road adventures. Equipped with comfortable seating and safety features.'
    },
    {
        'name': 'Jeep 4x4 Toyota',
        'vehicle_type': 'jeep',
        'capacity': 4,
        'price_per_day': 5500,
        'description': 'Reliable Toyota jeep for adventure seekers. Great fuel efficiency and comfortable for longer journeys.'
    },
    {
        'name': 'Tourist Van (8 Seater)',
        'vehicle_type': 'van',
        'capacity': 8,
        'price_per_day': 8000,
        'description': 'Comfortable van for small group tours. Air-conditioned with spacious interiors.'
    },
    {
        'name': 'Tourist Van (10 Seater)',
        'vehicle_type': 'van',
        'capacity': 10,
        'price_per_day': 9500,
        'description': 'Larger van perfect for family groups. Extra cargo space for luggage and supplies.'
    },
    {
        'name': 'Coach Bus (30 Seater)',
        'vehicle_type': 'bus',
        'capacity': 30,
        'price_per_day': 15000,
        'description': 'Large coach bus for big group tours. Professional drivers and comfortable seating for all.'
    },
    {
        'name': 'Coach Bus (40 Seater)',
        'vehicle_type': 'bus',
        'capacity': 40,
        'price_per_day': 18000,
        'description': 'Extra large bus for large groups and tour operators. Premium comfort and safety features.'
    },
]

for vehicle_data in vehicles_data:
    vehicle, created = Vehicle.objects.get_or_create(
        name=vehicle_data['name'],
        defaults={
            'vehicle_type': vehicle_data['vehicle_type'],
            'capacity': vehicle_data['capacity'],
            'price_per_day': vehicle_data['price_per_day'],
            'description': vehicle_data['description'],
        }
    )
    status = "Created" if created else "Already exists"
    print(f"  {vehicle.name} - {status}")

print("\n✅ Sample data initialization complete!")
print(f"Total Destinations: {Destination.objects.count()}")
print(f"Total Vehicles: {Vehicle.objects.count()}")
