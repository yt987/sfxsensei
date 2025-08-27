from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json().get('ok') is True

def test_search_basic():
    r = client.post('/search', json={'query': 'sharp pain', 'k': 3})
    assert r.status_code == 200
    data = r.json()
    assert 'items' in data
    assert isinstance(data['items'], list)
