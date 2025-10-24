# Initial dictionary for demonstration
data = {'id': 101, 'name': 'Alice', 'role': 'Engineer'}

# 1. Create Operations (Adding/Initializing Data)
# dict[key] = value (Used for Creation if key is new)
data['department'] = 'IT'
print(f"After adding 'department': {data}")

# update(iterable)
new_info = {'location': 'New York', 'status': 'Active'}
data.update(new_info)
print(f"After update with new info: {data}")

# fromkeys(iterable, value=None) (Class method - creates a NEW dict)
default_keys = ['task1', 'task2', 'task3']
task_dict = dict.fromkeys(default_keys, 'Pending')
print(f"New dict fromkeys: {task_dict}")



# 2. Read Operations (Accessing Data)
# dict[key] (Accesses value - raises KeyError if key is missing)
print(f"Read value for 'name': {data['name']}")

# get(key, default=None) (Safe access - returns default if key is missing)
# None return if keys not found
print(f"Read value for 'location': {data.get('location')}")
print(f"Attempt to read missing 'salary': {data.get('salary', 'N/A')}")

# keys()
print(f"Keys view: {data.keys()}")

# values()
print(f"Values view: {data.values()}")

# items()
print(f"Items view (key-value pairs): {data.items()}")

# for key in dict: (Iteration)
print("\n--- 2. Read: for key in dict: ---")
for key in data:
    print(f"Key: {key}, Value: {data[key]}")

# iterate
for key, item in data.items():
    print(key, '->', item)

# 3. Update Operations (Modifying Data In-Place)
# dict[key] = new_value (Primary way to Update an existing key)
# if key not found then new with with key : value will created
data['role'] = 'Senior Engineer'
print(f"After updating 'role': {data}")

# update(iterable) (Used for bulk updates)
data.update({'location': 'London', 'id': 101}) # Update location, id is unchanged
print(f"After bulk update: {data}")

# setdefault(key, default=None)
# Case 1: if Key already exists, value is returned, dictionary is UNCHANGED.
# if not exist then key, value wll be added
current_status = data.setdefault('status', 'Unknown')
print(f"Existing 'status' value: {current_status}")
print(f"Dict remains unchanged: {data}")

# Case 2: Key does NOT exist, key is added with default value, then value is returned.
new_field = data.setdefault('age', 30)
print(f"New 'age' value: {new_field}")
print(f"Dict after creating 'age': {data}")
