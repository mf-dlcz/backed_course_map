"""

CHECK CLIMBING PASSES:

A climbing gym sells between 1 and 6 day passes per order. 

Write two functions: one to price an order and one to handle invalid orders.

price_passes(count): count is an integer. 

If it’s outside the allowed range, use raise to raise a ValueError with the exact message Choose 1 to 
6 passes. 

Otherwise, return the total at 12 dollars per pass as an integer.

quote_passes(count): Call price_passes inside a try block and return its result if it succeeds. 

Catch ValueError and return the exception’s message as a string. 

Use str() to get the message from the caught exception.

For example, quote_passes(3) returns 36, and quote_passes(7) returns "Choose 1 to 6 passes". 

Calling price_passes(7) directly raises the exception instead of returning a string.

"""

def price_passes(count):
    total = count * 12
    if count > 6 or count < 1:
        raise ValueError("Choose 1 to 6 passes")
    return total

def quote_passes(count):
    try:
        return price_passes(count)
    except ValueError as err:
        return str(err)