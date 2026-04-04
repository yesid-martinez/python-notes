lst = [3, 1, 4, 1, 5, 9]
tupl = (3, True, 4, False, 5, 9)
string = "Hello, World!"

def construction():
    l = list(string)     # ['H', 'e', 'l', 'l', 'o', ',', ' ', 'W', 'o', 'r', 'l', 'd', '!']
    s = set(lst)  # {1, 3, 4, 5, 9}
    t = tuple(lst)   # (3, 1, 4, 1, 5, 9)
    d = dict([("a", 1)]) # {'a': 1}
    d2 = dict(y=22, f=33) # {'y': 22, 'f': 33}
    print(list(range(10)))
    print(l)
    print(s)
    print(t)
    print(d)
    print(d2)
    print("Finished")

def built_in_functions():
    print(sum(lst))
    print(min(lst))
    print(max(lst))
    print(len(lst))

    # Boolean evaluation
    print(any(tupl)) # True if any element is truthy
    print(all(tupl)) # True if all elements are truthy

# map basic function
def square(x):
    return x ** 2

def iteration():
    for element in lst:
        print(element)
    
    print("Finished")

    for i, element in enumerate(lst):
        print(i, element)
    print("Finished")

    print(list(zip(lst, tupl)))
    print("Finished")

    # map(function, iterable) - Applies a function to every item and returns a object of the results.
    print(list(map(square, lst)))
    print(list(map(lambda x: x ** 2, lst))) # lamba: In-line anonymous function
    
    # squared = list(x**2 for x in lst) # Equivalent to the above lines
    squared_lst = [x**2 for x in lst]  # List comprehension - More concise and often faster than map/lambda
    print(squared_lst)
    print("Finished")

    # filter(function, iterable) - Returns items which condition is True
    print(list(filter(lambda x: x > 4, lst)))
    
    filtered = [x*2 for x in lst if x > 4]
    print(filtered)
    print("Finished")
    
    it = iter(string) # Create an iterator from the list
    while True:
        try:
            print(next(it))
        except StopIteration:
            print("Finished")
            break

def slicing():
    # Slicing list[start:stop(exclusive):step(default 1)]
    print(lst)
    print(lst[1:4])
    print(lst[:-1]) # All elements except the last one
    print(lst[::2]) # Every 2nd element
    print(lst[::-1]) # Reverse sequence; Reverse the list
    print(lst[:]) # Copy hole sequence
    print(string[slice(1, 3)]) # Output: "el"
    print("Finished")

def utils():
    # Utilities
    print(lst)
    lst.append(99) # Add element to the end of the list
    lst.insert(1, 77) # Insert element at specific index (index, element)
    lst.remove(5) # Remove element by value (first occurrence)
    print(lst)
    removed = lst.pop() # Remove and return the last element
    lst.pop(0) # Remove and return element at specific index
    print(lst)
    print("Finished")

def transformation():
    print("Default:", lst)

    print("Reversed:", list(reversed(lst))) # It only invert the current order, does not sort the list
    
    lst.sort()
    print("Sorted:", lst) # Sorts the list (modifies the original list)
    
    lst.sort(reverse=True) # Sorts the list in descending order (modifies the original list)
    print("Descending order:", lst)
    
    lst.sort(reverse=True) # Doesn't change the list as it's already in descending order

    # sorted(iterable, key=function) - Sort by function
    print(sorted(lst, key=square)) # Applies a function to each element as sorting criteria (does not modify the original list)