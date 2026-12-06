"""

FIX SWAP SHELF ENDS:

The swap_shelf_ends function should swap the first and last items in a list and return the updated list.

The current code accidentally replaces both positions with the same item.

Lists with fewer than two items should be returned unchanged.

"""

def swap_shelf_ends(items):
    if len(items) < 2:
        return items

    temp = items[0]
    items[0] = items[-1]
    items[-1] = temp
    
    return items