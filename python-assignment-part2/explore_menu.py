from part2_order_system import menu

#1 Print the full menu grouped by category
categories = set(item["category"] for item in menu.values())

for category in categories:
    print(f"\n==============={category}===============")
    for item, details in menu.items():
        if details["category"] == category:
            status = "Available" if details["available"] else "Unavailable"
            print(f"{item} \t₹{details["price"]} \t[{status}]")

#2 Using Dictionary Methods

#2.1 Print total number of items in the menu
print(f"\n{len(menu)}")

available_count = 0
most_expensive_item_price = 0
most_expensive_item_name = ""
under_150_items = {}
for item, details in menu.items():
    if details["available"]:
        available_count += 1

    if details["price"] > most_expensive_item_price:
        most_expensive_item_price = details["price"]
        most_expensive_item_name = item
    
    if details["price"] < 150:
        under_150_items[item] = details["price"]

#2.2 Print total number of available items
print(available_count)

#2.3 Print most expensive item
print(most_expensive_item_name, "-", most_expensive_item_price)

#2.4 All items priced under ₹150
print("\nPrint all items which are below ₹150")
for name, price in under_150_items.items():
   print(f"{name} - {price}")

