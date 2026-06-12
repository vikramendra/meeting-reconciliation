import { useEffect, useState } from "react";

import { fetchMeetings } from "../api/meetingApi";

import MeetingTable from "../blocks/MeetingTable";


export default function MeetingsView() {

    const [meetingRows, setMeetingRows] = useState([]);

    const [loadingFlag, setLoadingFlag] = useState(true);

    useEffect(() => {

        loadMeetingRows();

    }, []);


    async function loadMeetingRows() {

        try {

            const responseRows = await fetchMeetings();

            setMeetingRows(responseRows);

        } catch (error) {

            console.error(error);

        } finally {

            setLoadingFlag(false);
        }
    }


    if (loadingFlag) {

        return <p>Loading meetings...</p>;
    }


    return (

        <div>

            <MeetingTable
                meetingRows={meetingRows}
            />

        </div>
    );
}