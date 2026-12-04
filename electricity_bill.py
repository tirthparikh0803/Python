# Electricity Bill Calculator – Progressive Slab Calculation
print("=" * 42)
print("       ELECTRICITY BILL CALCULATOR")
print("=" * 42)

customer_name = input("Enter customer name: ").strip()
customer_id = input("Enter customer ID: ").strip()

try:
    units = float(input("Enter electricity units consumed: "))

    if not customer_name or not customer_id:
        print("Customer name and ID cannot be empty.")
    elif units < 0:
        print("Error: Negative units are not accepted.")
    else:
        if units <= 100:
            bill = units * 3
        elif units <= 200:
            bill = (100 * 3) + ((units - 100) * 5)
        elif units <= 300:
            bill = (100 * 3) + (100 * 5) + ((units - 200) * 7)
        else:
            bill = (100 * 3) + (100 * 5) + (100 * 7) + ((units - 300) * 10)

        print("\n" + "=" * 42)
        print("             ELECTRICITY BILL")
        print("=" * 42)
        print(f"Customer Name : {customer_name}")
        print(f"Customer ID   : {customer_id}")
        print(f"Units Consumed: {units:g}")
        print("-" * 42)
        print(f"Total Amount  : ₹{bill:.2f}")
        print("=" * 42)
        print("              THANK YOU!")
except ValueError:
    print("Please enter a valid number of units.")
