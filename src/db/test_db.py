from src.db.db import SimpleDB
from src.db.record import Record
class TestDB:
    @staticmethod
    def mock_record():
        return Record(
            student_id=1,
            course_id=101,
            score=95.0
        )

    def test_insert_and_query(self):
        db = SimpleDB()
        record = Record(
            student_id=1,
            course_id=101,
            score=95.0
        )
        db.insert(record)
        results = db.query(student_id=1)
        assert len(results) == 1
        assert results[0].student_id == 1
        assert results[0].course_id == 101
        assert results[0].score == 95.0

    def test_update(self):
        db = SimpleDB()
        record = Record(
            student_id=1,
            course_id=102,
            score=85.0
        )
        db.insert(record)
        updated_record = db.update(record.record_id, score=90.0)
        assert updated_record is not None
        assert updated_record.score == 90.0

    def test_delete(self):
        db = SimpleDB()
        record = Record(
            student_id=2,
            course_id=103,
            score=75.0
        )
        res = db.insert(record)
        success = db.delete(res.record_id)
        assert success is True
        results = db.query(student_id=2)
        print([r.to_dict() for r in results])
        assert len(results) == 0

    def test_query_no_results(self):
        db = SimpleDB()
        db.insert(self.mock_record())
        results = db.query(student_id=999)
        assert len(results) == 0

    def test_update_nonexistent_record(self):
        db = SimpleDB()
        updated_record = db.update(999, score=100.0)
        assert updated_record is None

    def test_delete_nonexistent_record(self):
        db = SimpleDB()
        success = db.delete(999)
        assert success is False

    def test_multiple_inserts_and_queries(self):
        db = SimpleDB()
        records = [
            Record(student_id=1, course_id=101, score=90.0),
            Record(student_id=1, course_id=102, score=80.0),
            Record(student_id=2, course_id=101, score=70.0)
        ]
        for record in records:
            db.insert(record)
        results_student_1 = db.query(student_id=1)
        assert len(results_student_1) == 2
        results_course_101 = db.query(course_id=101)
        assert len(results_course_101) == 2

    def test_insert_record_id_increment(self):
        db = SimpleDB()
        record1 = Record(student_id=1, course_id=101, score=90.0)
        record2 = Record(student_id=2, course_id=102, score=80.0)
        db.insert(record1)
        db.insert(record2)
        assert record1.record_id == 0
        assert record2.record_id == 1

    def test_to_dict_method(self):
        record = Record(
            student_id=3,
            course_id=104,
            score=88.0
        )
        record.record_id = 5
        record_dict = record.to_dict()
        assert record_dict == {
            "record_id": 5,
            "student_id": 3,
            "course_id": 104,
            "score": 88.0
        }

    