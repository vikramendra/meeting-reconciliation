from pydantic import BaseModel


class CalendarRecord(BaseModel):

    event_id: str

    title: str

    organizer: str

    start_time: str

    end_time: str

    location: str | None = None

    status: str