from sqlalchemy import Column, String, DateTime
from ims_app.db.database import Base
import datetime
import uuid

print("RCA FILE LOADED")   # debug

class RCA(Base):
    __tablename__ = "rca"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    work_item_id = Column(String)
    root_cause = Column(String)
    fix = Column(String)
    prevention = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)