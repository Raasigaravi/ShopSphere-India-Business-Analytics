"""
sellers.py
----------
Generate seller master data.
"""

import random
import pandas as pd

from faker import Faker

from config import (
    NUM_SELLERS,
    LOCATIONS
)

from utils import random_id, random_phone

fake = Faker("en_IN")


COMPANIES = [
    "TechZone",
    "UrbanMart",
    "StyleHub",
    "HomePlus",
    "KitchenKart",
    "BookWorld",
    "SportsArena",
    "BeautyNest",
    "DigitalStore",
    "PrimeRetail",
    "SmartDeals",
    "MegaShop"
]


def generate_sellers():

    sellers = []

    seller_number = 1

    states = list(LOCATIONS.keys())

    while seller_number <= NUM_SELLERS:

        state = random.choice(states)
        city = random.choice(LOCATIONS[state])

        sellers.append({

            "seller_id": random_id("SELL", seller_number),

            "seller_name": random.choice(COMPANIES) + " " + str(seller_number),

            "city": city,

            "state": state,

            "phone": random_phone(),

            "email": fake.company_email(),

            "rating": round(random.uniform(3.5, 5.0),2)

        })

        seller_number += 1

    return pd.DataFrame(sellers)