print("===== STUDENT GRADEBOOK ANALYTICS =====")


while True:
    try:
        n = int(input("Enter number of students: "))
        if n > 0:
            break
        print("Please enter a positive number.")
    except ValueError:
        print("Invalid input! Enter an integer.")


students = ()


for i in range(n):

    print("\nEnter details for Student", i + 1)

    roll_no = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")

    marks = []

    for j in range(1, 5):
        while True:
            try:
                mark = float(input(f"Enter marks in Subject {j} (0-100): "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Invalid input! Enter numeric marks.")

   
    marks_tuple = tuple(marks)

    
    student = (roll_no, name, marks_tuple)

    
    students += (student,)


results = []

print("\n========== STUDENT RESULTS ==========")

for student in students:

    
    roll, name, (m1, m2, m3, m4) = student

    total = m1 + m2 + m3 + m4
    percentage = total / 4

    
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    print("\nRoll Number:", roll)
    print("Name:", name)
    print("Marks:", m1, m2, m3, m4)
    print("Total:", total, "/ 400")
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)

    
    results.append((roll, name, total, percentage, grade))



topper = max(results, key=lambda x: x[3])
lowest = min(results, key=lambda x: x[3])

print("\n========== CLASS PERFORMANCE ==========")

print("\nClass Topper:")
print("Name:", topper[1])
print("Percentage:", round(topper[3], 2), "%")

print("\nLowest Scorer:")
print("Name:", lowest[1])
print("Percentage:", round(lowest[3], 2), "%")



subject_totals = [0, 0, 0, 0]

for student in students:
    roll, name, marks = student

    for j in range(4):
        subject_totals[j] += marks[j]

print("\n========== SUBJECT-WISE AVERAGES ==========")

for j in range(4):
    average = subject_totals[j] / n
    print(f"Subject {j + 1} Average: {average:.2f}")



pass_count = 0

for student in students:

    roll, name, marks = student

    if all(mark >= 33 for mark in marks):
        pass_count += 1

print("\nStudents passing all subjects:", pass_count)



ranked_students = tuple(
    sorted(results, key=lambda x: x[3], reverse=True)
)

print("\n========== STUDENT RANKING ==========")

for rank, student in enumerate(ranked_students, start=1):

    roll, name, total, percentage, grade = student

    print(
        f"Rank {rank}: {name} | "
        f"Roll: {roll} | "
        f"Percentage: {percentage:.2f}% | "
        f"Grade: {grade}"
    )

print("\nFinal Nested Student Tuple:")
print(students)

print("\n===== GRADEBOOK ANALYSIS COMPLETED =====")
