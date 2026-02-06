from datetime import datetime
from app.storage.memory_store import documents_store


class DocumentService:

    def __init__(self):
        self.store = documents_store

    def save_document(self, file_name: str, file_type: str):

        document_id = len(self.store) + 1

        document_data = {
            "id": document_id,
            "filename": file_name,
            "file_type": file_type,
            "uploaded_at": datetime.utcnow()
        }

        self.store[document_id] = document_data

        return document_data