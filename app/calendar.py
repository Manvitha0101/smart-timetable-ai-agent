from fastapi import APIRouter
from googleapiclient.discovery import build
from datetime import datetime
from . import auth  # Import module, NOT credentials directly

router = APIRouter()


@router.get("/calendar/events")
def get_events():
    if not auth.credentials:
        return {"error": "User not authenticated"}

    service = build("calendar", "v3", credentials=auth.credentials)

    now = datetime.utcnow().isoformat() + "Z"

    events_result = service.events().list(
        calendarId="primary",
        timeMin=now,
        maxResults=10,
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    events = events_result.get("items", [])

    return {"events": events}


@router.get("/calendar/create")
def create_event(summary: str, start: str, end: str):
    if not auth.credentials:
        return {"error": "User not authenticated"}

    service = build("calendar", "v3", credentials=auth.credentials)

    event = {
        "summary": summary,
        "start": {
            "dateTime": start,
            "timeZone": "Asia/Kolkata",
        },
        "end": {
            "dateTime": end,
            "timeZone": "Asia/Kolkata",
        }
    }

    created_event = service.events().insert(
        calendarId="primary",
        body=event
    ).execute()

    return {
        "message": "Event created successfully",
        "event_id": created_event["id"]
    }