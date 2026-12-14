"""

MERGING DICTIONARIES:

Complete the merge function. 

It accepts two dictionaries as input and returns a new merged dictionary that contains all the 
keys and values from the input dictionaries.

There are multiple solutions that use built-in Python functions, but we'll use only loops for practice:

1. Create an empty dictionary to hold the new merged result
2. Iterate over the key/value pairs of dict1 and add them to the merged dictionary
3. Iterate over the key/value pairs of dict2 and add them to the merged dictionary
4. Return the newly merged dictionary

If a key exists in both dictionaries, the value from the second dictionary should overwrite the value from the first dictionary. Here's the example usage:

"""

def merge(dict1, dict2):
    merged_dicts = {}

    for item in dict1:
        val1 = dict1[item]
        merged_dicts[item] = val1

    for item in dict2:
        val2 = dict2[item]
        merged_dicts[item] = val2

    return merged_dicts

Or

def merge(dict1, dict2):
    merged_dicts = {}

    for item in dict1:
        merged_dicts[item] = dict1[item]
        
    for item in dict2:
        merged_dicts[item] = dict2[item]

    return merged_dicts