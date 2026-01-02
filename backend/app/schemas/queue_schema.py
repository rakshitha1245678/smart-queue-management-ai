from pydantic import BaseModel

class QueueJoinRequest(BaseModel):
    pass

class QueueStatusResponse(BaseModel):
    position: int
    predicted_wait_time: int
