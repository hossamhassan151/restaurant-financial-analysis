import pandas as pd
import random
from datetime import datetime, timedelta

# -----------------------------
# Configuration: Branches, Orders, Payments
# -----------------------------
branches = [
    "Maadi", "Nasr City", "Heliopolis", "Zamalek",
    "New Cairo", "Dokki", "Mohandessin", "October",
    "Sheikh Zayed", "Alexandria", "Mansoura", "Tanta"
]

order_types = ["Dine-in", "Takeaway", "Delivery"]
payment_methods = ["Cash", "Card"]

# نحدد فترة سنة كاملة
start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)

# -----------------------------
# Generate Orders
# -----------------------------
orders = []
order_id = 1000
current_date = start_date

while current_date <= end_date:
    for branch in branches:
        # عدد الطلبات اليومية لكل فرع
        daily_orders = random.randint(20, 60)

        for _ in range(daily_orders):
            order_id += 1
            # قيمة الطلب بين 80 و 600
            amount = random.randint(80, 600)

            orders.append({
                "order_id": order_id,
                "order_date": current_date.strftime("%Y-%m-%d"),
                "branch": branch,
                "order_type": random.choice(order_types),
                "amount": amount,
                "payment_method": random.choice(payment_methods)
            })

    current_date += timedelta(days=1)

# تحويل اللست لـ DataFrame
orders_df = pd.DataFrame(orders)

# -----------------------------
# Save Data
# -----------------------------
orders_df.to_csv("data/orders.csv", index=False)

print("Orders data generated successfully!")
