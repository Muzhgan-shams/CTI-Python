# Question 1: Manage the library book list
books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]

print("Original book list:", books)

books.append("The Bad Beginning")
books.append("The Great Gatsby")

# Moby Dick is the damaged book.
books.remove("Moby Dick")
books.sort()

print("Final available books:", books)
print()

# Question 2: Store borrower details in an immutable tuple
borrower = ("Jane Doe", "B1023", "2025-10-15")

print("Borrower details:", borrower)

try:
    borrower[0] = "Jane Doe"
except TypeError:
    print("Modification failed: tuple elements cannot be reassigned.")

print("Number of borrower details:", len(borrower))

borrower_fields = ("Name", "Library ID", "Membership date")

for field, detail in zip(borrower_fields, borrower):
    print(f"{field}: {detail}")
print()


# Question 3: Pack and unpack book information
book_info = ("The Bad Beginning", "Lemony Snicket", 1999)

title, author, year = book_info

print("Book information:")
print(f"Title: {title}")
print(f"Author: {author}")
print(f"Publication year: {year}")
print()

# Question 4: Use slicing and indexing for weekly statistics
borrowed_books = [23, 19, 31, 27, 22, 30, 25]

# The slice includes weeks 2 through 5.
weeks_2_to_5 = borrowed_books[1:5]

# Week 1 is at index 0.
borrowed_books[0] = 20

print("Updated weekly borrowing list:", borrowed_books)
print("Borrowing records for weeks 2 to 5:", weeks_2_to_5)
