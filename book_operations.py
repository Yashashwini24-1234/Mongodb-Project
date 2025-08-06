from database import get_db

db=get_db()
books=db["books"]

def add_book():
    title=input("Title: ")
    author=input("Author: ")
    genre=input("Genre: ")
    year=int(input("Year: "))
    available=input("Available (yes/no): ").lower() == "yes"
    books.insert_one({
        "title": title,
        "author": author,
        "genre": genre,
        "year": year,
        "available": available
    })
    print("Book added successfully.")

def view_books():
    for book in books.find():
        print(book)

def search_book(): 
    title=input("Enter the title to search: ")
    result=books.find_one({"title": {"$regex":title,"$options":"i"}})
    print(result if result else "Book not found")

def update_book():
    title=input("Title to update: ")
    book=books.find_one({"title":title})
    if book:
        author=input(f"New author (current: {book['author']}): ") or book['author']
        books.update_one({"title": title}, {"$set": {"author": author}})
        print("Book updated.")
    else:
        print("Book not found.")

def delete_book():
    title=input("Title to delete: ")
    result=books.delete_one({"title": title})
    if result.deleted_count > 0:
        print("Book deleted.")
    else:
        print("Book not found.")

def summary_report():
    total_books=books.count_documents({})
    available_books=books.count_documents({"available":True})
    print(f"Total books: {total_books}")
    print(f"Available books: {available_books}")

