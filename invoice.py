import os
from datetime import datetime
from config import BILLS_DIR


def generate_invoice(title, items, total, name):

    if not os.path.exists(BILLS_DIR):
        os.makedirs(BILLS_DIR)

    filename = os.path.join(
        BILLS_DIR,
        f"{title}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    )

    now = datetime.now()

    with open(filename, "w", encoding="utf-8") as f:

        f.write("MEDSTORE PVT. LTD.\n")
        f.write("INVOICE\n")
        f.write("=" * 70 + "\n")
        f.write(f"Date  : {now.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Name  : {name}\n")
        f.write("-" * 70 + "\n")

        f.write(f"{'Medicine':20}{'Qty':12}{'Price':15}{'Discount':15}{'Total':15}\n")
        f.write("-" * 70 + "\n")

        for b in items:

            if isinstance(b, list) and len(b) >= 5:
                f.write(
                    f"{b[0]:20}"
                    f"{b[1]:12}"
                    f"{b[2]:15}"
                    f"{b[3]:15}"
                    f"{b[4]:15}\n"
                )

        f.write("-" * 70 + "\n")
        f.write(f"{'GRAND TOTAL:':<62}Rs. {total:.2f}\n")
        f.write("=" * 70 + "\n")

    # SCREEN OUTPUT
    print("\nMEDSTORE PVT. LTD.")
    print("INVOICE")
    print("=" * 70)
    print(f"Date  : {now.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Name  : {name}")
    print("-" * 70)

    print(f"{'Medicine':20}{'Qty':12}{'Price':15}{'Discount':15}{'Total':15}")
    print("-" * 70)

    for b in items:
        if isinstance(b, list) and len(b) >= 5:
            print(
                f"{b[0]:20}"
                f"{b[1]:12}"
                f"{b[2]:15}"
                f"{b[3]:15}"
                f"{b[4]:15}"
            )

    print("-" * 70)
    print(f"{'GRAND TOTAL:':<62}Rs. {total:.2f}")
    print("=" * 70)

    print("\nSaved at:", filename)

    return filename