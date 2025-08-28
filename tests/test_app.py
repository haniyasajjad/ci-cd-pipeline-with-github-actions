from app import app
import pytest

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_login_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"Login" in response.data

def test_welcome_page(client):
    response = client.get('/welcome')
    assert response.status_code == 200
    assert b"Welcome" in response.data