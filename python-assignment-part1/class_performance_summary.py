# Task 3 — Class Performance Summary

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("Name\t\t","|","Average\t","|","Status\t")
print("=" *45)

passed_student_count = 0
failed_student_count = 0
topper_name = ""
topper_average = 0
averages = []

for student in class_data:
    name = student[0]
    marks = student[1]
    status = ""

    avg = round(sum(marks)/len(marks), 2)
    averages.append(avg)
    if avg >= 60:
        status = "Pass"
        passed_student_count += 1
    else:
        status = "Fail"
        failed_student_count += 1

    # Topper
    if(avg > topper_average):
        topper_average = avg
        topper_name = name
    
    # Formatted Class Report
    print(name, "\t", "|", avg, "\t", "|", status)

# Number of students who passed and who failed
print("Number of students who passed: ", passed_student_count)
print("Number of students who failed: ", failed_student_count)

# Class Topper
print (topper_name, "-", topper_average)

# Class average
class_average = round(sum(averages)/len(averages), 2)
print("Class Average: ", class_average)