from sqlalchemy import Column, String, Date
from database import Base
import uuid

class Event(Base):
    __tablename__ = "events"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String)
    start_date = Column(Date)
    end_date = Column(Date)
    city = Column(String)
    category = Column(String)
