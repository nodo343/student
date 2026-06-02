class Student:
    def __init__(self, name: str, roll_number: int, grade: str):
        self.name = name
        self.roll_number = roll_number
        self.grade = grade.upper()

    def __str__(self) -> str:
        return f"Name: {self.name}, Roll Number: {self.roll_number}, Grade: {self.grade}"


class StudentManager:
    def __init__(self):
        self.students: list[Student] = []

    def add_student(self, student: Student) -> None:
        if self.find_student(student.roll_number) is not None:
            print(f"A student with roll number {student.roll_number} already exists.")
            return
        self.students.append(student)
        print("Student added successfully.")

    def list_students(self) -> None:
        if not self.students:
            print("No students found.")
            return
        print("\nStudents:")
        for student in self.students:
            print(student)
        print()

    def find_student(self, roll_number: int):
        for student in self.students:
            if student.roll_number == roll_number:
                return student
        return None

    def update_student(self, roll_number: int) -> None:
        student = self.find_student(roll_number)
        if student is None:
            print("Student not found.")
            return

        print("Enter new values (leave blank to keep current):")
        new_name = input(f"Name [{student.name}]: ").strip()
        new_grade = input(f"Grade [{student.grade}]: ").strip().upper()

        if new_name:
            student.name = new_name
        if new_grade:
            student.grade = new_grade

        print("Student updated successfully.")

    def remove_student(self, roll_number: int) -> None:
        student = self.find_student(roll_number)
        if student is None:
            print("Student not found.")
            return
        self.students.remove(student)
        print("Student removed successfully.")


def show_menu() -> None:
    print("\nStudent Management System")
    print("1. Add new student")
    print("2. List all students")
    print("3. Update student")
    print("4. Delete student")
    print("5. Exit")


def get_int_input(prompt: str):
    value = input(prompt).strip()
    if not value:
        return None
    if not value.isdigit():
        print("Please enter a valid number.")
        return None
    return int(value)


def main() -> None:
    manager = StudentManager()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            roll_number = get_int_input("Enter roll number: ")
            grade = input("Enter grade (A-F): ").strip().upper()
            if not name or roll_number is None or not grade:
                print("Invalid input. Please try again.")
                continue
            manager.add_student(Student(name, roll_number, grade))
        elif choice == "2":
            manager.list_students()
        elif choice == "3":
            roll_number = get_int_input("Enter roll number to update: ")
            if roll_number is None:
                continue
            manager.update_student(roll_number)
        elif choice == "4":
            roll_number = get_int_input("Enter roll number to delete: ")
            if roll_number is None:
                continue
            manager.remove_student(roll_number)
        elif choice == "5":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid option. Please select 1-5.")


if __name__ == "__main__":
    main()
