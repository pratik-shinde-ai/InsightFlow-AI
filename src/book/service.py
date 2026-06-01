from src.book.schema import createbook, getbook,Updatebook


class Bookservice:

    books=[
        {
    "book_id": 1,
    "book_name": "Space",
    "author": "Elon Musk",
    "page": 123,
    "publised": "2026-05-31"
  },
  {
    "book_id": 2,
    "book_name": "The Art of Programming",
    "author": "Donald Knuth",
    "page": 672,
    "publised": "2025-08-15"
  },
  {
    "book_id": 3,
    "book_name": "Clean Code",
    "author": "Robert C. Martin",
    "page": 464,
    "publised": "2024-11-20"
  },
  {
    "book_id": 4,
    "book_name": "Python Basics",
    "author": "Guido van Rossum",
    "page": 350,
    "publised": "2025-02-10"
  },
  {
    "book_id": 5,
    "book_name": "AI for Beginners",
    "author": "Andrew Ng",
    "page": 290,
    "publised": "2026-01-05"
  }
    ]


    @staticmethod
    def create_book(book:createbook):
        Bookservice.books.append(book)
        return{
            "messeage":"Book created Sussefuly",
            "data":book.model_dump()
        }
    

    @staticmethod
    def get_book(book_id:int):
        for b in Bookservice.books:
            if book_id==b["book_id"]:
                return b
            

    @staticmethod
    def get_allbooks():
        return Bookservice.books
    
    @staticmethod
    def delete_book(book_id:int):
        for index,book in enumerate (Bookservice.books):
            if(book_id==book["book_id"]):
                delete_book=Bookservice.books.pop(index)
                return{
                    "messeage" :"Book delete sussefuly",
                }
        return {
            "messeage" : "Book not Found"
        }
    
    @staticmethod
    def update_book(book_id:int,Updatebook):
        for index,book in enumerate(Bookservice.books):
            if book_id==book["book_id"]:
                book.update(Updatebook)
                return{
                    "messeage": "Update Susseful"
                }
