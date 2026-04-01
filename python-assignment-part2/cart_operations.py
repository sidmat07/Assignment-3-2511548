from part2_order_system import menu

# Sample cart - {"item": "Paneer Tikka", "quantity": 2, "price": 180.0}
cart = []

def add_item(cart, menu, item_name, quantity):
    # Check if the item exists in menu
    if item_name not in menu:
        print(f"{item_name} does not exist in menu")
        return
    
    # Check if the item is marked as available.
    if not menu[item_name]["available"]:
        print(f"{item_name} is unavailable")
        return

    # If the item is already in the cart, increase its quantity
    for item in cart:
        if item["item"] == item_name:
            item["quantity"] += quantity
            item["price"] = menu[item_name]["price"] * item["quantity"]
            return
    
    # Add Item
    cart.append({
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"] * quantity
    })

def remove_item(cart, item_name):
    for item in cart:
        if item["item"] == item_name:
            cart.remove(item)
            return
        
    print(f"{item_name} not in cart")

# Print cart
def print_cart(cart):
    print("\nCart:")
    for item in cart:
        print(item)

def print_summary(cart):
    print("\n========== Order Summary ==========")
    subtotal = 0

    for item in cart:
        subtotal += item["price"]
        print(f"{item['item']} \tx{item['quantity']} \t₹{item['price']}")

    gst = subtotal * 0.05
    total_payable = subtotal + gst
    print("-" * 35)
    print(f"Subtotal: \t\t₹{subtotal}")
    print(f"gst (5%): \t\t₹{gst}")
    print(f"Total payable: \t\t₹{total_payable}")
    print("=" * 35)

add_item(cart, menu, "Paneer Tikka", 2)
print_cart(cart)

add_item(cart, menu, "Gulab Jamun", 2)
print_cart(cart)

add_item(cart, menu, "Paneer Tikka", 1)
print_cart(cart)

add_item(cart, menu, "Mystery Burger", 1)
print_cart(cart)

add_item(cart, menu, "Chicken Wings", 1)
print_cart(cart)

remove_item(cart, "Gulab Jamun")
print_cart(cart)

print_summary(cart)
