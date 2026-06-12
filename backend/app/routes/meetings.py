from fastapi import APIRouter

from app.services.ingest import (
    load_crm_records,
    load_calendar_records
)

from app.services.reconcile import build_meeting_views

router = APIRouter(
    prefix="/meetings",
    tags=["Meetings"]
)


@router.get("")
def get_meetings():

    crm_rows = load_crm_records()

    calendar_rows = load_calendar_records()

    meeting_rows = build_meeting_views(
        crm_rows,
        calendar_rows
    )

    return meeting_rows


@router.get("/{meeting_key}")
def get_meeting_details(meeting_key: str):

    crm_rows = load_crm_records()

    calendar_rows = load_calendar_records()

    meeting_rows = build_meeting_views(
        crm_rows,
        calendar_rows
    )

    for meeting_row in meeting_rows:

        if meeting_row["meeting_key"] == meeting_key:
            return meeting_row

    return {
        "message": "Meeting not found"
    }