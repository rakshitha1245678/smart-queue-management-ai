from datetime import datetime
from sqlalchemy.orm import Session
from app.models.queue_event import QueueEvent


# FIFO queue logic using database-backed events

class QueueManager:
    def __init__(self, db: Session):
        self.db = db

    def join_queue(self):
        event = QueueEvent(join_time=datetime.utcnow())
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)

        position = self.db.query(QueueEvent).filter(
            QueueEvent.service_time == None
        ).count()

        return position

    def serve_next(self):
        event = self.db.query(QueueEvent).filter(
            QueueEvent.service_time == None
        ).order_by(QueueEvent.join_time).first()

        if not event:
            return None

        event.service_time = datetime.utcnow()
        event.wait_time = int(
            (event.service_time - event.join_time).total_seconds() / 60
        )

        self.db.commit()
        return event.wait_time
