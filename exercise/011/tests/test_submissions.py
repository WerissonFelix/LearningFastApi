from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_create_submission():
    with open("tests/book.pdf", 'rb') as file:
        route = '/submissions/'
        data = {
            "student_name": 'Mara',
            "student_email": 'mara10@gmail.com',
            "description": "My academic report"
        }
        
        file = {'document': ("book.pdf", file, "application/pdf")}
        
        response = client.post(route, data=data, files=file)    
        
        assert response.status_code == 200
        assert response.json()["student"]["name"] == "Mara"
        assert response.json()['document']['filename'] == "book.pdf"
        assert response.json()['document']['content_type'] == "application/pdf"
        
def test_invalid_name():
    with open("tests/book.pdf", 'rb') as file:
        route = "/submissions/"
        data = {
            "student_name": 'M',
            "student_email": "mara@gmail.com",
            "description": "My academic report"
        }
        
        files = {"document": ("book.pdf", file, "application/pdf")}
        
        response = client.post(route, data=data, files=files)
        
        assert response.status_code == 422
        assert response.json()['detail'][0]["type"] == "string_too_short"
        assert "student" not in response.json()
        assert "document" not in response.json()
        
def test_invalid_email():
    with open("tests/book.pdf", "rb") as file:
        route = "/submissions/"
        data = {
            "student_name": 'Mara',
            "student_email": 'mara.com',
            "description": "My academic report"
        }
        
        files = {"document": ("book.pdf", file, "application/pdf")}
        
        response = client.post(route, data=data, files=files)
        
        assert response.status_code == 422  
        assert response.json()['detail'][0]["type"] == "value_error"
        assert "student" not in response.json()
        assert "document" not in response.json()
        