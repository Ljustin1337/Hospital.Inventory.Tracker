"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json

class MedSupply:
    """
    Medical supply tracked for community health clinic operations.

    Supports Priya in preventing mid-appointment stockouts of critical items
    and surfacing low-stock items within each supply category. Also flags
    malformed transaction log entries so invalid lines cannot alter inventory
    counts.

    Operational Expectations:
    - Category Stock Transparency: Tracks on-hand and low-stock quantities,
      using thresholds by supply category (such as PPE, Wound Care, Medication,
      and Equipment).
    - Data Integrity: Flags misspelled commands, missing or non-numeric
      quantities, extra fields in rows, and impossible removals rather than
      silently changing counts.
    """

    def __init__(self, name, quantity, category, min_stock=10, is_active=True):
        self.name = name
        self.quantity = quantity
        self.category = category
        self.min_stock = min_stock
        self.is_active = is_active
    
    """
    Set up a new supply item with a starting count, 
    status and catergory. While setting the minimn stock of 10
    is set to active unless said otherwise.
    """
        # TODO: add your own parameters (self, plus each attribute you're
        # tracking) and store each one as self.whatever = whatever.
      
    min_stock = 10

    def is_low_stock(self):
        return self.quantity <= self.min_stock
  
glove_m= MedSupply("Nitrile Exam Gloves (M)",48, "PPE")

glove_l= MedSupply("Nitrile Exam Gloves (L)",15, "PPE")

print("Prior Changes:")
print(f" glove_m: qty={glove_m.quantity}, low={glove_m.is_low_stock()}")
print(f" glove_m: qty={glove_l.quantity}, low={glove_l.is_low_stock()}")

glove_m.quantity= 2

print("Changed glove(m) to 2:")
print(f" glove_m: qty={glove_m.quantity}, low={glove_m.is_low_stock()}")
print(f" glove_l: qty={glove_l.quantity}, low={glove_l.is_low_stock()}")

"""
    This method returns true if the stock ever hits the min stock
    so these items will stand out when restocking comes around
    and returns false of stock is above the needed threshold. 
"""
        # TODO: return True or False. Your stakeholder didn't say what
        # "low" means, so decide, and write down the assumption in
        # REFLECTION.md's "Assumptions" section.

def read_batch_file(filepath):
    """Read the batch file at `filepath` and return a list of its lines
    (strings), unchanged. Deciding whether a line is usable happens in
    validate_line(), not here. Use this docstring as the model for the
    ones you write below: what the function does, what it takes, and what
    it returns. 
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
            

 
    # TODO: implement. One choice worth making on purpose: a quantity can
    # be present but not a number ("five"). 
    # Wrap int(quantity) in a
    # try/except ValueError. That asks Python "did this work?" instead
    # of trying to predict every way it could fail.
    


def process_transactions(lines):
    """Process raw inventory log lines and apply valid updates to MedSupply objects.
    Takes a list of transaction lines. Prints a reason for each invalid line then returns a dictionary that maps out item name to their updated object.
    """
    inventory = {}
    
    for line_number, line in enumerate(lines, start=1):
        if not validate_line(line):
            print(f"Skipped Row {line_number}: Invalid >>> {line.strip()!r}")
            continue

        parts = [part.strip() for part in line.split(",")]
        command = parts[0]

        if command == "ADD":
            _, item_name, qty_str, category = parts
            qty = int(qty_str)
            if item_name in inventory:
                inventory[item_name].quantity += qty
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
            _ = inventory.get(item_name)
    return inventory



     
    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.
    pass


def find_item(items, name):
    """TODO: write your own docstring."""
    # TODO: implement
    pass


def export_to_json(items, filepath="inventory.json"):
    """TODO: write your own docstring. json.dump can't write your objects
    directly, so turn each one into a dict first."""
    # TODO: implement
    pass


def print_summary(items):
    """TODO: write your own docstring."""
    # TODO: implement. This one only prints, so it doesn't need to return
    # anything.
    pass


# TODO: point this at the data file for the scenario you chose.
lines = read_batch_file("/Users/jlee333/Desktop/Python Project 1/Hospital.Inventory.Tracker/starter/healthcare_transactions.txt")
items = process_transactions(lines)
print_summary(items)
export_to_json(items)
