# ShelfSpace – Library Lending Service

ShelfSpace is a Python-based library lending service developed as part of my Week 1 Software Development Engineering Internship at SkillMe.

The project demonstrates clean layered architecture, object-oriented programming, in-memory data storage, and unit testing using pytest.

## Features

- Manage book information using Book, Copy, and Loan models.
- Store books, copies, and loans using in-memory repositories.
- Checkout available book copies.
- Automatically calculate a 14-day loan due date.
- Return borrowed books and update availability.
- Handle errors for unavailable copies, invalid loans, and duplicate returns.

## Project Structure

```text
ShelfSpace/
│
├── tests/
│   └── test_library_service.py
│
├── models.py
├── store.py
├── library_service.py
├── README.md
└── requirements.txt
```

## Technologies Used

- Python
- Dataclasses
- Pytest
- Python Dictionaries

## Installation

1. Clone the repository:

```bash
git clone https://github.com/golkondasanjana27/ShelfSpace.git
```

2. Navigate to the project folder:

```bash
cd ShelfSpace
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests

Run the following command:

```bash
python -m pytest -v
```

## Architecture

- **models.py:** Defines Book, Copy, and Loan dataclasses.
- **store.py:** Implements in-memory book and loan repositories.
- **library_service.py:** Handles checkout and return business logic.
- **tests/:** Contains automated unit tests using pytest.

## Learning Outcomes

- Understanding layered software architecture.
- Separating business logic from storage.
- Implementing in-memory repositories.
- Handling application-specific exceptions.
- Writing unit tests using pytest.

## Author

Developed as part of the SkillMe Remote SDE Internship – Week 1.
