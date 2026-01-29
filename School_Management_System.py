import os

# Parent Class
class Person:
    def __init__(self, pid, name, age):
        self.pid = pid
        self.name = name
        self.age = age


# Child Class (Inheritance)
class Student(Person):
    def __init__(self, sid, name, age, course):
        super().__init__(sid, name, age)
        self.course = course

    def to_string(self):
        return f"{self.pid},{self.name},{self.age},{self.course}\n"


# Management Class
class StudentManagementSystem:
    FILE_NAME = "students.txt"

    def add_student(self):
        sid = input("Enter Student ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")

        student = Student(sid, name, age, course)

        with open(self.FILE_NAME, "a") as file:
            file.write(student.to_string())

        print("✅ Student added successfully!\n")

    def view_students(self):
        if not os.path.exists(self.FILE_NAME):
            print("❌ No records found.\n")
            return

        print("\n--- Student Records ---")
        with open(self.FILE_NAME, "r") as file:
            for line in file:
                sid, name, age, course = line.strip().split(",")
                print(f"ID: {sid}, Name: {name}, Age: {age}, Course: {course}")
        print()

    def update_student(self):
        sid = input("Enter Student ID to update: ")
        found = False

        if not os.path.exists(self.FILE_NAME):
            print("❌ No records found.\n")
            return

        with open(self.FILE_NAME, "r") as file:
            lines = file.readlines()

        with open(self.FILE_NAME, "w") as file:
            for line in lines:
                if line.startswith(sid + ","):
                    name = input("Enter New Name: ")
                    age = input("Enter New Age: ")
                    course = input("Enter New Course: ")
                    file.write(f"{sid},{name},{age},{course}\n")
                    found = True
                else:
                    file.write(line)

        if found:
            print("✅ Student updated successfully!\n")
        else:
            print("❌ Student ID not found.\n")

    def delete_student(self):
        sid = input("Enter Student ID to delete: ")
        found = False

        if not os.path.exists(self.FILE_NAME):
            print("❌ No records found.\n")
            return

        with open(self.FILE_NAME, "r") as file:
            lines = file.readlines()

        with open(self.FILE_NAME, "w") as file:
            for line in lines:
                if line.startswith(sid + ","):
                    found = True
                else:
                    file.write(line)

        if found:
            print("✅ Student deleted successfully!\n")
        else:
            print("❌ Student ID not found.\n")


def main():
    sms = StudentManagementSystem()

    while True:
        print("===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            sms.add_student()
        elif choice == "2":
            sms.view_students()
        elif choice == "3":
            sms.update_student()
        elif choice == "4":
            sms.delete_student()
        elif choice == "5":
            print("👋 Exiting program. Thank you!")
            break
        else:
            print("❌ Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
