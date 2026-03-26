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