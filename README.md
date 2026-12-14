# HealthTrack – Patient Symptom Tracker

A full-stack patient symptom tracking application built with **Python, FastAPI, SQLAlchemy, SQLite, HTML, CSS, JavaScript, and Chart.js**.

HealthTrack allows users to record patient symptoms, assign severity levels, retrieve patient-specific symptom histories, and visualize symptom severity trends.

## Features

- Record patient symptoms using a web form.
- Validate patient IDs and symptom descriptions.
- Restrict symptom severity to a scale of 1–10.
- Automatically generate record IDs and timestamps.
- Retrieve symptom history for individual patients.
- Display records in chronological order.
- Visualize symptom severity trends using a line chart.
- Provide success and error feedback.
- Handle API and network errors.
- Maintain separate patient histories.
- Automated backend tests using Pytest.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Database | SQLite |
| ORM | SQLAlchemy |
| Data validation | Pydantic |
| Frontend | HTML, CSS, JavaScript |
| Visualization | Chart.js |
| API documentation | Swagger UI |
| Testing | Pytest, FastAPI TestClient |

## Project Structure

```text
HealthTrack/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── routes.py
│   ├── main.py
│   └── init_db.py
│
├── frontend/
│   └── index.html
│
├── tests/
│   ├── __init__.py
│   └── test_api.py
│
├── requirements.txt
├── .gitignore
├── README.md
└── healthtrack.db
```

The SQLite database file is generated locally and excluded from Git tracking.

## Application Architecture

```text
         User
          |
          v
    Web Dashboard
   HTML / CSS / JS
          |
          v
      FastAPI
          |
     +----+----+
     |         |
     v         v
  Pydantic   API Routes
 Validation
                |
                v
             SQLAlchemy
                |
                v
             SQLite DB
                |
                v
          Patient Records
                |
                v
       History and Chart
```

## Database Design

### SymptomLog

| Field | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| patient_id | String | Patient identifier |
| symptom_description | String | Description of symptom |
| severity | Integer | Severity from 1 to 10 |
| timestamp | DateTime | Record creation timestamp |

The timestamp is generated automatically by the backend using UTC time.

## API Documentation

The application provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API availability |
| POST | `/symptoms` | Create a symptom record |
| GET | `/symptoms/{patient_id}` | Retrieve patient symptom history |

### 1. Health Check

**GET `/health`**

Example response:

```json
{
  "status": "healthy",
  "message": "HealthTrack API is running"
}
```

### 2. Create Symptom

**POST `/symptoms`**

Example request:

```json
{
  "patient_id": "TEST001",
  "symptom_description": "Headache",
  "severity": 6
}
```

Successful response: `201 Created`.

### 3. Retrieve Patient History

**GET `/symptoms/TEST001`**

Returns symptom records belonging to the specified patient, ordered by timestamp in ascending order.

### Validation Rules

- Patient ID must not be empty.
- Symptom description must not be empty or whitespace.
- Severity must be an integer between 1 and 10.
- Invalid request data returns HTTP `422 Unprocessable Entity`.

## Installation and Setup

### Prerequisites

- Python 3.10 or later.
- pip.
- Git.

### 1. Clone the repository

```bash
git clone <YOUR_PUBLIC_GITHUB_REPOSITORY_URL>
cd HealthTrack
```

Replace the placeholder with the actual public repository URL after publishing.

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Initialize the database

```bash
python -m app.init_db
```

### 6. Start the application

```bash
python -m uvicorn app.main:app --reload
```

## Access the Application

- Dashboard: http://127.0.0.1:8000/
- Swagger API Documentation: http://127.0.0.1:8000/docs
- Health Check: http://127.0.0.1:8000/health

## Running Tests

Run the automated backend tests:

```bash
python -m pytest -v
```

The tests cover:

- API health check.
- Successful symptom creation.
- Empty symptom description validation.
- Severity boundary validation.
- Patient history retrieval.
- Patient-specific data separation.
- Empty patient history.

**Current test result:** 8 passed.

## Technical Decisions

1. **FastAPI:** Used to build lightweight REST API endpoints and provide automatic Swagger documentation.
2. **SQLite:** Selected as a simple local relational database without requiring a separate database server.
3. **SQLAlchemy:** Used as the ORM to interact with database records.
4. **Pydantic:** Used for request validation and response serialization.
5. **Dependency injection:** Database sessions are provided to endpoints through FastAPI dependencies.
6. **Isolated testing:** Automated tests use an in-memory SQLite database so they do not modify the application's persistent database.
7. **Patient filtering:** Symptom history is retrieved using the patient identifier.
8. **Chart.js:** Used to visualize symptom severity across recorded entries.

## Limitations and Future Improvements

- Authentication and role-based access control are not implemented.
- The application uses a local SQLite database.
- Chart.js is loaded through a CDN and requires internet access for the chart library.
- Production deployment and persistent cloud storage are not configured.

Possible future improvements include authentication, database migration support, deployment, and more advanced patient analytics.

## AI Usage Disclosure

AI assistance was used during development to support implementation guidance, code explanations, debugging, testing, and project documentation.

The application was developed and tested through iterative implementation and manual verification of its features.

## Disclaimer

HealthTrack is an educational software project for symptom record management. It is not a diagnostic system and does not provide medical advice.

Use synthetic patient data for demonstrations. Do not enter real patient information into this assessment project.
