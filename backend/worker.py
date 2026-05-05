import redis
import json
import time
import uuid

from db import SessionLocal
from models import WorkItem

redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)

STREAM = "signals_stream"

print("🚀 Worker started...")

last_id = "$"

while True:
    messages = redis_client.xread({STREAM: last_id}, block=5000, count=10)

    if messages:
        for stream, entries in messages:
            for entry_id, data in entries:

                signal = json.loads(data["data"])
                component_id = signal["component_id"]

                existing = redis_client.get(component_id)

                if existing:
                    print(f"🔁 Existing Work Item: {existing}")

                else:
                    db = SessionLocal()

                    item = WorkItem(
                        component_id=component_id,
                        severity=signal["severity"]
                    )

                    db.add(item)
                    db.commit()
                    db.refresh(item)

                    work_id = item.id
                    db.close()

                    redis_client.set(component_id, work_id, ex=10)

                    print(f"🆕 Created Work Item (DB): {work_id}")

                last_id = entry_id

    time.sleep(1)