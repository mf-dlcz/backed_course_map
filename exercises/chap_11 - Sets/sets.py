"""

SETS:

Complete the remove_duplicates function. 

It should take a list of spells that a player has learned and return a new List where there is at most
one of each title. 

You can accomplish this in at least two ways:

Iteration:

- Create a set to track spells that have been seen
- Create a list to store the unique spells
- Iterate over the list
- If the spell is not in the set, add it to the set and the list
- Return the list

Set conversion:
- Convert the list to a set
- Convert the set back to a list and return it.
- It makes no sense to learn a spell twice! Once it's learned, it's learned forever.

"""
#first solution

def remove_duplicates(spells):
    spell_set = set(spells)
    return list(spell_set)

# second solution

def remove_duplicates(spells):
    unseen_spells = set()
    unique_spells = list()

    for spell in spells:
        if spell not in unseen_spells:
            unseen_spells.add(spell)
            unique_spells.append(spell)
    return unique_spells