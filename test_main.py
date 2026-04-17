from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_bookmark():
    response = client.post("/bookmarks", json={"title": "Test", "url": "test.com", "tags": "dev"})
    assert response.status_code == 200
    assert response.json()["title"] == "Test"

def test_list_bookmarks():
    response = client.post("/bookmarks", json={"title": "Test", "url": "test.com", "tags": "dev"})
    response = client.get("/bookmarks")
    assert response.status_code == 200
    assert isinstance(response.json(),list)
    
def test_filter_tag():
    response = client.post("/bookmarks", json={"title": "Test", "url": "test.com", "tags": "devUNICORN"})
    response = client.get("/bookmarks?tag=devUNICORN")
    assert response.status_code == 200
    assert all("devUNICORN" in b["tags"] for b in response.json())
    
def test_delete_bookmark():
    response = client.delete("/bookmarks/999")
    assert response.status_code == 404
    
def test_delete_bookmark_success():
    create_response = client.post("/bookmarks", json={"title": "Test", "url": "test.com", "tags": "dev"})
    new_id = create_response.json()["id"]
    response = client.delete(f"/bookmarks/{new_id}")
    assert response.status_code == 200
    
    
    