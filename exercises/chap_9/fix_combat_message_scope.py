"""

Fix Combat Message Scope

The program is supposed to build combat messages by passing values into functions with positional 
arguments.

Right now it has scope bugs:

some functions try to use variable names they do not have access to

one function passes the wrong values into another function

** Your task **
Fix the functions so they return the correct strings.

Expected behavior
- The program should build one combat message in 3 parts:
    - an attack line
    - a damage line
    - a summary line

Those parts should be joined into one final string with newline characters (\n) between them.

"""

def build_attack_line(hero_name, move_name):
    return hero_name + " uses " + move_name + "!"


def build_damage_line(target_name, damage_amount):
    return target_name + " takes " + str(damage_amount) + " damage."


def build_summary_line(hero_name, target_name, move_name):
    return hero_name + " hit " + target_name + " with " + move_name + "."


def build_combat_message(hero_name, move_name, target_name, damage_amount):
    attack_line = build_attack_line(hero_name, move_name)
    damage_line = build_damage_line(target_name, damage_amount)
    summary_line = build_summary_line(hero_name, target_name, move_name)
    return attack_line + "\n" + damage_line + "\n" + summary_line