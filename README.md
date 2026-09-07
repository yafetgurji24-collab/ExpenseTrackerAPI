# Expense Tracker API

A personal expense tracking API I built during my backend engineering internship at Zare Innovation.

Users sign up, log in and track their expenses. Every expense is linked to the user who created it so users only ever see their own data. You can filter expenses by category, month and year, and pull a monthly summary showing how much was spent per category.

## Stack
Python, FastAPI, SQLAlchemy, SQLite, JWT, bcrypt

## Run it

git clone https://github.com/yafetgurji24-collab/ExpenseTrackerAPI.git
cd ExpenseTrackerAPI
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload

Then open `http://127.0.0.1:8000/docs`

## Endpoints
- POST `/signup` — create account
- POST `/login` — get JWT token
- POST `/Expense` — create expense
- GET `/Expense` — list your expenses, filter by category/month/year
- PUT `/Expense/{id}` — update expense (only your own)
- DELETE `/Expense/{id}` — delete expense (only your own)
- GET `/Summary/Expense` — total spent per category
