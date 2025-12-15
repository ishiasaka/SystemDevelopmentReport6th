from fastapi import FastAPI, HTTPException
from src.db.db import SimpleDB
from src.models.record import Record
from src.db.record import Record as DBRecord
import pandas as pd

app = FastAPI()

db = SimpleDB()

@app.get("/records")
def get_records():
    return db.query()

@app.post("/records")
def create_record(record: Record):
    _record = DBRecord(
        student_id=record.student_id,
        course_id=record.course_id,
        score=record.score
    )
    db.insert(_record)
    return _record

@app.put("/records/{record_id}")
def update_record(record_id: int, record: Record):
    updated_record = db.update(record_id, student_id=record.student_id, course_id=record.course_id, score=record.score)
    if updated_record:
        return {"message": "Record updated"}
    raise HTTPException(status_code=404, detail="Record not found")

@app.delete("/records/{record_id}")
def delete_record(record_id: int):
    success = db.delete(record_id)
    if success:
        return {"message": "Record deleted"}
    raise HTTPException(status_code=404, detail="Record not found")

@app.get("/students/{student_id}/stats")
def get_student_stats(student_id: int):
    records = db.query(student_id=student_id)
    if not records:
        raise HTTPException(status_code=404, detail="No records found for the student")
    
    df = pd.DataFrame([record.to_dict() for record in records])
    print(df)
    df.groupby('course_id')['score'].mean()
    stats_df = df.groupby('course_id')['score'].agg(['mean', 'min', 'max']).to_dict("index")
    stats = [{"course_id": course_id, **metrics} for course_id, metrics in stats_df.items()]
    return stats
    

