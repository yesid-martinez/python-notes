def data_type(data):
    print(type(data))

def boolean_casting(value: bool):
    # The following values are considered False in a boolean context:
    # None, False, 0 (zero of any numeric type), 0.0 (zero float), 0j (zero complex), empty sequences and collections (e.g., '', [], (), {}, set())
    # All other values are considered True.
    print(bool(value))
    # Boolean values can be converted to numbers. True is converted to 1 and False is converted to 0.
    print(int(bool(value)))

def absolute(value):
    # Returns the absolute value of a number. The argument may be an integer, a floating point number, or an object implementing __abs__() method.
    print(abs(value))

def round_function(value, ndigits=None):
    # Rounds a number to a given precision in decimal digits (default 0 digits). The result is a floating point number.
    print(round(value, ndigits))