# FastAPI Calculator API

A simple Calculator API built using **FastAPI, SQLite, and SQLAlchemy**.

This project performs basic mathematical operations and stores calculation records in a SQLite database.

## Features

- Perform addition, subtraction, multiplication, and division.
- Save calculation records in SQLite.
- Fetch all calculation records.
- Search records using their ID.
- Update existing records.
- Delete records.
- Handle errors such as division by zero and invalid operators.

## Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Uvicorn

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/search` | Get all records |
| GET | `/searchby/{s_no}` | Search a record by ID |
| POST | `/calculate` | Perform calculation and save record |
| PUT | `/update/{s_no}` | Update a record |
| DELETE | `/delete?sno={id}` | Delete a record |

## Supported Operations

| Operation | Operator |
|---|---|
| add | + |
| sub | - |
| mult | * |
| div | / |

## Database

- Database: SQLite
- Table: `Calculator_Records`
- Stores numbers, operation, and calculation result.

## Learning Outcomes

Through this project, I learned:

- Connecting SQLite with FastAPI.
- Using SQLAlchemy ORM.
- Creating database tables and models.
- Performing CRUD operations.
- Managing database sessions using `Depends()`.
- Handling HTTP exceptions and status codes.

---