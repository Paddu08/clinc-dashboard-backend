from pydantic import BaseModel
from typing import Optional
from datetime import date,datetime
from sqlmodel import SQLModel

from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field


class Notes_db(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}

    id: Optional[int] = Field(default=None, primary_key=True)

    patient_name: str
    date: date
    summary: str
    status: str

    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)


class Note(SQLModel):
    id: Optional[int]
    patient_name: str
    date: date
    summary: str
    status: str
    created_at: datetime
    updated_at: datetime
    

class NoteCreate(BaseModel):
    patient_name: str
    date: date
    summary: str
    status: str


class NoteUpdate(BaseModel):
    patient_name: Optional[str]
    date: Optional[date]
    summary: Optional[str]
    status: Optional[str]
