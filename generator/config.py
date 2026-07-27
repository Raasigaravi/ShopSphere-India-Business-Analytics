"""
config.py
----------
Central configuration for the ShopSphere India dataset generator.
"""

from datetime import datetime

# ==========================================================
# RANDOM SEED
# ==========================================================

RANDOM_SEED = 42

# ==========================================================
# DATASET SIZE
# ==========================================================

NUM_CUSTOMERS = 10000
NUM_PRODUCTS = 500
NUM_SELLERS = 100
NUM_ORDERS = 50000
NUM_ORDER_ITEMS = 120000
NUM_REVIEWS = 40000

# ==========================================================
# DATE RANGE
# ==========================================================

START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2025, 12, 31)

# ==========================================================
# CUSTOMER SEGMENTS
# ==========================================================

CUSTOMER_SEGMENTS = [
    "Budget",
    "Regular",
    "Premium",
    "Business"
]

# ==========================================================
# PRODUCT CATEGORIES
# ==========================================================

PRODUCT_CATEGORIES = {
    "Electronics": [
        "Mobile",
        "Laptop",
        "Smart Watch",
        "Headphones",
        "Tablet"
    ],

    "Fashion": [
        "Shirt",
        "Jeans",
        "Kurta",
        "Saree",
        "Shoes"
    ],

    "Home & Kitchen": [
        "Mixer",
        "Cookware",
        "Storage Box",
        "Pressure Cooker",
        "Dinner Set"
    ],

    "Beauty": [
        "Shampoo",
        "Face Wash",
        "Perfume",
        "Lipstick",
        "Body Lotion"
    ],

    "Sports": [
        "Cricket Bat",
        "Football",
        "Yoga Mat",
        "Dumbbells",
        "Badminton Racket"
    ],

    "Books": [
        "Fiction",
        "Programming",
        "Biography",
        "Academic",
        "Self Help"
    ],

    "Furniture": [
        "Chair",
        "Table",
        "Sofa",
        "Bed",
        "Wardrobe"
    ],

    "Appliances": [
        "Air Fryer",
        "Microwave",
        "Washing Machine",
        "Refrigerator",
        "Vacuum Cleaner"
    ]
}

# ==========================================================
# PAYMENT METHODS
# ==========================================================

PAYMENT_METHODS = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Wallet",
    "Net Banking",
    "Cash on Delivery",
    "EMI"
]

# ==========================================================
# SHIPPING MODES
# ==========================================================

SHIP_MODES = [
    "Standard",
    "Express",
    "Same Day",
    "Scheduled"
]

# ==========================================================
# ORDER STATUS
# ==========================================================

ORDER_STATUS = [
    "Delivered",
    "Cancelled",
    "Returned"
]

# ==========================================================
# INDIAN STATES & CITIES
# ==========================================================

LOCATIONS = {
    "Tamil Nadu": [
        "Chennai",
        "Coimbatore",
        "Madurai"
    ],

    "Karnataka": [
        "Bengaluru",
        "Mysuru",
        "Mangaluru"
    ],

    "Maharashtra": [
        "Mumbai",
        "Pune",
        "Nagpur"
    ],

    "Telangana": [
        "Hyderabad",
        "Warangal"
    ],

    "Delhi": [
        "New Delhi"
    ],

    "Gujarat": [
        "Ahmedabad",
        "Surat"
    ],

    "West Bengal": [
        "Kolkata"
    ],

    "Kerala": [
        "Kochi",
        "Thiruvananthapuram"
    ],

    "Rajasthan": [
        "Jaipur"
    ],

    "Uttar Pradesh": [
        "Lucknow",
        "Noida"
    ]
}