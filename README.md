# Flask Books API

A simple CRUD API for managing books, built with Flask and SQLAlchemy.

## Features

- List all books (`GET /books`)
- Add a new book (`POST /books`)
- Update a book (`PUT /books/<book_id>`)
- Delete a book (`DELETE /books/<book_id>`)

## Getting Started

### Prerequisites

- Python 3.11+
- pip
- [Postman](https://www.postman.com/) or `curl` for testing

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Afsal-S/Flask-project.git
   cd Flask-project/books/api/data
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install flask flask_sqlalchemy
   ```

4. Initialize the database:
   ```bash
   python
   ```
   Then in the Python shell:
   ```python
   from app import create_app
   from models import db
   app = create_app()
   with app.app_context():
       db.create_all()
   exit()
   ```

### Running the API

```bash
python app.py
```

The API will be available at `http://127.0.0.1:5000`.

## API Endpoints

### List all books

- **GET** `/books`
- Response: JSON array of books

### Add a new book

- **POST** `/books`
- Body (JSON):
  ```json
  {
    "title": "Book Title",
    "author": "Author Name"
  }
  ```

### Update a book

- **PUT** `/books/<book_id>`
- Body (JSON):
  ```json
  {
    "title": "New Title",
    "author": "New Author"
  }
  ```

### Delete a book

- **DELETE** `/books/<book_id>`

## Project Structure

```
books/api/data/
│
├── app.py
├── models.py
├── routes.py
├── config.py
└── ...
```

## License

This project is licensed under the MIT
