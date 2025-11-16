def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """

    # Check if dct is a dictionary
    if not isinstance(dct, dict):
        return -1

    # If key exists, print its original value
    if key in dct:
        print(f"Original value for '{key}':", dct[key])

    # Update or add the key-value pair
    dct[key] = value
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26
# Example usage

my_dict = {}
print(update_dictionary(my_dict, "name", "Alice"))

my_dict = {"age": 25}
print(update_dictionary(my_dict, "age", 26))

my_dict = {'a': 1, 'b': 2}
print(update_dictionary(my_dict, 'b', 99))  # Prints original value and returns updated dict
print(update_dictionary(my_dict, 'c', 100)) # Adds new key and returns updated dict