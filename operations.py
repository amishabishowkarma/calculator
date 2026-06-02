from config import INVENTORY_FILE
from invoice import generate_invoice

DISCOUNT_RATE = 0.05


def update_file(medicines):
    with open(INVENTORY_FILE, "w", encoding="utf-8") as f:
        for m in medicines:
            f.write(",".join(m) + "\n")


# ---------------- SELL ----------------
def sell_medicine(medicines, cart, customer):

    bill = []
    total = 0

    for name, qty, unit in cart:

        found = False

        for m in medicines:

            if name.strip().lower() in m[0].strip().lower():
                found = True

                stock = int(m[2])
                tab_price = float(m[3])
                strip_price = float(m[4])
                strip_size = int(m[5])

                discount = 0

                # STRIP
                if unit == "strip":

                    price = qty * strip_price

                    if qty >= 2:
                        discount = price * DISCOUNT_RATE

                    final = price - discount
                    reduce_stock = qty * strip_size

                # TABLET
                else:

                    price = qty * tab_price
                    final = price
                    reduce_stock = qty

                if stock < reduce_stock:
                    print("Not enough stock:", m[0])
                    break

                m[2] = str(stock - reduce_stock)

               
                bill.append([
                    m[0],
                    f"{qty} {unit}",
                    f"Rs. {price:.2f}",
                    f"Rs. {discount:.2f}",
                    f"Rs. {final:.2f}"
                ])

                total += final
                break

        if not found:
            print("Medicine not found:", name)

    if len(bill) == 0:
        print("No valid transaction → Bill not generated")
        return

    update_file(medicines)

    print("\n========= SALES BILL =========")

    print(f"{'Medicine':20}{'Qty':15}{'Price':15}{'Disc':15}{'Total':15}")
    print("-" * 80)

    for b in bill:
        print(
            f"{b[0]:20}"
            f"{b[1]:15}"
            f"{b[2]:15}"
            f"{b[3]:15}"
            f"{b[4]:15}"
        )

    print("-" * 80)
    print("GRAND TOTAL:", round(total, 2))

    generate_invoice("sale", bill, total, customer)


# ---------------- RESTOCK ----------------
def restock_medicine(medicines, cart, supplier):

    bill = []
    total = 0

    for name, qty, unit in cart:

        found = False

        for m in medicines:

            if name.strip().lower() in m[0].strip().lower():
                found = True

                stock = int(m[2])
                tab_price = float(m[3])
                strip_price = float(m[4])
                strip_size = int(m[5])

                if unit == "strip":
                    price = qty * strip_price
                    add = qty * strip_size
                else:
                    price = qty * tab_price
                    add = qty

                m[2] = str(stock + add)

                bill.append([
                    m[0],
                    f"{qty} {unit}",
                    f"Rs. {price:.2f}",
                    "Rs. 0.00",
                    f"Rs. {price:.2f}"
                ])

                total += price
                break

        if not found:
            print("Medicine not found:", name)

    if len(bill) == 0:
        print("No valid restock → Bill not generated")
        return

    update_file(medicines)

    print("\n========= RESTOCK BILL =========")

    print(f"{'Medicine':20}{'Qty':15}{'Price':15}{'Disc':15}{'Total':15}")
    print("-" * 80)

    for b in bill:
        print(
            f"{b[0]:20}"
            f"{b[1]:15}"
            f"{b[2]:15}"
            f"{b[3]:15}"
            f"{b[4]:15}"
        )

    print("-" * 80)
    print("TOTAL:", round(total, 2))

    generate_invoice("restock", bill, total, supplier)