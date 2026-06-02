from config import INVENTORY_FILE

def read_inventory():
    data = []
    try:
        with open(INVENTORY_FILE, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 6:
                    data.append(parts)
    except FileNotFoundError:
        print("Inventory file not found!")
    return data


def display_inventory(medicines):
    print("\nMEDICINE INVENTORY")
    print("-" * 70)
    print(f"{'Name':25}{'Brand':15}{'Stock':7}{'Tab':7}{'Strip':7}{'Size'}")
    print("-" * 70)

    for m in medicines:
        print(f"{m[0]:25}{m[1]:15}{m[2]:7}{m[3]:7}{m[4]:7}{m[5]}")
    print("-" * 70)