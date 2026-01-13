from datetime import datetime, timedelta
from sqlmodel import Session, select
from db.db import engine
from db.models import Notes_db

def seed_notes():
    with Session(engine) as session:

        existing = session.exec(select(Notes_db)).first()
        if existing:
            print("Notes already seeded")
            return

        notes = [
            Notes_db(
                patient="John Smith",
                date=datetime.now() - timedelta(days=2),
                summary="Follow-up for blood pressure",
                status="Draft",
            ),
            Notes_db(
                patient="Emily Davis",
                date=datetime.now() - timedelta(days=1),
                summary="Routine diabetes check",
                status="Reviewed",
            ),
            Notes_db(
                patient="Michael Brown",
                date=datetime.now(),
                summary="Chest pain evaluation",
                status="Submitted",
            ),
        ]

        session.add_all(notes)
        session.commit()
        print("Database seeded successfully.")

if __name__ == "__main__":
    seed_notes()
