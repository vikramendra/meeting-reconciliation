const API_ROOT = "http://localhost:8000";


export async function fetchMeetings() {

    const responseBox = await fetch(
        `${API_ROOT}/meetings`
    );

    const meetingRows =
        await responseBox.json();

    return meetingRows;
}


export async function fetchMeetingDetails(
    meetingKey
) {

    const responseBox = await fetch(
        `${API_ROOT}/meetings/${meetingKey}`
    );

    const meetingRow =
        await responseBox.json();

    return meetingRow;
}