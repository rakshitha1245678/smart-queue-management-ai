from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.queue_event import QueueEvent

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/predict")
def predict_wait_time(db: Session = Depends(get_db)):
    queue_length = db.query(QueueEvent).count()
    predicted_time = queue_length * 2  # simple logic (2 min per user)
    return {"predicted_wait_time_minutes": predicted_time}
