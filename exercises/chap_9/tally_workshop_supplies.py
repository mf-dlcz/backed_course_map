"""
TALLY WORKSHOP SUPPLIES:

Write tally_supplies(entries, requested_item) to report how many units of a supply 

arrived and how many delivery entries listed it.

entries is a list of (item, quantity) tuples. 

Use a for loop to unpack each tuple into an item name and an integer quantity. 

Only include entries whose item name exactly matches requested_item.

Return two values in order: the total quantity and the number of matching entries. 

Count each matching entry once, even if its quantity is 0. 

If nothing matches, including when the list is empty, return (0, 0).

For example, tally_supplies([("brush", 4), ("tray", 9), ("brush", 2)], "brush") returns 
(6, 2).


"""

def tally_supplies(entries, requested_item):
    quantity = 0
    matching_entries = 0

    for entry,item in entries:
        if entry == requested_item:
            quantity += item
            matching_entries += 1

    return (quantity, matching_entries)