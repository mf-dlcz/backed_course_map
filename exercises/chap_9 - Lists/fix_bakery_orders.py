"""

FIX BAKERY ORDERS

Three bakery functions contain different bugs. 

- Fix them so they return the expected values and pass the unit tests.

** Expected behavior **
    - get_order_label(item) returns "Order: " followed by the item name. It must return the text instead of printing it.

    - calculate_cost(price, quantity) returns the price multiplied by the quantity. Use the parameters in the order shown.

    - can_fulfill(stock, requested) returns True when there is enough stock to fill the order, including when the amounts are equal. Otherwise, it returns False.

"""

def get_order_label(item):
    return "Order: " + item


def calculate_cost(quantity, price):
    return price * quantity


def can_fulfill(stock, requested):
    if stock >= requested:
        return True
    return False