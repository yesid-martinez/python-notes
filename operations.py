def division_operations():
    n1 = 7
    n2 = 2

    r1 = n1 // n2 # It returns the integer part of the division, discarding any fractional part.
    r2 = n1 / n2 # It returns the result of the division as a float, including any fractional part.
    r3 = n1 % n2 # It returns the remainder of the division.

    print(f"Result 1: {r1}")
    print(f"Result 2: {r2}")
    print(f"Result 3: {r3}")