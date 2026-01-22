from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.queue_event import QueueEvent

# FIFO queue operations using database-backed events

router = APIRouter(prefix="/queue", tags=["Queue"])

@router.post("/join")
def join_queue(db: Session = Depends(get_db)):
    position = db.query(QueueEvent).count() + 1
    event = QueueEvent(position=position)
    db.add(event)
    db.commit()
    return {
        "message": "Joined queue successfully",
        "position": position
    }

@router.post("/serve")
def serve_queue(db: Session = Depends(get_db)):
    event = db.query(QueueEvent).first()
    if not event:
        return {
            "message": "No customers in queue",
            "wait_time_minutes": 0
        }

    wait_time = event.position * 2
    db.delete(event)
    db.commit()
    return {"message": "Customer served", "wait_time_minutes": wait_time}

@router.get("/status")
def queue_status(db: Session = Depends(get_db)):
    return {"queue_length": db.query(QueueEvent).count()}
