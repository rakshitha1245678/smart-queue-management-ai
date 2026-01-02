from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.queue_event import QueueEvent

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/predict")
def predict_wait_time(db: Session = Depends(get_db)):
    """
    Predicts wait time based on current queue length.
    Simple rule: 2 minutes per customer.
    """
