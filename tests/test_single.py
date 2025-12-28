from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_ok_1():
    r = client.get("/romannumeral?query=1")
    assert r.status_code == 200
    assert r.json() == {"input":"1", "output":"I"}

def test_ok_52():
    r = client.get("/romannumeral?query=52")
    assert r.status_code == 200
    assert r.json() == {"input": "52", "output": "LII"}

def test_missing_query():
    r = client.get("/romannumeral")
    assert r.status_code == 400

def test_not_integer():
    r = client.get("/romannumeral?query=xs")
    assert r.status_code == 400

def test_out_of_range():
    r = client.get("/romannumeral?query=500")
    assert r.status_code == 400