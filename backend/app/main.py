"""
Smart Queue Management API
Entry point for FastAPI backend
"""


from fastapi import FastAPI
from app.database import Base, engine
from app.routes import queue_router, analytics_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Queue Management API")

app.include_router(queue_router)
app.include_router(analytics_router)
