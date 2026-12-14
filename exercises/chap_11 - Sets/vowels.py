"""

VOWELS:

Complete the count_vowels function. It takes a string and returns:

- The total number of vowels in the string (count every occurrence, not just unique)
- A set of the unique vowels found in the string

We are only interested in the 5 vowels: a, e, i, o, u, and their capitalized versions.

Treat uppercase and lowercase vowels as separate. For example, "A" and "a" are not the same.

"""

def count_vowels(text):
    vowels = {"a", "e", "i", "o", "u", "A", "E", "I", "O", "U"}
    total_vowels = 0
    unique_vowels = set()

    # iterating over each char in text
    for char in text:
        # checking if each char in text matches the vowels set
        if char in vowels:
            # incrementing total vowels if char is in vowels
            total_vowels += 1
            # adding the matched char to unique_vowels
            unique_vowels.add(char)
        
    return (total_vowels, unique_vowels)