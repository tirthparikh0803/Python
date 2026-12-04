# Task 4: Shopping Bill Calculator
product = input("Enter product name: ").strip()

try:
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))
    discount = float(input("Enter discount percentage: "))

    if not product:
        print("Product name cannot be empty.")
    elif price < 0 or quantity < 0 or not 0 <= discount <= 100:
        print("Invalid input. Check price, quantity and discount.")
    else:
        subtotal = price * quantity
        discount_amount = subtotal * discount / 100
        final_amount = subtotal - discount_amount

        print("\n----- SHOPPING BILL -----")
        print("Product:", product)
        print("Price:", f"₹{price:.2f}")
        print("Quantity:", quantity)
        print("Subtotal:", f"₹{subtotal:.2f}")
        print("Discount:", f"₹{discount_amount:.2f}")
        print("Final payable amount:", f"₹{final_amount:.2f}")
except ValueError:
    print("Please enter valid numeric values for price, quantity and discount.")
