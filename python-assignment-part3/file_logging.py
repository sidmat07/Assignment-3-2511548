import requests
from datetime import datetime

# Logger function
def log_error(function_name, error_type, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("python-assignment-part3/error_log.txt", "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] ERROR in {function_name}: {error_type} - {message}\n")

# Trigger a connection error
def fetch_products():
    try:
        response = requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=5)
    except requests.exceptions.ConnectionError as e:
        log_error("fetch_products", "Connection Error", str(e))

# Trigger HTTP error
def search_product(product_id):
    try:
        response = requests.get(f"https://dummyjson.com/products/{product_id}", timeout=5)

        if response.status_code != 200:
            log_error("search_product", "HTTP Error", f"{response.status_code} not found for product ID {product_id}")

    except Exception as e:
        log_error("search_product", "Excpetion", str(e))

fetch_products()
search_product(9999)

# Read and print the full contents of error_log.txt
print("\n------ Error Log Contents ------")
with open("python-assignment-part3/error_log.txt", "r", encoding="utf-8") as file:
    print(file.read())