def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Check if both x and y are numeric
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        print("Error: Value of x =", x, ", Value of y =", y)
        return -1

    # Swap using arithmetic operations without a third variable
    x = x + y #10+20 = 30
    y = x - y #30-20 = 10
    x = x - y #30 - 10 = 20

    print("Swapped values: x =", x, ", y =", y)
    return 0  # Optional: indicate success


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

# Example usage
swap(9, 17)
swap("Apple", 10)  # Will return -1