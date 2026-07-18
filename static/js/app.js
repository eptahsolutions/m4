// THE RETRO BARBER (TRB) FRONTEND LOGIC

document.addEventListener("DOMContentLoaded", () => {
    // Initialize icons
    lucide.createIcons();

    // Fetch and populate dynamic data
    fetchServices();
    fetchLocations();
    renderTimeSlots();
    setupCalendar();

    // Setup mobile menu
    setupMobileMenu();
});

// Mock state for Booking Wizard
let currentStep = 1;
const bookingState = {
    location: "",
    service: "",
    date: "",
    time: "",
    name: "",
    phone: "",
    email: ""
};

// -------------------------------------------------------------
// 1. API DATA FETCHES
// -------------------------------------------------------------

async function fetchServices() {
    try {
        const response = await fetch('/api/services');
        const result = await response.json();
        
        if (result.status === 'success') {
            renderServicesMenu(result.data);
            renderServiceBookingOptions(result.data);
        } else {
            showError('services-container', 'Failed to load services menu.');
        }
    } catch (error) {
        console.error('Error fetching services:', error);
        showError('services-container', 'Backend connection error. Please run the Flask server.');
    }
}

async function fetchLocations() {
    try {
        const response = await fetch('/api/locations');
        const result = await response.json();
        
        if (result.status === 'success') {
            renderLocations(result.data);
            renderLocationBookingOptions(result.data);
        } else {
            showError('locations-container', 'Failed to load branch details.');
        }
    } catch (error) {
        console.error('Error fetching locations:', error);
        showError('locations-container', 'Backend connection error. Please run the Flask server.');
    }
}

// -------------------------------------------------------------
// 2. UI RENDERING LOGIC
// -------------------------------------------------------------

let selectedServiceCategory = "";

function renderServicesMenu(categories) {
    const tabsContainer = document.getElementById('services-tabs');
    const container = document.getElementById('services-container');
    
    if (!tabsContainer || !container) return;

    // Set default category to the first one if not set
    if (!selectedServiceCategory && categories.length > 0) {
        selectedServiceCategory = categories[0].category;
    }

    // 1. Render Category Tabs
    tabsContainer.innerHTML = '';
    categories.forEach(cat => {
        const tabBtn = document.createElement('button');
        const isActive = cat.category === selectedServiceCategory;
        
        if (isActive) {
            tabBtn.className = 'px-5 py-2.5 bg-retro-dark text-retro-cream border border-retro-gold rounded-sm text-xs font-bold uppercase tracking-wider transition-all duration-300 shadow-md';
        } else {
            tabBtn.className = 'px-5 py-2.5 border border-retro-dark/20 bg-retro-ivory/50 hover:border-retro-dark text-retro-dark/70 hover:text-retro-dark rounded-sm text-xs font-bold uppercase tracking-wider transition-all duration-300';
        }
        
        tabBtn.textContent = cat.category;
        tabBtn.onclick = () => {
            selectedServiceCategory = cat.category;
            renderServicesMenu(categories); // Re-render tab states and items
        };
        tabsContainer.appendChild(tabBtn);
    });

    // 2. Render Active Category Items
    container.innerHTML = '';
    const activeCategory = categories.find(c => c.category === selectedServiceCategory);
    
    if (activeCategory && activeCategory.items.length > 0) {
        activeCategory.items.forEach(item => {
            const card = document.createElement('div');
            card.className = 'vintage-border bg-retro-ivory p-6 rounded-sm shadow-sm flex justify-between items-start gap-4 transition-all duration-300 border-retro-gold/20 hover:border-retro-gold hover:shadow-md animate-fade-in';
            card.innerHTML = `
                <div class="space-y-2 flex-grow">
                    <div class="flex justify-between items-baseline gap-2">
                        <h4 class="font-bold text-retro-dark font-serif tracking-wide text-lg">${item.name}</h4>
                        <span class="font-serif font-bold text-retro-gold whitespace-nowrap text-xl">₹${item.price}</span>
                    </div>
                    <div class="flex items-center space-x-2 text-xs text-retro-gold">
                        <i data-lucide="clock" class="w-3.5 h-3.5 shrink-0"></i>
                        <span>${item.duration}</span>
                    </div>
                    <p class="text-xs text-retro-dark/80 font-light leading-relaxed">${item.description}</p>
                </div>
            `;
            container.appendChild(card);
        });
    }
    lucide.createIcons();
}

function renderLocations(locations) {
    const container = document.getElementById('locations-container');
    container.innerHTML = '';

    locations.forEach(loc => {
        const locCard = document.createElement('div');
        
        if (loc.is_coming_soon) {
            locCard.className = 'vintage-border border-dashed bg-retro-card/20 p-6 rounded-sm flex flex-col justify-between opacity-70';
            locCard.innerHTML = `
                <div class="space-y-4 py-8 text-center">
                    <i data-lucide="hourglass" class="w-8 h-8 text-retro-gold mx-auto animate-pulse"></i>
                    <h3 class="text-xl font-bold font-serif uppercase tracking-wider text-gray-300">${loc.name}</h3>
                    <p class="text-xs text-gray-500 max-w-xs mx-auto leading-relaxed">We are expanding our premium grooming lounges to new locations. Stay tuned!</p>
                </div>
            `;
        } else {
            locCard.className = 'glass-card rounded-sm p-6 space-y-4 shadow-md flex flex-col justify-between';
            const instagramHtml = loc.instagram ? `
                <div class="flex items-center space-x-2.5">
                    <i data-lucide="instagram" class="w-4 h-4 text-retro-gold shrink-0"></i>
                    <a href="https://instagram.com/${loc.instagram.substring(1)}" target="_blank" class="text-gray-300 hover:text-retro-gold transition-colors duration-200">${loc.instagram}</a>
                </div>
            ` : '';

            const emailHtml = loc.email ? `
                <div class="flex items-center space-x-2.5">
                    <i data-lucide="mail" class="w-4 h-4 text-retro-gold shrink-0"></i>
                    <a href="mailto:${loc.email}" class="text-gray-300 hover:text-retro-gold transition-colors duration-200">${loc.email}</a>
                </div>
            ` : '';

            locCard.innerHTML = `
                <div class="space-y-4">
                    <div class="flex justify-between items-center">
                        <span class="text-xs uppercase tracking-widest text-retro-gold font-bold bg-retro-amber/10 px-2.5 py-0.5 rounded border border-retro-amber/20">${loc.city}</span>
                        <i data-lucide="map-pin" class="w-5 h-5 text-retro-amber"></i>
                    </div>
                    <h3 class="text-xl font-bold font-serif uppercase tracking-wider text-white">${loc.name}</h3>
                    <p class="text-xs text-gray-400 leading-relaxed font-light">${loc.address}</p>
                    <div class="border-t border-retro-amber/20 pt-4 space-y-2 text-xs">
                        <div class="flex items-center space-x-2.5">
                            <i data-lucide="phone" class="w-4 h-4 text-retro-gold shrink-0"></i>
                            <a href="tel:${loc.phone.replace(/\s+/g, '')}" class="text-gray-300 hover:text-retro-gold transition-colors duration-200">${loc.phone}</a>
                        </div>
                        ${instagramHtml}
                        ${emailHtml}
                        <div class="flex items-center space-x-2.5">
                            <i data-lucide="clock" class="w-4 h-4 text-retro-gold shrink-0"></i>
                            <span class="text-gray-300">${loc.hours}</span>
                        </div>
                    </div>
                </div>
                <div class="pt-6">
                    <a href="${loc.map_link}" target="_blank" class="block w-full border border-[#1c4639]/40 hover:border-[#f4efe3] bg-zinc-900/40 hover:bg-[#f4efe3]/10 text-gray-300 hover:text-white p-2.5 text-center text-xs font-bold uppercase tracking-wider transition-all duration-300 rounded-sm">
                        View on Map
                    </a>
                </div>
            `;
        }
        container.appendChild(locCard);
    });
    lucide.createIcons();
}

function renderLocationBookingOptions(locations) {
    const container = document.getElementById('branch-options');
    container.innerHTML = '';

    // Filter out coming soon branches for bookings
    const activeLocations = locations.filter(loc => !loc.is_coming_soon);

    activeLocations.forEach(loc => {
        const option = document.createElement('div');
        option.className = 'border border-zinc-800 bg-zinc-900/50 p-5 rounded-sm cursor-pointer hover:border-retro-gold transition-all duration-300 text-center flex flex-col space-y-2 select-none';
        option.setAttribute('data-id', loc.id);
        option.innerHTML = `
            <i data-lucide="map-pin" class="w-6 h-6 text-retro-amber mx-auto"></i>
            <h4 class="font-serif font-bold uppercase text-sm text-white">${loc.name}</h4>
            <p class="text-[10px] text-gray-400">${loc.city}</p>
        `;
        option.onclick = () => selectBranch(loc.id, option);
        container.appendChild(option);
    });
    lucide.createIcons();
}

function renderServiceBookingOptions(categories) {
    const container = document.getElementById('service-options');
    container.innerHTML = '';

    categories.forEach(category => {
        const group = document.createElement('div');
        group.className = 'space-y-3';
        group.innerHTML = `
            <h4 class="text-xs uppercase tracking-widest text-retro-gold font-bold border-b border-zinc-800 pb-1.5">${category.category}</h4>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
                ${category.items.map(item => `
                    <div class="service-select-card border border-zinc-800 bg-zinc-900/50 p-4 rounded-sm cursor-pointer hover:border-retro-gold transition-all duration-300 flex justify-between items-center select-none" 
                         data-id="${item.id}" onclick="selectService('${item.id}', this)">
                        <div>
                            <h5 class="font-bold text-sm text-white">${item.name}</h5>
                            <span class="text-[10px] text-gray-400">${item.duration}</span>
                        </div>
                        <span class="font-serif font-bold text-retro-gold">₹${item.price}</span>
                    </div>
                `).join('')}
            </div>
        `;
        container.appendChild(group);
    });
}

function showError(containerId, message) {
    const container = document.getElementById(containerId);
    container.innerHTML = `
        <div class="col-span-full border border-red-900/50 bg-red-950/20 text-red-400 p-6 rounded-sm text-center">
            <i data-lucide="alert-triangle" class="w-8 h-8 mx-auto mb-2 text-red-500"></i>
            <h4 class="font-serif font-bold uppercase tracking-widest text-white">Notice</h4>
            <p class="text-xs font-light">${message}</p>
        </div>
    `;
    lucide.createIcons();
}

// -------------------------------------------------------------
// 3. BOOKING FLOW LOGIC (STEPPER WIZARD)
// -------------------------------------------------------------

function selectBranch(id, element) {
    // Remove active styling from siblings
    document.querySelectorAll('#branch-options > div').forEach(el => {
        el.classList.remove('booking-selected-card');
    });
    // Add styling to selected
    element.classList.add('booking-selected-card');
    bookingState.location = id;
}

function selectService(id, element) {
    // Remove active styling from all service cards
    document.querySelectorAll('.service-select-card').forEach(el => {
        el.classList.remove('booking-selected-card');
    });
    // Add styling to selected
    element.classList.add('booking-selected-card');
    bookingState.service = id;
}

function renderTimeSlots() {
    const container = document.getElementById('time-options');
    if (!container) return;
    container.innerHTML = '';

    const timeSlots = [
        "09:30 AM", "10:30 AM", "11:30 AM", 
        "01:30 PM", "02:30 PM", "03:30 PM", 
        "04:30 PM", "05:30 PM", "06:30 PM", "07:30 PM"
    ];

    timeSlots.forEach(slot => {
        const btn = document.createElement('div');
        btn.className = 'border border-zinc-800 bg-zinc-900/50 p-3 rounded-sm cursor-pointer hover:border-retro-gold transition-all duration-300 text-center text-xs font-bold text-gray-300 select-none';
        btn.textContent = slot;
        btn.setAttribute('data-time', slot);

        if (bookingState.time === slot) {
            btn.classList.add('booking-selected-card');
        }

        btn.onclick = () => selectTimeSlot(slot, btn);
        container.appendChild(btn);
    });
}

function selectTimeSlot(slot, element) {
    document.querySelectorAll('#time-options > div').forEach(el => {
        el.classList.remove('booking-selected-card');
    });
    element.classList.add('booking-selected-card');
    bookingState.time = slot;
    document.getElementById('booking-time').value = slot;
}

let calendarMonth = new Date().getMonth();
let calendarYear = new Date().getFullYear();

function renderCalendar() {
    const daysContainer = document.getElementById('calendar-days');
    const monthYearHeader = document.getElementById('calendar-month-year');
    if (!daysContainer || !monthYearHeader) return;

    daysContainer.innerHTML = '';
    
    const months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
    monthYearHeader.textContent = `${months[calendarMonth]} ${calendarYear}`;

    // Get first day of the month and total days
    const firstDayIndex = new Date(calendarYear, calendarMonth, 1).getDay();
    const totalDays = new Date(calendarYear, calendarMonth + 1, 0).getDate();

    // Today's date for reference
    const today = new Date();
    today.setHours(0,0,0,0);

    // Spacer cells
    for (let i = 0; i < firstDayIndex; i++) {
        const spacer = document.createElement('div');
        spacer.className = 'py-2';
        daysContainer.appendChild(spacer);
    }

    // Days cells
    for (let day = 1; day <= totalDays; day++) {
        const dayCell = document.createElement('button');
        dayCell.type = 'button';
        dayCell.className = 'py-2 hover:bg-retro-amber/10 hover:text-retro-gold transition-all duration-200 rounded-sm font-medium focus:outline-none';
        dayCell.textContent = day;

        const cellDate = new Date(calendarYear, calendarMonth, day);
        cellDate.setHours(0,0,0,0);

        // Format to YYYY-MM-DD
        const yyyy = calendarYear;
        const mm = String(calendarMonth + 1).padStart(2, '0');
        const dd = String(day).padStart(2, '0');
        const dateStr = `${yyyy}-${mm}-${dd}`;

        // Disable past dates
        if (cellDate < today) {
            dayCell.className += ' opacity-25 cursor-not-allowed pointer-events-none';
        } else {
            dayCell.onclick = () => {
                bookingState.date = dateStr;
                document.getElementById('booking-date').value = dateStr;
                renderCalendar(); // Re-render to show selected state
            };
        }

        // Highlight selected date
        if (bookingState.date === dateStr) {
            dayCell.className += ' bg-retro-gold text-retro-dark font-bold shadow-[0_0_10px_rgba(197,155,39,0.4)]';
        }

        daysContainer.appendChild(dayCell);
    }
}

function changeMonth(direction) {
    const today = new Date();
    
    if (direction === -1) {
        // Don't go to previous month if it's in the past
        if (calendarYear === today.getFullYear() && calendarMonth === today.getMonth()) {
            return;
        }
        calendarMonth--;
        if (calendarMonth < 0) {
            calendarMonth = 11;
            calendarYear--;
        }
    } else {
        calendarMonth++;
        if (calendarMonth > 11) {
            calendarMonth = 0;
            calendarYear++;
        }
    }
    renderCalendar();
}

function setupCalendar() {
    const prevBtn = document.getElementById('prev-month-btn');
    const nextBtn = document.getElementById('next-month-btn');
    if (prevBtn && nextBtn) {
        prevBtn.onclick = () => changeMonth(-1);
        nextBtn.onclick = () => changeMonth(1);
    }
    renderCalendar();
}

function updateStepperUI() {
    // Update Stepper Labels
    for (let i = 1; i <= 4; i++) {
        const ind = document.getElementById(`step-indicator-${i}`);
        if (i === currentStep) {
            ind.className = 'text-retro-gold border-b-2 border-retro-amber pb-6';
        } else if (i < currentStep) {
            ind.className = 'text-emerald-500 border-b-2 border-emerald-500 pb-6';
        } else {
            ind.className = 'pb-6 text-gray-500';
        }
    }

    // Hide/Show Steps
    for (let i = 1; i <= 4; i++) {
        const stepDiv = document.getElementById(`step-${i}`);
        if (i === currentStep) {
            stepDiv.classList.remove('hidden');
        } else {
            stepDiv.classList.add('hidden');
        }
    }

    // Buttons Visibility
    const prevBtn = document.getElementById('prev-btn');
    const nextBtn = document.getElementById('next-btn');
    const submitBtn = document.getElementById('submit-btn');

    if (currentStep === 1) {
        prevBtn.disabled = true;
        prevBtn.classList.add('opacity-50', 'cursor-not-allowed');
    } else {
        prevBtn.disabled = false;
        prevBtn.classList.remove('opacity-50', 'cursor-not-allowed');
    }

    if (currentStep === 4) {
        nextBtn.classList.add('hidden');
        submitBtn.classList.remove('hidden');
    } else {
        nextBtn.classList.remove('hidden');
        submitBtn.classList.add('hidden');
    }
}

function validateStep() {
    if (currentStep === 1) {
        if (!bookingState.location) {
            alert('Please select a branch location.');
            return false;
        }
    }
    if (currentStep === 2) {
        if (!bookingState.service) {
            alert('Please select a service.');
            return false;
        }
    }
    if (currentStep === 3) {
        const dateInput = document.getElementById('booking-date').value;
        const timeInput = document.getElementById('booking-time').value;
        if (!dateInput || !timeInput) {
            alert('Please select appointment Date and Time slot.');
            return false;
        }
        bookingState.date = dateInput;
        bookingState.time = timeInput;
    }
    return true;
}

function nextStep() {
    if (validateStep()) {
        currentStep++;
        updateStepperUI();
    }
}

function prevStep() {
    if (currentStep > 1) {
        currentStep--;
        updateStepperUI();
    }
}

async function handleBookingSubmit(event) {
    event.preventDefault();

    // Populate Step 4 info
    const nameInput = document.getElementById('booking-name').value;
    const phoneInput = document.getElementById('booking-phone').value;
    const emailInput = document.getElementById('booking-email').value;
    
    if (!nameInput || !phoneInput || !emailInput) {
        alert('Please fill out your Name, Phone Number, and Email.');
        return;
    }

    if (!emailInput.includes('@') || !emailInput.includes('.')) {
        alert('Please enter a valid email address.');
        return;
    }

    bookingState.name = nameInput;
    bookingState.phone = phoneInput;
    bookingState.email = emailInput;

    const submitBtn = document.getElementById('submit-btn');
    const prevBtn = document.getElementById('prev-btn');

    // Loading State
    submitBtn.disabled = true;
    submitBtn.textContent = 'Booking Chair...';

    try {
        const response = await fetch('/api/book', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(bookingState)
        });

        const result = await response.json();

        if (response.status === 201 && result.status === 'success') {
            // Show Success screen
            document.getElementById('booking-form').classList.add('hidden');
            
            const successDiv = document.getElementById('booking-success');
            successDiv.classList.remove('hidden');

            // Render Ticket
            document.getElementById('confirmed-name').textContent = result.data.name;
            document.getElementById('ticket-id').textContent = result.data.id;
            document.getElementById('ticket-location').textContent = formatName(result.data.location);
            document.getElementById('ticket-service').textContent = formatName(result.data.service);
            document.getElementById('ticket-date').textContent = result.data.date;
            document.getElementById('ticket-time').textContent = result.data.time;
            document.getElementById('ticket-client').textContent = result.data.name;
            document.getElementById('ticket-email').textContent = result.data.email;

            lucide.createIcons();
        } else {
            alert(`Booking failed: ${result.message}`);
        }
    } catch (error) {
        console.error('Error submitting booking:', error);
        alert('Failed to connect to backend server to submit booking.');
    } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = 'Submit Booking';
    }
}

function resetBookingFlow() {
    // Reset state
    currentStep = 1;
    bookingState.location = "";
    bookingState.service = "";
    bookingState.date = "";
    bookingState.time = "";
    bookingState.name = "";
    bookingState.phone = "";
    bookingState.email = "";

    // Clear inputs
    document.getElementById('booking-date').value = '';
    document.getElementById('booking-time').value = '';
    document.getElementById('booking-name').value = '';
    document.getElementById('booking-phone').value = '';
    document.getElementById('booking-email').value = '';

    // Clear cards active states
    document.querySelectorAll('#branch-options > div').forEach(el => {
        el.classList.remove('booking-selected-card');
    });
    document.querySelectorAll('.service-select-card').forEach(el => {
        el.classList.remove('booking-selected-card');
    });
    document.querySelectorAll('#time-options > div').forEach(el => {
        el.classList.remove('booking-selected-card');
    });

    // Reset calendar
    calendarMonth = new Date().getMonth();
    calendarYear = new Date().getFullYear();
    renderCalendar();

    // Reset view
    document.getElementById('booking-success').classList.add('hidden');
    document.getElementById('booking-form').classList.remove('hidden');
    
    updateStepperUI();
}

function formatName(str) {
    if (!str) return '';
    return str.split('-').map(word => word.charAt(0).toUpperCase() + word.slice(1)).join(' ');
}

// -------------------------------------------------------------
// 4. MOBILE HAMBURGER MENU
// -------------------------------------------------------------

function setupMobileMenu() {
    const btn = document.getElementById('mobile-menu-btn');
    const menu = document.getElementById('mobile-menu');
    const menuIcon = document.getElementById('menu-icon');
    const closeIcon = document.getElementById('close-icon');

    btn.addEventListener('click', () => {
        const isHidden = menu.classList.contains('hidden');
        if (isHidden) {
            menu.classList.remove('hidden');
            menuIcon.classList.add('hidden');
            closeIcon.classList.remove('hidden');
        } else {
            menu.classList.add('hidden');
            menuIcon.classList.remove('hidden');
            closeIcon.classList.add('hidden');
        }
    });

    // Close menu when clicking nav link
    document.querySelectorAll('.mobile-nav-link').forEach(link => {
        link.addEventListener('click', () => {
            menu.classList.add('hidden');
            menuIcon.classList.remove('hidden');
            closeIcon.classList.add('hidden');
        });
    });
}
