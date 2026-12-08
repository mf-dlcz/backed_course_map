"""

QUEST STATUS:

Complete the get_quest_status function. 

It accepts a progress dictionary (structure defined above) and should return the value of 

the "status" field for the "bridge_run" quest. 

You do not need to use any loops for this task.

Note, you can chain dictionary keys on the progress dictionary to access the nested quest 

information inside another dictionary:

"""

def get_quest_status(progress):
    return progress["quests"]["bridge_run"]["status"]