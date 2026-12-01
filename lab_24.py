import csv
def read_all_students(filename):
    file = open(filename, "r")
    reader = csv.DictReader(file)
    print("\n========== ALL ENROLLED STUDENTS ==========")
    print("Roll No\tName\tSubject\tMarks")
    count = 0
    for row in reader:
        print(row["RollNo"], "\t", row["Name"], "\t",
              row["Subject"], "\t", row["Marks"])
        count = count + 1
    print("-------------------------------------------")
    print("Total Records:", count)
    file.close()
def filter_students_above_threshold(filename, threshold=50):
    file = open(filename, "r")
    reader = csv.DictReader(file)
    print("\n======= STUDENTS WITH MARKS > 50 =======")
    print("Roll No\tName\tSubject\tMarks")
    count = 0
    for row in reader:
        if int(row["Marks"]) > threshold:
            print(row["RollNo"], "\t", row["Name"], "\t",
                  row["Subject"], "\t", row["Marks"])
            count = count + 1
    print("---------------------------------------")
    print("Qualified Students Count:", count)
    file.close()
while True:
    print("\n===== STUDENT RESULT ANALYSIS SYSTEM =====")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ")
    if choice == "1":
        read_all_students("students_data.csv")
    elif choice == "2":
        filter_students_above_threshold("students_data.csv", 50)
    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break
    else:
        print("Invalid Choice! Please enter 1, 2 or 3.")