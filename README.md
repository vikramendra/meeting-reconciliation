# Meeting Reconciliation App

## Overview

This project ingests meeting information from two independent sources:

* CRM records
* Calendar records

The application reconciles records that appear to represent the same real-world meeting and exposes the results through a REST API and a simple React-based user interface.

The reconciled view also highlights data conflicts between the two sources so that users can understand where information differs.

---

## Project Structure

### Backend

```text
backend/

├── app/
│   ├── routes/
│   │   └── meetings.py
│   │
│   ├── services/
│   │   ├── ingest.py
│   │   ├── reconcile.py
│   │   ├── dedupe.py
│   │   └── conflict_check.py
│   │
│   ├── contracts/
│   │   ├── crm_record.py
│   │   ├── calendar_record.py
│   │   └── meeting_view.py
│   │
│   └── main.py
│
├── data/
│   ├── crm_events.json
│   └── calendar_events.json
│
└── requirements.txt
```

### Frontend

```text
frontend/

├── src/
│
│   ├── views/
│   │   ├── MeetingsView.jsx
│   │   └── MeetingDetailsView.jsx
│   │
│   ├── blocks/
│   │   ├── MeetingTable.jsx
│   │   ├── ConflictBadge.jsx
│   │   └── SourceTag.jsx
│   │
│   ├── api/
│   │   └── meetingApi.js
│   │
│   ├── App.jsx
│   └── main.jsx
```

---

## How To Run

### Backend

```bash
cd backend

pip install -r requirements.txt

uvicorn app.main:application --reload
```

Backend runs at:

```text
http://localhost:8000
```

### Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend runs at:

```text
http://localhost:5173
```

---

## Reconciliation Approach

The solution follows a simple reconciliation workflow:

1. Load CRM records.
2. Load Calendar records.
3. Remove duplicate calendar entries.
4. Compare records from both sources.
5. Generate a confidence score.
6. Build a reconciled meeting view.
7. Identify field-level conflicts.

The objective is not to force every record into a match, but to identify the most likely meeting pair based on available information.

---

## Matching Strategy

Matching is based on a combination of:

* Client company information
* Meeting subject/title similarity
* Relationship owner and organizer correspondence

Each matching signal contributes to a confidence score.

The highest scoring candidate above the threshold is selected as the reconciled match.

---

## Conflict Handling

When two matched records contain different values for the same field, the difference is preserved and exposed to the user.

Examples include:

* Location mismatch
* Status mismatch

The application does not automatically overwrite conflicting information.

---

## Data Quality Considerations

The provided datasets contain several real-world data quality issues:

* Missing values
* Incomplete records
* Potential duplicate records
* Inconsistent formatting
* Conflicting source data

The application attempts to continue processing records whenever possible instead of failing the entire reconciliation process.

---

## API Endpoints

### Retrieve all reconciled meetings

```http
GET /meetings
```

### Retrieve a single reconciled meeting

```http
GET /meetings/{meeting_key}
```

---


 ## Future Improvements

If additional time were available, I would consider the following enhancements:

### Reconciliation Improvements

* Fuzzy matching using similarity algorithms for meeting titles and client names.
* Configurable confidence thresholds.
* More advanced duplicate detection across both sources.
* Better handling of malformed dates and missing fields.

### API Improvements

* Pagination and filtering support.
* Search by company, client, or meeting status.
* API versioning strategy.
* Standardized error responses.

### Security

* Authentication and authorization using JWT or OAuth.
* Role-based access control for meeting visibility.
* Request validation hardening.
* Rate limiting to protect API endpoints.

### Frontend Improvements

* Sorting and filtering capabilities.
* Conflict-focused views.
* Meeting search functionality.
* Improved responsive design.

### Reliability and Observability

* Structured logging.
* Health check endpoints.
* Centralized error handling.
* Request tracing and monitoring.

### Deployment and Operations

* Docker containerization.
* CI/CD pipeline integration.
* Environment-specific configuration.
* Cloud deployment support.

### Data Management

* Persistent database storage instead of file-based JSON data.
* Audit history for reconciliation decisions.
* Historical tracking of source changes.

### Cross-Origin and Network Controls

* Restrict CORS to approved frontend domains.
* Configure security headers.
* HTTPS-only deployment.

### Testing

* Unit tests for reconciliation logic.
* Integration tests for API endpoints.
* End-to-end frontend testing.
* Automated regression testing.
