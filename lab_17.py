students = {
    "101": {
        "Name": "Aman",
        "Marks": [85, 90, 78]
    },

    "102": {
        "Name": "Riya",
        "Marks": [92, 88, 95]
    },

    "103": {
        "Name": "Karan",
        "Marks": [74, 80, 82]
    }
}
def calculate_results(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average
def display_student(roll, student):
    marks = student["Marks"]
    total, average = calculate_results(marks)
    print("Roll No:", roll,
          "| Name:", student["Name"],
          "| Marks:", marks,
          "| Total:", total,
          "| Average:", round(average, 2), "%")
def add_student(records, roll, name, marks):
    if roll in records:

        print("[ERROR] Roll Number Already Exists!")
    else:
        records[roll] = {
            "Name": name,
            "Marks": marks
        }
        print("[SUCCESS] Student", name,
              "(Roll No:", roll,
              ") added successfully.")
def view_students():
    print("\n--- All Student Records ---")
    for roll, student in students.items():
        display_student(roll, student)
    print("Total Students:", len(students))
def register_student():
    print("\n--- Add New Student ---")
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    marks = []
    print("Enter marks for 3 subjects:")
    for i in range(3):
        mark = int(input("Subject " + str(i+1) + ": "))
        marks.append(mark)
    add_student(students, roll, name, marks)
def search_student():
    roll = input("Enter Roll Number to search: ")
    student = students.get(roll)
    if student != None:
        print("\n[RECORD FOUND]")
        display_student(roll, student)
    else:

        print("[ERROR] No student found with Roll Number", roll)
def main():
    while True:
        print("\n================================")
        print("   STUDENT RECORDS MANAGEMENT SYSTEM")
        print("================================")
        print("1. Display All Students")
        print("2. Add New Student")
        print("3. Search Student")
        print("4. Exit")
        choice = input("\nEnter choice (1-4): ")
        if choice == "1":
            view_students()
        elif choice == "2":
            register_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("\nThank you for using Student Records System.")
            print("Goodbye!")
            break
        else:
            print("Invalid Choice! Please enter 1 to 4.")
main()