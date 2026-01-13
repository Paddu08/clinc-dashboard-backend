from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel

from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field


class Notes_db(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}

    id: Optional[int] = Field(default=None, primary_key=True)

    patient: str
    date: datetime
    summary: str
    status: str

    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)


class Note(SQLModel):
    id: Optional[int]
    patient: str
    date: datetime
    summary: str
    status: str
    created_at: datetime
    updated_at: datetime


class NoteCreate(SQLModel):
    patient: str
    date: datetime
    summary: str
    status: str


class NoteUpdate(BaseModel):
    patient: Optional[str]
    date: Optional[datetime]
    summary: Optional[str]
    status: Optional[str]
