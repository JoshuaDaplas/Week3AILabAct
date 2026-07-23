def check_borrowing(overdue_books, status):
    if overdue_books == "yes":
        return "Not allowed: overdue books"
    elif status == "suspended":
        return "Not allowed: suspended account"
    else:
        return "Borrowing allowed"

allowed = 0

while True:
    name = input("Name: ").lower()

    if name == "exit":
        break

    overdue = input("Overdue books? (yes/no): ").lower()
    status = input("Status (active/suspended): ").lower()
    books = int(input("How many books?: "))

    result = check_borrowing(overdue, status)
    print(result)

    if result == "Borrowing allowed":
        if books <= 0:
            print("Enter at least 1 book.")
        elif books > 3:
            print("Only 3 books allowed.")
            print("You can borrow 3 books.")
            allowed += 1
        else:
            print("You can borrow", books, "book(s).")
            allowed += 1

print("Students allowed to borrow:", allowed)