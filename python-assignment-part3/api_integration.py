# Task 2 — API Integration

import requests

url = "https://dummyjson.com/products?limit=20"

# Step 1 — Fetch and Display Products:
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    products = data["products"]

    print("\n------------- Product List -------------")
    print("ID | Title\t | Category\t | Price\t | Rating")
    print("---|-------------|---------------|---------------|-------")

    for p in products:
        print(f"{p['id']}  | {p['title']} | {p['category']} | ${p['price']} | {p['rating']}")

# Step 2 — Filter and Sort:
# Filter only those with a rating ≥ 4.5
filtered = [p for p in products if p['rating'] >= 4.5]

def get_price(product):
    return product['price']

# Sort by price in descending order
sorted_products = sorted(filtered, key=get_price, reverse=True)

# Print sorted list with rating >= 4.5 and price in descending order
print("\nSorted List with rating >= 4.5: ")
for p in sorted_products:    
    print(f"{p['title']} - Price: ${p['price']} & Rating: {p['rating']}")

# Step 3 — Search by Category:
url_laptops = "https://dummyjson.com/products/category/laptops"
response = requests.get(url_laptops)

if response.status_code == 200:
    data = response.json()
    laptops = data["products"]

    print("\n---- Laptops ----")
    for p in laptops:
        print(f"{p['title']} - Price: ${p['price']}")

else:
    print("No Laptops Found")

# Step 4 — POST Request (Simulated):
post_url = "https://dummyjson.com/products/add"

new_product = {
  "title": "My Custom Product",
  "price": 999,
  "category": "electronics",
  "description": "A product I created via API"
}

response = requests.post(post_url, json = new_product)

print("\n---- POST Response ----")
print(response.json())