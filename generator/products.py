"""
products.py
-----------
Generate product master data for ShopSphere India.
"""

import random
import pandas as pd

from config import (
    NUM_PRODUCTS,
    PRODUCT_CATEGORIES
)

from utils import random_id


BRANDS = {
    "Electronics": ["Samsung", "Apple", "OnePlus", "Sony", "Boat"],
    "Fashion": ["Levis", "Nike", "Puma", "Allen Solly", "Biba"],
    "Home & Kitchen": ["Prestige", "Pigeon", "Milton", "Cello", "Wonderchef"],
    "Beauty": ["Lakme", "Mamaearth", "Nivea", "Dove", "Loreal"],
    "Sports": ["SG", "Cosco", "Yonex", "Nivia", "Adidas"],
    "Books": ["Penguin", "HarperCollins", "McGraw Hill", "Pearson", "S Chand"],
    "Furniture": ["Godrej", "Durian", "Nilkamal", "Ikea", "Urban Ladder"],
    "Appliances": ["LG", "Samsung", "Whirlpool", "IFB", "Philips"]
}


def generate_products():

    products = []

    product_number = 1

    categories = list(PRODUCT_CATEGORIES.keys())

    while product_number <= NUM_PRODUCTS:

        category = random.choice(categories)

        sub_category = random.choice(PRODUCT_CATEGORIES[category])

        brand = random.choice(BRANDS[category])

        cost = round(random.uniform(100, 50000), 2)

        margin = random.uniform(0.10, 0.40)

        selling_price = round(cost * (1 + margin), 2)

        products.append({

            "product_id": random_id("PROD", product_number),

            "product_name": f"{brand} {sub_category}",

            "category": category,

            "sub_category": sub_category,

            "brand": brand,

            "cost_price": cost,

            "selling_price": selling_price

        })

        product_number += 1

    return pd.DataFrame(products)