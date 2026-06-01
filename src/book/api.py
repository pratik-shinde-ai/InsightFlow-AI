from fastapi import FastAPI
from src.book.schema import createbook, getbook,Updatebook
from src.book.service import Bookservice

app=FastAPI()

@app.post("/")
def create_book(book:createbook):
    return Bookservice.create_book(book)

@app.get("/{book_id}")
def get_book(book_id:int):
    return Bookservice.get_book(book_id)

@app.get("/")
def get_allbook():
    return Bookservice.get_allbooks()

@app.delete("/{book_id}")
def delete_book(book_id:int):
    return Bookservice.delete_book(book_id)

@app.patch("/{book_id}")
def update_book(book_id:int):
    return Bookservice.update_book(book_id,Updatebook)


