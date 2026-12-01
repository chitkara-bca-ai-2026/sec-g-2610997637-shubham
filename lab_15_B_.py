students = {
    "101": {
        "Name": "Aman",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [85, 90, 78]
    },

    "102": {
        "Name": "Riya",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [92, 88, 95]
    },

    "103": {
        "Name": "Karan",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [74, 80, 82]
    }
}

def view_students():

    print("\n--- Enrolled Student Records ---")

    for roll, student in students.items():

        print("Roll No:", roll,
              "| Name:", student["Name"],
              "| Branch:", student["Branch"],
              "| Semester:", student["Semester"],
              "| Marks:", student["Marks"])

    print("Total Students:", len(students))

def search_student():
    roll = input("Enter Roll Number to search: ")
    student = students.get(roll)
    if student != None:
        print("\n[FOUND] Student Record")
        print("Name:", student["Name"])
        print("Branch:", student["Branch"])
        print("Semester:", student["Semester"])
        print("Marks:", student["Marks"])
    else:
        print("Student Not Found!")

def register_student():
    roll = input("Enter Roll Number: ")
    if roll in students:

        print("Roll Number Already Exists!")
    else:
        name = input("Enter Student Name: ")
        branch = input("Enter Branch: ")
        semester = input("Enter Semester: ")
        marks = []
        print("Enter marks in 3 subjects:")
        for i in range(3):

            mark = int(input("Subject " + str(i+1) + ": "))

            marks.append(mark)
        students[roll] = {
            "Name": name,
            "Branch": branch,
            "Semester": semester,
            "Marks": marks
        }
        print("Student Registered Successfully!")

def update_student():
    roll = input("Enter Roll Number to update: ")
    student = students.get(roll)
    if student != None:
        print("Current Name:", student["Name"])
        print("1. Update Branch")
        print("2. Update Semester")
        choice = input("Choose field to update: ")
        if choice == "1":
            branch = input("Enter New Branch: ")
            student["Branch"] = branch
            print("Branch Updated Successfully!")
        elif choice == "2":
            semester = input("Enter New Semester: ")
            student["Semester"] = semester
            print("Semester Updated Successfully!")
        else:
            print("Invalid Choice!")
    else:
        print("Student Not Found!")
def academic_performance():
    roll = input("Enter Roll Number: ")
    student = students.get(roll)
    if student != None:
        marks = student["Marks"]
        total = sum(marks)
        average = total / len(marks)
        print("\n========== ACADEMIC REPORT ==========")
        print("Student Name:", student["Name"])
        print("Subject Marks:", marks)
        print("Total Marks:", total, "/ 300")
        print("Average Marks:", round(average, 2), "%")
        if average >= 40:
            print("Final Result: PASS")
        else:
            print("Final Result: FAIL")
        print("=====================================")
    else:
        print("Student Not Found!")
def delete_student():
    roll = input("Enter Roll Number to delete: ")
    student = students.pop(roll, None)
    if student != None:
        print("[SUCCESS] Record for", student["Name"],
              "deleted successfully.")
    else:
        print("Student Not Found!")
def main():
    while True:
        print("\n======================================")
        print(" STUDENT INFORMATION MANAGEMENT SYSTEM")
        print("======================================")
        print("1. View All Students")
        print("2. Search Student by Roll Number")
        print("3. Register New Student")
        print("4. Update Student Details")
        print("5. View Academic Performance")
        print("6. Delete Student Record")
        print("7. Exit")
        choice = input("\nEnter your choice (1-7): ")
        if choice == "1":
            view_students()
        elif choice == "2":
            search_student()
        elif choice == "3":
            register_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            academic_performance()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            print("Thank You! Goodbye!")
            break
        else:
            print("Invalid Choice! Please enter 1")
main()