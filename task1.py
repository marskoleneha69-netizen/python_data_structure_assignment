#product collections
products = ["laptop", "mouse", "keyboard", "monitor", "printer", "usb"]
sample_products = ("laptop", 45000, "electronics")

print("2nd product:", products[1])
print("last product:", products[-1])

# append a new item to the list
products.append("headphones")
print("updated list:", products)

# convert tuple to list to modify and back
temp_list = list(sample_products)
temp_list[1] = 48000
sample_product = tuple(temp_list)
print("update tuple:", sample_product)