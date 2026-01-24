from sqlmodel import Session, select
from fastapi import Depends, HTTPException
from typing import Union, List

from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI, HTTPException, Depends
from .db.models import Note, NoteCreate, NoteUpdate, Notes_db
from datetime import datetime, date, timedelta
from .db.db import get_session, create_db_and_tables
from .db.seed import seed_notes
from sqlmodel import Session

from sqlmodel import text

app = FastAPI()

origins = [
    "https://clinc-dashboard-frontend.vercel.app",

    "http://localhost:5173",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def on_startup():
    create_db_and_tables()
    seed_notes()


from fastapi import Query
from sqlmodel import select, func

@app.get("/api/v1/notes", status_code=200)
async def get_notes(
    page: int = Query(1, ge=1),
    limit: int = Query(5, ge=1, le=100),
    session: Session = Depends(get_session),
):
    offset = (page - 1) * limit

    notes = session.exec(
        select(Notes_db)
        .offset(offset)
        .limit(limit)
        .order_by(Notes_db.date.desc())
    ).all()

   
    total = session.exec(
        select(func.count()).select_from(Notes_db)
    ).one()

    total_pages = (total + limit - 1) // limit

    return {
        "items": notes,
        "total": total,
        "page": page,
        "limit": limit,
        "totalPages": total_pages,
    }

    


@app.post("/api/v1/notes", response_model=Notes_db, status_code=201)
async def create_note(
    body: NoteCreate,
    session: Session = Depends(get_session)
):
    note = Notes_db(
        patient_name=body.patient_name,
        date=body.date,
        summary=body.summary,
        status=body.status,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )

    session.add(note)
    session.commit()
    session.refresh(note)

    return note


@app.put("/api/v1/notes/{id}", response_model=Notes_db, status_code=201)
async def update_note(
    id: int,
    body: NoteUpdate,
    session: Session = Depends(get_session)
):
    note = session.get(Notes_db, id)

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    data = body.model_dump(exclude_unset=True)

    for key, value in data.items():
        setattr(note, key, value)

    note.updated_at = datetime.utcnow()

    session.add(note)
    session.commit()
    session.refresh(note)

    return note


@app.delete("/api/v1/notes/{id}", status_code=201)
async def delete_note(
    id: int,
    session: Session = Depends(get_session)
):
    note = session.get(Notes_db, id)

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    session.delete(note)
    session.commit()

    return {
        "status": "deleted",
        "id": id
    }
