# Import csv module to read/write CSV files
import csv

# Import os module to check if a file exists
import os


# Define a class to manage students
class StudentManager:

    # Class variable: CSV file name
    FILENAME = r"D:\Project_Mrs_Lotfi\students_managment\students.csv"

    # Constructor: runs automatically when object is created
    def __init__(self):
        # List to store all students
        self.students = []

        # Load students from CSV file (if exists)
        self.load_students()

    # -----------------------------
    # Load students from CSV file
    # -----------------------------
    def load_students(self):
        # Check if the CSV file exists
        if os.path.exists(self.FILENAME):

            # Open the file in read mode
            with open(self.FILENAME, mode="r", newline="", encoding="utf-8") as file:

                # Read CSV data as dictionaries
                reader = csv.DictReader(file)

                # Loop through each row in the CSV
                for row in reader:

                    # Convert string values to float for calculations
                    row["midterm"] = float(row["midterm"])
                    row["final"] = float(row["final"])
                    row["total"] = float(row["total"])

                    # Add student record to the list
                    self.students.append(row)

    # -----------------------------
    # Save students to CSV file
    # -----------------------------
    def save_students(self):
        # Open the file in write mode (overwrites old data)
        with open(self.FILENAME, mode="w", newline="", encoding="utf-8") as file:

            # Define column headers
            fieldnames = ["name", "student_id", "midterm", "final", "total"]

            # Create CSV writer object
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            # Write header row
            writer.writeheader()

            # Write all student records
            writer.writerows(self.students)

    # -----------------------------
    # Add a new student
    # -----------------------------
    def add_student(self):
        # Ask user for student name
        name = input("Enter full name: ")

        # Ask user for student ID
        student_id = input("Enter student id: ")

        # Check for duplicate student ID
        for s in self.students:
            if s["student_id"] == student_id:
                print("Student ID already exists!\n")
                return  # Stop function if duplicate found

        # Get midterm score safely
        midterm = self.get_float("Midterm score: ")

        # Get final score safely
        final = self.get_float("Final score: ")

        # Calculate total score (40% midterm, 60% final)
        total = round(0.4 * midterm + 0.6 * final, 2)

        # Create student dictionary
        student = {
            "name": name,
            "student_id": student_id,
            "midterm": midterm,
            "final": final,
            "total": total
        }

        # Add student to list
        self.students.append(student)

        # Confirmation message
        print("Student added successfully!\n")

    # -----------------------------
    # Display all students
    # -----------------------------
    def show_students(self):
        # Check if student list is empty
        if not self.students:
            print("No students have been added!\n")
            return

        # Print header
        print("--- Students List ---\n")

        # Loop through each student
        for s in self.students:
            print(f" Full name: {s['name']}")
            print(f" Student ID: {s['student_id']}")
            print(f" Midterm score: {s['midterm']}")
            print(f" Final score: {s['final']}")
            print(f" Total score: {s['total']:.2f}")
            print("------------------------")

        print()  # Blank line

    # -----------------------------
    # Search student by ID
    # -----------------------------
    def search_student(self):
        # Ask user for student ID
        sid = input("Enter student id: ")

        # Loop through student list
        for s in self.students:
            # Check if ID matches
            if s["student_id"] == sid:
                print("--- Student Info ---\n")
                print(f" Name: {s['name']}")
                print(f" Midterm score: {s['midterm']}")
                print(f" Final score: {s['final']}")
                print(f" Total score: {s['total']:.2f}\n")
                return  # Stop after finding student

        # If student not found
        print("Student not found!\n")

    # -----------------------------
    # Safe float input method
    # -----------------------------
    def get_float(self, prompt):
        # Keep asking until valid number is entered
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Please enter a valid number.")

    # -----------------------------
    # Main menu loop
    # -----------------------------
    def run(self):
        # Infinite loop to keep program running
        while True:
            print("=== Student Score Management System ===")
            print("1. Add student")
            print("2. Show student list")
            print("3. Search student")
            print("4. Save information")
            print("5. Exit")

            # Get user's menu choice
            choice = input("Enter your choice: ")

            # Call appropriate function
            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.show_students()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                self.save_students()
                print("✓ Information saved successfully ✓\n")
            elif choice == "5":
                self.save_students()
                print("Exit program!")
                break  # Exit loop
            else:
                print("Invalid option!\n")


# -----------------------------
# Program entry point
# -----------------------------
if __name__ == "__main__":
    # Create StudentManager object
    manager = StudentManager()

    # Start the menu system
    manager.run()
