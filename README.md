# Employee Management API

A small Django REST Framework project for learning how to build a REST API. It manages employee records and is still being developed.

## Getting started

1. Clone the repository and enter the project directory.
2. Create and activate a virtual environment.
3. Install the dependencies:

   ```bash
   pip install django djangorestframework
   ```

4. Set a local Django secret key in your shell:

   ```bash
   export DJANGO_SECRET_KEY='replace-this-with-a-local-secret-key'
   ```

5. Apply migrations and start the development server:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

The API will be available at `http://127.0.0.1:8000/employees/`.

## Endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| GET, POST | `/employees/` | List employees or create one |
| GET, PUT, PATCH, DELETE | `/employees/<id>/` | Retrieve, update, or delete an employee |
| GET | `/employees/count/` | Get the employee count |
| GET | `/employees/hello/` | Basic API greeting |

This project is for educational use. Feel free to explore the code and build on it while learning DRF.
