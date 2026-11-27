import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)

catalog = {
    "Electronics": [("Wireless Mouse", 799, 0.30), ("Bluetooth Speaker", 2499, 0.25),
                    ("Smartphone", 18999, 0.12), ("Laptop", 54999, 0.10),
                    ("Headphones", 1999, 0.28)],
    "Fashion": [("Cotton Kurta", 899, 0.40), ("Running Shoes", 2999, 0.35),
                ("Denim Jeans", 1799, 0.38), ("Silk Saree", 4999, 0.32)],
    "Home and Kitchen": [("Pressure Cooker", 2199, 0.22), ("Mixer Grinder", 3499, 0.20),
                         ("Bedsheet Set", 1299, 0.30), ("Non-Stick Pan", 999, 0.26)],
    "Beauty": [("Face Wash", 299, 0.45), ("Hair Oil", 249, 0.42), ("Perfume", 1499, 0.40)],
    "Books": [("Novel", 399, 0.25), ("Exam Guide", 599, 0.22), ("Notebook Pack", 199, 0.30)],
    "Furniture": [("Office Chair", 6999, 0.12), ("Study Table", 8999, 0.10),
                  ("Bookshelf", 4499, 0.14)],
}
categories = list(catalog)
cat_p = [0.28, 0.24, 0.18, 0.12, 0.10, 0.08]
regions = ["North", "South", "East", "West", "Central"]
region_p = [0.22, 0.26, 0.14, 0.28, 0.10]
payments = ["UPI", "Credit Card", "Debit Card", "Net Banking", "Cash on Delivery"]
payment_p = [0.42, 0.20, 0.14, 0.08, 0.16]
statuses = ["Delivered", "Cancelled", "Returned", "Shipped"]
status_p = [0.84, 0.07, 0.06, 0.03]
discounts = [0, 0.05, 0.10, 0.15, 0.20, 0.30]
discount_p = [0.35, 0.15, 0.20, 0.12, 0.12, 0.06]

first = ["Aarav", "Diya", "Rohan", "Sneha", "Kabir", "Ananya", "Vikram", "Meera",
         "Arjun", "Pooja", "Rahul", "Isha", "Nikhil", "Tanvi", "Aditya"]
last = ["Patil", "Sharma", "Iyer", "Deshmukh", "Reddy", "Gupta", "Nair", "Joshi",
        "Singh", "Kulkarni"]
customers = []
for i in range(150):
    name = first[i % len(first)] + " " + last[(i * 7) % len(last)]
    region = str(rng.choice(regions, p=region_p))
    customers.append((f"C-{101 + i}", name, region))

dates = pd.date_range("2025-01-01", "2025-12-31")
month_w = {1: 1.0, 2: 0.9, 3: 1.0, 4: 1.0, 5: 1.1, 6: 1.0, 7: 1.1, 8: 1.2,
           9: 1.2, 10: 1.6, 11: 1.7, 12: 1.3}
w = np.array([month_w[d.month] for d in dates])
w = w / w.sum()

rows = []
for i in range(900):
    order_id = f"ORD-{1001 + i}"
    date = dates[rng.choice(len(dates), p=w)].strftime("%Y-%m-%d")
    cust_id, cust_name, region = customers[rng.integers(len(customers))]
    payment = str(rng.choice(payments, p=payment_p))
    status = str(rng.choice(statuses, p=status_p))
    for _ in range(int(rng.integers(1, 4))):
        category = str(rng.choice(categories, p=cat_p))
        items = catalog[category]
        product, price, margin = items[rng.integers(len(items))]
        qty = 1 if price > 5000 else int(rng.integers(1, 5))
        disc = float(rng.choice(discounts, p=discount_p))
        sales = round(price * qty * (1 - disc), 2)
        profit = round(sales - price * qty * (1 - margin), 2)
        rows.append([order_id, date, cust_id, cust_name, product, category,
                     region, sales, qty, disc, profit, payment, status])

df = pd.DataFrame(rows, columns=[
    "Order ID", "Order Date", "Customer ID", "Customer Name", "Product",
    "Category", "Region", "Sales", "Quantity", "Discount", "Profit",
    "Payment Method", "Order Status"
])

# Add realistic messiness for the cleaning step
idx = rng.choice(len(df), 30, replace=False)
df.loc[idx[:10], "Region"] = None
df.loc[idx[10:20], "Payment Method"] = None
df.loc[idx[20:], "Profit"] = None
low = rng.choice(len(df), 40, replace=False)
df.loc[low, "Category"] = df.loc[low, "Category"].str.lower()
df = pd.concat([df, df.sample(15, random_state=1)], ignore_index=True)

out = Path("data/raw/ecommerce_raw.csv")
out.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(out, index=False)
print("Sample dataset created:", out, "rows:", len(df))
