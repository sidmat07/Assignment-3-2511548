#  Task 1 — Data Parsing & Profile Cleaning

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for student in raw_students:
    # Removal of white/trailing spaces and converted to Title case
    name = student["name"].strip().title()

    # Convert roll to int
    roll = int(student["roll"])

    # Convert marks_str to integer and creating a marks list
    marks = list(map(int, student["marks_str"].split(", ")))

    # validate name
    is_valid = all(word.isalpha() for word in name.split())

    if is_valid:
        print("✓ Valid name: ", name)
    else:
        print("✗ Invalid name: "), name

    # Store Cleaned Data
    cleaned_students.append({
        "name": name,
        "roll": roll,
        "marks": marks
    })

    # Profile Card
    print("=" * 30)
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks : {marks}")
    print("=" * 30)

# Changes for roll no 103
for student in cleaned_students:
    if student["roll"] == 103:
        print("\nAll Caps + Lower case for roll no 103: ")
        print(student["name"].upper())
        print(student["name"].lower())
