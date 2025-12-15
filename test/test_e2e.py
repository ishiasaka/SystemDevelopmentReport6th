from fastapi.testclient import TestClient
from src.main import app

class TestE2E:
    client = TestClient(app)

    def test_create_3_records(self):
        records = [
            {"student_id": 1, "course_id": 101, "score": 95.0},
            {"student_id": 1, "course_id": 102, "score": 85.0},
            {"student_id": 2, "course_id": 101, "score": 75.0}
        ]
        for record in records:
            response = self.client.post("/records", json=record)
            assert response.status_code == 200
            data = response.json()
            assert data["student_id"] == record["student_id"]
            assert data["course_id"] == record["course_id"]
            assert data["score"] == record["score"]
    
    def test_get_student_1_stats(self):
        response = self.client.get("/students/1/stats")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2  # Two courses for student 1
        course_ids = {stat["course_id"] for stat in data}
        assert course_ids == {101, 102}
        for stat in data:
            if stat["course_id"] == 101:
                assert stat["mean"] == 95.0
                assert stat["min"] == 95.0
                assert stat["max"] == 95.0
            elif stat["course_id"] == 102:
                assert stat["mean"] == 85.0
                assert stat["min"] == 85.0
                assert stat["max"] == 85.0
    
    def test_get_student_2_stats(self):
        response = self.client.get("/students/2/stats")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1  # One course for student 2
        stat = data[0]
        assert stat["course_id"] == 101
        assert stat["mean"] == 75.0
        assert stat["min"] == 75.0
        assert stat["max"] == 75.0

    def test_get_nonexistent_student_stats(self):
        response = self.client.get("/students/999/stats")
        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "No records found for the student"

    def test_update_record(self):
        # Create a record
        record = {"student_id": 3, "course_id": 103, "score": 65.0}
        response = self.client.post("/records", json=record)
        assert response.status_code == 200
        data = response.json()
        record_id = data["record_id"]

        # Update the record
        updated_record = {"student_id": 3, "course_id": 103, "score": 75.0}
        response = self.client.put(f"/records/{record_id}", json=updated_record)
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "Record updated"

        # Verify the update
        response = self.client.get("/students/3/stats")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        stat = data[0]
        assert stat["course_id"] == 103
        assert stat["mean"] == 75.0
        assert stat["min"] == 75.0
        assert stat["max"] == 75.0

    def test_delete_record(self):
        # Create a record
        record = {"student_id": 4, "course_id": 104, "score": 55.0}
        response = self.client.post("/records", json=record)
        assert response.status_code == 200
        data = response.json()
        record_id = data["record_id"]

        # Delete the record
        response = self.client.delete(f"/records/{record_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "Record deleted"

        # Verify deletion
        response = self.client.get("/students/4/stats")
        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "No records found for the student"

    def test_update_nonexistent_record(self):
        updated_record = {"student_id": 5, "course_id": 105, "score": 85.0}
        response = self.client.put("/records/9999", json=updated_record)
        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "Record not found"

    def test_delete_nonexistent_record(self):
        response = self.client.delete("/records/9999")
        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "Record not found"
