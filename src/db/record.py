from typing import Annotated, Any, Optional

class Record:

    record_id: int

    student_id: int

    course_id: int

    score: float

    def __init__(self, student_id: int, course_id: int, score: float, record_id: Optional[int] = None) -> None:
        self.student_id = student_id
        self.course_id = course_id
        self.score = score
        

    def to_dict(self) -> dict[str, Any]:
        return {
            "record_id": self.record_id if hasattr(self, "record_id") else None,
            "student_id": self.student_id,
            "course_id": self.course_id,
            "score": self.score
        }
    
    def __str__(self) -> str:
        return f"Record(record_id={self.record_id}, student_id={self.student_id}, course_id={self.course_id}, score={self.score})"