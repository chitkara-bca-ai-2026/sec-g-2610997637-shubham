books = [
    ("Python Crash Course", "Eric Matthes", "2019", "Programming"),
    ("Automate the Boring Stuff", "Al Sweigart", "2020", "Programming"),
    ("Artificial Intelligence: A Modern Approach", "Stuart Russell", "2021", "AI"),
    ("Clean Code", "Robert C. Martin", "2008", "Software Engineering")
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
    print("\n===== LIBRARY BOOK & CATEGORY MANAGER =====")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")
    if choice == "1":
        print("\n--- Current Library Catalog ---")

        for title, author, year, category in books:
            print("Title:", title)
            print("Author:", author)
            print("Year:", year)
            print("Genre:", category)
            print("-------------------------")
        print("Total Books:", len(books))

    elif choice == "2":
        print("\n--- Add New Book Record ---")

        title = input("Enter book title: ")
        author = input("Enter author name: ")
        year = input("Enter publication year: ")
        category = input("Enter category/genre: ")
 
        new_book = (title, author, year, category)

        books.append(new_book)
        library_categories.add(category)

        print("\nBook added successfully!")
        print("Category set updated:", category)
    
    elif choice == "3":
        print("\n--- Unique Library Categories ---")

        for category in sorted(library_categories):
            print("-", category)

        print("Total Unique Genres:", len(library_categories))
  
    elif choice == "4":
        print("\n--- Add Category to Student Wishlist ---")
        category = input("Enter requested category: ")
        student_wishlist.add(category)
        print("Category added to student wishlist!")
        print("Student Wishlist:", student_wishlist)
    elif choice == "5":
        print("\n--- Category Gap Analysis ---")
        common = library_categories.intersection(student_wishlist)
        missing = student_wishlist.difference(library_categories)
        all_categories = library_categories.union(student_wishlist)

        print("\nCommon Categories:", common)
        print("Missing Categories:", missing)
        print("All Categories:", all_categories)
    elif choice == "6":
        print("\nThank you for using Library Manager!")
        break
    else:
        print("Invalid choice! Please enter a number from 1 to 6.")