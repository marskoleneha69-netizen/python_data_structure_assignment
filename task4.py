catalog = [
    ("Laptop", 45000, "Electronics"),
    ("Mouse", 500, "Accessories"),
    ("Keyboard", 1200, "Accessories"),
    ("Monitor", 8000, "Electronics"),
    ("Webcam", 1500, "Accessories"),
    ("Smartphone", 20000, "Electronics")
]
category_to_products = {}

for name, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = [] 
    category_to_products[category].append(name)

print("Category Map:", category_to_products)
max_category = max(category_to_products, key=lambda k: len(category_to_products[k]))

print(f"\nCategory with maximum products: {max_category}")
print("Products in this category:", category_to_products[max_category])