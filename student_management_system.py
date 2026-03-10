class Student:

    def __init__(self, id, name, course, age, fees):
        self.id = id
        self.name = name
        self.course = course
        self.age = age
        self.fees = fees


class StudentManagementSystem:

    def __init__(self):
        self.students = []
        self.admin_user = "admin"
        self.admin_pass = "1234"

    # ---------------- LOGIN ----------------

    def login(self):

        print("\n===== ADMIN LOGIN =====")

        username = input("Username: ")
        password = input("Password: ")

        if username == self.admin_user and password == self.admin_pass:
            print("\nLogin Successful")
            self.dashboard()
        else:
            print("Invalid Login")

    # ---------------- DASHBOARD ----------------

    def dashboard(self):

        while True:

            print("\n===== ADMIN DASHBOARD =====")

            print("1 Add Student")
            print("2 View Students")
            print("3 Search Student")
            print("4 Edit Student")
            print("5 Delete Student")
            print("6 Course Management")
            print("7 Fees Management")
            print("8 Exit")

            choice = input("Select Option: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.edit_student()

            elif choice == "5":
                self.delete_student()

            elif choice == "6":
                self.course_management()

            elif choice == "7":
                self.fees_management()

            elif choice == "8":
                print("Exiting System")
                break

    # ---------------- ADD STUDENT ----------------

    def add_student(self):

        id = len(self.students) + 1
        name = input("Student Name: ")
        course = input("Course: ")
        age = input("Age: ")
        fees = input("Fees: ")

        student = Student(id, name, course, age, fees)

        self.students.append(student)

        print("Student Added Successfully")

    # ---------------- VIEW STUDENTS ----------------

    def view_students(self):

        print("\nID | Name | Course | Age | Fees")

        for s in self.students:
            print(s.id, "|", s.name, "|", s.course, "|", s.age, "|", s.fees)

    # ---------------- SEARCH STUDENT ----------------

    def search_student(self):

        name = input("Enter Student Name: ")

        for s in self.students:
            if s.name.lower() == name.lower():
                print(s.id, s.name, s.course, s.age, s.fees)
                return

        print("Student Not Found")

    # ---------------- EDIT STUDENT ----------------

    def edit_student(self):

        id = int(input("Enter Student ID: "))

        for s in self.students:
            if s.id == id:

                s.name = input("New Name: ")
                s.course = input("New Course: ")
                s.age = input("New Age: ")

                print("Student Updated")
                return

        print("Student Not Found")

    # ---------------- DELETE STUDENT ----------------

    def delete_student(self):

        id = int(input("Enter Student ID: "))

        for s in self.students:
            if s.id == id:
                self.students.remove(s)
                print("Student Deleted")
                return

        print("Student Not Found")

    # ---------------- COURSE MANAGEMENT ----------------

    def course_management(self):

        course = input("Enter Course Name: ")
        print("Course Added:", course)

    # ---------------- FEES MANAGEMENT ----------------

    def fees_management(self):

        id = int(input("Enter Student ID: "))
        fees = input("Enter Fees Amount: ")

        for s in self.students:
            if s.id == id:
                s.fees = fees
                print("Fees Updated")
                return

        print("Student Not Found")


# ---------------- RUN PROGRAM ----------------

sms = StudentManagementSystem()
sms.login()