import pytest
from fastapi.testclient import TestClient
from app.main import app, fake_db

client = TestClient(app)

# SENIOR QA MOVE: State management. 
# This fixture clears our fake database before each test runs.
@pytest.fixture(autouse=True)
def reset_db():
    fake_db.clear()
    yield

# --- HEALTH CHECK ---

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "API is working!"}

# --- HAPPY PATHS (Main business flows) ---

def test_register_user_success():
    payload = {"username": "johndoe", "email": "john@example.com", "age": 25}
    response = client.post("/register", json=payload)
    assert response.status_code == 201
    assert response.json()["username"] == "johndoe"

def test_get_existing_user():
    # Setup: Inject a user directly into the database state
    fake_db["janedoe"] = {"username": "janedoe", "email": "jane@example.com", "age": 30}
    
    response = client.get("/users/janedoe")
    assert response.status_code == 200
    assert response.json()["email"] == "jane@example.com"

def test_get_users_pagination():
    # Setup: Populate database with 5 users
    for i in range(5):
        fake_db[f"user{i}"] = {"username": f"user{i}", "email": f"user{i}@test.com", "age": 20 + i}
    
    # Test limits and skipping
    response = client.get("/users?limit=2&skip=1")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["username"] == "user1"  # Skips user0, so user1 is first

# --- EDGE CASES & NEGATIVE SCENARIOS ---

def test_register_duplicate_user_conflict():
    payload = {"username": "johndoe", "email": "john@example.com", "age": 25}
    
    # First request succeeds
    client.post("/register", json=payload)
    
    # Second request with the same username should trigger our 409 exception
    response = client.post("/register", json=payload)
    assert response.status_code == 409
    assert response.json()["detail"] == "Username already exists"

def test_get_nonexistent_user():
    # Trying to fetch a user that is not in the DB
    response = client.get("/users/ghostuser")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

# --- BOUNDARY VALUE ANALYSIS (Data Validation) ---

def test_register_user_underage():
    # Age 17 is exactly one unit below the accepted boundary of 18
    payload = {"username": "youngkid", "email": "kid@example.com", "age": 17}
    response = client.post("/register", json=payload)
    assert response.status_code == 422
    assert "age" in response.text

def test_register_user_username_too_short():
    # Username minimum length is 3 characters
    payload = {"username": "ab", "email": "ab@example.com", "age": 20}
    response = client.post("/register", json=payload)
    assert response.status_code == 422