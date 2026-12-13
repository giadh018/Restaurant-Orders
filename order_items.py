from bson import Decimal128
from decimal import Decimal, InvalidOperation
from database import db, read_id


def list_items():
    print("\nORDER ITEMS")

    for item in db.order_items.find():
        print(
            f"ID: {item['_id']} | "
            f"Order: {item['order_id']} | "
            f"Item: {item['item_name']} | "
            f"Quantity: {item['quantity']} | "
            f"Price: {item['unit_price']}"
        )


def add_item():
    order_id = read_id("Order ID: ")

    if order_id is None:
        return

    if db.orders.find_one({"_id": order_id}) is None:
        print("Order not found.")
        return

    item_name = input("Item name: ").strip()

    if not item_name:
        print("Item name cannot be empty.")
        return

    try:
        quantity = int(input("Quantity: "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        return

    try:
        price = Decimal(input("Unit price (e.g. 14.90): ").strip())

        if not price.is_finite() or price < 0:
            print("Price must be a non-negative number.")
            return

        unit_price = Decimal128(price)
    except (InvalidOperation, ValueError, OverflowError):
        print("Invalid price. Use a decimal point, e.g. 14.90.")
        return

    item = {
        "order_id": order_id,
        "item_name": item_name,
        "quantity": quantity,
        "unit_price": unit_price
    }

    result = db.order_items.insert_one(item)
    print(f"Item created. ID: {result.inserted_id}")


def update_item():
    item_id = read_id("Item ID: ")

    if item_id is None:
        return

    try:
        quantity = int(input("New quantity: "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        return

    result = db.order_items.update_one(
        {"_id": item_id},
        {"$set": {"quantity": quantity}}
    )

    if result.matched_count == 0:
        print("Item not found.")
    else:
        print("Item quantity saved.")


def delete_item():
    item_id = read_id("Item ID: ")

    if item_id is None:
        return

    result = db.order_items.delete_one({"_id": item_id})

    if result.deleted_count == 0:
        print("Item not found.")
    else:
        print("Item deleted.")