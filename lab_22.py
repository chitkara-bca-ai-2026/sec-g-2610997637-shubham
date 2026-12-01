with open("report.txt", "w") as file:
    file.write("Annual Technology and AI Progress Report.\n")
    file.write("The adoption of Artificial Intelligence accelerated across business units.\n")
    file.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
    file.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
    file.write("The company plans further investments in AI research and machine learning.\n")

def search_keyword(filename, keyword):
    count = 0
    with open(filename, "r") as file:
        for line_number, line in enumerate(file, start=1):

            if keyword.lower() in line.lower():

                occurrences = line.lower().count(keyword.lower())
                count = count + occurrences

                print("Line", line_number, "(match):", line.strip())

    print("\n[FOUND] Total occurrences of", keyword, ":", count)

def display_document(filename):

    with open(filename, "r") as file:

        print("\n--- Full Report Document (report.txt) ---")

        for line in file:
            print(line.strip())

while True:

    print("\n===== KEYWORD SEARCH UTILITY =====")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":

        keyword = input("Enter keyword to search: ")
        search_keyword("report.txt", keyword)

    elif choice == "2":

        display_document("report.txt")

    elif choice == "3":

        print("Thank you for using Keyword Search Utility. Goodbye!")
        break

    else:

        print("Invalid choice! Please enter 1, 2 or 3.")