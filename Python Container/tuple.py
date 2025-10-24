# Initial tuple for demonstration
my_tuple = ('apple', 'banana', 'cherry', 'apple', 'date')
print(f"Initial tuple: {my_tuple}")

# 1. Create Operations (Initialization/New Tuple Generation)

# tuple = (item1, item2, ...) (Initialization)
single_element_tuple = ('mango',) # Note the required comma for a single item tuple otherwise it will be a sinle variable int,str, float etc.
print(f"Single-element tuple: {single_element_tuple}")

# tuple() or tuple(iterable)
new_tuple_from_list = tuple(['fig', 'grape', 'honeydew'])
empty_tuple = tuple()
print(f"New tuple from list: {new_tuple_from_list}")
print(f"Empty tuple: {empty_tuple}")

# tuple_a + tuple_b (Operator - Creates a NEW tuple)
tuple_a = ('one', 'two')
tuple_b = (3, 4)
combined_tuple = tuple_a + tuple_b
print(f"Combined tuple: {combined_tuple}")
print(f"Original tuple_a remains unchanged: {tuple_a}")

# 2. Read Operations (Accessing Data)
# tuple[i] (Indexing)
print(f"Element at index 2: {my_tuple[2]}")
print(f"Last element: {my_tuple[-1]}")

# tuple[i:j] (Slicing)
print(f"Slice from index 1 to 3 (exclusive): {my_tuple[1:4]}")

# index(item)
# give first index only in case of multiple occurences.
# error if item not found: ValueError: tuple.index(x): x not in tuple
print(f"Index of 'cherry': {my_tuple.index('cherry')}")

# count(item)
print(f"Count of 'apple': {my_tuple.count('apple')}")

# for item in tuple: (Iteration)
print("\nItems in the tuple:")
for fruit in my_tuple:
    print(f"- {fruit}")

# 3. Delete Operation (Variable Deletion Only)
# del tuple (Statement - Deletes the variable reference)
tuple_to_delete = ('x', 'y', 'z')

del tuple_to_delete

try:
    print(f"Attempting to access deleted tuple: {tuple_to_delete}")
except NameError as e:
    print(f"Successfully deleted variable: {e}")