string = "Hello, World!"
multi_line_string = """This is a multi-line
string example."""
integer_num = 1
float_num = 1.5
boolean_value = True

def show_data_types():
    print("String:", string)
    print("Multi-line string:", multi_line_string)
    print("Integer:", integer_num)
    print("Float:", float_num)
    print("Boolean:", boolean_value)

# Global level of the module. It will be executed when the module is imported or run directly.
# print("Hellooooooo, World!") # Bad practice!

if __name__ == "__main__":
    print("This will only be printed if the module is run directly.")