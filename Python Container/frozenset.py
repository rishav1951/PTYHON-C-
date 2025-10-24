🔹 What is frozenset?
An immutable version of set.
You cannot add or remove elements once it's created.
Useful when you need a hashable set (e.g., as a dictionary key or in another set).


✅ Available Functions for frozenset
Since it's immutable, only non-modifying set operations are available:

Method                          Description.
copy()                      Returns a shallow copy.
union(other)                Returns a new set with elements from both sets.
intersection(other)         Common elements.
difference(other)           Elements in self but not in other.
symmetric_difference(other) Elements in either but not both.
issubset(other)             Checks if all elements are in other.
issuperset(other)           Checks if all elements of other are in self.
isdisjoint(other)           Checks if sets have no elements in common


# 🔹 CREATE
fs = frozenset([1, 2, 3])
print("Created frozenset:", fs)

# 🔹 READ
print("Is 2 in frozenset?", 2 in fs)
print("Length:", len(fs))
print("Iterating:")
for item in fs:
    print(item)

# 🔹 UPDATE (simulate by creating a new frozenset)
# Add element 4
fs_updated = fs.union([4])
print("After adding 4:", fs_updated)

# 🔹 DELETE (simulate by creating a new frozenset)
# Remove element 2
fs_deleted = fs.difference([2])
print("After removing 2:", fs_deleted)

# 🔹 Other operations
fs2 = frozenset([3, 4, 5])
print("Union:", fs.union(fs2))
print("Intersection:", fs.intersection(fs2))
print("Difference:", fs.difference(fs2))
print("Symmetric Difference:", fs.symmetric_difference(fs2))
print("Is subset?", fs.issubset(fs2))
print("Is disjoint?", fs.isdisjoint(fs2))