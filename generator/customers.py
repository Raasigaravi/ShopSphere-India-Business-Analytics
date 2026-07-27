"""
customers.py
-------------
Generate realistic customer data for ShopSphere India.
"""

import random
import pandas as pd
from faker import Faker

from config import (
    NUM_CUSTOMERS,
    CUSTOMER_SEGMENTS,
    LOCATIONS
)

from utils import (
    random_id,
    random_phone,
    random_pincode,
    random_date
)

fake = Faker("en_IN")


def generate_customers():
    customers = []

    customer_number = 1

    for state, cities in LOCATIONS.items():

        # Customers are distributed across all cities
        for city in cities:

            count = max(1, NUM_CUSTOMERS // sum(len(c) for c in LOCATIONS.values()))

            for _ in range(count):

                first_name = fake.first_name()
                last_name = fake.last_name()

                customers.append({

                    "customer_id": random_id("CUST", customer_number),

                    "first_name": first_name,

                    "last_name": last_name,

                    "gender": random.choice(
                        ["Male", "Female"]
                    ),

                    "date_of_birth": fake.date_of_birth(
                        minimum_age=18,
                        maximum_age=65
                    ),

                    "email": fake.email(),

                    "phone": random_phone(),

                    "city": city,

                    "state": state,

                    "pincode": random_pincode(),

                    "customer_segment": random.choices(

                        CUSTOMER_SEGMENTS,

                        weights=[35, 40, 20, 5],

                        k=1

                    )[0],

                    "signup_date": random_date().date()

                })

                customer_number += 1

                if customer_number > NUM_CUSTOMERS:
                    break

            if customer_number > NUM_CUSTOMERS:
                break

        if customer_number > NUM_CUSTOMERS:
            break

    df = pd.DataFrame(customers)

    return df