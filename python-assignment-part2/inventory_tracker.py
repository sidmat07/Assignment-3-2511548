from part2_order_system import inventory
from cart_operations import cart
import copy

inventory_backup = copy.deepcopy(inventory)

# To prove deep copy
inventory["Butter Chicken"]["stock"] = 5

print("Original Inventory: ", inventory["Butter Chicken"]["stock"])
print("Backup Inventory: ", inventory_backup["Butter Chicken"]["stock"])

# Restore inventory
inventory = copy.deepcopy(inventory_backup)
print(cart)

# Simulate order fulfilment: deduct the quantities from the final cart in Task 2 from the corresponding items in inventory
for item in cart:
    name = item["item"]
    qty = item["quantity"]

    if name in inventory:
        if inventory[name]["stock"] >= qty:
            inventory[name]["stock"] -=qty
        else:
            print(f"Warning: Only {inventory[name]["stock"]} {name} available")
    else:
        print(f"{name} is not present in inventory")

# Reorder alert
for item, details in inventory.items():
    # eg: make manual changes in stock for Paneer Tikka
    if item == "Paneer Tikka":
        details["reorder_level"] = 8 # So that reorder alert gets printed
    if details["stock"] <= details["reorder_level"]:
        print(f"⚠ Reorder Alert: {item} - Only {details['stock']} left (reorder level: {details['reorder_level']})")

# Print both inventories
print("\nFinal Inventory: ", inventory)
print("\nBackup Inventory: ", inventory_backup)