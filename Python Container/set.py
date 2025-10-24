# Initial sets for demonstration
# sets in Python are unordered collections of unique elements.
A = {'apple', 'banana', 'cherry'}
B = {'cherry', 'date', 'elderberry'}

# 1. Create Operations (Adding/New Set Generation)
# add(item)
A.add('date')

# update(iterable) (Equivalent to |= operator - Union)
A.update(['fig', 'grape', 'date']) # 'date' is ignored as it exists

# set.union(other, ...) (Creates a NEW set)
union_set = A.union(B)
print(f"Union of A and B (A | B): {union_set}")

# set.intersection(other, ...) (Creates a NEW set)
intersection_set = A.intersection(B)
print(f"Intersection of A and B (A & B): {intersection_set}")

# set.difference(other, ...) (Creates a NEW set)
difference_set = A.difference(B)
print(f"Difference A - B (A - B): {difference_set}")



# 2. Read Operations (Accessing Data)
# item in set
print(f"Is 'banana' in A? {'banana' in A}")

# for item in set: (Iteration)
for fruit in A:
    print(f"- {fruit}")

# set.issubset(other)
set_c = {'apple', 'fig'}
print(f"Is {set_c} a subset of A? {set_c.issubset(A)}")

# set.issuperset(other)
print(f"Is A a superset of {set_c}? {A.issuperset(set_c)}")



# 3. Update Operations (In-Place Modification)
# Re-initializing A for clearer demonstration of in-place updates
A = {'apple', 'banana', 'cherry', 'date'}
B = {'cherry', 'date', 'elderberry'}

# set.intersection_update(other, ...) (Keeps only common elements)
A.intersection_update(B) # A becomes {'cherry', 'date'}

# set.difference_update(other, ...) (Removes elements present in the other set)
A = {'apple', 'banana', 'cherry', 'date'} # Reset A
A.difference_update(B) # A removes 'cherry' and 'date'
print(f"A after difference_update(B): {A}")



# 4. Delete Operations (Removing Data)
# Using the current set A: {'apple', 'banana'}

# remove(item) (Raises KeyError if item not found)
A.remove('apple')

# discard(item) (Safe removal - no error if item not found)
A.discard('banana')
A.discard('kiwi') # 'kiwi' is not in A, but no error is raised

# pop() (Removes and returns an arbitrary element)
A.update({'fig', 'grape'}) # Add elements back to pop
popped_item = A.pop()
print(f"Popped arbitrary item: {popped_item}")
print(f"A after pop(): {A}")

# clear()
A.clear()

# del set (Statement - Deletes the variable reference)
set_to_delete = {1, 2, 3}
del set_to_delete
try:
    print(set_to_delete)
except NameError as e:
    print(f"Error after 'del set_to_delete': {e}. The variable no longer exists.")