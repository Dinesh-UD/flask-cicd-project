import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_status(client):
    response = client.get('/')
    assert response.status_code == 200

def test_home_message(client):
    response = client.get('/')
    data = response.get_json()
    assert data['message'] == 'Hello! My Flask CI/CD app is working!'

def test_home_version(client):
    response = client.get('/')
    data = response.get_json()
    assert data['version'] == '1.0'

def test_health(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json()['status'] == 'healthy'
