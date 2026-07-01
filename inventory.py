# ==============================
# INVENTORY MANAGEMENT SYSTEM
# ==============================

import json
import os

# File name to store data
FILE_NAME = "inventory.json"


# ------------------------------
# Load data from JSON file
# ------------------------------
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}


# ------------------------------
# Save data to JSON file
# ------------------------------
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


# ------------------------------
# Add product
# ------------------------------
def add_product(data):
    pid = input("Enter Product ID: ")

    if pid in data:
        print("❌ Product already exists!")
        return

    name = input("Enter Product Name: ")
    price = float(input("Enter Price: "))
    quantity = int(input("Enter Quantity: "))

    data[pid] = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    print("✅ Product added successfully!")


# ------------------------------
# View products
# ------------------------------
def view_products(data):
    if not data:
        print("❌ No products found.")
        return

    print("\n===== PRODUCT LIST =====")
    for pid, details in data.items():
        print(f"ID: {pid}")
        print(f"Name: {details['name']}")
        print(f"Price: {details['price']}")
        print(f"Quantity: {details['quantity']}")
        print("------------------------")


# ------------------------------
# Update product
# ------------------------------
def update_product(data):
    pid = input("Enter Product ID to update: ")

    if pid not in data:
        print("❌ Product not found!")
        return

    print("1. Update Price")
    print("2. Update Quantity")

    choice = input("Enter choice: ")

    if choice == "1":
        data[pid]["price"] = float(input("Enter new price: "))

    elif choice == "2":
        data[pid]["quantity"] = int(input("Enter new quantity: "))

    else:
        print("❌ Invalid choice!")
        return

    print("✅ Product updated successfully!")


# ------------------------------
# Delete product
# ------------------------------
def delete_product(data):
    pid = input("Enter Product ID to delete: ")

    if pid in data:
        del data[pid]
        print("✅ Product deleted successfully!")
    else:
        print("❌ Product not found!")


# ------------------------------
# MAIN MENU
# ------------------------------
def main():
    data = load_data()

    while True:
        print("\n====== INVENTORY MENU ======")
        print("1. Add Product")
        print("2. View Products")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_product(data)

        elif choice == "2":
            view_products(data)

        elif choice == "3":
            update_product(data)

        elif choice == "4":
            delete_product(data)

        elif choice == "5":
            save_data(data)
            print("👋 Exiting... Data saved.")
            break

        else:
            print("❌ Invalid choice!")

        save_data(data)


# Run program
if __name__ == "__main__":
    main()