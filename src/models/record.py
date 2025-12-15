from pydantic import BaseModel, AfterValidator
from typing import Annotated

class Record(BaseModel):
    student_id: int
    course_id: int
    score: Annotated[float, AfterValidator(lambda v: v if 0 <= v <= 100 else ValueError("Score must be between 0 and 100"))]