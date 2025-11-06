# Data Types
string = "Hello, World!"
multi_line_string = """This is a multi-line
string example."""
integer_num = 1
float_num = 1.5
boolean_value = True

print(type(string).__name__)
print(type(integer_num))
print(type(float_num))
print(type(boolean_value))

# Replace (String method)
new_multi_string = multi_line_string.replace("multi-line", "replace")
print(new_multi_string)

# Lower & Upper cases (String methods)
print(string.lower())
print(string.upper())

list_items = [1, 2, 3, 4, 5]
print(list_items[0]) # Direct Access
print(list_items[2:4 + 1]) # Multiple Access (3 -> 5)
print(list_items[1:]) # From index 1 to end
print(list_items[:3 + 1]) # From start to index 3
print(list_items[::2]) # Every second item starting from index 0
print(list_items[1::2]) # Every second item starting from index 1
print(list_items[-1]) # Last item
print(list_items[::-1]) # Reversed list

# Dictionary
keys = {
    "key1": "value1",
    "key2": "value2",
    "key3": "value3",
    "key3": "value4"  # Duplicate key; will overwrite previous "key3"
}
print(keys)
print(keys["key2"]) # Accesing single value
print(keys.keys()) # Accessing all keys
print(keys.values()) # Accessing all values
print(keys.items()) # Accessing all key-value pairs

keys["key1"] = "new_value1" 
print(keys["key1"])

print(keys["key3"]) # Accessing duplicate key
# Access the most recently assigned value for "key3"

keys["key4"] = "value5" # Adding new key-value pair
print(keys["key4"])