import json
import time
from ims_app.core.redis_client import client as redis_client
STREAM = "signals_stream"

def start_worker():
    print("🚀 Worker started and waiting for signals...")

    last_id = "$"

    while True:
        try:
            messages = redis_client.xread(
                {STREAM: last_id},
                block=5000,
                count=10
            )

            if messages:
                for stream, entries in messages:
                    for entry_id, data in entries:
                        signal = json.loads(data["data"])
                        print("✅ Received Signal:", signal)
                        last_id = entry_id

        except Exception as e:
            print("❌ Error:", e)

        time.sleep(1)


if __name__ == "__main__":
    start_worker()