# Django Database Connection - MariaDB

## Project Description
This project demonstrates how to connect a Django application to a MariaDB database. It includes a Student model, Django Admin integration, and a custom database connection testing command.

## Technologies Used
- Python
- Django
- MariaDB
- MySQLclient
- Visual Studio Code

## Database Configuration
- Database Name: schooldb
- Database User: schooluser
- Database Engine: MySQL (MariaDB)

## Features
- Django and MariaDB database connection
- Student model with student number, full name, and course
- Django Admin integration
- Custom checkdb management command
- Database connection success and failure testing

## Setup Instructions

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install the required packages:
   `pip install django mysqlclient`
4. Create the MariaDB database named `schooldb`.
5. Configure the database credentials using the `DB_PASSWORD` environment variable.
6. Run migrations:
   `python manage.py migrate`
7. Create a superuser:
   `python manage.py createsuperuser`
8. Start the development server:
   `python manage.py runserver`

## Test Database Connection

Run:

`python manage.py checkdb`

## Author
Reymark O. Nagrana
BS Information Systems 2A
DMMMSU - North La Union Campus
