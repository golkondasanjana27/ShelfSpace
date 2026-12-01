
import pytest
from datetime import date, timedelta

from models import Book, Copy
from store import BookRepository, LoanRepository
from library_service import (
    LibraryService,
    NoCopyAvailableError,
    LoanNotFoundError,
    LoanAlreadyReturnedError,
    BookNotFoundError
)


@pytest.fixture
def library():
    book_repository = BookRepository()
    loan_repository = LoanRepository()

    service = LibraryService(
        book_repository,
        loan_repository
    )

    book = Book(
        title="Python Programming",
        author="John Smith",
        isbn="12345"
    )

    copy = Copy(
        copy_id="C101",
        book=book
    )

    book_repository.add(book)
    book_repository.add_copy(copy)

    return service, book_repository, loan_repository, copy


def test_successful_checkout(library):
    service, book_repo, loan_repo, copy = library

    loan = service.checkout("12345", "Sanjana")

    assert loan.borrower_name == "Sanjana"
    assert loan.due_date == date.today() + timedelta(days=14)
    assert copy.is_available is False
    assert loan_repo.get(loan.loan_id) is loan


def test_checkout_with_no_copies_available(library):
    service, book_repo, loan_repo, copy = library

    service.checkout("12345", "Sanjana")

    with pytest.raises(NoCopyAvailableError):
        service.checkout("12345", "Another Student")


def test_successful_return(library):
    service, book_repo, loan_repo, copy = library

    loan = service.checkout("12345", "Sanjana")

    returned_loan = service.return_copy(loan.loan_id)

    assert returned_loan.returned is True
    assert copy.is_available is True


def test_return_already_returned_loan(library):
    service, book_repo, loan_repo, copy = library

    loan = service.checkout("12345", "Sanjana")

    service.return_copy(loan.loan_id)

    with pytest.raises(LoanAlreadyReturnedError):
        service.return_copy(loan.loan_id)


def test_return_invalid_loan_id(library):
    service, book_repo, loan_repo, copy = library

    with pytest.raises(LoanNotFoundError):
        service.return_copy("INVALID_ID")


def test_checkout_invalid_isbn(library):
    service, book_repo, loan_repo, copy = library

    with pytest.raises(BookNotFoundError):
        service.checkout("INVALID_ISBN", "Sanjana")
