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
              "| Sem:", student["Semester"],
              "| Marks:", student["Marks"])
    print("Total Enrolled Students:", len(students))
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
        print("Student Not Found")
def register_student():
    print("\n--- Register New Student ---")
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
        print("[SUCCESS] Student", name,
              "registered successfully!")
def update_student():
    roll = input("Enter Roll Number to update: ")
    student = students.get(roll)
    if student != None:
        print("\nCurrent Details for", student["Name"],
              "(Roll", roll, ")")
        print("1. Branch:", student["Branch"])
        print("2. Semester:", student["Semester"])
        choice = input("Choose field to update (1 or 2): ")
        if choice == "1":
            new_branch = input("Enter new branch: ")
            student["Branch"] = new_branch
            print("[SUCCESS] Branch updated!")
        elif choice == "2":
            new_semester = input("Enter new semester: ")
            student["Semester"] = new_semester
            print("[SUCCESS] Semester updated to",
                  new_semester)
        else:
            print("Invalid Choice!")
    else:
        print("Student Not Found!")
def academic_performance():
    roll = input("Enter Roll Number for Academic Performance: ")
    student = students.get(roll)
    if student != None:
        marks = student["Marks"]
        total = sum(marks)
        average = total / len(marks)
        print("\n========== ACADEMIC REPORT ==========")
        print("Student Name:", student["Name"],
              "(Roll:", roll, ")")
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
        print("\n[SUCCESS] Record for",
              student["Name"], "(Roll No:", roll,
              ") deleted successfully.")
    else:
        print("Student Not Found!")
def main():
    while True:
        print("\nSelect an operation:")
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
            print("\nThank you for using Student Information System.")
            print("Goodbye!")
            break
        else:
            print("Invalid Choice! Please enter 1 to 7.")
main()