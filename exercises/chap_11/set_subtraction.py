"""

SET SUBTRACTION:

Complete the find_missing_ids function.

It accepts two lists as input, and returns a new set of all the IDs that are in the first list but 
are not in the second.

Naturally, the result should not have any duplicate IDs.

"""

def find_missing_ids(first_ids, second_ids):
    # Empty set to store ids
    all_ids = set()

    # Iterating over first_ids list
    for id in first_ids:
        # Checking if id is not present in second_ids
        if id not in second_ids:
            # Adding ids to all_ids
            all_ids.add(id)
    return all_ids