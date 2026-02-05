// Destinations Data
const destinations = [
    {
        id: 1,
        name: 'Everest Base Camp Trek',
        image: 'assets/images/hero-mountains.jpg',
        description: 'Experience the ultimate Himalayan adventure! Trek to the base of the world\'s highest peak through stunning landscapes, Sherpa villages, and ancient monasteries.',
        duration: '12-14 Days',
        season: 'Mar-May, Sep-Nov',
        price: 125000,
        highlights: ['Mount Everest views', 'Namche Bazaar market', 'Tengboche Monastery', 'Khumbu Glacier', 'Sherpa culture']
    },
    {
        id: 2,
        name: 'Annapurna Circuit Trek',
        image: 'assets/images/manang.jpg',
        description: 'One of the world\'s best treks! Journey around the Annapurna massif through diverse landscapes from lush subtropical forests to high-altitude deserts.',
        duration: '15-18 Days',
        season: 'Mar-May, Oct-Nov',
        price: 135000,
        highlights: ['Thorong La Pass', 'Diverse landscapes', 'Hot springs at Tatopani', 'Manang valley', '360° mountain views']
    },
    {
        id: 3,
        name: 'Langtang Valley Trek',
        image: 'assets/images/langtang.jpg',
        description: 'Discover the hidden gem close to Kathmandu! Trek through rhododendron forests, Tamang villages, and yak pastures with spectacular views of Langtang Lirung.',
        duration: '7-10 Days',
        season: 'Mar-May, Sep-Nov',
        price: 65000,
        highlights: ['Kyanjin Gompa', 'Langtang cheese factory', 'Tamang heritage', 'Less crowded trails', 'Quick access from Kathmandu']
    },
    {
        id: 4,
        name: 'Manaslu Circuit Trek',
        image: 'assets/images/hero-mountains.jpg',
        description: 'Off-the-beaten-path adventure around the world\'s 8th highest mountain! This challenging trek offers pristine mountain scenery and authentic cultural experiences.',
        duration: '14-16 Days',
        season: 'Sep-Nov, Mar-May',
        price: 145000,
        highlights: ['Larkya La Pass crossing', 'Remote mountain villages', 'Tibetan Buddhist culture', 'Pristine wilderness', 'Mt. Manaslu views']
    },
    {
        id: 5,
        name: 'Upper Mustang Trek',
        image: 'assets/images/mustang.jpg',
        description: 'Step into the forbidden kingdom! Trek through the arid Trans-Himalayan region with its unique Tibetan culture, ancient cave dwellings, and medieval walled city.',
        duration: '10-12 Days',
        season: 'Year-round',
        price: 155000,
        highlights: ['Lo Manthang walled city', 'Ancient cave dwellings', 'Tibetan Buddhism', 'Unique landscapes', 'Royal Palace visit']
    },
    {
        id: 6,
        name: 'Gokyo Lakes Trek',
        image: 'assets/images/hero-mountains.jpg',
        description: 'Alternative Everest region trek with stunning turquoise lakes! Climb Gokyo Ri for panoramic views of four 8,000m peaks including Everest, Lhotse, Makalu, and Cho Oyu.',
        duration: '11-13 Days',
        season: 'Mar-May, Oct-Nov',
        price: 115000,
        highlights: ['Five Gokyo Lakes', 'Gokyo Ri summit', 'Ngozumpa Glacier', 'Four 8000m peaks', 'Sacred lakes']
    },
    {
        id: 7,
        name: 'Poon Hill & Ghorepani Trek',
        image: 'assets/images/pokhara.jpg',
        description: 'Perfect introduction to Himalayan trekking! Short but spectacular trek offering sunrise views over Annapurna and Dhaulagiri ranges from Poon Hill.',
        duration: '4-5 Days',
        season: 'Mar-May, Sep-Nov',
        price: 35000,
        highlights: ['Poon Hill sunrise', 'Annapurna panorama', 'Rhododendron forests', 'Gurung culture', 'Family-friendly']
    },
    {
        id: 8,
        name: 'Annapurna Base Camp Trek',
        image: 'assets/images/pokhara.jpg',
        description: 'Trek into the heart of the Annapurna Sanctuary! Walk through diverse landscapes from terraced fields to alpine meadows, surrounded by towering peaks.',
        duration: '7-10 Days',
        season: 'Mar-May, Sep-Nov',
        price: 75000,
        highlights: ['Annapurna Base Camp', 'Mountain amphitheater', 'Machhapuchhre views', 'Gurung villages', 'Natural hot springs']
    }
];

// Vehicles Data
const vehicles = [
    {
        id: 1,
        name: 'Mahindra Bolero 4WD',
        type: 'jeep',
        capacity: 7,
        price: 8500,
        description: 'Rugged and reliable 4WD jeep perfect for mountain terrain. All-weather capable with excellent ground clearance.'
    },
    {
        id: 2,
        name: 'Toyota Land Cruiser',
        type: 'jeep',
        capacity: 5,
        price: 12000,
        description: 'Premium 4x4 vehicle for luxury mountain travel. Spacious interiors with air conditioning and leather seats.'
    },
    {
        id: 3,
        name: 'Scorpio 4x4 Jeep',
        type: 'jeep',
        capacity: 8,
        price: 9500,
        description: 'Powerful and spacious 4WD vehicle ideal for group travel with strong suspension for rough mountain roads.'
    },
    {
        id: 4,
        name: 'Hiace Tourist Van',
        type: 'van',
        capacity: 12,
        price: 11000,
        description: 'Comfortable tourist van with reclining seats and ample luggage space. Perfect for medium-sized groups.'
    },
    {
        id: 5,
        name: 'Coaster Mini Bus',
        type: 'bus',
        capacity: 25,
        price: 18000,
        description: 'Spacious mini bus for large trekking groups. Comfortable reclining seats and large luggage compartment.'
    },
    {
        id: 6,
        name: 'Tata Sumo 4WD',
        type: 'jeep',
        capacity: 9,
        price: 7500,
        description: 'Economic and reliable mountain vehicle. Sturdy build perfect for rough terrains and long journeys.'
    },
    {
        id: 7,
        name: 'Deluxe Tourist Bus',
        type: 'bus',
        capacity: 40,
        price: 25000,
        description: 'Large comfortable bus for major expeditions. Premium reclining seats with entertainment system and washroom.'
    }
];

// Render Destinations
function renderDestinations(data = destinations) {
    const container = document.getElementById('destinationsList');
    if (!container) return;

    container.innerHTML = data.map(dest => `
        <div class="destination-card">
            <div class="destination-image">
                <img src="${dest.image || 'assets/images/hero-mountains.jpg'}" alt="${dest.name}">
                <div class="destination-title">${dest.name}</div>
                <div class="season-badge">${dest.season}</div>
            </div>
            <div class="card-content">
                <h3 class="card-title">${dest.name}</h3>
                <p class="card-text">${dest.description.substring(0, 100)}...</p>
                <div class="destination-info">
                    <span>⏱️ <strong>${dest.duration}</strong></span>
                    <span>🚙 Jeep Access</span>
                </div>
                <div class="destination-highlights">
                    <h4>✨ Highlights:</h4>
                    <ul>
                        ${dest.highlights.slice(0, 3).map(h => `<li>${h}</li>`).join('')}
                    </ul>
                </div>
                <p class="price">Rs. ${dest.price.toLocaleString()}</p>
                <a href="#booking" class="btn btn-primary">Book Trek 🚀</a>
            </div>
        </div>
    `).join('');
}

// Render Vehicles
function renderVehicles(data = vehicles) {
    const container = document.getElementById('vehiclesList');
    if (!container) return;

    container.innerHTML = data.map(vehicle => `
        <div class="vehicle-card">
            <div class="vehicle-header">
                <div class="vehicle-type">${vehicle.type.charAt(0).toUpperCase() + vehicle.type.slice(1)}</div>
                <h3>${vehicle.name}</h3>
            </div>
            <div class="vehicle-details">
                <div class="vehicle-specs">
                    <div class="vehicle-spec">
                        <span>👥 Capacity</span>
                        <strong>${vehicle.capacity} Passengers</strong>
                    </div>
                    <div class="vehicle-spec">
                        <span>💰 Price/Day</span>
                        <strong>Rs. ${vehicle.price.toLocaleString()}</strong>
                    </div>
                </div>
                <p class="vehicle-description">${vehicle.description}</p>
                <a href="#booking" class="btn btn-primary btn-large">Book Now</a>
            </div>
        </div>
    `).join('');
}

// Filter Destinations
function filterDestinations() {
    const searchTerm = document.getElementById('searchInput')?.value.toLowerCase() || '';
    const filtered = destinations.filter(dest =>
        dest.name.toLowerCase().includes(searchTerm) ||
        dest.description.toLowerCase().includes(searchTerm)
    );
    renderDestinations(filtered);
}

// Filter Vehicles by Type
function filterVehicles(type) {
    const buttons = document.querySelectorAll('.filter-btn');
    buttons.forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');

    if (type === 'all') {
        renderVehicles(vehicles);
    } else {
        const filtered = vehicles.filter(v => v.type === type);
        renderVehicles(filtered);
    }
}

// Price Calculator
function calculatePrice() {
    const destSelect = document.querySelector('select[name="destination"]');
    const vehicleSelect = document.querySelector('select[name="vehicle"]');
    const peopleInput = document.querySelector('input[name="people"]');
    const dateInput = document.querySelector('input[name="date"]');
    const priceBox = document.getElementById('priceBreakdown');

    if (!destSelect || !vehicleSelect || !peopleInput || !priceBox) return;

    const destId = destSelect.value;
    const vehicleId = vehicleSelect.value;
    const numPeople = parseInt(peopleInput.value) || 0;
    const travelDate = dateInput ? dateInput.value : '';

    // Check if all required fields are filled
    if (!destId || !vehicleId || !numPeople) {
        priceBox.innerHTML = '<div class="price-empty">Select destination, vehicle, and number of people</div>';
        return;
    }

    // Get destination and vehicle
    const destination = destinations.find(d => d.id == destId);
    const vehicle = vehicles.find(v => v.id == vehicleId);

    // Calculate base prices
    const trekPrice = destination.price;
    const days = parseInt(destination.duration.match(/\d+/)[0]);
    const vehiclePrice = vehicle.price * days;
    const subtotal = trekPrice + vehiclePrice;

    // Calculate discount
    let discount = 0;
    let discountText = '';

    if (numPeople >= 10) {
        discount = subtotal * 0.15;
        discountText = 'Group Discount (10+ people) - 15%';
    } else if (numPeople >= 5) {
        discount = subtotal * 0.10;
        discountText = 'Group Discount (5-9 people) - 10%';
    }

    // Check early bird discount (60+ days)
    if (travelDate) {
        const today = new Date();
        const tripDate = new Date(travelDate);
        const daysAhead = Math.floor((tripDate - today) / (1000 * 60 * 60 * 24));

        if (daysAhead >= 60) {
            const earlyDiscount = subtotal * 0.12;
            discount += earlyDiscount;
            discountText += (discountText ? ' + ' : '') + `Early Bird (${daysAhead} days) - 12%`;
        }
    }

    const total = subtotal - discount;
    const perPerson = total / numPeople;

    // Display result
    priceBox.innerHTML = `
        <div class="price-box">
            <h3>Price Breakdown</h3>
            <div class="price-line">
                <span>Trek Package:</span>
                <span>Rs. ${trekPrice.toLocaleString()}</span>
            </div>
            <div class="price-line">
                <span>Vehicle (${days} days):</span>
                <span>Rs. ${vehiclePrice.toLocaleString()}</span>
            </div>
            <div class="price-line">
                <span>Subtotal:</span>
                <span>Rs. ${subtotal.toLocaleString()}</span>
            </div>
            ${discount > 0 ? `
            <div class="price-line discount">
                <span>${discountText}</span>
                <span>- Rs. ${discount.toLocaleString('en-IN', { maximumFractionDigits: 0 })}</span>
            </div>` : ''}
            <div class="price-line total">
                <span>Total:</span>
                <span>Rs. ${total.toLocaleString('en-IN', { maximumFractionDigits: 0 })}</span>
            </div>
            <div class="price-line perperson">
                <span>Per Person:</span>
                <span>Rs. ${perPerson.toLocaleString('en-IN', { maximumFractionDigits: 0 })}</span>
            </div>
        </div>
    `;
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    renderDestinations();
    renderVehicles();

    // Setup booking form
    const destSelect = document.querySelector('select[name="destination"]');
    const vehicleSelect = document.querySelector('select[name="vehicle"]');

    if (destSelect) {
        destSelect.innerHTML = '<option value="">Choose destination</option>' +
            destinations.map(d => `<option value="${d.id}">${d.name} - Rs. ${d.price.toLocaleString()}</option>`).join('');
        destSelect.addEventListener('change', calculatePrice);
    }

    if (vehicleSelect) {
        vehicleSelect.innerHTML = '<option value="">Choose vehicle</option>' +
            vehicles.map(v => `<option value="${v.id}">${v.name} - Rs. ${v.price.toLocaleString()}/day</option>`).join('');
        vehicleSelect.addEventListener('change', calculatePrice);
    }

    const peopleInput = document.querySelector('input[name="people"]');
    const dateInput = document.querySelector('input[name="date"]');

    if (peopleInput) peopleInput.addEventListener('input', calculatePrice);
    if (dateInput) dateInput.addEventListener('change', calculatePrice);

    // Handle form submissions
    const bookingForm = document.getElementById('bookingForm');
    if (bookingForm) {
        bookingForm.addEventListener('submit', (e) => {
            e.preventDefault();
            alert('Thank you for booking! Our team will contact you soon.');
            bookingForm.reset();
            calculatePrice();
        });
    }

    const contactForm = document.querySelector('.contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();
            alert('Thank you for your message! We will get back to you soon.');
            contactForm.reset();
        });
    }
});
