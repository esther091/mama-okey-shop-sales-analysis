# Generating simulated sales data for Mama Okey's provision store
# (consumer sales only; synthetic data for a portfolio project)

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(30)   # same "random" data every run, so the project is reproducible
N_ROWS = 1500
DEFAULT_QTY = (1, 10)

# ---------------------------------------------------------------
# PRODUCT CATALOGUE: the rulebook for what the shop sells
# popularity = how often the item is picked, relative to the others
# price / qty = (min, max) allowed for one sale of that size
# ---------------------------------------------------------------
catalogue = {
        "Rice": {
        "category": "Food & Groceries", "popularity": 5,
        "sizes": {"per kg": {"price": (2200, 2800), "qty": (1, 5)}},
    },
    "Spaghetti": {
        "category": "Food & Groceries", "popularity": 6,
        "sizes": {"500g pack": {"price": (1100, 1500), "qty": (1, 10)}},
    },
    "Indomie noodles": {
        "category": "Food & Groceries", "popularity": 10,
        "sizes": {"single pack": {"price": (300, 400), "qty": (1, 10)}},
    },
    "Milo": {
        "category": "Beverages", "popularity": 6,
        "sizes": {
            "400g refill": {"price": (4500, 5500),  "qty": (1, 5)},
            "1kg tin":     {"price": (9500, 12000), "qty": (1, 5)},
        },
    },
    "Peak Milk": {
        "category": "Beverages", "popularity": 6,
        "sizes": {
            "small tin": {"price": (1200, 1600), "qty": (1, 4)},
            "big tin":   {"price": (5500, 7000), "qty": (1, 2)},
        },
    },
    "Bournvita": {
        "category": "Beverages", "popularity": 4,
        "sizes": {
            "sachet": {"price": (400, 550),   "qty": (1, 4)},
            "450g":   {"price": (4000, 5000), "qty": (1, 2)},
        },
    },
    "Cabin biscuit": {
        "category": "Snacks & Biscuits", "popularity": 6,
        "sizes": {"pack": {"price": (300, 500), "qty": (1, 5)}},
    },
    "Gala sausage roll": {
        "category": "Snacks & Biscuits", "popularity": 6,
        "sizes": {"single": {"price": (300, 400), "qty": (1, 4)}},
    },
    "Pringles": {
        "category": "Snacks & Biscuits", "popularity": 2,
        "sizes": {"can": {"price": (2500, 3500), "qty": (1, 10)}},
    },
    "Omo detergent": {
        "category": "Household Essentials", "popularity": 5,
        "sizes": {
            "small": {"price": (500, 800),   "qty": (1, 3)},
            "large": {"price": (2800, 3500), "qty": (1, 2)},
        },
    },
    "Bar soap": {
        "category": "Household Essentials", "popularity": 7,
        "sizes": {"single": {"price": (300, 500), "qty": (1, 4)}},
    },
    "Toilet tissue": {
        "category": "Household Essentials", "popularity": 4,
        "sizes": {
            "single roll": {"price": (300, 450),   "qty": (1, 4)},
            "pack":        {"price": (1500, 2200), "qty": (1, 2)},
        },
    },
    "Vegetable oil": {
        "category": "Cooking Essentials", "popularity": 5,
        "sizes": {
            "1L": {"price": (3500, 4500),   "qty": (1, 2)},
            "5L": {"price": (17000, 22000), "qty": (1, 2)},
        },
    },
    "Salt": {
        "category": "Cooking Essentials", "popularity": 8,
        "sizes": {"pack": {"price": (200, 350), "qty": (1, 4)}},
    },
    "Tomato paste (Gino)": {
        "category": "Cooking Essentials", "popularity": 9,
        "sizes": {
            "sachet": {"price": (100, 150),  "qty": (2, 10)},
            "tin":    {"price": (800, 1200), "qty": (1, 3)},
        },
    },
}

# ---------------------------------------------------------------
# Properties of the SALE (not the product), each with probabilities
# ---------------------------------------------------------------
customer_types = {"walk-in": 0.7, "regular": 0.3}
payment_methods = {"cash": 0.5, "transfer": 0.3, "POS": 0.2}

# ---------------------------------------------------------------
# Quick tests: check the catalogue before building on it
# ---------------------------------------------------------------
print("Number of items:", len(catalogue))
print("Milo sizes:", list(catalogue["Milo"]["sizes"].keys()))
print("Milo 400g refill price range:", catalogue["Milo"]["sizes"]["400g refill"]["price"])
print("Total popularity:", sum(item["popularity"] for item in catalogue.values()))
print("Customer probabilities add to:", sum(customer_types.values()))
print("Payment probabilities add to:", sum(payment_methods.values()))