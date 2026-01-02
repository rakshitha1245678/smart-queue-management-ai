from sqlalchemy.orm import Session
from app.models.queue_event import QueueEvent

class WaitTimePredictor:
    def __init__(self, db: Session):
        self.db = db

    def predict(self):
        events = self.db.query(QueueEvent).filter(
            QueueEvent.wait_time != None
        ).all()

        if not events:
            return 0

        avg_wait = sum(e.wait_time for e in events) / len(events)

        active_queue = self.db.query(QueueEvent).filter(
            QueueEvent.service_time == None
        ).count()

        predicted_wait = int(avg_wait * active_queue)
        return predicted_wait
