"""
A dictionary in Python is a built-in data structure used to store data in key-value pairs. You can think of it like a
real-world dictionary: you look up a specific word (the key) to find its definition (the value).
"""
"""
Key Characteristics
Ordered: Starting from Python 3.7, dictionaries maintain the exact order in which items are inserted.
Mutable: You can change, add, or remove items after the dictionary is created.
Unique Keys: Keys must be unique and use immutable data types (like strings, numbers, or tuples). Values, 
however, can be of any data type and can repeat
"""
#Here is a practical example showing how to create, access, and modify a dictionary:
# 1. Creating a dictionary using curly braces {}
user_profile = {
    "username": "coder_99",
    "email": "coder99@example.com",
    "age": 25,
    "is_active": True
}

# 2. Accessing a value using its key
print(user_profile["username"])
# Output: coder_99

# 3. Adding a new key-value pair
user_profile["country"] = "United Kingdom"

# 4. Modifying an existing value
user_profile["age"] = 26

# 5. Removing a key-value pair
del user_profile["is_active"]

# Printing the updated dictionary
print(user_profile)
# Output: {'username': 'coder_99', 'email': 'coder99@example.com', 'age': 26, 'country': 'United Kingdom'}

# Another example of dictionary
walmart_inventory = {}

walmart_inventory[1001] = {"name": "Smartphone", "price": 299.99, "stock": 50}
print("After adding new product:", walmart_inventory)


walmart_inventory[1001]["price"] = 279.99
walmart_inventory[1001]["stock"] = 45
print("After updating product:", walmart_inventory)


removed_product = walmart_inventory.pop(1001)
print("Removed product:", removed_product)
print("Final inventory:", walmart_inventory)