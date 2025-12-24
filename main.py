from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Book Store API", version="1.0")

# In-memory database
books_db = []
current_id = 1

# Data models
class Book(BaseModel):
    id: Optional[int] = None
    title: str
    author: str
    price: float
    genre: str = "General"

class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    genre: str = "General"

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[float] = None
    genre: Optional[str] = None

# 1. ROOT - GET
@app.get("/")
def read_root():
    return {"message": "Book Store API", "total_books": len(books_db)}

# 2. CREATE - POST
@app.post("/books/")
def create_book(book: BookCreate):
    global current_id
    new_book = {
        "id": current_id,
        "title": book.title,
        "author": book.author,
        "price": book.price,
        "genre": book.genre
    }
    books_db.append(new_book)
    current_id += 1
    return new_book

# 3. READ ALL - GET
@app.get("/books/")
def read_books():
    return books_db

# 4. READ ONE - GET
@app.get("/books/{book_id}")
def read_book(book_id: int):
    for book in books_db:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail=f"Book with ID {book_id} not found")

# 5. UPDATE - PUT
@app.put("/books/{book_id}")
def update_book(book_id: int, book_update: BookUpdate):
    for book in books_db:
        if book["id"] == book_id:
            if book_update.title is not None:
                book["title"] = book_update.title
            if book_update.author is not None:
                book["author"] = book_update.author
            if book_update.price is not None:
                book["price"] = book_update.price
            if book_update.genre is not None:
                book["genre"] = book_update.genre
            return book
    raise HTTPException(status_code=404, detail=f"Book with ID {book_id} not found")

# 6. DELETE - DELETE
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    global books_db
    for i, book in enumerate(books_db):
        if book["id"] == book_id:
            deleted_book = books_db.pop(i)
            return {
                "message": "Book deleted successfully",
                "deleted_book": deleted_book,
                "remaining_books": len(books_db)
            }
    raise HTTPException(status_code=404, detail=f"Book with ID {book_id} not found")