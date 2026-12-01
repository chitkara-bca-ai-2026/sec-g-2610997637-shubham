import os

def append_entry(filename, entry):
    with open(filename, "a") as file:
        file.write(entry + "\n")
    print("[SUCCESS] New entry logged to", filename)
def display_log(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file:
            entries = file.readlines()
        print("\n========== DAILY LOG BOOK ==========")
        count = 0
        for entry in entries:
            count = count + 1
            print("[{:02d}] {}".format(count, entry.strip()))
        print("\nTotal Logged Entries:", count)
        print("====================================")
    else:
        print("No log file found.")
def main():
    filename = "daily_log.txt"
    if not os.path.exists(filename):
        with open(filename, "w") as file:
            file.write("09:00 AM - System server startup verified.\n")
            file.write("10:30 AM - Morning attendance synchronized.\n")
            file.write("02:15 PM - Network security patch applied.\n")
    while True:
        print("\n================================")
        print("       OFFICE DAILY LOG BOOK")
        print("================================")
        print("1. Add Log Entry")
        print("2. Display Complete Log")
        print("3. Exit")
        choice = input("\nEnter choice (1-3): ")
        if choice == "1":
            entry = input("Enter log entry: ")
            append_entry(filename, entry)
        elif choice == "2":
            display_log(filename)
        elif choice == "3":
            print("\nThank you for using the Daily Log Book.")
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1 to 3.")
main()