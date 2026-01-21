# Django Flight Routes System – Machine Test

## Description
This project implements a Flight Routes system using Django to solve the following problems:

1. Find the Nth Left or Right Node in an Airport Route.
2. Find the Longest Node based on duration in an Airport.
3. Find the Shortest Node based on duration between two Airports.

## Tech Stack
- Python 3.x
- Django
- SQLite
- HTML (Django Templates)

## Setup Instructions

```bash
git clone <repo-url>
cd flight_routes
python -m venv venv
source venv/bin/activate
pip install django
python manage.py migrate
python manage.py runserver
