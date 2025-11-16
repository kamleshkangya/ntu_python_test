def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    # Check if lst is a list
    if not isinstance(lst, list):
        return -1

    i = 0
    while i < len(lst):
        if isinstance(lst[i], (int, float)) and lst[i] < 0:
            return lst[i]
        i += 1

    return "No negatives"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]
# Example usage
print(find_first_negative([3, 5, -1, 7, -2, 8]))   # Output: -1
print(find_first_negative([2, 10, 7, 0]))   # Output: "No negatives"
print(find_first_negative([3, 5, 0, -2, 7]))   # Output: -2
print(find_first_negative([1, 2, 3]))          # Output: "No negatives"
print(find_first_negative("not a list"))       # Output: -1