# Task 3 — Exception Handling

import requests

# Part A — Guarded Calculator

def safe_divide(a, b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

# Test
print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))

# Part B — Guarded File Reader
def read_file_safe(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    finally:
        print("File operation attempt complete.")

# Test
print(read_file_safe("python-assignment-part3/python_notes.txt"))
print(read_file_safe("python-assignment-part3/ghost_file.txt"))

# Part C — Robust API Calls

def fetch_products():
    try:
        response = requests.get("https://dummyjson.com/products?limit=10", timeout=5)
        return response.json()
    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")
    except Exception as e:
        print("Error: ", e)

def add_product():
    try:
        post_url = "https://dummyjson.com/products/add"
        new_product = {
        "title": "My Custom Product",
        "price": 999,
        "category": "electronics",
        "description": "A product I created via API"
        }

        response = requests.post(post_url, json=new_product, timeout=5)
        return response.json()
    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")
    except Exception as e:
        print("Error: ", e)

print("Fetch Product: ", fetch_products())
print("Add Product: ", add_product())

# Part D — Input Validation Loop:
while True:
    input_text = input("\nEnter a product ID to look up (1–100), or 'quit' to exit: ")

    if input_text.lower() == "quit":
        break

    if not input_text.isdigit():
        print("Invalid input. Please enter a number.")
        continue

    id = int(input_text)
    if id < 1 or id > 100:
        print("Please enter a number between 1 and 100")
        continue

    try:
        response = requests.get(f"https://dummyjson.com/products/{id}", timeout=5)

        if response.status_code == 404:
            print("Product not found.")
        elif response.status_code == 200:
            data = response.json()
            print(f"Title: {data['title']} & Price: ${data['price']}")
    
    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")
    except Exception as e:
        print("Error: ", e)