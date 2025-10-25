from dto.student import Student
from service.student_service import StudentService

def main():
    service = StudentService()
    students = []

    number_of_students = int(input("Enter the number of students: "))
    for i in range(number_of_students):
        print(f"\nEnter details for student {i + 1}")
        name = input("Enter student name: ")
        roll_number = int(input("Enter roll number: "))
        marks = []

        num_subjects = int(input("Enter number of subjects: "))
        for j in range(num_subjects):
            while True:
                try:
                    mark = int(input(f"Subject {j + 1} marks: "))
                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    else:
                        print("Marks should be between 0 and 100.")
                except ValueError:
                    print("Please enter a valid number.")

        student = Student(name, roll_number, marks)
        students.append(student)

    print("\n Report Cards ")
    for student in students:
        service.print_report_card(student)

def start_program():
    main()

if __name__ == "__main__":
    start_program()
