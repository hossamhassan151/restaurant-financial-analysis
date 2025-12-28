import pandas as pd
import random
from datetime import datetime

# -----------------------------
# Configuration
# -----------------------------
branches = [
    "Maadi", "Nasr City", "Heliopolis", "Zamalek",
    "New Cairo", "Dokki", "Mohandessin", "October",
    "Sheikh Zayed", "Alexandria", "Mansoura", "Tanta"
]

# فترة سنة كاملة
months = pd.date_range(start="2024-01-01", end="2024-12-31", freq='MS')
# freq='MS' → بداية كل شهر (Month Start)

# -----------------------------
# Generate Food Cost
# -----------------------------
food_cost_list = []

for month_start in months:  # لكل شهر
    for branch in branches:
        # Food cost نسبة من الإيراد (افتراضياً بين 55%-65%)
        # هنا الرقم عشوائي بس منطقي
        estimated_revenue = random.randint(200000, 350000)  
        # revenue تقديري للشهر لكل فرع
        cost_percentage = random.uniform(0.55, 0.65)  
        # نسبة food cost
        food_cost = int(estimated_revenue * cost_percentage)

        food_cost_list.append({
            "month": month_start.strftime("%Y-%m"),
            "branch": branch,
            "food_cost": food_cost
        })

food_cost_df = pd.DataFrame(food_cost_list)
food_cost_df.to_csv("data/food_cost.csv", index=False)

print("Food cost data generated successfully!")

# -----------------------------
# Generate Expenses
# -----------------------------
expenses_list = []

for month_start in months:
    for branch in branches:
        rent = random.randrange(12000 , 25001 , 500)
        salaries = random.randrange(40000 , 60001 , 100)
        utilities = random.randint(10000 , 15000)
        other_expenses = random.randint(5000 , 8000)

        expenses_list.append({
            "month" : month_start.strftime("%Y-%m"),
            "branch" : branch , 
            "rent" : rent ,
            "salaries" : salaries ,
            "utilities" : utilities ,
            "other_expenses" : other_expenses

        })

expenses_list_df = pd.DataFrame (expenses_list)
expenses_list_df.to_csv("data/expenses.csv", index= False)

print("Expenses data generated successfully!")
