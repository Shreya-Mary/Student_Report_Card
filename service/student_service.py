class StudentService:
    def print_report_card(self, student):
        name = student.get_name()
        roll_number = student.get_roll_number()
        total = student.calculate_total()
        average = student.calculate_average()
        grade = student.get_grade()

        print("\nReport Card")
        print(f"Name         : {name}")
        print(f"Roll Number  : {roll_number}")
        print(f"Total Marks  : {total}")
        print(f"Average Marks: {average:.2f}")
        print(f"Grade        : {grade}")
