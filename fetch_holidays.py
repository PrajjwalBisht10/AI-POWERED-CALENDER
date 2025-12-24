# fetch_holidays.py
from datetime import date, timedelta
import holidays
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Event

today = date.today()
one_year_later = today + timedelta(days=365)

# India public holidays
indian_holidays = holidays.India(years=[today.year, today.year + 1])

db: Session = SessionLocal()
added_count = 0

for day, name in indian_holidays.items():
    if today <= day <= one_year_later:
        # Check if already exists
        exists = db.query(Event).filter(
            Event.name == name,
            Event.start_date == day,
            Event.city == "Bengaluru"
        ).first()

        if not exists:
            event = Event(
                name=name,
                start_date=day,
                end_date=day,
                city="Bengaluru",
                category="festival"
            )
            db.add(event)
            added_count += 1

db.commit()

# Print all events for verification
all_events = db.query(Event).order_by(Event.start_date).all()
print("\n=== All events in DB ===")
for e in all_events:
    print(f"{e.start_date} - {e.name} ({e.category})")
print("========================\n")

db.close()
print(f"Holidays synced successfully. {added_count} new holidays added.")
