🔹 What is Counter?

A subclass of dict designed for counting hashable objects.
Stores elements as dictionary keys and their counts as values.


Method                  Description.
update(iterable)    Add counts from iterable.
subtract(iterable)  Subtract counts.
elements()          Iterator over elements repeated by count.
most_common(n)      List of most common elements
+, -, &,            ``
clear()             Remove all items
del c[key]          Delete a specific key



from collections import Counter

# 🔹 CREATE
# Create a Counter from a list
c = Counter(['apple', 'banana', 'apple', 'orange', 'banana', 'apple'])
print("Created Counter:")
print(c)

# 🔹 READ
print("\nReading values:")
print("Count of 'apple':", c['apple'])
print("All items:", list(c.items()))
print("All keys:", list(c.keys()))
print("All values:", list(c.values()))

# 🔹 UPDATE
print("\nUpdating counts:")
c.update(['banana', 'banana', 'grape'])  # Adds counts
print(c)

# You can also subtract counts
c.subtract(['apple', 'banana'])
print("After subtracting one 'apple' and one 'banana':")
print(c)

# 🔹 DELETE
print("\nDeleting 'orange':")
del c['orange']
print(c)

# 🔹 Other useful Counter methods

# elements()
print("\nAll elements (repeated by count):")
print(list(c.elements()))   # ['apple', 'apple', 'banana', 'banana', 'banana', 'grape']

# most_common()
print("\nMost common elements:")
print(c.most_common(2))  # Top 2 most common

# arithmetic operations
c2 = Counter(['apple', 'grape', 'grape', 'kiwi'])

print("\nSecond Counter:")
print(c2)

print("\nAddition (c + c2):")
print(c + c2)

print("\nSubtraction (c - c2):")
print(c - c2)

print("\nIntersection (min counts):")
print(c & c2)

print("\nUnion (max counts):")
print(c | c2)

# clear()
print("\nClearing Counter:")
c.clear()
print(c)