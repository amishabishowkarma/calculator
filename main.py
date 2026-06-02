from read import read_inventory, display_inventory
from operations import sell_medicine, restock_medicine


def main():

    while True:
        print("\nMEDSTORE SYSTEM")
        print("1.View Inventory")
        print("2. Sell Medicine")
        print("3. Restock Medicine")
        print("4. Exit")

        choice = input("Enter choice: ")

        medicines = read_inventory()

        if choice == "1":
            display_inventory(medicines)

        elif choice == "2":
            customer = input("Customer: ")
            cart = []

            while True:
                name = input("Medicine: ")

                # ---------------- QUANTITY VALIDATION ----------------
                while True:
                    try:
                        qty = int(input("Quantity: "))

                        if qty <= 0:
                            print(" Invalid quantity! Number must be positive.")
                            continue

                        break

                    except ValueError:
                        print(" Invalid input! Please enter a numeric value.")

                # ---------------- UNIT VALIDATION ----------------
                while True:
                    unit = input("Unit (tablet/strip): ").lower()

                    if unit not in ["tablet", "strip"]:
                        print(" Invalid unit! Use 'tablet' or 'strip' only.")
                        continue

                    break

                cart.append([name, qty, unit])

                if input("More? (y/n): ").lower() != "y":
                    break

            sell_medicine(medicines, cart, customer)

        elif choice == "3":
            supplier = input("Supplier: ")
            cart = []

            while True:
                name = input("Medicine: ")

                # ---------------- QUANTITY VALIDATION ----------------
                while True:
                    try:
                        qty = int(input("Quantity: "))

                        if qty <= 0:
                            print(" Invalid quantity! Number must be positive.")
                            continue

                        break

                    except ValueError:
                        print(" Invalid input! Please enter a numeric value.")

                # ---------------- UNIT VALIDATION ----------------
                while True:
                    unit = input("Unit (tablet/strip): ").lower()

                    if unit not in ["tablet", "strip"]:
                        print(" Invalid unit! Use 'tablet' or 'strip' only.")
                        continue

                    break

                cart.append([name, qty, unit])

                if input("More? (y/n): ").lower() != "y":
                    break

            restock_medicine(medicines, cart, supplier)

        elif choice == "4":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()