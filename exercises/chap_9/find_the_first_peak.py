"""
FIND THE FIRST PEAK:

Complete the find_first_peak function.

- It should loop through a list of numbers and return the index of the first value that is greater than both of its immediate neighbors.

    - Do not check the first or last value because each is missing a neighbor.

    - Return -1 if there is no peak.

-   Lists with fewer than 3 values have no peak.

"""

def find_first_peak(numbers):
    val = 0

    for num in range(1, len(numbers) - 1):
        if numbers[num] > numbers[num - 1] and numbers[num] > numbers[num + 1]:
            return num
    return -1