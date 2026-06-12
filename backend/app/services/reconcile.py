from app.services.conflict_check import find_issues


MATCH_LIMIT = 70


def calculate_match_score(crm_item, calendar_item):

    score = 0

    company_name = crm_item.get("client_company", "")

    meeting_title = calendar_item.get("title", "")

    if company_name:

        if company_name.lower() in meeting_title.lower():

            score += 50

    owner_name = crm_item.get(
        "relationship_owner",
        ""
    ).split(" ")[0]

    organizer_name = calendar_item.get(
        "organizer",
        ""
    )

    if owner_name.lower() in organizer_name.lower():

        score += 20

    subject_name = crm_item.get(
        "subject",
        ""
    )

    if subject_name.lower() in meeting_title.lower():

        score += 30

    return score


def build_meeting_views(
    crm_rows,
    calendar_rows
):

    meeting_rows = []

    for crm_item in crm_rows:

        best_match = None

        best_score = 0

        for calendar_item in calendar_rows:

            current_score = calculate_match_score(
                crm_item,
                calendar_item
            )

            if current_score > best_score:

                best_score = current_score

                best_match = calendar_item

        if best_score >= MATCH_LIMIT:

            meeting_rows.append(
                {
                    "meeting_key": crm_item["crm_id"],
                    "title": crm_item["subject"],
                    "company": crm_item.get(
                        "client_company"
                    ),
                    "crm_reference": crm_item[
                        "crm_id"
                    ],
                    "calendar_reference": best_match[
                        "event_id"
                    ],
                    "confidence": best_score,
                    "issues": find_issues(
                        crm_item,
                        best_match
                    )
                }
            )

    return meeting_rows