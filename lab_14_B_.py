books = [
    ("Python Basics", "John", "2019", "Programming"),
    ("Artificial Intelligence", "David", "2020", "AI"),
    ("Data Science", "Peter", "2021", "Data Science"),
    ("Software Design", "Mark", "2022", "Software Engineering")
]

library_categories = set()
for book in books:
    library_categories.add(book[3])
    
student_wishlist = {
    "AI",
    "Cloud Computing",
    "Robotics",
    "Cybersecurity"
}
while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ")
    if choice == "1":
        print("\n--- Library Books ---")
        for book in books:
            title, author, year, category = book
            print("Title:", title)
            print("Author:", author)
            print("Year:", year)
            print("Category:", category)
            print("-------------------")
        print("Total Books:", len(books))
    elif choice == "2":
        print("\n--- Add New Book ---")
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        year = input("Enter year: ")
        category = input("Enter category: ")
        new_book = (title, author, year, category)
        books.append(new_book)
        library_categories.add(category)
        print("Book added successfully!")
    elif choice == "3":
        print("\n--- Library Categories ---")
        for category in sorted(library_categories):
            print(category)
        print("Total Categories:", len(library_categories))
    elif choice == "4":
        print("\n--- Student Wishlist ---")
        category = input("Enter requested category: ")
        student_wishlist.add(category)
        print(category, "added to student wishlist!")
    elif choice == "5":
        print("\n===== CATEGORY GAP ANALYSIS =====")
        print("Library Holdings:", library_categories)
        print("Student Wishlist:", student_wishlist)
        available = library_categories & student_wishlist
        print("\n1. Already Available in Library:")
        print(available)
        needed = student_wishlist - library_categories
        print("\n2. Purchase Order Needed:")
        print(needed)
        combined = library_categories | student_wishlist
        print("\n3. Full Combined Genre Coverage:")
        print(combined)
    elif choice == "6":
        print("Thank you for using Library Manager. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter 1 to 6.")