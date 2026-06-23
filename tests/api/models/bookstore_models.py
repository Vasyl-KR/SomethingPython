from dataclasses import dataclass, field
from typing import List


@dataclass
class Book:
    isbn: str = ""
    title: str = ""
    sub_title: str = ""
    author: str = ""
    publish_date: str = ""
    publisher: str = ""
    pages: int = 0
    description: str = ""
    website: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> "Book":
        return cls(
            isbn=data.get("isbn", ""),
            title=data.get("title", ""),
            sub_title=data.get("subTitle", ""),
            author=data.get("author", ""),
            publish_date=data.get("publish_date", ""),
            publisher=data.get("publisher", ""),
            pages=data.get("pages", 0),
            description=data.get("description", ""),
            website=data.get("website", ""),
        )


@dataclass
class BooksResponse:
    books: List[Book] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> "BooksResponse":
        return cls(books=[Book.from_dict(b) for b in data.get("books", [])])
