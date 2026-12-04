"""
Task 2: Smart Pharmacy Inventory and Sales System
Topic : Loops (for, range(), conditions in loops, counters, accumulators)

Processes a number of medicines, calculates sales and remaining stock,
warns about low stock and prints a final daily report.
"""

LOW_STOCK_LIMIT = 10  # remaining stock below this needs restocking


def read_int(prompt, minimum):
    """Read a whole number that is at least `minimum`."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("  Error: please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Error: value must be at least {minimum}.")
        else:
            return value


def read_price(prompt):
    """Read a price that is greater than zero."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  Error: please enter a valid number.")
            continue
        if value <= 0:
            print("  Error: price must be greater than 0.")
        else:
            return value


def read_medicine_name():
    """Read a non-empty medicine name."""
    while True:
        name = input("  Medicine name: ").strip()
        if name:
            return name
        print("  Error: name cannot be empty.")


def main():
    print("=== Smart Pharmacy Inventory and Sales System ===\n")

    total_medicines = read_int("How many medicines to process? ", 1)

    total_revenue = 0.0      # accumulator
    restock_count = 0        # counter
    restock_list = []        # names of medicines needing restock

    # for loop + range(): one pass per medicine
    for number in range(1, total_medicines + 1):
        print(f"\n--- Medicine {number} of {total_medicines} ---")
        name = read_medicine_name()
        stock = read_int("  Current stock: ", 0)
        price = read_price("  Price per unit (Rs.): ")

        # Keep asking until quantity sold is available in stock
        while True:
            quantity = read_int("  Quantity sold: ", 0)
            if quantity > stock:
                print(f"  Error: only {stock} unit(s) in stock. Try again.")
            else:
                break

        sale_amount = quantity * price
        remaining = stock - quantity
        total_revenue += sale_amount

        print(f"  Sale amount     : Rs. {sale_amount:,.2f}")
        print(f"  Remaining stock : {remaining}")

        # Condition inside the loop: low-stock check
        if remaining < LOW_STOCK_LIMIT:
            print(f"  WARNING: Low stock for {name}! Restock needed.")
            restock_count += 1
            restock_list.append(name)

    print("\n" + "=" * 44)
    print("          DAILY PHARMACY REPORT")
    print("=" * 44)
    print(f"Medicines processed       : {total_medicines}")
    print(f"Total revenue             : Rs. {total_revenue:,.2f}")
    print(f"Medicines needing restock : {restock_count}")
    if restock_list:
        print(f"Restock list              : {', '.join(restock_list)}")
    print("=" * 44)


if __name__ == "__main__":
    main()
