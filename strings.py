def concat(age):
    # print('Next month, you will be ' + str(int(age) + 1) + ' years old.')

    print(f"Next month, you will be {int(age) + 1} years old.")
    # f-string: Allows for easier string formatting and variable interpolation.

    # String concatenation: str can only concatenate with another str
        # print('Axel' + 42) Error!
    # Code will have to explicitly convert the integer to a string; python cannot do it automatically

def replication(data, quant):
    # str can be multiplied by an integer to repeat the string
    print(data * quant)

def extract(string, start, end = None): # None default value  means it will go to the end of the string if not provided    
    if end is None:
        print(string[start])
        # Indexing: Extracts a single character at the specified index
    else:
        print(string[start:end])
        # Slicing (Range): Extracts a substring from index start to end-1
        # It works for collections like lists and tuples as well

def upper_lower(string):
    print(string.upper()) 
    print(string.lower())

def replace_string():
    # Multi-line string
    multi_line_string = """This is a multi-line string.
    It can span multiple lines.
    It preserves line breaks and indentation."""

    new_multi_string = multi_line_string.replace("multi-line", "replace")
    print(new_multi_string)