# Student Grade Evaluation Program

marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

average = sum(marks) / 5

# Grade Calculation
if average >= 85:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 55:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "Fail"

print("\nAverage Marks:", round(average, 2))
print("Grade:", grade)
