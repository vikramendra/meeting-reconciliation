from pydantic import BaseModel


class MeetingView(BaseModel):

    meeting_key: str

    title: str

    company: str | None = None

    crm_reference: str | None = None

    calendar_reference: str | None = None

    confidence: int

    issues: list[str] = []