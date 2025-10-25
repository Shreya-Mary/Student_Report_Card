class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def get_name(self):
        return self.name

    def get_roll_number(self):
        return self.roll_number

    def get_marks(self):
        return self.marks

    def calculate_total(self):
        return sum(self.marks)

    def calculate_average(self):
        if len(self.marks) == 0:
            return 0
        return self.calculate_total() / len(self.marks)

    def get_grade(self):
        average = self.calculate_average()
        if average >= 90:
            return "GRADE A"
        elif average >= 75:
            return "GRADE B"
        elif average >= 60:
            return "GRADE C"
        elif average >= 50:
            return "GRADE D"
        else:
            return "GRADE F"
