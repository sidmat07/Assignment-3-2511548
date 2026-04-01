# Task 2 — Marks Analysis Using Loops & Conditionals

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

# function to get grades
def grade_received(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    else:
        return "F"

print("Student: ", student_name)
print("\nMarks Received: ")

#1 Print each subject along side its marks and grade
for i in range(len(subjects)):
    print(subjects[i], " - ", grade_received(marks[i]))

#2.1 Print total marks
print("Total marks received: ", sum(marks))

#2.2 Print Average
print("Average: ", round(sum(marks)/len(marks), 2))

#2.3 Highest Scoring Subject
max_marks = max(marks)
highest_scoring_subject = subjects[marks.index(max_marks)]
print("Highest Scoring Subject: ", highest_scoring_subject, "-", max_marks)

#2.3 Lowest Scoring Subject
min_marks = min(marks)
lowest_scoring_subject = subjects[marks.index(min_marks)]
print("Lowest Scoring Subject: ", lowest_scoring_subject, "-", min_marks)

#3 Simulate a marks-entry system that allows adding new subjects
new_count = 0
while True:
    subject = input("\nEnter subject name (or type 'done' to stop): ")

    if subject.lower() == "done":
        break

    try:
        mark = int(input("Enter marks (0-100): "))

        if 0 <= mark <= 100:
            subjects.append(subject)
            marks.append(mark)
            new_count += 1
        else:
            print("Invalid marks! Must be between 0 and 100.")

    except:
        print("Invalid input! Enter numeric value.")

# Updated Average
print("\nNew Subjects Added: ", new_count)
print("Updated Average: ", round(sum(marks)/len(marks), 2))