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
        # keys match in both lists
        if room in second_tally:
            # Add value of first_tally to combined_tallies
            combined_tallies[room] = first_tally[room]
            # Add value of second_tally to combined_tallies 
            # Total value 4 + 2 = 6 
            combined_tallies[room] += second_tally[room]

        # first_tally key does not match second_tally key
        elif room not in second_tally:
            #Add first_tally key to combined_tallies
            combined_tallies[room] = first_tally[room]
        
        elif first_tally[room] == 0 or second_tally[room] == 0:
            break

    for room in second_tally:
        if room not in first_tally:
            combined_tallies[room] = second_tally[room]

    return combined_tallies