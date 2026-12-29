# AI-Based Student performance analyzer

print("=" * 45)
print("       STUDENT PERFORMANCE ANALYZER")
print("=" * 45)

name = input("\nEnter Student Name: ")

subjects = ["Python", "Machine Learning", "Mathematics",
            "Data Science", "Computer Science"]

marks = []

print("\nEnter Your Subject Marks")

for subject in subjects:
    mark = int(input(f"{subject}: "))
    marks.append(mark)

total = sum(marks)
average = total / len(subjects)

print("\n" + "=" * 45)
print("          PERFORMANCE REPORT")
print("=" * 45)

print(f"\nStudent Name : {name}")
print(f"Total Marks  : {total}/500")
print(f"Average      : {average:.2f}%")

if average >= 90:
    grade = "A+"
    feedback = "Excellent Performance!"
elif average >= 80:
    grade = "A"
    feedback = "Very Good Performance!"
elif average >= 70:
    grade = "B"
    feedback = "Good Performance!"
elif average >= 50:
    grade = "C"
    feedback = "Keep Improving!"
else:
    grade = "D"
    feedback = "More Practice Needed!"

print(f"Grade        : {grade}")
print(f"Feedback     : {feedback}")

print("\nSUBJECT-WISE ANALYSIS")

for subject, mark in zip(subjects, marks):
    bar = "█" * (mark // 10)
    print(f"{subject:20} {bar} {mark}%")

print("\n" + "=" * 45)
print("       ANALYSIS COMPLETED SUCCESSFULLY")
print("=" * 45)