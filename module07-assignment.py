# Module 7 Assignment: Organizing Data with Lists and Tuples
# TechElectronics Inventory Tracking System

# Create product tuples
product1 = ("P001", "VAR Replay Tablet", 799.9, 6, "Tablets")
product2 = ("P002", "Match Analysis Laptop", 1299.99, 4, "Laptops")
product3 = ("P003", "Stadium Noise Headphones", 199.99, 12, "Audio")
product4 = ("P004", "Referee Smartwatch", 249.99, 8, "Wearables")
product5 = ("P005", "Team Communication Headset", 349.99, 10, "Audio")

# Create inventory list
inventory = [product1, product2, product3, product4, product5]

# Display all products
print("\nCurrent Inventory:")
print("-" * 60)

for product in inventory:
    print(product)

# Access specific elements
print("\n\nAccessing Specific Products:")
print("-" * 60)

first_product = inventory[0]
last_product = inventory[-1]
third_product_name = inventory[2][1]
second_price = inventory[1][2]
second_quantity = inventory[1][3]

print("First Product:", first_product)
print("Last Product:", last_product)
print("Third product name:", third_product_name)
print("Second Product Price:", second_price)
print("Second Product Quantity:", second_quantity)

# Slicing subsets
print("\n\nProduct Subsets using Slicing:")
print("-" * 60)

first_three = inventory[:3]
middle_products = inventory[2:5]
all_except_first = inventory[1:]

print("First three:", first_three)
print("Middle products:", middle_products)
print("All except first:", all_except_first)

# Add new products
product6 = ("P006", "Smartphone X", 899.99, 7, "Mobile Phones")
product7 = ("P007", "Gaming Laptop", 1599.99, 3, "Laptops")

inventory.append(product6)
inventory.append(product7)

print("\n\nAdding New Products:")
print("-" * 60)

for product in inventory:
    print(product)

# Remove a product
removed_product = inventory.pop(2)

print("\n\nRemoving a Product:")
print("-" * 60)

print("Removed:", removed_product)

for product in inventory:
    print(product)

# Insert product
product8 = ("P008", "Wireless Earbuds", 149.99, 15, "Audio")
inventory.insert(1, product8)

print("\n\nInserting a Product:")
print("-" * 60)

for product in inventory:
    print(product)

# Redo access and slicing after modifications
first_product = inventory[0]
last_product = inventory[-1]
third_product_name = inventory[2][1]
second_price = inventory[1][2]
second_quantity = inventory[1][3]

first_three = inventory[:3]
middle_products = inventory[2:5]
all_except_first = inventory[1:]

# Category lists
mobile_phones = []
laptops = []
audio = []
wearables = []
tablets = []

for product in inventory:
    if product[4] == "Mobile Phones":
        mobile_phones.append(product)
    elif product[4] == "Laptops":
        laptops.append(product)
    elif product[4] == "Audio":
        audio.append(product)
    elif product[4] == "Wearables":
        wearables.append(product)
    elif product[4] == "Tablets":
        tablets.append(product)

print("\n\nProducts by Category:")
print("-" * 60)

print("Mobile Phones:", mobile_phones)
print("Laptops:", laptops)
print("Audio:", audio)

# Inventory statistics
total_products = len(inventory)
total_value = sum(product[2] * product[3] for product in inventory)

product_names = [product[1] for product in inventory]
product_prices = [product[2] for product in inventory]

print("\n\nInventory Statistics:")
print("-" * 60)

print("Total products:", total_products)
print("Total value:", total_value)
print("Product names:", product_names)
print("Product prices:", product_prices)

# Expensive products
expensive_products = [product for product in inventory if product[2] > 500]

print("\n\nExpensive Products (> $500):")
print("-" * 60)

print(expensive_products)

# Low stock
low_stock = [product for product in inventory if product[3] < 5]

print("\n\nLow Stock Alert (< 5 units):")
print("-" * 60)

print(low_stock)

# Price lists
original_prices = [product[2] for product in inventory]
discounted_prices = [price * 0.9 for price in original_prices]

print("\n\nPrice Lists:")
print("-" * 60)

print("Original:", original_prices)
print("Discounted:", discounted_prices)

# Name formatting
uppercase_names = [product[1].upper() for product in inventory]
product_codes = [product[0][:3] + product[1][:3] for product in inventory]

print("\n\nFormatted Product Names:")
print("-" * 60)

print("Uppercase:", uppercase_names)
print("Codes:", product_codes)

# Loop analysis
mobile_count = 0
laptop_value = 0
most_expensive = inventory[0]

for product in inventory:
    if product[4] == "Mobile Phones":
        mobile_count += 1
    if product[4] == "Laptops":
        laptop_value += product[2] * product[3]
    if product[2] > most_expensive[2]:
        most_expensive = product

print("\n\nLoop-Based Analysis:")
print("-" * 60)

print("Mobile phone count:", mobile_count)
print("Total laptop value:", laptop_value)
print("Most expensive:", most_expensive)

# Conditionals
restock_list = []
high_value_items = []

price_ranges = {"under_100": 0, "100_to_500": 0, "over_500": 0}

for product in inventory:
    price = product[2]
    quantity = product[3]

    if quantity < 5:
        restock_list.append(product)

    if price > 500 and quantity > 10:
        high_value_items.append(product)

    if price < 100:
        price_ranges["under_100"] += 1
    elif price <= 500:
        price_ranges["100_to_500"] += 1
    else:
        price_ranges["over_500"] += 1

print("\n\nConditional Analysis:")
print("-" * 60)

print("Restock list:", restock_list)
print("High value items:", high_value_items)
print("Price ranges:", price_ranges)

# Functions
def calculate_product_value(product):
    return product[2] * product[3]

def find_products_by_category(inventory, category):
    return [product for product in inventory if product[4] == category]

def apply_discount(inventory, discount_percent):
    discounted = []
    for product in inventory:
        new_price = product[2] * (1 - discount_percent / 100)
        discounted.append((product[0], product[1], new_price, product[3], product[4]))
    return discounted

print("\n\nFunction-Based Operations:")
print("-" * 60)

total_inventory_value = sum(calculate_product_value(p) for p in inventory)

audio_products = find_products_by_category(inventory, "Audio")

discount_inventory = apply_discount(inventory, 15)

print("Total inventory value:", total_inventory_value)
print("Audio products:", audio_products)
print("15% discount inventory:", discount_inventory)

# Inventory report
def generate_inventory_report(inventory):

    total_products = len(inventory)

    total_value = sum(product[2] * product[3] for product in inventory)

    categories = list(set(product[4] for product in inventory))

    low_stock = [product for product in inventory if product[3] < 5]

    average_price = sum(product[2] for product in inventory) / len(inventory)

    return {
        "total_products": total_products,
        "total_value": total_value,
        "categories": categories,
        "low_stock": low_stock,
        "average_price": average_price
    }

report = generate_inventory_report(inventory)

print("\n\nComprehensive Inventory Report:")
print("-" * 60)

print(report)
