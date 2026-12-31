"""

DIFFERENT TYPES OF EXCEPTIONS:

Take a look at the get_player_record function. It raises an exception for negative player_ids.

Complete the process_player_record() function so that it:

Calls get_player_record(player_id) and returns its result if no error occurs.

Returns the following string if an IndexError is raised: index is too high

Returns the error object itself if any other exception happens.

"""

def process_player_record(player_id):
    pass


# Don't edit below this line


def get_player_record(player_id):
    if player_id < 0:
        raise Exception("negative ids not allowed")
    players = [
        {"name": "Slayer", "level": 128},
        {"name": "Dorgoth", "level": 300},
        {"name": "Saruman", "level": 4000},
    ]
    return players[player_id]