from src.db.record import Record

class SimpleDB:

    data: list[Record]
    index = 0

    def __init__(self):
        self.data = []

    def insert(self, record: Record):
        record.record_id = self.index
        self.data.append(record)
        self.index += 1
        return record

    def query(self, **kwargs):
        results = self.data
        for key, value in kwargs.items():
            results = [record for record in results if getattr(record, key) == value]
        return results
    
    def update(self, record_id, **kwargs):
        for record in self.data:
            if record.record_id == record_id:
                for key, value in kwargs.items():
                    setattr(record, key, value)
                return record
        return None
    
    def delete(self, record_id):
        for i, record in enumerate(self.data):
            if record.record_id == record_id:
                self.data.pop(i)
                return True
        return False
    