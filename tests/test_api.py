from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_prediction():
    response = client.post("/predict", json={"text": "AI is growing fast"})
    assert response.status_code == 200