class Student:
    def __init__(self, name):
        if name == "":
            raise ValueError("Student name cannot be empty")
        self.name = name
        self.subject_names = []
        self.marks_list = []

    def add_marks(self, sub, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")
        self.subject_names.append(sub)
        self.marks_list.append(marks)

    def calculate_total(self):
        total = 0
        for m in self.marks_list:
            total = total + m
        return total

    def calculate_average(self):
        if len(self.marks_list) == 0:
            raise ValueError("No marks added")
        return self.calculate_total() / len(self.marks_list)

    def get_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"

    def get_result(self):
        if self.calculate_average() >= 40:
            return "Pass"
        else:
            return "Fail"


def run_analyzer():
    name = input("Enter student name: ")
    while name == "":
        print("Name cannot be empty")
        name = input("Enter student name: ")

    student = Student(name)

    num_subjects = int(input("Enter number of subjects: "))

    for i in range(num_subjects):
        sub = input("\nEnter subject name: ")
        marks = float(input("Enter marks (0-100): "))
        
        while True:
            try:
                student.add_marks(sub, marks)
                break
            except ValueError as e:
                print(e)
                marks = float(input("Enter marks again: "))

    print("\nStudent Report")
    print("Student Name:", student.name)
    print("No of Subjects:", len(student.subject_names))

    for i in range(len(student.subject_names)):
        print(student.subject_names[i], ":", student.marks_list[i])

    print("Total Marks:", student.calculate_total())
    print("Average Percentage:", round(student.calculate_average(), 2), "%")
    print("Grade:", student.get_grade())
    print("Final Result:", student.get_result())


if __name__ == "__main__":
    run_analyzer()
