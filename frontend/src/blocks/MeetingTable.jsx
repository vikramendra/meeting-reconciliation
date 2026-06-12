export default function MeetingTable({
    meetingRows
}) {

    return (

        <table border="1">

            <thead>

                <tr>
                    <th>Title</th>
                    <th>Company</th>
                    <th>Confidence</th>
                </tr>

            </thead>

            <tbody>

                {
                    meetingRows.map(
                        (meetingRow) => (

                            <tr
                                key={
                                    meetingRow.meeting_key
                                }
                            >

                                <td>
                                    {meetingRow.title}
                                </td>

                                <td>
                                    {meetingRow.company}
                                </td>

                                <td>
                                    {meetingRow.confidence}
                                </td>

                            </tr>
                        )
                    )
                }

            </tbody>

        </table>
    );
}