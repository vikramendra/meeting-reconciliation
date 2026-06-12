def find_issues(crm_item, calendar_item):

    issue_tags = []

    crm_location = crm_item.get("location")

    calendar_location = calendar_item.get("location")

    if crm_location and calendar_location:

        if crm_location.lower() != calendar_location.lower():

            issue_tags.append("location_mismatch")

    crm_status = crm_item.get("status")

    calendar_status = calendar_item.get("status")

    if crm_status and calendar_status:

        if crm_status.lower() != calendar_status.lower():

            issue_tags.append("status_mismatch")

    return issue_tags