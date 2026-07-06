from fastapi import FastAPI

app = FastAPI()

# Books Data
books = [
    {
        "id": 1,
        "title": "The Guide",
        "author": "R K Narayan",
        "genre": "Fiction",
        "language": "English",
        "available": True
    },
    {
        "id": 2,
        "title": "Wings of Fire",
        "author": "A P J Abdul Kalam",
        "genre": "Biography",
        "language": "English",
        "available": True
    },
    {
        "id": 3,
        "title": "Python Basics",
        "author": "Code Team",
        "genre": "Technology",
        "language": "English",
        "available": False
    },
    {
        "id": 4,
        "title": "Telugu Stories",
        "author": "Local Author",
        "genre": "Fiction",
        "language": "Telugu",
        "available": True
    },
    {
        "id": 5,
        "title": "Indian History",
        "author": "History Team",
        "genre": "History",
        "language": "English",
        "available": False
    },
    {
        "id": 6,
        "title": "Science Facts",
        "author": "Science Team",
        "genre": "Science",
        "language": "Hindi",
        "available": True
    }
]


# Home API
@app.get("/")
def home():
    return {"message": "Library API is running"}


# Get All Books / Filter by Genre
@app.get("/books")
def get_books(genre: str = None):
    if genre:
        filtered_books = []
        for book in books:
            if book["genre"].lower() == genre.lower():
                filtered_books.append(book)
        return filtered_books
    return books


# Get Book by ID
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    return {"error": "Book not found"}


# Filter by Language
@app.get("/books-by-language")
def get_books_by_language(language: str = None):
    if language:
        filtered_books = []
        for book in books:
            if book["language"].lower() == language.lower():
                filtered_books.append(book)
        return filtered_books
    return books
