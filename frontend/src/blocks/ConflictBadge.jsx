export default function ConflictBadge({
    issueName
}) {

    return (

        <span
            style={{
                marginRight: "8px"
            }}
        >
            ⚠ {issueName}
        </span>
    );
}