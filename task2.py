product_categories = ["Electronics", "Accessories", "Electronics", "Hardware", "Accessories"]
categories_set = set(product_categories)
print("Initial Categories Set:", categories_set)
categories_set.add("Networking") 
categories_set.add("Electronics")
print("After adding categories:", categories_set)
check_cat = "Hardware"
exists = check_cat in categories_set
print(f"Kya '{check_cat}' set mein hai?:", exists)
print("Total Unique Categories:", len(categories_set))