from database import client
from orders import (
    list_orders,
    add_order,
    update_order,
    delete_order
)
from order_items import (
    list_items,
    add_item,
    update_item,
    delete_item
)


def main():
    client.admin.command("ping")
    print("Connected to MongoDB!")

    while True:
        print("\nRESTAURANT ORDERS")
        print("1. List orders")
        print("2. Add order")
        print("3. Update order status")
        print("4. Delete order")
        print("5. List order items")
        print("6. Add order item")
        print("7. Update item quantity")
        print("8. Delete order item")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            list_orders()
        elif choice == "2":
            add_order()
        elif choice == "3":
            update_order()
        elif choice == "4":
            delete_order()
        elif choice == "5":
            list_items()
        elif choice == "6":
            add_item()
        elif choice == "7":
            update_item()
        elif choice == "8":
            delete_item()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    try:
        main()
    finally:
        client.close()