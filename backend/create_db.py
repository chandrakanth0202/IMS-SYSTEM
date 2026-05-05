print("CREATE_DB FILE STARTED")

from ims_app.db.database import engine, Base

# import models so SQLAlchemy knows about tables
from ims_app.models.work_item import WorkItem
from ims_app.models.rca import RCA

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")