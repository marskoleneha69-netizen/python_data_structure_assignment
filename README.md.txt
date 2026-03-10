# Store Inventory System - Python Assignment
# Tasks: Lists, Tuples, Sets, and Dictionaries

# Task 1: Lists and Tuples
print("=" * 50)
print("TASK 1: Lists and Tuples")
print("=" * 50)

# List of 6 products
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Desk"]
print(f"Product List: {products}")

# Tuple with product details (name, price, category)
product_tuple = ("Laptop", 999.99, "Electronics")
print(f"Product Tuple: {product_tuple}")

# Add new items to the list
products.append("USB Cable")
products.extend(["Charger", "Speaker"])
print(f"Updated List: {products}")

# Task 2: Product Categories (Sets)
print("\n" + "=" * 50)
print("TASK 2: Product Categories (Sets)")
print("=" * 50)

categories = {"Electronics", "Furniture", "Accessories", "Electronics", "Furniture"}
print(f"Unique Categories (Set): {categories}")
print(f"No duplicates allowed in Sets!")

# Task 3: Product Prices (Dictionaries)
print("\n" + "=" * 50)
print("TASK 3: Product Prices (Dictionaries)")
print("=" * 50)

prices = {
    "Laptop": 999.99,
    "Mouse": 29.99,
    "Keyboard": 79.99,
    "Monitor": 299.99,
    "Headphones": 149.99,
    "Desk": 399.99
}
print(f"Product Prices: {prices}")

# Change a price
prices["Mouse"] = 24.99
print(f"Updated Mouse price: {prices['Mouse']}")

# Add new item
prices["USB Cable"] = 9.99
print(f"Added USB Cable: {prices['USB Cable']}")

# Delete an item
del prices["Desk"]
print(f"Removed Desk from inventory")

# Calculate average price
average_price = sum(prices.values()) / len(prices)
print(f"Average Price: ${average_price:.2f}")

# Task 4: Combined Tasks
print("\n" + "=" * 50)
print("TASK 4: Combined Tasks")
print("=" * 50)

# Catalog with product details
catalog = [
    ("Laptop", 999.99, "Electronics"),
    ("Mouse", 24.99, "Accessories"),
    ("Keyboard", 79.99, "Accessories"),
    ("Monitor", 299.99, "Electronics"),
    ("Headphones", 149.99, "Electronics"),
    ("USB Cable", 9.99, "Accessories")
]

# Group products by category
category_products = {}
for product, price, category in catalog:
    if category not in category_products:
        category_products[category] = []
    category_products[category].append(product)

print("Products by Category:")
for category, items in category_products.items():
    print(f"  {category}: {items}")

# Find category with most products
max_category = max(category_products, key=lambda x: len(category_products[x]))
print(f"\nCategory with most products: {max_category} ({len(category_products[max_category])} products)")