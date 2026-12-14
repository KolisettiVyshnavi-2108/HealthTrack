
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db


# Create an isolated in-memory SQLite database for testing
test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


@pytest.fixture
def client():
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_symptom(client):
    payload = {
        "patient_id": "PATIENT001",
        "symptom_description": "Headache",
        "severity": 6
    }

    response = client.post("/symptoms", json=payload)

    assert response.status_code == 201
    assert response.json()["patient_id"] == "PATIENT001"
    assert response.json()["symptom_description"] == "Headache"
    assert response.json()["severity"] == 6
    assert response.json()["id"] is not None


def test_reject_empty_description(client):
    payload = {
        "patient_id": "PATIENT001",
        "symptom_description": "",
        "severity": 5
    }

    response = client.post("/symptoms", json=payload)

    assert response.status_code == 422


@pytest.mark.parametrize("severity", [0, 11])
def test_reject_invalid_severity(client, severity):
    payload = {
        "patient_id": "PATIENT001",
        "symptom_description": "Stomach pain",
        "severity": severity
    }

    response = client.post("/symptoms", json=payload)

    assert response.status_code == 422


def test_get_patient_symptoms(client):
    payload = {
        "patient_id": "PATIENT001",
        "symptom_description": "Fever",
        "severity": 4
    }

    client.post("/symptoms", json=payload)

    response = client.get("/symptoms/PATIENT001")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["symptom_description"] == "Fever"


def test_patient_data_separation(client):
    client.post(
        "/symptoms",
        json={
            "patient_id": "PATIENT001",
            "symptom_description": "Headache",
            "severity": 6
        }
    )

    client.post(
        "/symptoms",
        json={
            "patient_id": "PATIENT002",
            "symptom_description": "Cough",
            "severity": 3
        }
    )

    response = client.get("/symptoms/PATIENT001")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["patient_id"] == "PATIENT001"
    assert response.json()[0]["symptom_description"] == "Headache"


def test_empty_patient_history(client):
    response = client.get("/symptoms/UNKNOWN001")

    assert response.status_code == 200
    assert response.json() == []
