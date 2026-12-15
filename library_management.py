#This is a beginner-friendly Library Management System using Python.
#Features
#Add a book
#View all books
#Search for a book
#Borrow a book
#Return a book
#Exit

books = []

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter book name: ")
        books.append(book)
        print("Book added successfully!")

    elif choice == "2":
    print("Available Books:")

    for book in books:
        print(book)

    print("Total available books:", len(books))


    elif choice == "3":
        book = input("Enter book name to search: ")

        if book in books:
            print("Book is available")
        else:
            print("Book not found")

    elif choice == "4":
        book = input("Enter book name to borrow: ")

        if book in books:
            books.remove(book)
            print("Book borrowed successfully!")
        else:
            print("Book not available")

    elif choice == "5":
        book = input("Enter book name to return: ")
        books.append(book)
        print("Book returned successfully!")

    elif choice == "6":
        print("Thank you for using Library Management System!")
        break
    elif choice == "7":
    book = input("Enter book name to delete: ")

    if book in books:
        books.remove(book)
        print("Book deleted successfully!")
        
    else:
        print("Book not found!")

    else:
        print("Invalid choice! Try again.")
