export default function SourceTag({
    crmReference,
    calendarReference
}) {

    return (

        <div>

            {
                crmReference && (
                    <p>
                        CRM :
                        {" "}
                        {crmReference}
                    </p>
                )
            }

            {
                calendarReference && (
                    <p>
                        Calendar :
                        {" "}
                        {calendarReference}
                    </p>
                )
            }

        </div>
    );
}