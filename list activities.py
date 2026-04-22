# Part 1: Identify & Create (Warm-up)

# 1. Tuple of 5 favorite fruits
fruits = ("apple", "banana", "mango", "grapes", "orange")
print("Tuple (fruits):", fruits)

# 2. List of 5 daily tasks
tasks = ["wake up", "eat breakfast", "study", "exercise", "sleep"]
print("\nList (tasks):", tasks)

# 3. Set of unique numbers from the list [1, 2, 2, 3, 4, 4, 5]
numbers_list = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers_list)
print("\nOriginal list:", numbers_list)
print("Set (unique numbers):", unique_numbers)

# 4. Dictionary with keys: "name", "age", "course"
student = {"name": "Joanne", "age": 19, "course": "BSIT"}
print("\nDictionary (student):", student)


# Part 2: Manipulation Challenge

# List Tasks
print("\n--- LIST TASKS ---")

# Add a new task
tasks.append("read a book")
print("After adding a task:", tasks)

# Remove one task
tasks.remove("exercise")
print("After removing a task:", tasks)

# Sort the list
tasks.sort()
print("After sorting:", tasks)


# Tuple Tasks
print("\n--- TUPLE TASKS ---")
print("Original tuple:", fruits)

try:
    fruits[0] = "pineapple"
except TypeError as e:
    print("Error:", e)
    print("Explanation: Tuples are immutable, meaning you cannot change their values.")


# Set Tasks
print("\n--- SET TASKS ---")

# Add a number
unique_numbers.add(6)
print("After adding 6:", unique_numbers)

# Remove a number
unique_numbers.remove(3)
print("After removing 3:", unique_numbers)

# Show how duplicates are removed
duplicates_example = [1, 1, 2, 2, 3, 3, 4]
print("List with duplicates:", duplicates_example)
print("Set removes duplicates:", set(duplicates_example))


# Dictionary Tasks
print("\n--- DICTIONARY TASKS ---")

# Add a new key "grade"
student["grade"] = "A"
print("After adding grade:", student)

# Update "age"
student["age"] = 19
print("After updating age:", student)

# Print all keys and values
print("\nKeys and Values:")
for key, value in student.items():
    print(key, ":", value)
