# Restaurant Orders

This is a simple restaurant order management app built with Python and MongoDB. You can add, view, update and delete orders and their items through a terminal menu.

## Getting started

Make sure Python 3 is installed and MongoDB is running at localhost:27017.

Install the required package:

```bash
python -m pip install -r requirements.txt
```

Start the app:

```bash
python main.py
```

## Using the app

Choose an option from the menu. Start by creating an order, then copy its ID to add items to it.

Use the item ID to update or delete an item. Enter prices with a decimal point, such as 14.90.

Delete an order's items before deleting the order itself.

The app uses the restaurant_orders database and can start with no existing data.