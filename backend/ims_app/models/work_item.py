from sqlalchemy import Column, String, DateTime
from ims_app.db.database import Base
import datetime
import uuid

print("WORK_ITEM FILE LOADED")   # debug line

class WorkItem(Base):
    __tablename__ = "work_items"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    component_id = Column(String)
    status = Column(String, default="OPEN")
    start_time = Column(DateTime, default=datetime.datetime.utcnow)
    end_time = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)