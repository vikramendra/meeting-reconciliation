def remove_duplicate_calendar_records(calendar_rows):

    seen_keys = set()

    clean_rows = []

    for calendar_item in calendar_rows:

        unique_key = (
            calendar_item.get("title"),
            calendar_item.get("start_time")
        )

        if unique_key in seen_keys:
            continue

        seen_keys.add(unique_key)

        clean_rows.append(calendar_item)

    return clean_rows