import json
from pathlib import Path


DATA_FOLDER = Path("data")


def load_crm_records():

    crm_file = DATA_FOLDER / "crm_events.json"

    with open(crm_file, encoding="utf-8") as source:

        return json.load(source)


def load_calendar_records():

    calendar_file = DATA_FOLDER / "calendar_events.json"

    with open(calendar_file, encoding="utf-8") as source:

        return json.load(source)