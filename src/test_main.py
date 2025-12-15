from pytest_mock import MockerFixture
from src.db.db import SimpleDB
from src.db.record import Record as DBRecord
from src.models.record import Record
from fastapi import HTTPException
import src.main
import pytest

class TestMain:

    def test_create_record(self, mocker: MockerFixture):
        mock_insert = mocker.patch("src.main.db.insert")
        mock_insert.side_effect = lambda record: record
        record = Record(
            student_id=1,
            course_id=101,
            score=95.0
        )

        response = src.main.create_record(record)
        assert mock_insert.called
        assert response.student_id == 1
        assert response.course_id == 101
        assert response.score == 95.0

    def test_get_records(self, mocker: MockerFixture):
        mock_query = mocker.patch("src.main.db.query")
        mock_query.return_value = [
            DBRecord(student_id=1, course_id=101, score=95.0),
            DBRecord(student_id=2, course_id=102, score=85.0)
        ]

        response = src.main.get_records()
        assert mock_query.called
        assert len(response) == 2
        assert response[0].student_id == 1
        assert response[1].student_id == 2

    def test_update_record(self, mocker: MockerFixture):
        mock_update = mocker.patch("src.main.db.update")
        mock_update.return_value = DBRecord(student_id=1, course_id=101, score=90.0)

        record = Record(
            student_id=1,
            course_id=101,
            score=90.0
        )

        response = src.main.update_record(0, record)
        assert mock_update.called
        assert response["message"] == "Record updated"

    def test_update_record_not_found(self, mocker: MockerFixture):
        mock_update = mocker.patch("src.main.db.update")
        mock_update.return_value = None

        record = Record(
            student_id=1,
            course_id=101,
            score=90.0
        )

        with pytest.raises(src.main.HTTPException) as exc_info:
            src.main.update_record(999, record)
        assert exc_info.value.status_code == 404
        assert exc_info.value.detail == "Record not found"
    
    def test_delete_record(self, mocker: MockerFixture):
        mock_delete = mocker.patch("src.main.db.delete")
        mock_delete.return_value = True

        response = src.main.delete_record(0)
        assert mock_delete.called
        assert response["message"] == "Record deleted"

    def test_delete_record_not_found(self, mocker: MockerFixture):
        mock_delete = mocker.patch("src.main.db.delete")
        mock_delete.return_value = False

        with pytest.raises(src.main.HTTPException) as exc_info:
            src.main.delete_record(999)
        assert exc_info.value.status_code == 404
        assert exc_info.value.detail == "Record not found"

    
    def test_get_student_stats(self, mocker: MockerFixture):
        mock_query = mocker.patch("src.main.db.query")
        mock_query.return_value = [
            DBRecord(record_id=1, student_id=1, course_id=101, score=90.0),
            DBRecord(record_id=2, student_id=1, course_id=101, score=80.0),
            DBRecord(record_id=3, student_id=1, course_id=102, score=70.0)
        ]

        response = src.main.get_student_stats(1)
        assert mock_query.called
        assert len(response) == 2
        response_dict = {stat['course_id']: stat for stat in response}
        assert response_dict[101]['mean'] == 85.0
        assert response_dict[101]['min'] == 80.0
        assert response_dict[101]['max'] == 90.0
        assert response_dict[102]['mean'] == 70.0
        assert response_dict[102]['min'] == 70.0
        assert response_dict[102]['max'] == 70.0
    def test_get_student_stats_no_records(self, mocker: MockerFixture):
        mock_query = mocker.patch("src.main.db.query")
        mock_query.return_value = []

        with pytest.raises(HTTPException) as exc_info:
            src.main.get_student_stats(999)
        assert exc_info.value.status_code == 404
        assert exc_info.value.detail == "No records found for the student"
        


