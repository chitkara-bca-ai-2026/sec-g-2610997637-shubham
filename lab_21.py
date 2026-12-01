import os

def get_document_statistics(filename):
    with open(filename, "r") as file:
        lines = file.readlines()
    line_count = len(lines)
    word_count = 0
    char_count = 0
    for line in lines:
        words = line.split()
        word_count = word_count + len(words)
        char_count = char_count + len(line)
    return line_count, word_count, char_count
def display_document(filename):

    with open(filename, "r") as file:

        lines = file.readlines()
    print("\n--- Document Preview (document.txt) ---")
    for i in range(len(lines)):

        print(i + 1, "|", lines[i].strip())

def main():
    filename = "document.txt"
    if not os.path.exists(filename):
        with open(filename, "w") as file:
            file.write("Artificial Intelligence is transforming modern industries.\n")
            file.write("Python provides powerful libraries for text processing and data analysis.\n")
            file.write("Developers use file handling to store and retrieve persistent records.\n")
            file.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")

    while True:
        print("\n================================")
        print("    DOCUMENT STATISTICS ANALYZER")
        print("================================")
        print("1. Calculate Document Statistics")
        print("2. Display Document Content")
        print("3. Exit")
        choice = input("\nEnter choice (1-3): ")
        if choice == "1":
            line_count, word_count, char_count = get_document_statistics(filename)
            print("\n========== DOCUMENT REPORT ==========")
            print("Target File    :", filename)
            print("Total Lines    :", line_count)
            print("Total Words    :", word_count)
            print("Total Characters:", char_count)
            print("=====================================")
        elif choice == "2":
            display_document(filename)
        elif choice == "3":
            print("\nThank you for using Document Statistics Analyzer.")
            print("Goodbye!")
            break
        else:

            print("Invalid choice! Please enter 1 to 3.")

main()