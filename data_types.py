multi_line_string = """This is a multi-line
string example."""

def data_type(data):
    print(type(data))

# Global level of the module. It will be executed when the module is imported or run directly.
# print("Bad practice! Global level code.")

if __name__ == "__main__":
    data_type(multi_line_string)
    print("This will only be printed if the module is run directly.")