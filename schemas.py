from pydantic import BaseModel

class Book(BaseModel):
    title: str
    author: str
    description: str | None = None
    year: int

class BookCreate(Book):
    pass

class Book(Book):
    id: int

    class Config:
        # orm_mode = True
        from_attributes = True