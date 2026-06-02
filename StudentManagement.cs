using System;
using System.Collections.Generic;

namespace StudentManagementApp
{
    class Person
    {
        private string _name;

        public string Name
        {
            get => _name;
            set
            {
                if (string.IsNullOrWhiteSpace(value))
                    throw new ArgumentException("Name cannot be empty.");
                _name = value.Trim();
            }
        }

        public Person(string name)
        {
            Name = name;
        }

        public virtual string DisplayInfo()
        {
            return $"Name: {Name}";
        }
    }

    class Student : Person
    {
        private char _grade;

        public int RollNumber { get; set; }

        public char Grade
        {
            get => _grade;
            set
            {
                var upper = char.ToUpper(value);
                if (upper < 'A' || upper > 'F')
                    throw new ArgumentException("Grade must be a letter from A to F.");
                _grade = upper;
            }
        }

        public Student(string name, int rollNumber, char grade)
            : base(name)
        {
            if (rollNumber <= 0)
                throw new ArgumentException("Roll Number must be a positive integer.");
            RollNumber = rollNumber;
            Grade = grade;
        }

        public override string DisplayInfo()
        {
            return $"Name: {Name}, Roll Number: {RollNumber}, Grade: {Grade}";
        }

        public override string ToString()
        {
            return DisplayInfo();
        }
    }

    class StudentManager
    {
        private readonly List<Person> _students = new List<Person>();

        public void AddStudent(Student student)
        {
            if (FindStudent(student.RollNumber) != null)
            {
                Console.WriteLine($"A student with roll number {student.RollNumber} already exists.");
                return;
            }

            _students.Add(student);
            Console.WriteLine("Student added successfully.");
        }

        public void ListStudents()
        {
            if (_students.Count == 0)
            {
                Console.WriteLine("No students found.");
                return;
            }

            Console.WriteLine("\nStudents:");
            foreach (var person in _students)
            {
                Console.WriteLine(person.DisplayInfo());
            }
            Console.WriteLine();
        }

        public Student FindStudent(int rollNumber)
        {
            foreach (var person in _students)
            {
                if (person is Student student && student.RollNumber == rollNumber)
                    return student;
            }
            return null;
        }

        public void SearchStudent(int rollNumber)
        {
            var student = FindStudent(rollNumber);
            if (student == null)
            {
                Console.WriteLine("Student not found.");
                return;
            }
            Console.WriteLine("Student found:");
            Console.WriteLine(student.DisplayInfo());
        }

        public void UpdateGrade(int rollNumber, char grade)
        {
            var student = FindStudent(rollNumber);
            if (student == null)
            {
                Console.WriteLine("Student not found.");
                return;
            }

            try
            {
                student.Grade = grade;
                Console.WriteLine("Grade updated successfully.");
            }
            catch (ArgumentException ex)
            {
                Console.WriteLine(ex.Message);
            }
        }
    }

    class Program
    {
        static void ShowMenu()
        {
            Console.WriteLine("\nStudent Management System");
            Console.WriteLine("1. Add new student");
            Console.WriteLine("2. List all students");
            Console.WriteLine("3. Search student by roll number");
            Console.WriteLine("4. Update student grade");
            Console.WriteLine("5. Exit");
        }

        static int? ReadInt(string prompt)
        {
            Console.Write(prompt);
            var input = Console.ReadLine();
            if (string.IsNullOrWhiteSpace(input))
                return null;

            if (int.TryParse(input.Trim(), out var value) && value > 0)
                return value;

            Console.WriteLine("Please enter a valid positive integer.");
            return null;
        }

        static char? ReadGrade(string prompt)
        {
            Console.Write(prompt);
            var input = Console.ReadLine();
            if (string.IsNullOrWhiteSpace(input) || input.Trim().Length != 1)
            {
                Console.WriteLine("Grade must be a single letter from A to F.");
                return null;
            }

            var grade = char.ToUpper(input.Trim()[0]);
            if (grade < 'A' || grade > 'F')
            {
                Console.WriteLine("Grade must be a letter from A to F.");
                return null;
            }

            return grade;
        }

        static void Main()
        {
            var manager = new StudentManager();

            while (true)
            {
                ShowMenu();
                Console.Write("Choose an option: ");
                var choice = Console.ReadLine();

                switch (choice)
                {
                    case "1":
                        Console.Write("Enter student name: ");
                        var name = Console.ReadLine()?.Trim();
                        var rollNumber = ReadInt("Enter roll number: ");
                        var grade = ReadGrade("Enter grade (A-F): ");

                        if (string.IsNullOrWhiteSpace(name) || rollNumber == null || grade == null)
                        {
                            Console.WriteLine("Invalid input. Please try again.");
                            break;
                        }

                        try
                        {
                            manager.AddStudent(new Student(name, rollNumber.Value, grade.Value));
                        }
                        catch (ArgumentException ex)
                        {
                            Console.WriteLine(ex.Message);
                        }
                        break;
                    case "2":
                        manager.ListStudents();
                        break;
                    case "3":
                        var searchRoll = ReadInt("Enter roll number to search: ");
                        if (searchRoll != null)
                            manager.SearchStudent(searchRoll.Value);
                        break;
                    case "4":
                        var updateRoll = ReadInt("Enter roll number to update grade: ");
                        if (updateRoll == null)
                            break;
                        var newGrade = ReadGrade("Enter new grade (A-F): ");
                        if (newGrade == null)
                            break;
                        manager.UpdateGrade(updateRoll.Value, newGrade.Value);
                        break;
                    case "5":
                        Console.WriteLine("Exiting application. Goodbye!");
                        return;
                    default:
                        Console.WriteLine("Invalid option. Please select 1-5.");
                        break;
                }
            }
        }
    }
}
