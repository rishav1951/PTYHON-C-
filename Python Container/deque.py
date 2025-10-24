from collections import deque

# Initial deque
d = deque(['apple', 'banana', 'cherry'])
print(f"Initial deque: {d}")

# 1. Create Operations (Adding Data)
# append(item) - Add to the right end (O(1))
d.append('date')

# appendleft(item) - Add to the left end (O(1))
d.appendleft('avocado')

# extend(iterable) - Extend to the right end
d.extend(['elderberry', 'fig'])

# extendleft(iterable) - Extend to the left end (Elements are added in REVERSE order)
d.extendleft(['grape', 'honeydew'])
print(f"After extendleft(['grape', 'honeydew']): {d}")
# 'honeydew' was added first, then 'grape'

# insert(i, item) - Insert at a specific index (Inefficient, O(n))
d.insert(2, 'kiwi')

# + operator (Creates a NEW deque)
new_deque = d + deque(['lemon'])
print(f"New deque using +: {new_deque}")



# 2. Read Operations (Accessing Data)
# deque[i] - Accesses element by index (O(n) for the middle)
print(f"Element at index 0: {d[0]}")
print(f"Element at index -1: {d[-1]}")

# deque[i:j] - Slicing (Inefficient, O(n))
# it is not working
# If you need slicing, you can convert the deque to a list first:
# sliced = list(d)[1:4]
print(f"Slice from index 2 to 5: {d[2:6]}")

# count(item)
print("\n--- 2. Read: count(item) ---")
d.append('apple') # Add a duplicate for demonstration
print(f"Count of 'apple': {d.count('apple')}")

# index(item, [start, stop])
try:
    print(f"Index of 'date': {d.index('date')}")
except ValueError:
    print("'date' not found")



# 3. Update Operations (Modifying Data In-Place)
# deque[i] = new_item - Replace item by index (Inefficient, O(n))
d[2] = 'jabuticaba'
print(f"After updating index 2: {d}")

# rotate(n) - Move elements from one end to the other
d.rotate(1) # Rotate 1 step to the right
print(f"After rotate(1): {d}")

d.rotate(-2) # Rotate 2 steps to the left
print(f"After rotate(-2): {d}")



# 4. Delete Operations (Removing Data)
# pop() - Removes and returns from the right end (O(1))
popped_right = d.pop()
print(f"Popped from right: {popped_right}")
print(f"Deque after pop(): {d}")

# popleft() - Removes and returns from the left end (O(1))
popped_left = d.popleft()
print(f"Popped from left: {popped_left}")
print(f"Deque after popleft(): {d}")

# remove(item) - Removes first occurrence of item by value (Inefficient, O(n))
# error if item not found: ValueError: 'Rishav' is not in deque
d.remove('apple')
print(f"Deque after remove('apple'): {d}")

# del deque[i] (Statement) - Deletes item by index (Inefficient, O(n))
# Invalid index error: IndexError: deque index out of range
del d[2]
print(f"Deque after del d[2]: {d}")

# clear()
d.clear()
print(f"Deque after clear(): {d}")