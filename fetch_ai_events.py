# # fetch_ai_events.py
# import openai
# from datetime import date
# from sqlalchemy.orm import Session
# from database import SessionLocal
# from models import Event
# import json

# openai.api_key = ""  # Replace with your key

# def fetch_events_from_ai():
#     prompt = f"""
#     List all upcoming events in Bengaluru from today ({date.today()}) to next year.
#     Include concerts, pop culture events, festivals, trending shows/movies.
#     Provide output ONLY as JSON array of objects with fields:
#     name, start_date (YYYY-MM-DD), end_date (YYYY-MM-DD), category
#     """

#     try:
#         response = openai.ChatCompletion.create(
#             model="gpt-4",
#             messages=[{"role": "user", "content": prompt}],
#             temperature=0.5
#         )

#         content = response['choices'][0]['message']['content']
#         events = json.loads(content)
#     except Exception as e:
#         print("Error fetching AI events:", e)
#         return

#     db: Session = SessionLocal()
#     added_count = 0

#     for e in events:
#         print("Processing event:", e)
#         name = e.get("name")
#         start_date = e.get("start_date")
#         end_date = e.get("end_date") or start_date
#         category = e.get("category")

#         if not (name and start_date and category):
#             continue

#         exists = db.query(Event).filter(
#             Event.name == name,
#             Event.start_date == start_date,
#             Event.city == "Bengaluru"
#         ).first()

#         if not exists:
#             db_event = Event(
#                 name=name,
#                 start_date=start_date,
#                 end_date=end_date,
#                 city="Bengaluru",
#                 category=category
#             )
#             db.add(db_event)
#             added_count += 1

#     db.commit()
#     db.close()
#     print(f"{added_count} new AI events added")

# fetch_ai_events.py
import openai
import os
from datetime import date
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Event
import json
import re

# Use OpenAI API key from environment
openai.api_key = os.getenv("OPENAI_API_KEY", "")

def fetch_events_from_ai():
    prompt = f"""
    List all upcoming events in Bengaluru from today ({date.today()}) to next year.
    Include concerts, pop culture events, festivals, trending shows/movies.
    Provide output ONLY as a JSON array of objects with fields:
    name, start_date (YYYY-MM-DD), end_date (YYYY-MM-DD), category
    """

    try:
        # Using new OpenAI API for >=1.0.0
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )


        # Get the text content
        content = response.choices[0].message.content

        # Extract JSON array only
        match = re.search(r"\[.*\]", content, re.DOTALL)
        if not match:
            print("No JSON found in AI response")
            return
        content = match.group(0)

        # Parse JSON
        events = json.loads(content)

    except Exception as e:
        print("Error fetching AI events:", e)
        return

    # Store in DB
    db: Session = SessionLocal()
    added_count = 0
    for e in events:
        name = e.get("name")
        start_date = e.get("start_date")
        end_date = e.get("end_date") or start_date
        category = e.get("category")

        if not (name and start_date and category):
            continue

        # Avoid duplicates
        exists = db.query(Event).filter(
            Event.name == name,
            Event.start_date == start_date,
            Event.city == "Bengaluru"
        ).first()

        if not exists:
            db_event = Event(
                name=name,
                start_date=start_date,
                end_date=end_date,
                city="Bengaluru",
                category=category
            )
            db.add(db_event)
            added_count += 1

    db.commit()
    db.close()
    print(f"{added_count} new AI events added")
