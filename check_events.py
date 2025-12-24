# check_events.py
from database import SessionLocal
from models import Event

db = SessionLocal()
all_events = db.query(Event).order_by(Event.start_date).all()
for e in all_events:
    print(e.start_date, e.name, e.category)
db.close()
