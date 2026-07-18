import threading
from datetime import datetime

class DataStore:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(DataStore, cls).__new__(cls)
                cls._instance._initialize_data()
            return cls._instance

    def _initialize_data(self):
        # 3 Branches starting with Chaitanyapuri, Hyderabad
        self.locations = [
            {
                "id": "chaitanyapuri",
                "name": "Chaitanyapuri Branch",
                "city": "Hyderabad",
                "address": "Chaitanyapuri, Hyderabad",
                "phone": "+91 63050 53509",
                "hours": "9:00 AM - 9:00 PM",
                "instagram": "@theretrobarber_chaitanyapuri",
                "email": "contact@theretrobarbersalon.com",
                "map_link": "https://maps.app.goo.gl/p1wuaqid9DfCDW25A",
                "is_coming_soon": False
            },
            {
                "id": "ameerpet",
                "name": "Ameerpet Branch",
                "city": "Hyderabad",
                "address": "Ameerpet, Hyderabad, Telangana",
                "phone": "+91 63050 53509",
                "hours": "9:00 AM - 9:00 PM",
                "instagram": "@theretrobarber_ameerpet",
                "email": "contact@theretrobarbersalon.com",
                "map_link": "https://maps.app.goo.gl/bie49KDTnGEHr1pP6",
                "is_coming_soon": False
            },
            {
                "id": "mansoorabad",
                "name": "Mansoorabad Branch",
                "city": "Hyderabad",
                "address": "Mansoorabad, Hyderabad, Telangana",
                "phone": "+91 80084 82626",
                "hours": "9:00 AM - 9:00 PM",
                "instagram": "@theretrobarber_mansoorabad",
                "email": "contact@theretrobarbersalon.com",
                "map_link": "https://maps.app.goo.gl/hViJ5qk1uaT5Sadx9",
                "is_coming_soon": False
            }
        ]

        # Service listings grouped by categories from client brief
        self.services = [
            {
                "category": "Hair Services",
                "items": [
                    {"id": "mens-haircut-no-wash", "name": "Men's Haircut (Without Wash)", "price": 250, "duration": "25 mins", "description": "Classic cut finished with a premium hair tonic style."},
                    {"id": "mens-haircut-wash", "name": "Men's Haircut (With Wash)", "price": 300, "duration": "40 mins", "description": "Precision haircut accompanied by a relaxing shampoo and conditioning wash."},
                    {"id": "kids-cut", "name": "Kid's Cut", "price": 200, "duration": "20 mins", "description": "A gentle and stylish cut for young gentlemen under 12."},
                    {"id": "womens-basic-cut-cond", "name": "Female Basic Haircut + Deep Conditioning", "price": 600, "duration": "45 mins", "description": "Standard trimming and alignment paired with deep nourishing care."},
                    {"id": "womens-adv-cut-cond", "name": "Female Advanced Haircut + Deep Conditioning", "price": 900, "duration": "60 mins", "description": "Custom layer or style cut paired with premium hair conditioning."},
                    {"id": "split-ends-cond", "name": "Split Ends + Deep Conditioning", "price": 700, "duration": "40 mins", "description": "Targeted split-ends removal and damage control treatment."},
                    {"id": "hair-spa-essential", "name": "Essential Hair Spa", "price": 1000, "duration": "60 mins", "description": "A restorative hair and scalp treatment for strengthening."},
                    {"id": "hair-spa-protein", "name": "Protein Hair Spa", "price": 1500, "duration": "75 mins", "description": "Intense protein therapy to repair damaged cuticles and restore shine."},
                    {"id": "keratin-treatment", "name": "Keratin Treatment", "price": 3000, "duration": "120 mins", "description": "Advanced smoothing treatment to eliminate frizz and add intense shine."},
                    {"id": "hair-botox", "name": "Hair Botox Treatment", "price": 4000, "duration": "120 mins", "description": "Deep conditioning treatment that reconstructs and hydrates damaged hair."},
                    {"id": "hair-coloring", "name": "Hair Coloring (Global)", "price": 1500, "duration": "90 mins", "description": "Premium global hair coloring with customized tone styling."},
                    {"id": "hair-highlights", "name": "Hair Highlights / Balayage", "price": 2000, "duration": "100 mins", "description": "Dynamic multi-dimensional highlights or hand-painted balayage accents."}
                ]
            },
            {
                "category": "Beard & Grooming",
                "items": [
                    {"id": "beard-trim-style", "name": "Beard Trim & Styling", "price": 150, "duration": "20 mins", "description": "Expert beard line outline and volume styling."},
                    {"id": "beard-sculpting", "name": "Beard Sculpting", "price": 300, "duration": "30 mins", "description": "Premium beard styling with straight razor line contours and hot towels."},
                    {"id": "classic-shave", "name": "Classic Straight Razor Shave", "price": 250, "duration": "30 mins", "description": "Traditional straight razor shave with pre-shave oil, hot towels, and balm."},
                    {"id": "luxury-grooming", "name": "Luxury Gentleman's Grooming", "price": 800, "duration": "60 mins", "description": "Classic cut, premium beard design, and hot towel charcoal cleanup."}
                ]
            },
            {
                "category": "Skin & Facials",
                "items": [
                    {"id": "clean-up", "name": "Clean Up", "price": 800, "duration": "35 mins", "description": "Deep pore cleansing scrub and face pack to remove tan."},
                    {"id": "diamond-facial", "name": "Diamond Facial", "price": 1400, "duration": "60 mins", "description": "Premium skin polishing treatment for youthful, radiant glow."},
                    {"id": "gold-facial", "name": "Gold Facial", "price": 2200, "duration": "60 mins", "description": "Luxury gold dust treatment for ultimate skin firming and cell rejuvenation."},
                    {"id": "skin-detan", "name": "Organic Skin De-Tan", "price": 600, "duration": "30 mins", "description": "Gentle tan removal pack enriched with natural botanicals."},
                    {"id": "skin-treatments", "name": "Custom Skin Therapy / Acne Care", "price": 1500, "duration": "50 mins", "description": "Targeted skin care therapy to clarify, hydrate, and heal skin cells."}
                ]
            },
            {
                "category": "Beauty & Packages",
                "items": [
                    {"id": "makeup-premium", "name": "Premium Event Makeup", "price": 2500, "duration": "90 mins", "description": "Luxury event or party makeup styled to highlight natural features."},
                    {"id": "mens-basic-pkg", "name": "Men's Basic Package", "price": 10000, "duration": "180 mins", "description": "Pre-grooming, basic haircut, shave, facial, and mani-pedi combo."},
                    {"id": "mens-adv-pkg", "name": "Men's Advanced Package", "price": 12000, "duration": "240 mins", "description": "Luxury premium groom package with gold facial, hair spa, and complete styling."},
                    {"id": "womens-basic-pkg", "name": "Women's Basic Package", "price": 12000, "duration": "210 mins", "description": "Pre-bridal basic styling, advanced haircut, facial, and mani-pedi."},
                    {"id": "womens-adv-pkg", "name": "Women's Advanced Package", "price": 15000, "duration": "300 mins", "description": "Ultimate bridal styling: Diamond facial, body polishing, hair spa, and custom styling."},
                    {"id": "premium-grooming-svc", "name": "Premium Grooming Experience", "price": 3500, "duration": "120 mins", "description": "Ultimate multi-treatment package including premium styling, beard grooming, and facial spa."}
                ]
            }
        ]

        # Local list to hold bookings
        self.bookings = []
        self.booking_counter = 1

    def get_locations(self):
        return self.locations

    def get_services(self):
        return self.services

    def add_booking(self, booking_data):
        with self._lock:
            # Generate a new unique booking ID
            booking_id = f"TRB-{self.booking_counter:04d}"
            self.booking_counter += 1

            new_booking = {
                "id": booking_id,
                "location": booking_data["location"],
                "service": booking_data["service"],
                "date": booking_data["date"],
                "time": booking_data["time"],
                "name": booking_data["name"],
                "phone": booking_data["phone"],
                "email": booking_data["email"],
                "created_at": datetime.now().isoformat()
            }
            self.bookings.append(new_booking)
            return new_booking

    def get_bookings(self):
        with self._lock:
            return list(self.bookings)
