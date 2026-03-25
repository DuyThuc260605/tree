from fastapi.testclient import TestClient
from ai_access_control.main import app

client = TestClient(app)


def test_post_and_get_data():
    payload = {"role":"user","endpoint":"/items","method":"GET","frequency":1,"session_state":"active"}
    r = client.post("/api/data", json=payload)
    assert r.status_code == 200
    body = r.json()
    assert "id" in body

    r2 = client.get("/api/data")
    assert r2.status_code == 200
    items = r2.json()
    assert isinstance(items, list)


def test_predict_no_model():
    payload = {"role":"user","endpoint":"/items","method":"GET","frequency":1,"session_state":"active"}
    r = client.post("/api/predict", json=payload)
    assert r.status_code == 200
    body = r.json()
    assert "rule_decision" in body and "ai" in body


def test_train_bad_request_when_no_labels():
    r = client.post("/api/train")
    assert r.status_code == 400
    assert r.json().get("detail") == "No labeled data available for training"
