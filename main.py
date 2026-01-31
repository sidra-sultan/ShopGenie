from datetime import datetime

name = input("Enter your name:\n")

item_li = [
    "chips", "chocolates", "juice", "sandwich", "bread", "milk", "cookies",
    "eggs", "cheese", "butter", "apple", "banana", "orange", "tomato",
    "potato", "onion", "rice", "pasta", "chicken", "fish",
    "yogurt", "cereal", "coffee", "tea", "soda", "water", "mango",
    "grapes", "carrot", "cucumber", "spinach", "lettuce", "beef",
    "sauce", "soap", "shampoo", "toothpaste", "detergent", "napkins",
    "cookies_chocolate", "peanuts"
]

item_price = [
    50, 30, 50, 150, 200, 150, 120, 10, 250, 180, 100, 40, 60, 30,
    25, 20, 80, 100, 300, 350,
    90, 200, 150, 120, 60, 30, 150,
    180, 40, 35, 30, 50, 400,
    350, 60, 220, 90, 150, 50,
    130, 70
]


print("\nEnter name of item you want to buy from the given list:")
print("Item name ----------------------- Item price")
for i in range(len(item_li)):
    print(f"{item_li[i]} ----------------------- {item_price[i]}")

flag = True
price = []
tprice = []
quantity = []
bought_items = []

while flag:
    item = input("\nEnter item name or 0 to end shopping:\n").lower()

    if item == "0":
        flag = False
        break 

    if item in item_li:
        q = int(input("Enter quantity:\n"))
        index = item_li.index(item)
        bought_items.append(item)
        quantity.append(q)
        price.append(item_price[index])
        tprice.append(q * item_price[index])
    else:
        print("Enter a valid item.")

# After shopping, ask for promo code
promo_code = "DISCOUNT20"
use_promo = input("\nDo you have a promo code? (yes/no): ").lower()
discount = 0

if use_promo == "yes":
    entered_code = input("Enter promo code: ").upper()
    if entered_code == promo_code:
        discount = 0.2  # 20% discount
        print("Promo code applied! You get 20% off.")
    else:
        print("Invalid promo code.")

# Print bill
print("\n--------- YOUR BILL ---------")
print(f"Date & Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
print("Item             Quantity     Price     TotalPrice")

total = 0
for i in range(len(bought_items)):
    print(f"{bought_items[i]:<15} {quantity[i]:<10} {price[i]:<8} {tprice[i]}")
    total += tprice[i]

# Apply discount
if discount > 0:
    discount_amount = total * discount
    total -= discount_amount
    print(f"\nDiscount Applied: 20%")

# Add tax if total > 1000
if total > 1000:
    total += 120
    print("Total Price + Tax: ", total)
else:
    print("Total Price: ", total)

print(f"\nThank you for shopping, {name}!")





