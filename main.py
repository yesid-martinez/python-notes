# Data Types
string = "Hello, World!"
multi_line_string = """This is a multi-line
string example."""
integer_num = 1
float_num = 1.5
boolean_value = True
list_items = [1, 2, 3, 4, 5]

print(type(string).__name__)
print(type(integer_num))
print(type(float_num))
print(type(boolean_value))
print(type(list_items))

# Replace (String method)
new_multi_string = multi_line_string.replace("multi-line", "replace")
print(new_multi_string)

# Lower & Upper cases (String methods)
print(string.lower())
print(string.upper())