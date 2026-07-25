from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from unittest.mock import patch
from app.main import app, get_session
from app.database import Base
from app.models import Intake
import pytest

def override_get_session():
    with Session(engine) as session:
        yield session

app.dependency_overrides[get_session] = override_get_session


SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})



@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)

MOCK_RESULT = {
    "symptoms": ["headache", "fever"],
    "urgency": "high",
    "suggested_specialty": "general practice",
    "red_flags": ["high fever"],
    "summary": "Patient reports headache and high fever."
}

client = TestClient(app)

def test_start_app():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_intake():
    with patch("app.main.analyze_intake", return_value=MOCK_RESULT):
        response = client.post("/intake", json={"raw_text": "I have a headache"})
        assert response.status_code == 200

def test_get_intake():
    with patch("app.main.analyze_intake", return_value=MOCK_RESULT):
        # cria o intake
        create = client.post("/intake", json={"raw_text": "I have a headache"})
        intake_id = create.json()["id"]
        # busca pelo id
        response = client.get(f"/intake/{intake_id}")
        assert response.status_code == 200

def test_get_intake_not_found():
    response = client.get("/intake/999")
    assert response.status_code == 404

def test_list_intakes():
    with patch("app.main.analyze_intake", return_value=MOCK_RESULT):
        client.post("/intake", json={"raw_text": "I have a headache"})
        client.post("/intake", json={"raw_text": "I have a fever"})
        response = client.get("/intakes")
        assert response.status_code == 200
        assert response.json()["total"] == 2
    
