def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    # Check if both inputs are numeric
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        return -1

    # Avoid division by zero
    if divisor == 0:
        return False

    # Check divisibility
    return num % divisor == 0


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3
# Example usage
print(check_divisibility(-10, 2))     # Output: True
print(check_divisibility(-7, 3))     # Output: False
print(check_divisibility(10, 2))     # Output: True
print(check_divisibility(10, 3))     # Output: False
print(check_divisibility("10", 2))   # Output: -1
print(check_divisibility(10, 0))     # Output: False