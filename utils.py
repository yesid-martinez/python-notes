def data_type(data):
    print(type(data))

def boolean_casting(value: bool):
    # The following values are considered False in a boolean context:
    # None, False, 0 (zero of any numeric type), 0.0 (zero float), 0j (zero complex), empty sequences and collections (e.g., '', [], (), {}, set())
    # All other values are considered True.
    print(bool(value))
    # Boolean values can be converted to numbers. True is converted to 1 and False is converted to 0.
    print(int(bool(value)))

def length(data):
    # built-in function that returns the number of items in an object.
    print(len(data))
    # It works with any object that has a length, such as strings, lists, tuples, dictionaries, etc.

# Pending tuples, sets, dictionaries, ranges, bytes, bytearrays, memoryviews, frozensets, etc.