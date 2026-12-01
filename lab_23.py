import os

# Function to store student marks
def store_student(filename, name, marks):

    file = open(filename, "a")

    file.write(name + "," + str(marks) + "\n")

    file.close()

    print("Record stored successfully!")


# Function to display records and calculate average
def display_and_calculate_average(filename):

    if os.path.exists(filename) == False:
        print("File does not exist!")
        return

    file = open(filename, "r")

    total_marks = 0
    total_students = 0

    print("\n--------- STUDENT MARKS LEDGER ---------")
    print("No.   Student Name       Marks Obtained")
    print("----------------------------------------")

    for line in file:

        data = line.strip().split(",")

        if len(data) == 2:

            name = data[0]
            marks = int(data[1])

            total_students = total_students + 1
            total_marks = total_marks + marks

            print(total_students, "    ", name, "              ", marks)

    file.close()

    print("----------------------------------------")

    if total_students > 0:

        average = total_marks / total_students

        print("Total Students :", total_students)
        print("Total Marks    :", total_marks)
        print("Class Average  : {:.2f}".format(average))

    else:
        print("No student records found!")


# Create file with sample records if it does not exist
filename = "student_marks.txt"

if os.path.exists(filename) == False:

    file = open(filename, "w")

    file.write("Aman,85\n")
    file.write("Riya,92\n")
    file.write("Karan,78\n")

    file.close()


# Main Program
while True:

    print("\nSTUDENT MARKS FILE HANDLING TOOL")

    print("1. Add & Store Student Marks")
    print("2. Display Records & Class Average")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    # Choice 1: Add student marks
    if choice == "1":

        name = input("Enter Student Name: ")

        try:
            marks = int(input("Enter Marks (0-100): "))

            if marks >= 0 and marks <= 100:

                store_student(filename, name, marks)

            else:
                print("Invalid Marks! Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter marks in numbers only!")

    # Choice 2: Display records
    elif choice == "2":

        display_and_calculate_average(filename)

    # Choice 3: Exit
    elif choice == "3":

        print("Thank you for using Student Marks Tool. Goodbye!")

        break

    else:
        print("Invalid Choice! Please enter 1, 2 or 3.")