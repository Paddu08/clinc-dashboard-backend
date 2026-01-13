from typing import Optional
from datetime import datetime

from fastapi import FastAPI
from sqlmodel import SQLModel, Field, create_engine, Session
from .models import Notes_db,NoteCreate


DATABASE_URL = "sqlite:///clinc_dashboard.db"

engine = create_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False},
    
)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)



def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
