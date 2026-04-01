from part2_order_system import sales_log

#4.1 Print total revenue per day
revenue_per_day = {}

best_selling_day = ""
best_selling_revenue = 0

for date, orders in sales_log.items():
    total = 0
    for order in orders:
        total += order["total"]
    revenue_per_day[date] = total

print("Revenue per day: ")
for date, total in revenue_per_day.items():
    print(f"{date}: ₹{total}")
    if total > best_selling_revenue:
        best_selling_day = date
        best_selling_revenue = total

#4.2 Print the best-selling day
print(max(revenue_per_day, key=revenue_per_day.get)) # Way 1
print(best_selling_day) # Way 2

# Most ordered item
item_count = {}

for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            item_count[item] = item_count.get(item, 0) + 1

#4.3 Print most ordered item
print(max(item_count, key=item_count.get))

#4.4 Add the following new day to sales_log and then reprint the revenue-per-day table and best-selling day to show the stats update correctly
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

for date, orders in sales_log.items():
    if date not in revenue_per_day:
        total = 0
        for order in orders:
            total += order["total"]
        revenue_per_day[date] = total

# Updated revenue per day
print("Updated Revenue per day: ")
for date, total in revenue_per_day.items():
    print(f"{date}: ₹{total}")

# max revenue overall
print(max(revenue_per_day, key=revenue_per_day.get))

# numbered list using enumerate
count = 1

print("\nAll Orders: ")

for date, orders in sales_log.items():
    for i, order in enumerate(orders, start = count):
        items = ", ".join(order["items"])
        print(f"{i}. [{date}] Order #{order['order_id']} - ₹{order['total']:.2f} - Items: {items}")

    count += len(orders)