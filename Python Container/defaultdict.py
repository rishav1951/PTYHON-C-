🔹 What is defaultdict?

A subclass of dict from the collections module.
Automatically creates a default value for missing keys using a factory function (like int, list, str, etc.)

Feature                         Description.
default_factory             Function used to create default values.
get(key, default)           Safe access with fallback.
keys(), values(), items()   Standard dict methodsdel 
dd[key]                     Deletes a keyin keywordChecks key existence



from collections import defaultdict

# 🔹 CREATE
# Create a defaultdict with list as default factory
dd = defaultdict(list)

# Add items
dd['fruits'].append('apple')
dd['fruits'].append('banana')
dd['vegetables'].append('carrot')

print("After creation:")
print(dd)

# 🔹 READ
print("\nReading values:")
print("Fruits:", dd['fruits'])           # Existing key
print("Dairy:", dd['dairy'])             # Missing key, auto-creates empty list

# 🔹 UPDATE
print("\nUpdating values:")
dd['fruits'].append('mango')             # Add to existing list
dd['dairy'].extend(['milk', 'cheese'])   # Add to newly created list
print(dd)

# 🔹 DELETE
print("\nDeleting 'vegetables':")
del dd['vegetables']
print(dd)

# 🔹 Other useful functions
print("\nAll keys:", list(dd.keys()))
print("All values:", list(dd.values()))
print("All items:", list(dd.items()))
print("Get with default:", dd.get('meat', ['no meat']))
print("Check existence:", 'fruits' in dd)

# 🔹 Iteration
print("\nIterating over items:")
for key, value in dd.items():
    print(f"{key}: {value}")



