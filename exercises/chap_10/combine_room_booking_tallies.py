"""

COMBINE ROOM BOOKING TALLIES:

A community center tracks room bookings in two separate tallies. 

Each tally is a dictionary whose keys are room names and whose values are integer counts. 

Negative counts represent cancellations.

Write combine_bookings(first_tally, second_tally) using for loops to iterate over dictionary keys. 

Return a new dictionary without changing either input.

For a room in both tallies, add its two counts.

For a room in only one tally, use that tally's count.

Leave out any room whose final count is zero. Keep negative totals.

Either tally may be empty. The order of rooms in the result doesn't matter.


"""

