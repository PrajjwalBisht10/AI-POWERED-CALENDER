# from fastapi import FastAPI
# from sqlalchemy.orm import Session
# from datetime import date

# from database import engine, SessionLocal
# from models import Base, Event

# app = FastAPI()

# # Create tables
# Base.metadata.create_all(bind=engine)

# # Dependency
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @app.get("/")
# def root():
#     return {"message": "Dynamic Calendar API is running"}

# @app.post("/add-event")
# def add_event(
#     name: str,
#     start_date: date,
#     end_date: date,
#     city: str,
#     category: str
# ):
#     db: Session = SessionLocal()

#     event = Event(
#         name=name,
#         start_date=start_date,
#         end_date=end_date,
#         city=city,
#         category=category
#     )

#     db.add(event)
#     db.commit()
#     db.refresh(event)

#     return {"status": "event added", "event_id": event.id}

# @app.get("/events-by-date")
# def get_events_by_date(selected_date: date, city: str):
#     db: Session = SessionLocal()

#     events = db.query(Event).filter(
#         Event.city == city,
#         Event.start_date <= selected_date,
#         Event.end_date >= selected_date
#     ).all()

#     return events

# @app.get("/all-events")
# def get_all_events():
#     db: Session = SessionLocal()
#     return db.query(Event).all()

from fastapi import FastAPI
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Event

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/all-events")
def get_all_events():
    db: Session = SessionLocal()
    events = db.query(Event).all()
    return events
