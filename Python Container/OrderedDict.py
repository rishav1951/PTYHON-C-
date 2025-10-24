🔹 What is OrderedDict?

A dictionary subclass from the collections module.
Maintains the insertion order of keys (before Python 3.7, regular dict did not).
Useful when order matters (e.g., for serialization, predictable iteration).

Method                          Description.
move_to_end(key, last=True) Moves key to end or beginning.
popitem(last=True)          Pops last or first item.
clear()                     Removes all items.
keys(), .values(), .items() Standard dict methods
del, assignment             Delete or update items



from collections import OrderedDict

# 🔹 CREATE
od = OrderedDict()
od['name'] = 'Rishav'
od['age'] = 25
od['city'] = 'Utrecht'

print("Created OrderedDict:")
print(od)

# 🔹 READ
print("\nReading values:")
print("Name:", od['name'])
print("Keys:", list(od.keys()))
print("Values:", list(od.values()))
print("Items:", list(od.items()))

# 🔹 UPDATE
print("\nUpdating values:")
od['age'] = 26  # Modify existing
od['country'] = 'Netherlands'  # Add new
print(od)

# 🔹 DELETE
print("\nDeleting 'city':")
del od['city']
print(od)

# 🔹 Other OrderedDict-specific methods

# move_to_end()
print("\nMoving 'name' to end:")
od.move_to_end('name')
print(od)

print("\nMoving 'country' to beginning:")
od.move_to_end('country', last=False)
print(od)

# popitem()
print("\nPopping last item:")
key, value = od.popitem()
print(f"Popped: {key} -> {value}")
print(od)

print("\nPopping first item:")
key, value = od.popitem(last=False)
print(f"Popped: {key} -> {value}")
print(od)

# clear()
print("\nClearing OrderedDict:")
od.clear()
print(od)