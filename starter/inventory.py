"""
Command line inventory tracker for community health clinic operations.

Reads raw transaction lines from `healthcare_transactions.txt` and applies valid `ADD` and `REMOVE` updates to `MedSupply` objects
while running `SEARCH` lookups through `find_item`. Invalid rows and impossible removals are skipped with printed reasons, summaries 
are printed, and tracked inventory items are written to `inventory.json`.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""

import json

class MedSupply:
    """
    Medical supply tracked for community health clinic operations.

    Supports Priya in preventing mid-appointment stockouts of critical items and surfacing low-stock items within each supply category. Also flags malformed transaction 
    log entries so invalid lines cannot alter inventory counts.

    Operational Expectations:
    - Category Stock Transparency: Tracks on-hand and low-stock quantities, using a single threshhold of 10 for all category such as PPE, Wound Care, Medication, and Equipment.
    - Data Integrity: Flags misspelled commands, missing or non-numeric quantities, extra fields in rows, and impossible removals rather than silently changing counts.
    """

    def __init__(self, name, quantity, category, min_stock=10):
        """Set up a new supply item with a starting count, status and category. While setting the minimun stock of 10 is unless said otherwise. """

        self.name = name
        self.quantity = quantity
        self.category = category
        self.min_stock = min_stock
    
    def is_low_stock(self):
        """Returns True if the quantity is less than or equal to min_stock else returns False. (default = 10) """
        return self.quantity<= self.min_stock

def read_batch_file(filepath):
    """Open filepath in read-only UTF-8 mode and return all lines as a list of strings.

    Takes a file path string and returns the raw lines unchanged so validation and parsing happen in separate functions.
    """
    with open(filepath, "r", encoding="utf-8") as file:
        return file.readlines()

filepath = "/Users/jlee333/Desktop/Python Project 1/Hospital.Inventory.Tracker/starter/healthcare_transactions.txt"
lines = read_batch_file(filepath)

def validate_line(line):
    """Validate a transaction line, returning True if valid or False otherwise. 
    
    ADD has 4 comma-separated values: the command, a non-empty item, a positive integer quantity, and a non-empty category. 
    REMOVE has 3 values: the command, a non-empty item name, and a positive integer quantity. 
    SEARCH has 2 values: the command and a non-empty search target. 
    Any line that doesn't meet these criteria returns False. 
    """

    cleared = line.strip()
    if not cleared:
        return False

    meds = [med.strip() for med in cleared.split(",")]
    command = meds[0]

    if command == "ADD":
        if len(meds) != 4 or not meds[1] or not meds[3]:
                return False
        try:
            qty = int(meds[2])
        except ValueError:
            return False
            
        if qty <= 0:
            return False
        
        return True

    elif command == "REMOVE":
        if len(meds) != 3 or not meds[1]:
            return False
        try:
            qty = int(meds[2])
        except ValueError:
            return False   
        if qty <= 0:
            return False

        return True

    elif command == "SEARCH":
        if len(meds) != 2 or not meds[1]:
            return False   
        return True
    
    return False
        

def invalid_input(line):
    """Acquires the malformed data and returns the reason for failing.

    Uses a command lookup to check for ADD, SEARCH, and REMOVE. Depending on the error type the failure it returns the reson for failure
    (blank line, unknown command, wrong number, empty slot, or positive whole number)
    """
    
    if not line.strip():
        return "blank line"
    
    parts = [part.strip() for part in line.split(",")]
    expected = {"ADD": 4, "REMOVE": 3, "SEARCH": 2}
    command = parts[0]

    if command not in expected:
        return "Unknown Command"
    if len(parts) != expected[command]:
        return "wrong number of fields"
    if "" in parts:
        return "Empty slot"
    return "value must be a positive whole number"


def process_transactions(lines):
    """""Process raw inventory lines and apply valid updates to MedSupply objects.

    Takes a list of strings, prints skipped-line reasons, search results, and category warnings, and returns a dictionary mapping
    each item name to its updated MedSupply object.
    """
    inventory = {}
    
    for line_number, line in enumerate(lines, start=1):
        if not validate_line(line):
            print(f"Skipped Row {line_number}: {invalid_input(line)} >>> {line.strip()!r}")
            continue

        parts = [part.strip() for part in line.split(",")]
        command = parts[0]

        if command == "ADD":
            _, item_name, qty_str, category = parts
            qty = int(qty_str)
            if item_name in inventory:
                item = inventory[item_name]
                if category != item.category:
                    print(f"Warning Row {line_number}: category {category!r} conflicting "
                          f"with {item.category!r} for {item_name}: Keeping the original")
                item.quantity += qty
            else:
                inventory[item_name] = MedSupply(item_name, qty, category)

        elif command == "REMOVE":
            _, item_name, qty_str = parts
            qty = int(qty_str)
            if item_name not in inventory:
                print(f"Skipped Row {line_number}: Item not available for REMOVE >>> {item_name}")
                continue
            item = inventory[item_name] 
            if item.quantity < qty:
                print(f"Skipped Row {line_number}: Insufficient stock to reduce {qty} "
                      f"of {item_name} (have {item.quantity})")
                continue
            item.quantity -= qty

        elif command == "SEARCH":
            _, item_name = parts
            item = find_item(inventory, item_name)
            if item is None:
                print(f"Row {line_number}: SEARCH not found >>> {item_name}")
            else:
                print(f"Row {line_number}: SEARCH found {item_name} (qty {item.quantity})")
    return inventory


def find_item(inventory, name):
    """Look up name as a key in inventory and return its object, or None if not found."""   
    return inventory.get(name)    

def export_to_json(items_by_name, filepath="inventory.json"):
    """Write tracked MedSupply objects to a JSON file and return the file path.

    Take a dictionary mapping item names to MedSupply objects, convert each
    item into a plain dictionary, and write the results to filepath.
    Return the file path.
    """

    records = [
        {"name" : item.name,
        "quantity" : item.quantity,
        "category" : item.category,
        "min_stock" : item.min_stock,
        }
        for item in items_by_name.values()
    ]
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)
    return filepath    

def print_summary(items):
    """Print all tracked objects and a second list of items that need to be replenished."""  
    print("Inventory List")
    for item in items.values():
        print(f"- {item.name} ({item.category}): (Stock: {item.quantity})")

    print("\nLow Stock Items")
    for item in items.values():
        if item.is_low_stock():
            print(f"- {item.name}: (Stock: {item.quantity} (minium_qty: {item.min_stock})")

lines = read_batch_file("/Users/jlee333/Desktop/Python Project 1/Hospital.Inventory.Tracker/starter/healthcare_transactions.txt")

inventory = process_transactions(lines)
print_summary(inventory)
export_to_json(inventory)