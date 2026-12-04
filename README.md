# Health Clinic Inventory Tracker 


- **Title and one-line summary:**  Command-line inventory tracker for community health clinic operations

- **Business scenario:** Priya is dealing with inventory issues and mid-appointment supply shortages. She needs a reliable report of what items are being used, as well as a system to catch malformed log lines so bad data entries never get recorded and disrupt care when the clinic is at its busiest.

- **What it does:** The script reads the clinic's daily inventory transaction logs and organizes each item into a structured supply profile (`MedSupply`). Before any updates are made to the inventory list, an automatic check verifies that each `ADD`, `REMOVE`, and `SEARCH` command is formatted correctly with valid, positive quantities. Any invalid line is skipped with a printed reason to protect data integrity. Once the script processes all valid transactions, it prints a full summary of available stock along with a separate list of items that need to be replenished. Finally, the updated inventory is exported to `inventory.json` for use by the clinic.

- **Findings:** Running the script on `healthcare_transactions.txt` produces an updated inventory count for each item and flags 24 skipped rows that failed verification. These rejections include wrong field counts, empty slots, non-numeric quantities, and impossible removals due to insufficient quantity. Using the default threshold of 10, only two supplies need to be restocked: Blood Pressure Cuffs (0) and Elastic Bandages (1).

- **Key decisions:** The class attributes selected were `name`, `quantity`, `category`, and `min_stock=10` to capture everything needed to track each supply and its quantity without unnecessary complexity. My main assumption is keeping the default threshold at 10 until we can establish category baselines. For lookups, `find_item` uses a dictionary keyed by item name. This gives an `O(1)` average time complexity to return the matching `MedSupply` object instead of scanning the whole list.

- **How to run it:** python3 starter/inventory.py 
  - Ensure you're in "Hospital.Inventory.Tracker" before running 



- **Reflection:** 2-3 bullets on what you learned and what you'd improve,
  - For the next update of this we should update the low stock items into a unique low stock per category. 
  - Having the print results being sorted accordingly 
