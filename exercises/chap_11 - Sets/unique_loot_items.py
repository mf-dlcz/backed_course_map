"""

UNIQUE LOOT ITEMS:

You are given a list of item names as strings. 

Your job is to return a set of the unique item names.

You can create an empty set with set() and add items with the add method.

It should:

Take a list of strings items (loot item names)

Build a set containing each item only once

Return that set

You should use a loop to go through the list and add each item to a set.


"""

def unique_items(items):
    # unique_names set
    unique_names = set()

    # Used to iterate over each specific item
    for item in items:
       # adds items to unique_names
       unique_names.add(item)
    return unique_names