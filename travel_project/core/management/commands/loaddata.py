from django.core.management.base import BaseCommand
from core.models import Destination, Vehicle


class Command(BaseCommand):
    help = 'Load sample trekking destinations and vehicles data'

    def handle(self, *args, **options):
        # Clear existing data
        self.stdout.write("Clearing existing data...")
        Destination.objects.all().delete()
        Vehicle.objects.all().delete()

        # Create Trekking Destinations
        self.stdout.write("\nCreating trekking destinations...")

        destinations_data = [
            {
                'name': 'Everest Base Camp Trek',
                'description': 'Experience the ultimate Himalayan adventure! Trek to the base of the world\'s highest peak through stunning landscapes, Sherpa villages, and ancient monasteries. This iconic journey offers breathtaking views of Mount Everest, Lhotse, and Ama Dablam. Perfect for adventure seekers looking to challenge themselves in the heart of the Himalayas.',
                'duration': '12-14 Days',
                'best_season': 'Mar-May, Sep-Nov',
                'price': 125000.00,
                'highlights': 'Mount Everest views,Namche Bazaar market,Tengboche Monastery,Khumbu Glacier,Sherpa culture,Sagarmatha National Park,High altitude experience,Buddhist monasteries'
            },
            {
                'name': 'Annapurna Circuit Trek',
                'description': 'One of the world\'s best treks! Journey around the Annapurna massif through diverse landscapes from lush subtropical forests to high-altitude deserts. Cross the challenging Thorong La Pass at 5,416m and witness stunning sunrise views over the Himalayan peaks. Experience diverse cultures and terraced farmlands.',
                'duration': '15-18 Days',
                'best_season': 'Mar-May, Oct-Nov',
                'price': 135000.00,
                'highlights': 'Thorong La Pass,Diverse landscapes,Hot springs at Tatopani,Manang valley,Tilicho Lake optional,Multiple climate zones,Ancient villages,360° mountain views'
            },
            {
                'name': 'Langtang Valley Trek',
                'description': 'Discover the hidden gem close to Kathmandu! Trek through rhododendron forests, Tamang villages, and yak pastures with spectacular views of Langtang Lirung. This less-crowded trail offers authentic mountain experiences, cheese factories, and the beautiful Kyanjin Gompa monastery. Perfect for those with limited time.',
                'duration': '7-10 Days',
                'best_season': 'Mar-May, Sep-Nov',
                'price': 65000.00,
                'highlights': 'Kyanjin Gompa,Langtang cheese factory,Tamang heritage,Kyanjin Ri viewpoint,Less crowded trails,Glacial valleys,Wildlife spotting,Quick access from Kathmandu'
            },
            {
                'name': 'Manaslu Circuit Trek',
                'description': 'Off-the-beaten-path adventure around the world\'s 8th highest mountain! This challenging trek offers pristine mountain scenery, remote villages, and authentic cultural experiences. Cross the Larkya La Pass and witness incredible views of Manaslu, Himchuli, and numerous other peaks. Limited permits make it exclusive.',
                'duration': '14-16 Days',
                'best_season': 'Sep-Nov, Mar-May',
                'price': 145000.00,
                'highlights': 'Larkya La Pass crossing,Remote mountain villages,Tibetan Buddhist culture,Pristine wilderness,Mt. Manaslu views,Limited trekkers,Authentic experiences,Diverse ecosystems'
            },
            {
                'name': 'Upper Mustang Trek',
                'description': 'Step into the forbidden kingdom! Trek through the arid Trans-Himalayan region with its unique Tibetan culture, ancient cave dwellings, and medieval walled city of Lo Manthang. Experience colorful cliffs, ancient monasteries, and a culture frozen in time. Rain-shadow area allows year-round trekking.',
                'duration': '10-12 Days',
                'best_season': 'Year-round',
                'price': 155000.00,
                'highlights': 'Lo Manthang walled city,Ancient cave dwellings,Tibetan Buddhism,Unique landscapes,Year-round trekking,Royal Palace visit,Restricted area,Desert mountains'
            },
            {
                'name': 'Gokyo Lakes Trek',
                'description': 'Alternative Everest region trek with stunning turquoise lakes! Climb Gokyo Ri for panoramic views of four 8,000m peaks including Everest, Lhotse, Makalu, and Cho Oyu. Trek past five sacred glacial lakes and explore the massive Ngozumpa Glacier. Less crowded than Everest Base Camp route.',
                'duration': '11-13 Days',
                'best_season': 'Mar-May, Oct-Nov',
                'price': 115000.00,
                'highlights': 'Five Gokyo Lakes,Gokyo Ri summit,Ngozumpa Glacier,Four 8000m peaks,Sacred lakes,Sherpa villages,Less crowded route,Stunning photography'
            },
            {
                'name': 'Poon Hill & Ghorepani Trek',
                'description': 'Perfect introduction to Himalayan trekking! Short but spectacular trek offering sunrise views over Annapurna and Dhaulagiri ranges from Poon Hill. Walk through beautiful rhododendron forests, charming Gurung villages, and terraced farmlands. Ideal for families and beginners with moderate fitness.',
                'duration': '4-5 Days',
                'best_season': 'Mar-May, Sep-Nov',
                'price': 35000.00,
                'highlights': 'Poon Hill sunrise,Annapurna panorama,Rhododendron forests,Gurung culture,Easy trek,Family-friendly,Terraced fields,Hot springs nearby'
            },
            {
                'name': 'Annapurna Base Camp Trek',
                'description': 'Trek into the heart of the Annapurna Sanctuary! Walk through diverse landscapes from terraced fields to alpine meadows, surrounded by towering peaks. Reach the base camp amphitheater with 360-degree mountain views. Experience traditional Gurung culture and natural hot springs. Moderate difficulty trek.',
                'duration': '7-10 Days',
                'best_season': 'Mar-May, Sep-Nov',
                'price': 75000.00,
                'highlights': 'Annapurna Base Camp,Mountain amphitheater,Machhapuchhre views,Gurung villages,Natural hot springs,Moderate difficulty,Bamboo forests,Diverse landscapes'
            }
        ]

        for dest_data in destinations_data:
            destination = Destination.objects.create(**dest_data)
            self.stdout.write(self.style.SUCCESS(f"✓ Created: {destination.name}"))

        self.stdout.write(self.style.SUCCESS(f"\n✅ Successfully created {Destination.objects.count()} destinations"))

        # Create Vehicles (Jeeps, Vans, Buses)
        self.stdout.write("\nCreating vehicles...")

        vehicles_data = [
            {
                'name': 'Mahindra Bolero 4WD',
                'vehicle_type': 'jeep',
                'capacity': 7,
                'price_per_day': 8500.00,
                'description': 'Rugged and reliable 4WD jeep perfect for mountain terrain. Equipped with comfortable seating, music system, and experienced driver. Ideal for small groups and families heading to trekking starting points. All-weather capable with excellent ground clearance.'
            },
            {
                'name': 'Toyota Land Cruiser',
                'vehicle_type': 'jeep',
                'capacity': 5,
                'price_per_day': 12000.00,
                'description': 'Premium 4x4 vehicle for luxury mountain travel. Spacious interiors, air conditioning, leather seats, and advanced safety features. Perfect for comfortable long-distance travel to remote areas. Experienced mountain drivers ensure safe journeys.'
            },
            {
                'name': 'Scorpio 4x4 Jeep',
                'vehicle_type': 'jeep',
                'capacity': 8,
                'price_per_day': 9500.00,
                'description': 'Powerful and spacious 4WD vehicle ideal for group travel. Strong suspension for rough mountain roads. Includes luggage carrier, first aid kit, and communication equipment. Popular choice for trekking groups and adventure tours.'
            },
            {
                'name': 'Hiace Tourist Van',
                'vehicle_type': 'van',
                'capacity': 12,
                'price_per_day': 11000.00,
                'description': 'Comfortable tourist van with reclining seats and ample luggage space. Perfect for medium-sized groups traveling together. Features air conditioning, charging ports, and entertainment system. Well-maintained and ideal for highway travel to trek starting points.'
            },
            {
                'name': 'Coaster Mini Bus',
                'vehicle_type': 'bus',
                'capacity': 25,
                'price_per_day': 18000.00,
                'description': 'Spacious mini bus for large trekking groups and expeditions. Comfortable reclining seats, air conditioning, music system, and large luggage compartment. Experienced drivers familiar with mountain routes. Cost-effective for groups of 15+ people.'
            },
            {
                'name': 'Tata Sumo 4WD',
                'vehicle_type': 'jeep',
                'capacity': 9,
                'price_per_day': 7500.00,
                'description': 'Economic and reliable mountain vehicle. Sturdy build perfect for rough terrains and long journeys. Simple but comfortable interiors with basic amenities. Great value for budget-conscious travelers and trekkers. Popular for local transportation.'
            },
            {
                'name': 'Deluxe Tourist Bus',
                'vehicle_type': 'bus',
                'capacity': 40,
                'price_per_day': 25000.00,
                'description': 'Large comfortable bus for major trekking expeditions and group tours. Features premium reclining seats, air conditioning, entertainment system, washroom, and refreshment service. Perfect for organized group treks and corporate outings to mountain destinations.'
            }
        ]

        for vehicle_data in vehicles_data:
            vehicle = Vehicle.objects.create(**vehicle_data)
            self.stdout.write(self.style.SUCCESS(f"✓ Created: {vehicle.name} ({vehicle.get_vehicle_type_display()})"))

        self.stdout.write(self.style.SUCCESS(f"\n✅ Successfully created {Vehicle.objects.count()} vehicles"))
        self.stdout.write("\n" + "="*60)
        self.stdout.write(self.style.SUCCESS("✨ Sample data loaded successfully!"))
        self.stdout.write("="*60)
        self.stdout.write("\nYou can now:")
        self.stdout.write("- Browse destinations at: http://localhost:8000/destinations/")
        self.stdout.write("- View vehicles at: http://localhost:8000/vehicles/")
        self.stdout.write("- Start booking treks with jeep transport!")
