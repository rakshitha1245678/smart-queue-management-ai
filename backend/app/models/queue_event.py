from sqlalchemy import Column, Integer
from app.database import Base

class QueueEvent(Base):
    __tablename__ = "queue_events"

    id = Column(Integer, primary_key=True, index=True)
    position = Column(Integer)
