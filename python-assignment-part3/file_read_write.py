# Task 1 — File Read & Write Basics
# Part A - Write

lines = [
    "Topic 1: Variables store data. Python is dynamically typed.\n",
    "Topic 2: Lists are ordered and mutable.\n",
    "Topic 3: Dictionaries store key-value pairs.\n",
    "Topic 4: Loops automate repetitive tasks.\n",
    "Topic 5: Exception handling prevents crashes.\n"
]

# Write in python notes
with open("python-assignment-part3/python_notes.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)

print("File written successfully.")

# Append in python notes
with open("python-assignment-part3/python_notes.txt", "a", encoding="utf-8") as file:
    file.write("Topic 6: How to write in file.\n")
    file.write("Topic 7: How to append in existinng file.\n")

print("Lines appended.")

# Part B - Read

with open("python-assignment-part3/python_notes.txt", "r", encoding="utf-8") as file:
    all_lines = file.readlines()

# Print each line with proper numbering
for i, line in enumerate(all_lines, start=1):
    print(f"{i}. {line.strip()}")

# Count and print total number of lines
print(f"Total number of lines: {len(all_lines)}")

# Keyword search
keyword = input("\nEnter keyword to search: ").lower()

found = False
for line in all_lines:
    if keyword in line.lower():
        print(line.strip())
        found = True

if not found:
    print("No matching lines found.")