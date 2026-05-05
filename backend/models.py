from sqlalchemy import Column, String, DateTime
from datetime import datetime
import uuid
from db import Base

class WorkItem(Base):
    __tablename__ = "work_items"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    component_id = Column(String)
    severity = Column(String)
    status = Column(String, default="OPEN")
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime, nullable=True)