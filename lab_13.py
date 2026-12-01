inventory = ["Notebook", "Pen", "Eraser", "Ruler"]

while True:
    print("\n================================")
    print("     INVENTORY CONTROL SYSTEM")
    print("================================")

    print("\nSelect an operation:")
    print("1. View Inventory")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Sort Inventory")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    
    if choice == "1":
        print("\n--- Current Inventory ---")

        for i in range(len(inventory)):
            print(i + 1, ".", inventory[i])

    
    elif choice == "2":
        item = input("Enter item name to add: ")

        if item.strip() != "":
            inventory.append(item)
            print('[SUCCESS]', item, "added to inventory.")
        else:
            print("[ERROR] Item name cannot be empty.")

    
    elif choice == "3":
        item = input("Enter item name to remove: ")

        if item in inventory:
            inventory.remove(item)
            print('[SUCCESS]', item, "removed from inventory.")
        else:
            print("[ERROR] Item not found in inventory.")

    elif choice == "4":
        inventory.sort()

        print("\n[SUCCESS] Inventory sorted alphabetically.")
        print("Updated Inventory:")

        for i in range(len(inventory)):
            print(i + 1, ".", inventory[i])

    elif choice == "5":
        print("\nThank you for using Inventory Control System!")
        print("Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice. Please enter 1 to 5.")