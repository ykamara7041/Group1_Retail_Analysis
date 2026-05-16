"""
Group 1 - Big Data / Data Science Project
Sales and Customer Analysis for a Retail Store
Dataset Generator (Synthetic Data)

Group Members:
  - Yaya M Kamara  (ID: 10876) - Group Head
  - Tommy C Carnbe (ID: 7500)  - Member
  - Zipporah P Morgan (ID: 9263) - Member
  - Massa D Karngar (ID: 9225)  - Member
  - Sunnyboy Sobe  (ID: 7441)  - Member
  - Fomba B. Bahbay (ID: 5681) - Member
"""

import csv
import random
import math
from datetime import datetime, timedelta

random.seed(42)

# ── Configuration ────────────────────────────────────────────────────────────
START_DATE = datetime(2022, 1, 1)
END_DATE   = datetime(2024, 12, 31)
N_CUSTOMERS = 500
N_RECORDS   = 10000

PRODUCTS = [
    ("P001", "Electronics",   "Laptop",        899.99),
    ("P002", "Electronics",   "Smartphone",    499.99),
    ("P003", "Electronics",   "Headphones",     79.99),
    ("P004", "Electronics",   "Tablet",        329.99),
    ("P005", "Clothing",      "T-Shirt",        19.99),
    ("P006", "Clothing",      "Jeans",          49.99),
    ("P007", "Clothing",      "Sneakers",       89.99),
    ("P008", "Clothing",      "Jacket",        129.99),
    ("P009", "Home & Garden", "Sofa",          599.99),
    ("P010", "Home & Garden", "Coffee Table",  149.99),
    ("P011", "Home & Garden", "Blender",        59.99),
    ("P012", "Home & Garden", "Vacuum Cleaner",119.99),
    ("P013", "Books",         "Python Basics",  29.99),
    ("P014", "Books",         "Data Science",   39.99),
    ("P015", "Books",         "Machine Learning",44.99),
    ("P016", "Sports",        "Yoga Mat",       34.99),
    ("P017", "Sports",        "Running Shoes",  99.99),
    ("P018", "Sports",        "Bicycle",       349.99),
    ("P019", "Food & Beverage","Coffee Beans",  15.99),
    ("P020", "Food & Beverage","Protein Powder", 49.99),
]

PROMOTIONS = ["None", "10% Off", "20% Off", "Buy 1 Get 1", "Seasonal Sale", "Flash Sale"]
PROMO_DISCOUNT = {"None":0, "10% Off":0.10, "20% Off":0.20,
                  "Buy 1 Get 1":0.50, "Seasonal Sale":0.15, "Flash Sale":0.25}

CITIES = ["Monrovia","Gbarnga","Buchanan","Kakata","Zwedru","Harper","Voinjama","Tubmanburg","Greenville","Sanniquellie"]
GENDERS = ["Male","Female"]
AGE_GROUPS = ["18-24","25-34","35-44","45-54","55+"]

# ── Helpers ──────────────────────────────────────────────────────────────────
def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

def seasonal_weight(date):
    """Higher sales in Nov-Dec (holiday), Mar-Apr (spring), Jul-Aug (summer)."""
    month = date.month
    if month in (11, 12): return 2.5
    if month in (3, 4):   return 1.5
    if month in (7, 8):   return 1.8
    return 1.0

# ── Generate Customers ───────────────────────────────────────────────────────
customers = []
for cid in range(1, N_CUSTOMERS + 1):
    customers.append({
        "customer_id": f"C{cid:04d}",
        "gender":      random.choice(GENDERS),
        "age_group":   random.choice(AGE_GROUPS),
        "city":        random.choice(CITIES),
        "signup_date": random_date(START_DATE, END_DATE - timedelta(days=30)).strftime("%Y-%m-%d"),
    })

# ── Generate Transactions ────────────────────────────────────────────────────
records = []
for i in range(N_RECORDS):
    customer   = random.choice(customers)
    product    = random.choice(PRODUCTS)
    sale_date  = random_date(START_DATE, END_DATE)

    # Apply seasonal weighting (re-sample date if weight check fails)
    while random.random() > 1.0 / seasonal_weight(sale_date):
        sale_date = random_date(START_DATE, END_DATE)

    promo = random.choices(
        PROMOTIONS,
        weights=[50, 15, 12, 8, 10, 5],
        k=1
    )[0]

    qty          = random.randint(1, 5)
    unit_price   = product[3]
    discount_pct = PROMO_DISCOUNT[promo]
    discount_amt = round(unit_price * discount_pct, 2)
    net_price    = round(unit_price - discount_amt, 2)
    total_amount = round(net_price * qty, 2)

    records.append({
        "transaction_id":  f"T{i+1:06d}",
        "customer_id":     customer["customer_id"],
        "gender":          customer["gender"],
        "age_group":       customer["age_group"],
        "city":            customer["city"],
        "product_id":      product[0],
        "product_name":    product[2],
        "category":        product[1],
        "quantity":        qty,
        "unit_price":      unit_price,
        "discount_pct":    discount_pct,
        "discount_amount": discount_amt,
        "net_price":       net_price,
        "total_amount":    total_amount,
        "promotion":       promo,
        "date":            sale_date.strftime("%Y-%m-%d"),
        "year":            sale_date.year,
        "month":           sale_date.month,
        "quarter":         math.ceil(sale_date.month / 3),
        "day_of_week":     sale_date.strftime("%A"),
    })

# ── Save CSVs ────────────────────────────────────────────────────────────────
import os
os.makedirs(".", exist_ok=True)

with open("retail_sales.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=records[0].keys())
    w.writeheader()
    w.writerows(records)

with open("customers.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=customers[0].keys())
    w.writeheader()
    w.writerows(customers)

print(f"✅ Generated {len(records)} transactions for {len(customers)} customers.")
print("   Files: retail_sales.csv, customers.csv")
