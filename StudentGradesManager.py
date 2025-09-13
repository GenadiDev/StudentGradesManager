students = {}

n = int(input("Enter number of students: ")) 

for i in range(n):
    name = input("\nEnter student name {i+1}: ")
    math = float(input("Math grade: "))
    english = float(input("English grade: "))
    informatics = float(input("Informatics grade"))

# Calculates the average grade for each entered student.    
    avg = (math + english + informatics) / 3
    students[name] = round(avg, 2)

# Сортиране по успех
sorted_students = sorted(students.items(), key=lambda x: x[1], reverse=True)

# Student ranking based on their average grades (sorted).
print("\nКласация по среден успех:")
for student, avg in sorted_students:
    print(f"{student}: {avg}")

# Displays the top and lowest performing student based on average grade.
best = sorted_students[0]
worst = sorted_students[-1]
print("\nBest_student: {best[0]} with an average grade {best[1]}")
print("Needs improvement: {worst[0]} with an average grade {worst[1]}")
