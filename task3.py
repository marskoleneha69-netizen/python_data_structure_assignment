price_dict = {
    "Laptop": 45000,
    "Mouse": 500,
    "Keyboard": 1200,
    "Monitor": 8000,
    "USB Cable": 250,
    "Webcam": 1500
}
price_dict["Headphones"] = 2000
price_dict["Mouse"] = 550  
product_to_remove = "USB Cable"
if product_to_remove in price_dict:
    del price_dict[product_to_remove]
    print(f"\n{product_to_remove} ko remove kar diya gaya hai.")
else:
    print(f"\nOops! {product_to_remove} dictionary mein nahi hai.")
total_price = sum(price_dict.values())
total_items = len(price_dict)
average_price = total_price / total_items

print("Updated Price List:", price_dict)
print(f"Average Price of all products: {average_price:.2f}")