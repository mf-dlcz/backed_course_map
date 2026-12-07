"""

ITERATING OVER A DICTIONARY:

Complete the get_most_common_enemy function. 

It accepts an enemies_dict dictionary that maps each enemy's name to its count:

{"jackal": 1, "kobold": 2, "soldier": 3, "gremlin": 5}

Iterate over all enemies in the dictionary, keeping track of the enemy with the highest count.

If enemies_dict is empty, return the Python None value (not a string).

Return only the name of the enemy with the highest count.

If there are multiple enemies with the same highest count, return the first one found.

"""

def get_most_common_enemy(enemies_dict):
    highest_count = None
    max_so_far = float("-inf")

    for enemy in enemies_dict:
        val = enemies_dict[enemy]
        
        if val > max_so_far:
            max_so_far = val
            highest_count = enemy

    return highest_count