
SUBJECTS = ("English", "Maths", "Computer")
# get_marks function 
def get_marks(subject):
    while True:
        marks = input(f"Enter {subject} marks: ")

        if not marks.isdigit():
            print("Invalid marks, try again")
            continue

        marks = int(marks)

        if marks < 0 or marks > 100:
            print("Invalid marks, try again")
            continue

        return marks

# calculate_result function 
def calculate_result(marks):
    total = sum(marks)
    percentage = round(total / (len(marks) * 100) * 100, 2)
    if percentage>=80:
        grade="A"
    elif percentage>=70 and percentage<80:
        grade="B"
    elif percentage>=60 and percentage<70:
        grade ="C"
    elif percentage>=50 and percentage<60:
        grade ="D"
    else:
        grade ="F"
    return (total ,percentage ,grade)

# print_report function 
def print_report(name ,marks):
    print("\n----- Student Report Card -----")
    print(f"Name: {name}")
    for i in range(len(SUBJECTS)):
        print(SUBJECTS[i] ,marks[i])

    total, percentage, grade = calculate_result(marks)

    if grade == "F":
        result = "Fail"
    else:
        result = "Pass"

    print(f"Total: {total}")
    print(f"Percentage: {percentage}%")
    print(f"Grade: {grade}")
    print(f"Result: {result}")


# find_topper function 
def find_topper(students):
    topper_name =""
    highest_percentage =0
    for student in students:
        name = student[0]
        marks = student[1]

        total, percentage, grade = calculate_result(marks)

        if topper_name == "" or percentage > highest_percentage:
            highest_percentage = percentage
            topper_name = name

    return (topper_name, highest_percentage)

students = []

student_count = int(input("How many students? "))
while student_count <= 0:
    print("Please enter at least 1 student.")
    student_count = int(input("How many students? "))

for i in range(student_count):
    name = input(f"\nEnter student {i+1} name: ").title()

    marks = ()

    for subject in SUBJECTS:
        subject_marks = get_marks(subject)
        marks += (subject_marks,)

    student = (name, marks)
    students.append(student)


# Print all students report cards
for student in students:
    name = student[0]
    marks = student[1]

    print_report(name, marks)


# Find topper
topper_name, topper_percentage = find_topper(students)

print("\n----- Class Topper -----")
print(f"Topper: {topper_name}")
print(f"Percentage: {topper_percentage}%")


# Calculate class average
total_percentage = 0

for student in students:
    marks = student[1]
    total, percentage, grade = calculate_result(marks)
    total_percentage += percentage

class_average = round(total_percentage / student_count, 2)

print(f"\nClass Average: {class_average}%")