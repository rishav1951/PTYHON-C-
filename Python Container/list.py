# 1. Create Operations (Adding/Initializing Data)
# Initialization (Fundamental Create)
items = ['apple', 'banana', 'cherry']
empty_list = list()
print(f"Initial list: {items}")
print(f"Empty list: {empty_list}")

# append(item)
items.append('date')
print(f"After append('date'): {items}")

# insert(index, item)
# if index greater than size then item appended at last, if less than 0 index then leftmost index (0)
items.insert(1, 'blueberry')
print(f"After insert(1, 'blueberry'): {items}")

# extend(iterable)
# anything is iterable like list, tuple, set, dictionary, heap. deque
# but for dictionary only keys will be inserted
items.extend(['elderberry', 'fig'])
print(f"After extend(['elderberry', 'fig']): {items}")

# + operator (Creates a new list)
new_list = items + ['grape']
print(f"Original list remains: {items}")
print(f"New list using +: {new_list}")



# 2. Read Operations (Accessing Data)
# list[index] : for invalid index error IndexError: list index out of range
print(f"Element at index 0: {items[0]}")
print(f"Element at last index (-1): {items[-1]}")

# list[start:end:step] (Slicing)
# step = negative means in reverse order
# in forward index start from 0
# in backward index start from 1
print(f"Slice from index 1 to 4: {items[1:5]}")
print(f"Reverse slice: {items[::-1]}")

# index(item)
# gives first index in case of multiple same value
# give error if not found -> ValueError: 'Bittus' is not in list
print(f"Index of 'cherry': {items.index('cherry')}")

# count(item)
# Add a duplicate for demonstration
items.append('apple')
print(f"Count of 'apple': {items.count('apple')}")

# len(list) (Built-in function)
print(f"Length of the list: {len(items)}")

# for item in list:
for item in items:
    print(f"- {item}")



# 3. Update Operations (Modifying Data In-Place)
# We will use the list: ['apple', 'blueberry', 'banana', 'cherry', 'date', 'elderberry', 'fig', 'apple']
# list[index] = new_item
items[0] = 'avocado'
print(f"After updating index 0: {items}")

# list[start:end] = new_iterable (Slice assignment)
# if less data provided then slice size then pehle slice cute hote hai fir replace hota hai so, let 5 slice cut hue lekin 3 hi insert hoga. so, error nhi aayega.
items[4:7] = ['grapefruit', 'honeydew']
print(f"After replacing slice [4:7]: {items}")

# sort(*args, **kwargs)
# sort me data displace permanently hota hai.
items.sort()
print(f"After sorting: {items}")

# reverse()
items.reverse()
print(f"After reversing: {items}")


# 4. Delete Operations (Removing Data)
# We will use the current list: ['honeydew', 'grapefruit', 'elderberry', 'date', 'cherry', 'blueberry', 'banana', 'avocado', 'apple'] (Note: order depends on previous Update steps).

# pop(index)
# index negative me reverse dir se pop hoga.
# if index oor error ->: IndexError: pop index out of range
popped_item = items.pop(1)  # Remove 'grapefruit'
print(f"After pop(1): {items}")

# remove(item)
# remove first occurence only in case of duplicate
# if item not found then error -> ValueError: list.remove(x): x not in list
items.remove('date') # Removes the first occurrence of 'date'
print(f"After remove('date'): {items}")

# del list[index] (Statement)
#/ if index oor error->: IndexError: list assignment index out of range
del items[1] # Delete 'elderberry'
print(f"After del items[1]: {items}")

# del list[start:end] (Statement)
# if index oor then no error
del items[1:3] # Delete 'cherry' and 'blueberry'
print(f"After del items[1:3]: {items}")

# clear()
items.clear()
print(f"After clear(): {items}")

# del list (Statement)
# Re-initialize the list to demonstrate deletion
items = [1, 2, 3]
del items
try:
    print(items)
except NameError as e:
    print(f"Error after 'del items': {e}. The variable no longer exists.")