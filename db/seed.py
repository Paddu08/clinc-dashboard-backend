from datetime import date, timedelta,datetime
import random
from sqlmodel import Session, select
from .db import engine
from .models import Notes_db


PATIENTS = [
    "John Smith", "Emily Davis", "Michael Brown", "Sarah Johnson",
    "David Wilson", "Laura Martinez", "Daniel Anderson", "Sophia Taylor",
    "James Thomas", "Olivia Moore", "Ethan White", "Ava Harris",
    "Noah Martin", "Isabella Thompson", "Liam Garcia"
]

SUMMARIES = [
    "Routine health check",
    "Follow-up for blood pressure",
    "Diabetes monitoring",
    "Chest pain evaluation",
    "Annual physical exam",
    "Medication review",
    "Headache and dizziness",
    "Post-surgery follow-up",
    "Lab results discussion",
    "Flu symptoms",
]

STATUSES = ["Draft", "Reviewed", "Submitted"]


def seed_notes(count=50):
    with Session(engine) as session:
        existing = session.exec(select(Notes_db)).first()
        if existing:
            print("Notes already seeded")
            return

        notes = []

        for i in range(count):
            note = Notes_db(
                patient_name=random.choice(PATIENTS),
                date=date.today() - timedelta(days=random.randint(0, 60)),
                summary=random.choice(SUMMARIES),
                status=random.choice(STATUSES),
                created_at=datetime.utcnow() - timedelta(days=random.randint(0, 60)),
                updated_at=datetime.utcnow(),
            )
            notes.append(note)

        session.add_all(notes)
        session.commit()

        print(f"Seeded {count} notes successfully.")


