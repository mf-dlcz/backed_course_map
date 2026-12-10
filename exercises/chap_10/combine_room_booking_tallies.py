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

def combine_bookings(first_tally, second_tally):
    combined_tallies = {}

    for room in first_tally:
        if room in second_tally:
            combined_tallies[room] = first_tally[room]
            combined_tallies[room] += second_tally[room]
        
        elif room not in second_tally:
            combined_tallies[room] = first_tally[room]

    for room in second_tally:
        if room not in first_tally:
            combined_tallies[room] = second_tally[room]

    return combined_tallies