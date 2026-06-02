class Person:
    def __init__(self, name: str):
        self.name = name

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Name cannot be empty.")
        self._name = value

    def display_info(self) -> str:
        return f"Name: {self.name}"


class Student(Person):
    def __init__(self, name: str, roll_number: int, grade: str):
        super().__init__(name)
        self.roll_number = roll_number
        self.grade = grade

    @property
    def roll_number(self) -> int:
        return self._roll_number

    @roll_number.setter
    def roll_number(self, value: int) -> None:
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Roll Number must be a positive integer.")
        self._roll_number = value

    @property
    def grade(self) -> str:
        return self._grade

    @grade.setter
    def grade(self, value: str) -> None:
        value = value.strip().upper()
        if len(value) != 1 or value not in "ABCDEF":
            raise ValueError("Grade must be a single letter from A to F.")
        self._grade = value

    def display_info(self) -> str:
        return f"Name: {self.name}, Roll Number: {self.roll_number}, Grade: {self.grade}"

    def __str__(self) -> str:
        return self.display_info()


class StudentManager:
    def __init__(self):
        self._students: list[Student] = []

    def add_student(self, student: Student) -> None:
        if self.find_student(student.roll_number) is not None:
            print(f"A student with roll number {student.roll_number} already exists.")
            return
        self._students.append(student)
        print("Student added successfully.")

    def list_students(self) -> None:
        if not self._students:
            print("No students found.")
            return
        print("\nStudents:")
        for student in self._students:
            print(student.display_info())
        print()

    def find_student(self, roll_number: int) -> Student | None:
        return next((student for student in self._students if student.roll_number == roll_number), None)

    def search_student(self, roll_number: int) -> None:
        student = self.find_student(roll_number)
        if student is None:
            print("Student not found.")
            return
        print("Student found:")
        print(student.display_info())

    def update_grade(self, roll_number: int, new_grade: str) -> None:
        student = self.find_student(roll_number)
        if student is None:
            print("Student not found.")
            return
        try:
            student.grade = new_grade
            print("Grade updated successfully.")
        except ValueError as error:
            print(error)


def show_menu() -> None:
    print("\nStudent Management System")
    print("1. Add new student")
    print("2. List all students")
    print("3. Search student by roll number")
    print("4. Update student grade")
    print("5. Exit")


def read_int(prompt: str) -> int | None:
    value = input(prompt).strip()
    if not value:
        print("Input cannot be empty.")
        return None
    try:
        number = int(value)
        if number <= 0:
            print("Please enter a positive integer.")
            return None
        return number
    except ValueError:
        print("Please enter a valid integer.")
        return None


def read_grade(prompt: str) -> str | None:
    value = input(prompt).strip().upper()
    if len(value) != 1 or value not in "ABCDEF":
        print("Grade must be a single letter from A to F.")
        return None
    return value


def main() -> None:
    manager = StudentManager()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            roll_number = read_int("Enter roll number: ")
            grade = read_grade("Enter grade (A-F): ")
            if not name or roll_number is None or grade is None:
                print("Invalid input. Please try again.")
                continue
            try:
                manager.add_student(Student(name, roll_number, grade))
            except ValueError as error:
                print(error)
        elif choice == "2":
            manager.list_students()
        elif choice == "3":
            roll_number = read_int("Enter roll number to search: ")
            if roll_number is None:
                continue
            manager.search_student(roll_number)
        elif choice == "4":
            roll_number = read_int("Enter roll number to update grade: ")
            if roll_number is None:
                continue
            grade = read_grade("Enter new grade (A-F): ")
            if grade is None:
                continue
            manager.update_grade(roll_number, grade)
        elif choice == "5":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid option. Please select 1-5.")


if __name__ == "__main__":
    main()
