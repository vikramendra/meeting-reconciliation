from pydantic import BaseModel


class CRMRecord(BaseModel):

    crm_id: str

    subject: str

    client_name: str | None = None

    client_company: str | None = None

    relationship_owner: str

    meeting_date: str

    meeting_time: str | None = None

    location: str | None = None

    status: str