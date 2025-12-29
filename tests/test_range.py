from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_range_ok_1_to_3():
    r = client.get("/romannumeral?min=1&max=3")
    assert r.status_code == 200
    assert r.json() == {
        "conversions": [
            {"input": "1", "output": "I"},
            {"input": "2", "output": "II"},
            {"input": "3", "output": "III"},
        ]
    }

def test_range_ok_includes_upper_bound():
    r = client.get("/romannumeral?min=3998&max=3999")
    assert r.status_code == 200
    assert r.json()["conversions"][-1] == {"input": "3999", "output": "MMMCMXCIX"}

def test_range_missing_max():
    r = client.get("/romannumeral?min=1")
    assert r.status_code == 400

def test_range_min_ge_max():
    r = client.get("/romannumeral?min=3&max=3")
    assert r.status_code == 400

def test_range_out_of_bounds_low():
    r = client.get("/romannumeral?min=0&max=3")
    assert r.status_code == 400

def test_range_out_of_bounds_high():
    r = client.get("/romannumeral?min=1&max=4000")
    assert r.status_code == 400

def test_mixed_mode_rejected():
    r = client.get("/romannumeral?query=5&min=1&max=3")
    assert r.status_code == 400