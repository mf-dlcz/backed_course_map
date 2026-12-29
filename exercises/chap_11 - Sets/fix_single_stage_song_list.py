"""

FIX THE SINGLE SONG STAGE LIST:

Fix single_stage_songs(stage_logs) using sets and for loops. 

Each inner list contains the song titles played on one festival stage. 

Return a set of titles played on exactly one stage.

A song can be played any number of times on the same stage and still qualify.

If it was played on two or more stages, leave it out.

Each inner list represents a separate stage, even if two lists have the same contents.

Empty stages don't change the result.

If no songs qualify, return an empty set.

single_stage_songs([
    ["Echo", "Echo", "Pulse"],
    ["Pulse", "Drift"],
    ["Pulse"],
])
# Returns {"Echo", "Drift"}

Echo qualifies because both plays were on the same stage. 

Pulse doesn't qualify because it was played on three stages.

"""

def single_stage_songs(stage_logs):
    # creates set
    single_stage = set()

    # looping over each list of stage_logs
    for stage in stage_logs:
        # checking individual songs
        for song in set(stage):
            if song in single_stage:
                single_stage.remove(song)
            else:
                single_stage.add(song)

    return single_stage