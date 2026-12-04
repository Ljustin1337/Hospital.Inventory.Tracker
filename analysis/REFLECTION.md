# Written Reflection

> **Instructions (delete before your final push):** this file has six
> required sections. Fill each one in based on what you actually built,
> not a generic textbook answer. Every block like this one, starting with
> **Instructions (delete before your final push)**, is guidance from us.
> **Delete each one, and every `_TODO_`, once you've written your
> answer.** Keep the `##` headings and your own writing.

## Assumptions (Question, Assumption, Risk)



1. Assumption 1
   - **Question:**  Because ADD transactions include a category while REMOVE and SEARCH commands do not, how should the system handle an ADD line that specifies a different category for an existing item, or a REMOVE/SEARCH command referencing an item that has not been added yet?
   - **Assumption:** An item's category is defined by its initial valid ADD transaction, and any subsequent ADD with a conflicting category like REMOVE/SEARCH targeting an unknown item is flagged as a warning without creating unintended inventory records.
   - **Risk:** If the transaction log uses later ADD entries to re-categorize supplies rather than treating category mismatches as errors, locking in the first category or skipping updates could make low stock reports inconsistent with actual clinic inventory.
2. Assumption 2
   - **Question:** What are the hourly and daily consumption rates for high-turn medical supplies such as gloves and gauze, how do restock lead times affect supply runway, and how does demand fluctuate based on daily or weekly patient volume?
   - **Assumption:** A standardized low-stock threshold of 10 units is applied uniformly across all inventory items to establish a consistent baseline for alerts.
   - **Risk:** A flat 10-unit threshold may be insufficient during high-volume clinic days or weeks, increasing the likelihood of stockouts on fast-moving supplies like gauze before replenishment arrives. Historical REMOVE entries in the transaction dataset can be analyzed to measure actual usage velocity and validate whether category-specific thresholds are needed.

## The 3+ edge cases you found and handled



1. **Blank line (Row 25)**
   - **Exact line:** `""` (empty line)
   - **What was wrong:** The row was left empty.
   - **What my code does:** My `validate_line()` strips the white spaces and sees the empty string to return `False`. Then `invalid_input` returns `"Blank Line"` My code skips the line then prints `Skipped Row 25: Blank Line >>> ''`.
2. **Removing a Non-Existent Item (Row 221)**
   - **Exact line:** `REMOVE,Nonexistent Item Nobody Ever Added,3`
   - **What was wrong:** The line passes format validation, but it tries to remove an item that was never added to the inventory.
   - **What my code does:** The line passes `validate_line()` since it matches a valid `REMOVE` format. However, in `process_transactions()`, the `if item_name not in inventory:` check catches it, **skips** the line, and prints `Skipped Row 221: Item not available for REMOVE >>> Nonexistent Item Nobody Ever Added`.
3. **Lowercase Command (Row 283)**
   - **Exact line:** `add,Surgical Face Masks,5,PPE`
   - **What was wrong:** `add` isn't a valid command because commands must be uppercase (`ADD`, `REMOVE`, or `SEARCH`).
   - **What my code does:** In `validate_line()`, `add` doesn't match any valid command, so the function returns `False`. Then `invalid_input()` checks `if command not in expected:` and returns `"Unknown Command"`. My code skips the line and prints `Skipped Row 283: Unknown Command >>> 'add,Surgical Face Masks,5,PPE'`.
4. **Non-numeric quantity (Row 155)**
   - **Exact line:** `ADD,Medical Tape,N/A,Wound Care`
   - **What was wrong:** The quantity field show `N/A` instead of a number.
   - **What my code does:** `validate_line()` catches the ValueError with `int()` and retruns false so the code keeps running. Then `invalid_input()` returns `"Value Must be a Positive Whole Number"`.
## Function scope
Every time a function is called it runs in its own local scope. Any variables it creates are used and then discarded once the function ends. For example, the variable name parts is reused in both invalid_input() and process_transactions() but neither function ever overwrites the other. Even with the same name, Python treats them as two completely separate variables. Instead of sharing variables directly, functions pass data in through parameters and send results back with return. If every variable were visible everywhere, invalid_input() could overwrite parts while process_transactions() was still using it and cause bugs that become a much bigger issue in the long run.

## Search complexity: linear scan vs. dict lookup

The inventory is stored in a Python dictionary (`inventory`) keyed by item name, mapping each name to its corresponding `MedSupply` object. Because each item name is unique, using a dictionary instead of a list lets us look up each item directly by its key. Inside `find_item()`, calling `inventory.get(name)` goes straight to the matching key and returns the `MedSupply` object, or returns `None` if it is not found so the script avoids a `KeyError` crash. It runs once per `SEARCH` line in the `process_transactions()` loop. This gives `find_item()` a time complexity of `O(1)` on average, because Python hashes the key and jumps directly to the item's memory slot instead of checking every item one by one. It is "on average" because a hash collision can occasionally slow a single lookup. Because the runtime does not depend on `n`, growing the inventory from 25 to 10,000 items still takes a single hash lookup per search. If those 10,000 items were stored in a list, `find_item()` would have to scan up to 10,000 items per search (`O(n)`).



## AI-assisted edge-case discovery

**Prompt I would use:** "My script expects lines formatted as ADD,item,qty,category, REMOVE,item,qty, or SEARCH,item. Brainstorm 10 realistic malformed or unexpected input lines, beyond blank lines and bad numbers, that could break a clinic inventory parser, and flag any assumptions you're unsure about." 

**How I would check its suggestions:** I would write down the result I expect for each suggested line. Then I would pass the lines into `validate_line()` and `process_transactions()` and compare the printed skip reasons and final inventory counts against my expectations. A line my code already rejects is confirmed. A line that returns `True` or crashes the script is a real gap to fix.

## One real AI prompt, checked



```text
"Don't update any of my code. What are some ways I can make it more efficient?" [pasted full analysis/inventory.py]
```


- **Technique:** **Task | Evidence | Output Constraint** The Task is `"What are some ways I can make it more efficient?"`, the Evidence is pasting my full `inventory.py` script so the AI reviewed my actual code instead of guessing, and the Output Constraint is `"Don't update any of my code"` so it only gave feedback without rewriting my file.
- **What came back:**  
  1. **Stop parsing valid lines twice.** `validate_line()` strips the line, splits it on commas, and converts the quantity with `int()`—then `process_transactions()` immediately splits and converts the exact same line all over again. [...]
  2. **Avoid re-parsing invalid lines and recreating `expected`.** When a row fails `validate_line()`, `invalid_input()` splits the line a second time and rebuilds `expected = {"ADD": 4, "REMOVE": 3, "SEARCH": 2}` on every call. [...]
  3. **Eliminate duplicate dictionary lookups in `ADD` and `REMOVE`.** Checking `if item_name in inventory:` (or `not in`) and then immediately doing `item = inventory[item_name]` hashes the key twice. [...]
- **How I checked it:**  I walked through `validate_line()` and `process_transactions()` in `analysis/inventory.py` line by line to confirm whether each valid row was actually being stripped, split, and converted with `int()` twice, and I re-ran `python3 analysis/inventory.py` on `data/healthcare_transactions.txt` to check the real runtime.
- **What the check showed:** The answer was right. My script does parse valid lines twice and reads the file with `readlines()`. It already runs instantly and meets every requirement, so I **kept my code as is** to avoid new bugs right before my final push. Suggestions for a future updates.
