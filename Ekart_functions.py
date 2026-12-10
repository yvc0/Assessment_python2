
# E-Commerce Shopping Management System

products = {
    1: {"name": "Laptop", "price": 50000},
    2: {"name": "Mobile", "price": 20000},
    3: {"name": "Headphones", "price": 2000},
    4: {"name": "Keyboard", "price": 1000},
    5: {"name": "Mouse", "price": 500}
}

cart = []


# Function 1: Display Products
def display_products():
    print("\n----- AVAILABLE PRODUCTS -----")

    for product_id, details in products.items():
        print(product_id, details["name"],
              "Rs.", details["price"])


# Function 2: Add Products to Cart
def add_to_cart():
    display_products()

    product_id = int(input("\nEnter Product ID: "))
    quantity = int(input("Enter Quantity: "))

    if product_id in products and quantity > 0:

        item = products[product_id]

        cart.append({
            "name": item["name"],
            "price": item["price"],
            "quantity": quantity
        })

        print("Product Added Successfully!")

    else:
        print("Invalid Product ID or Quantity")


# Function 3: View Shopping Cart
def view_cart():

    if len(cart) == 0:
        print("\nYour Cart is Empty")
        return

    print("\n----- SHOPPING CART -----")

    for item in cart:
        print(
            item["name"],
            "Price:", item["price"],
            "Quantity:", item["quantity"]
        )


# Function 4: Calculate Total
def calculate_total():

    total = 0

    for item in cart:
        total += item["price"] * item["quantity"]

    return total


# Function 5: Apply Discount
def apply_discount(total):

    if total >= 50000:
        discount = total * 0.20

    elif total >= 20000:
        discount = total * 0.10

    elif total >= 5000:
        discount = total * 0.05

    else:
        discount = 0

    return discount


# Function 6: Generate Bill
def generate_bill():

    if len(cart) == 0:
        print("Please add products before checkout.")
        return

    total = calculate_total()
    discount = apply_discount(total)
    final_amount = total - discount

    print("\n========== FINAL BILL ==========")

    view_cart()

    print("\nTotal Amount:", total)
    print("Discount:", discount)
    print("Final Amount:", final_amount)

    print("\nThank You For Shopping!")


# Main Program
while True:

    print("\n===== E-COMMERCE APPLICATION =====")
    print("1. Display Products")
    print("2. Add to Cart")
    print("3. View Cart")
    print("4. Checkout")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        display_products()

    elif choice == "2":
        add_to_cart()

    elif choice == "3":
        view_cart()

    elif choice == "4":
        generate_bill()

    elif choice == "5":
        print("Thank You! Visit Again.")
        break

    else:
        print("Invalid Choice")
