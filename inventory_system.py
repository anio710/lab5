import json
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

# Global variable
stock_data = {}


def addItem(item="default", qty=0, logs=None):
    """
    Add items to the inventory.
    
    Args:
        item (str): Name of the item to add
        qty (int): Quantity to add (must be non-negative)
        logs (list): Optional log list to track operations
    
    Raises:
        TypeError: If item is not a string
        ValueError: If quantity is negative or not an integer
    """
    if logs is None:
        logs = []
    
    if not isinstance(item, str):
        logging.error("Item must be a string")
        return
    
    if not isinstance(qty, int):
        logging.error("Quantity must be an integer")
        return
    
    if qty < 0:
        logging.warning(f"Negative quantity ({qty}) ignored for item '{item}'")
        return
    
    if not item:
        return
    
    stock_data[item] = stock_data.get(item, 0) + qty
    log_message = f"{datetime.now()}: Added {qty} of {item}"
    logs.append(log_message)
    logging.info(log_message)


def removeItem(item, qty):
    """
    Remove items from the inventory.
    
    Args:
        item (str): Name of the item to remove
        qty (int): Quantity to remove
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        if item not in stock_data:
            logging.warning(f"Item '{item}' not found in inventory")
            return False
        
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
        return True
    except KeyError:
        logging.error(f"Error: Item '{item}' not found in inventory")
        return False


def getQty(item):
    """
    Get the quantity of an item in inventory.
    
    Args:
        item (str): Name of the item
    
    Returns:
        int: Quantity of the item (0 if not found)
    """
    return stock_data.get(item, 0)


def loadData(file="inventory.json"):
    """
    Load inventory data from a JSON file.
    
    Args:
        file (str): Path to the JSON file
    """
    global stock_data
    try:
        with open(file, "r") as f:
            stock_data = json.load(f)
        logging.info(f"Data loaded from {file}")
    except FileNotFoundError:
        logging.warning(f"File {file} not found. Starting with empty inventory.")
        stock_data = {}
    except json.JSONDecodeError:
        logging.error(f"Invalid JSON in {file}. Starting with empty inventory.")
        stock_data = {}


def saveData(file="inventory.json"):
    """
    Save inventory data to a JSON file.
    
    Args:
        file (str): Path to the JSON file
    """
    try:
        with open(file, "w") as f:
            json.dump(stock_data, f, indent=2)
        logging.info(f"Data saved to {file}")
    except IOError as e:
        logging.error(f"Error saving data: {e}")


def printData():
    """
    Print a formatted report of all items in inventory.
    """
    print("\n" + "="*40)
    print("Items Report")
    print("="*40)
    if not stock_data:
        print("No items in inventory")
    else:
        for item, qty in stock_data.items():
            print(f"{item} -> {qty}")
    print("="*40 + "\n")


def checkLowItems(threshold=5):
    """
    Check for items below a specified quantity threshold.
    
    Args:
        threshold (int): Quantity threshold for low stock
    
    Returns:
        list: List of items below the threshold
    """
    result = []
    for item, qty in stock_data.items():
        if qty < threshold:
            result.append(item)
    return result


def main():
    """
    Main function to demonstrate inventory system functionality.
    """
    print("Starting Inventory System Demo\n")
    
    # Add items
    addItem("apple", 10)
    addItem("banana", 5)  # Changed from -2 to 5 (valid quantity)
    addItem("orange", 3)
    
    # This will be ignored with a warning
    addItem("grape", -2)
    
    # This will be ignored with an error
    addItem(123, 10)
    
    # Remove items
    removeItem("apple", 3)
    removeItem("orange", 1)
    
    # Try to remove non-existent item
    removeItem("mango", 1)
    
    # Check quantities
    print(f"\nApple stock: {getQty('apple')}")
    print(f"Low items (threshold=5): {checkLowItems()}")
    
    # Save and load data
    saveData()
    loadData()
    
    # Print final report
    printData()
    
    print("Demo completed successfully!")


if __name__ == "__main__":
    main()