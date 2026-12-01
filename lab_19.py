import os

def write_notes(filename, content):
    with open(filename, "w") as file:
        file.write(content)
    print("[SUCCESS] Notes successfully saved to", filename)
def read_notes(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file:

            content = file.read()
        return content
    else:
        return "No notes file exists yet."
def main():
    filename = "notes.txt"
    while True:
        print("\n================================")
        print("    STUDENT NOTES MANAGEMENT SYSTEM")
        print("================================")
        print("1. Write / Save Notes")
        print("2. View Saved Notes")
        print("3. Exit")
        choice = input("\nEnter choice (1-3): ")
        if choice == "1":
            print("\n--- Write Notes ---")
            content = input("Enter notes to save: ")
            write_notes(filename, content)
        elif choice == "2":
            print("\n--- Notes Content (notes.txt) ---")
            notes = read_notes(filename)
            print(notes)
        elif choice == "3":
            print("\nThank you for using the Notes Management System.")
            print("Goodbye!")
            break
        else:
            print("Invalid Choice! Please enter 1 to 3.")
main()