from datetime import date, timedelta
from uuid import uuid4
from models import Loan

class NoCopyAvailableError(Exception):
    pass


class LoanNotFoundError(Exception):
    pass


class LoanAlreadyReturnedError(Exception):
    pass


class BookNotFoundError(Exception):
    pass


class LibraryService:

    def __init__(self, book_repository, loan_repository):
        self.book_repository = book_repository
        self.loan_repository = loan_repository

    # Borrow a book
    def checkout(self, isbn, borrower_name):

        book = self.book_repository.get(isbn)

        if book is None:
            raise BookNotFoundError(
                f"No book found with ISBN: {isbn}"
            )

        copies = self.book_repository.list_copies(isbn)

        available_copy = None

        for copy in copies:
            if copy.is_available:
                available_copy = copy
                break

        if available_copy is None:
            raise NoCopyAvailableError(
                f"No available copies for ISBN: {isbn}"
            )

        available_copy.is_available = False

        loan = Loan(
            loan_id=str(uuid4()),
            copy=available_copy,
            borrower_name=borrower_name,
            due_date=date.today() + timedelta(days=14)
        )

        self.loan_repository.add(loan)

        return loan

    # Return a borrowed book
    def return_copy(self, loan_id):

        loan = self.loan_repository.get(loan_id)

        if loan is None:
            raise LoanNotFoundError(
                f"No loan found with ID: {loan_id}"
            )

        if loan.returned:
            raise LoanAlreadyReturnedError(
                f"Loan {loan_id} has already been returned"
            )

        loan.returned = True
        loan.copy.is_available = True

        return loan