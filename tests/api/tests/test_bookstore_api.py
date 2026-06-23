import allure

from tests.api.models.bookstore_models import Book, BooksResponse


@allure.suite("API")
@allure.feature("Bookstore")
class TestBookstoreApi:
    @allure.tag("Smoke")
    @allure.title("GET /Books returns non-empty list")
    def test_get_books_returns_books(self, api):
        data = api.get("BookStore/v1/Books")
        response = BooksResponse.from_dict(data)
        assert len(response.books) > 0

    @allure.title("GET /Books returns books with titles")
    def test_get_books_all_books_have_titles(self, api):
        data = api.get("BookStore/v1/Books")
        response = BooksResponse.from_dict(data)
        assert all(book.title for book in response.books)

    @allure.title("GET /Book by ISBN returns correct book")
    def test_get_book_by_isbn_returns_matching_book(self, api):
        data = api.get("BookStore/v1/Books")
        response = BooksResponse.from_dict(data)
        isbn = response.books[0].isbn
        book_data = api.get(f"BookStore/v1/Book?ISBN={isbn}")
        book = Book.from_dict(book_data)
        assert book.isbn == isbn
