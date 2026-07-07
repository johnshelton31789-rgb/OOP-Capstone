

# ================= CLASS =================

class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        self.country = country
        self.code = code
        self.product = product
        self.cost = int(cost)
        self.quantity = int(quantity)

    def get_cost(self):
        return self.cost

    def get_quantity(self):
        return self.quantity

    def __str__(self):
        return f"{self.country}, {self.code}, {self.product}, {self.cost}, {self.quantity}"


# ============== SHOE LIST ==============

shoe_list = []


# ============== FUNCTIONS ==============

def read_shoes_data():
    try:
        with open("inventory.txt", "r") as file:
            next(file)  # skip header

            for line in file:
                try:
                    country, code, product, cost, quantity = [x.strip() for x in line.split(",")]
                    shoe = Shoe(country, code, product, cost, quantity)
                    shoe_list.append(shoe)

                except ValueError:
                    print(f"Skipping invalid line: {line}")

        print("✅ Data loaded successfully.")

    except FileNotFoundError:
        print("❌ inventory.txt not found.")


def capture_shoes():
    country = input("Country: ")
    code = input("Code: ")
    product = input("Product: ")
    cost = int(input("Cost: "))
    quantity = int(input("Quantity: "))

    shoe = Shoe(country, code, product, cost, quantity)
    shoe_list.append(shoe)

    print("✅ Shoe added.")


def view_all():
    if not shoe_list:
        print("No data loaded.")
        return

    print("\n===== SHOE INVENTORY =====")
    print("Country | Code | Product | Cost | Quantity")
    print("-" * 60)

    for shoe in shoe_list:
        print(f"{shoe.country} | {shoe.code} | {shoe.product} | {shoe.cost} | {shoe.quantity}")

def re_stock():
    if not shoe_list:
        print("No data available.")
        return

    lowest = min(shoe_list, key=lambda x: x.quantity)

    print("\n📉 Lowest stock item:")
    print(lowest)

    choice = input("Restock this item? (y/n): ").lower()

    if choice == "y":
        add = int(input("Enter quantity to add: "))
        lowest.quantity += add
        print("✅ Stock updated.")
    else:
        print("No changes made.")


def search_shoe():
    code = input("Enter shoe code: ")

    for shoe in shoe_list:
        if shoe.code == code:
            print("\n✅ Shoe found:")
            print(shoe)
            return shoe

    print("❌ Shoe not found.")


def value_per_item():
    print("\n📊 VALUE REPORT")
    print("Product | Code | Total Value")
    print("-" * 40)

    for shoe in shoe_list:
        value = shoe.cost * shoe.quantity
        print(f"{shoe.product} | {shoe.code} | {value}")


def highest_qty():
    if not shoe_list:
        print("No data available.")
        return

    highest = max(shoe_list, key=lambda x: x.quantity)

    print("\n🔥 Highest quantity (FOR SALE ITEM):")
    print(highest)


def update_file():
    with open("inventory.txt", "w") as file:
        file.write("Country,Code,Product,Cost,Quantity\n")

        for shoe in shoe_list:
            file.write(f"{shoe.country},{shoe.code},{shoe.product},{shoe.cost},{shoe.quantity}\n")


# ============== MENU ==============

def menu():
    read_shoes_data()

    while True:
        print("""
================ INVENTORY MENU ================
1. View all shoes
2. Add shoe
3. Search shoe
4. Restock lowest item
5. Value per item
6. Highest quantity item
7. Save changes to file
0. Exit
================================================
""")

        choice = input("Choose option: ")

        if choice == "1":
            view_all()

        elif choice == "2":
            capture_shoes()

        elif choice == "3":
            search_shoe()

        elif choice == "4":
            re_stock()

        elif choice == "5":
            value_per_item()

        elif choice == "6":
            highest_qty()

        elif choice == "7":
            update_file()
            print("💾 File updated.")

        elif choice == "0":
            print("Exiting program...")
            break

        else:
            print("❌ Invalid option")


# ============== RUN PROGRAM ==============

menu()