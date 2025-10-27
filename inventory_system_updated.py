import json
import logging
from datetime import datetime

# Global variable
stock_data = {}

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")


def add_item(item="default", qty=0, logs=None):
    """Add quantity to an item in stock."""
    if logs is None:
        logs = []

    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning("Invalid item or quantity type in add_item()")
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")
    logging.info("Added %d of %s", qty, item)


def remove_item(item, qty):
    """Remove quantity from an item in stock."""
    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning("Invalid item or quantity type in remove_item()")
        return

    if item in stock_data:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
            logging.info("%s removed from inventory", item)
    else:
        logging.warning("Attempt to remove non-existing item: %s", item)


def get_qty(item):
    """Return quantity of a stock item."""
    return stock_data.get(item, 0)


def load_data(file_name="inventory.json"):
    """Load stock data from JSON file."""
    global stock_data
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            stock_data = json.load(file)
    except FileNotFoundError:
        logging.warning("File not found. Using empty inventory.")
        stock_data = {}
    except json.JSONDecodeError:
        logging.error("Invalid JSON. Using empty inventory.")
        stock_data = {}


def save_data(file_name="inventory.json"):
    """Save stock data to a JSON file."""
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(stock_data, file)


def print_data():
    """Print stock list."""
    print("Items Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """Return list of items below threshold stock."""
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    """Main inventory operations."""
    add_item("apple", 10)
    add_item("banana", -2)  # Test case
    add_item("orange", 3)

    remove_item("apple", 3)
    remove_item("orange", 1)

    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())

    save_data()
    load_data()
    print_data()


if __name__ == "__main__":
    main()
