from fastapi import HTTPException, FastAPI
from pydantic import BaseModel
import psycopg
from psycopg.rows import dict_row
from datetime import datetime

app = FastAPI()

@app.get("/")
def home():
    return {"message": "first line of fastapi"}

    

@app.get("/events")
def get_events():
    with psycopg.connect("dbname=seatly", row_factory=dict_row) as conn:
        events = conn.execute("SELECT event_id AS id, event_name AS name FROM events").fetchall()
    return events

@app.get("/events/{event_id}")
def get_event(event_id: int):
    with psycopg.connect("dbname=seatly", row_factory=dict_row) as conn:
        event = conn.execute("SELECT * FROM events WHERE event_id = %s;", (event_id, )).fetchone()

    if (event): return event
    raise HTTPException(status_code=404, detail=f"event with id: {event_id}, Not Found")


class EventCreate(BaseModel):
    event_name: str
    organizer_id: int
    max_allowed: int
    allowed_gender: str = "any"
    registration_starts: datetime
    registration_closes: datetime
    event_starts: datetime | None = None
    event_closes: datetime | None = None

@app.post("/events", status_code=201)
def add_event(event: EventCreate):
    with psycopg.connect("dbname=seatly", row_factory=dict_row) as conn:
        cursor = conn.execute("""
        INSERT INTO events (event_name, organizer_id, max_allowed, allowed_gender, registration_starts, registration_closes, event_starts, event_closes)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING event_id AS id, event_name AS name;""", (event.event_name, event.organizer_id, event.max_allowed, event.allowed_gender, event.registration_starts, event.registration_closes, event.event_starts, event.event_closes))

        new_event = cursor.fetchone()

    return new_event