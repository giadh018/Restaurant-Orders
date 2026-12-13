from datetime import datetime, timezone
from database import db, read_id


def list_orders():
    print("\nORDERS")

    for order in db.orders.find():
        print(
            f"ID: {order['_id']} | "
            f"Table: {order['table_number']} | "
            f"Status: {order['status']} | "
            f"Created: {order['created_at']}"
        )


def add_order():
    try:
        table_number = int(input("Table number: "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    if table_number <= 0:
        print("Table number must be greater than zero.")
        return

    order = {
        "table_number": table_number,
        "created_at": datetime.now(timezone.utc),
        "status": "pending"
    }

    result = db.orders.insert_one(order)
    print(f"Order created. ID: {result.inserted_id}")


def update_order():
    order_id = read_id("Order ID: ")

    if order_id is None:
        return

    status = input(
        "New status (pending/preparing/completed): "
    ).strip().lower()

    if status not in ["pending", "preparing", "completed"]:
        print("Invalid status.")
        return

    result = db.orders.update_one(
        {"_id": order_id},
        {"$set": {"status": status}}
    )

    if result.matched_count == 0:
        print("Order not found.")
    else:
        print("Order status saved.")


def delete_order():
    order_id = read_id("Order ID: ")

    if order_id is None:
        return

    # Keep items from referencing a deleted order
    if db.order_items.find_one({"order_id": order_id}):
        print("Delete the order's items first.")
        return

    result = db.orders.delete_one({"_id": order_id})

    if result.deleted_count == 0:
        print("Order not found.")
    else:
        print("Order deleted.")