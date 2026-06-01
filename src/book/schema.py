from pydantic import BaseModel
from datetime import date

class createbook(BaseModel):
    book_id: int
    book_name: str
    author: str
    page: int
    publised: date

class getbook(BaseModel):
    createbook

class Updatebook(BaseModel):
    createbook