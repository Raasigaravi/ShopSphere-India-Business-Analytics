"""
utils.py
---------
Helper functions for generating synthetic ShopSphere India data.
"""

import random
import string
from datetime import timedelta

from config import START_DATE, END_DATE


def random_date():
    """Return a random date between START_DATE and END_DATE."""
    delta = END_DATE - START_DATE
    return START_DATE + timedelta(days=random.randint(0, delta.days))


def random_id(prefix: str, number: int, width: int = 6):
    """
    Example:
    random_id("CUST", 1) -> CUST000001
    """
    return f"{prefix}{number:0{width}d}"


def random_phone():
    """Generate a realistic Indian mobile number."""
    return "9" + "".join(random.choices(string.digits, k=9))


def random_pincode():
    """Generate a 6-digit Indian PIN code."""
    return "".join(random.choices(string.digits, k=6))


def random_email(first_name, last_name):
    """Generate a simple email address."""
    domains = [
        "gmail.com",
        "outlook.com",
        "yahoo.com"
    ]

    return (
        f"{first_name.lower()}."
        f"{last_name.lower()}"
        f"{random.randint(1,999)}@"
        f"{random.choice(domains)}"
    )


def weighted_choice(options, weights):
    """Wrapper around random.choices()."""
    return random.choices(options, weights=weights, k=1)[0]