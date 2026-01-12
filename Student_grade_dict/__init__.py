class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def update_grade(self, new_grade):
        self.grade = new_grade

    def display(self):
        print(f"ID: {self.student_id}, Name: {self.name}, Grade: {self.grade}")


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        sid = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        grade = input("Enter Student Grade: ")
        student = Student(sid, name, grade)
        self.students.append(student)
        print("Student added successfully!")

    def update_student_grade(self):
        sid = input("Enter Student ID to update grade: ")
        for student in self.students:
            if student.student_id == sid:
                new_grade = input("Enter new grade: ")
                student.update_grade(new_grade)
                print("Grade updated successfully!")
                return
        print("Student not found!")

    def view_students(self):
        if not self.students:
            print("No students available.")
            return
        print("\n--- Student List ---")
        for student in self.students:
            student.display()

    def delete_student(self):
        sid = input("Enter Student ID to delete: ")
        for student in self.students:
            if student.student_id == sid:
                self.students.remove(student)
                print("Student deleted successfully!")
                return
        print("Student not found!")

    def run(self):
        while True:
            print("\n------ Student Grade Management System ------")
            print("1. Add Student")
            print("2. Update Student Grade")
            print("3. View Students")
            print("4. Delete Student")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.update_student_grade()
            elif choice == "3":
                self.view_students()
            elif choice == "4":
                self.delete_student()
            elif choice == "5":
                print("Thank you!")
                break
            else:
                print("Invalid choice!")


# Run the program
sms = StudentManagementSystem()
sms.run()
