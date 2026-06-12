import ConflictBadge from "../blocks/ConflictBadge";

import SourceTag from "../blocks/SourceTag";


export default function MeetingDetailsView({
    meetingRow
}) {

    if (!meetingRow) {

        return (
            <p>
                Select a meeting
            </p>
        );
    }

    return (

        <div>

            <h3>
                {meetingRow.title}
            </h3>

            <p>
                Company :
                {" "}
                {meetingRow.company}
            </p>

            <p>
                Confidence :
                {" "}
                {meetingRow.confidence}
            </p>

            <SourceTag
                crmReference={
                    meetingRow.crm_reference
                }
                calendarReference={
                    meetingRow.calendar_reference
                }
            />

            {
                meetingRow.issues?.map(
                    (issueName) => (

                        <ConflictBadge
                            key={issueName}
                            issueName={issueName}
                        />
                    )
                )
            }

        </div>
    );
}