#  Incident Management System (IMS)

##  Overview

This project is a backend-focused **Incident Management System** designed to handle large volumes of system signals efficiently.

Instead of creating one incident per signal, the system intelligently **groups similar signals (debouncing)** and generates a single work item — reducing noise and improving clarity.

This mimics real-world systems used in production environments.

---

##  Architecture

```
Client / UI
   ↓
FastAPI (app_main.py)
   ↓
Redis Stream (Queue)
   ↓
Worker (ims_app/workers/worker.py)
   ↓
SQLite Database (ims.db)
```

---

##  Key Features

###  1. Signal Ingestion API

* Built using FastAPI (`app_main.py`)
* Accepts structured signals via `/signals`

---

###  2. Asynchronous Processing

* Signals are pushed to Redis
* Worker consumes them independently

 Ensures non-blocking, scalable design

---

###  3. Debouncing Logic (Core Feature)

* Signals from same `component_id`
* Within 10 seconds
* Grouped into a single work item

```python
redis_client.set(component_id, work_id, ex=10)
```

Prevents duplicate incidents
 Reduces alert fatigue

---

###  4. Work Item Creation

Each grouped signal generates:

* Unique ID
* Status (`OPEN`)
* Timestamp

Stored in SQLite (`ims.db`)

---

###  5. Database (SQLite)

* Lightweight and easy setup
* Stores all work items
* Acts as source of truth

---

###  6. RCA Enforcement (Concept)

Incidents cannot be closed without Root Cause Analysis:

```python
if not rca:
    raise Exception("Cannot close without RCA")
```

---

###  7. MTTR Calculation

Measures incident resolution time:

```python
mttr = end_time - start_time
```

---

##  API Usage

###  POST `/signals`

Example request:

```json
{
  "component_id": "CACHE_CLUSTER_01",
  "timestamp": "2026-04-20T10:00:00",
  "error": "timeout",
  "severity": "P1"
}
```

---

##  Setup Instructions

###  Install Dependencies

```bash
pip install -r requirements.txt
```

If missing:

```bash
pip install fastapi uvicorn redis sqlalchemy
```

---

###  Start Redis

```bash
redis-server
```

---

###  Run API

```bash
python -m uvicorn app_main:app --reload
```

---

###  Run Worker

```bash
python -m ims_app.workers.worker
```

---

##  Testing the System

1. Open Swagger UI

```
http://127.0.0.1:8000/docs
```

2. Send multiple `/signals` quickly

3. Check worker logs

### Expected Output

```
🆕 Created Work Item: abc123
🔁 Existing Work Item: abc123
🔁 Existing Work Item: abc123
```

After 10 seconds:

```
🆕 Created Work Item: xyz456
```

---

##  Project Structure

```
IMS-SYSTEM/
└── backend/
    ├── app_main.py           # FastAPI entry point (USED)
    ├── ims.db               # SQLite database
    ├── db.py                # DB config (root)
    ├── models.py            # DB models (root)
    ├── dashboard.html       # UI (optional)
    ├── index.html           # UI (optional)
    ├── ims_app/             # Modular structure (advanced)
    │   ├── api/
    │   ├── core/
    │   │   └── redis_client.py
    │   ├── db/
    │   ├── models/
    │   ├── schemas/
    │   ├── services/
    │   └── workers/
    │       └── worker.py
```

---

##  Design Decisions

### Why Redis?

* Fast in-memory store
* Supports streams for async processing
* Ideal for queue-based systems

---

### Why Worker Architecture?

* Separates API from processing
* Handles high throughput
* Scales independently

---

### Why Debouncing?

* Prevents duplicate alerts
* Groups related failures
* Matches real production systems

---

##  Future Improvements

* Add full incident lifecycle API (OPEN → CLOSED)
* Build frontend dashboard (React)
* Add authentication
* Add retry & failure handling
* Add monitoring endpoints

---

##  Conclusion

This project demonstrates:

* Event-driven architecture
* Asynchronous processing
* Real-world incident handling patterns

It reflects how modern backend systems are designed for scalability and reliability.

---

