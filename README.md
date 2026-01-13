Clinic Dashboard – Backend

FastAPI + SQLModel backend for the Clinic Dashboard application.
This service provides CRUD APIs for patient notes with pagination, automatic database creation, and seed data for development and demo purposes.

Tech Stack

FastAPI

SQLModel (SQLAlchemy + Pydantic)

SQLite (local) / PostgreSQL (production)


CORS Middleware

Project Structure
backend/
│
├── app/
│   ├── main.py
│   ├── db/
│   │   ├── db.py
│   │   ├── models.py
│   │   └── seed.py
│
├── requirements.txt
└── README.md

Local Setup

Create a virtual environment:

python -m venv venv
source venv/bin/activate


Install dependencies:

pip install -r requirements.txt


Run the server:

uvicorn app.main:app --reload


The API will be available at:

http://localhost:8000

Environment Variables

For local development (optional):

DATABASE_URL=sqlite:///database.db


For production (Render, Railway, etc.):

DATABASE_URL=postgresql://user:password@host:port/dbname

CORS Configuration

The backend allows requests from:

http://localhost:5173
https://clinc-dashboard-frontend.vercel.app


This enables both local Vite and deployed frontend to access the API.

Automatic Database Setup

On application startup:

Tables are created if they do not exist

Seed data is inserted if the database is empty

This is handled in:

@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    seed_notes()


No manual migration or setup is required.

API Endpoints
Get Notes (Paginated)
GET /api/v1/notes?page=1&limit=5


Response:

{
  "items": [ ... ],
  "total": 50,
  "page": 1,
  "limit": 5,
  "totalPages": 10
}

Create Note
POST /api/v1/notes


Body:

{
  "patient": "John Smith",
  "date": "2025-01-10",
  "summary": "Routine checkup",
  "status": "Draft"
}

Update Note
PUT /api/v1/notes/{id}


Body (partial updates allowed):

{
  "status": "Reviewed"
}

Delete Note
DELETE /api/v1/notes/{id}

Data Model

Each note stored in the database contains:

id          integer
patient     string
date        date
summary     string
status      string
created_at  datetime
updated_at  datetime

Pagination Logic

Pagination is implemented using SQL offset + limit:

offset = (page - 1) * limit


Total pages:

(total + limit - 1) // limit


Notes are ordered by most recent date first.

Valid Status Values

Draft

Reviewed

Submitted

The frontend uses these values to render colored badges.

Production (Render)

Use this start command:

fastapi run main.py

Render will automatically:

Create tables

Seed the database

Start the API

Frontend Integration




The frontend consumes:

GET    /api/v1/notes
POST   /api/v1/notes
PUT    /api/v1/notes/{id}
DELETE /api/v1/notes/{id}


This backend is production-ready, paginated, seeded, and designed specifically for the Clinic Dashboard frontend.