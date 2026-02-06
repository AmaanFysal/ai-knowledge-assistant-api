from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.document_service import DocumentService
from app.schemas.document import DocumentResponse

router = APIRouter(prefix="/documents", tags=["Documents"])

service = DocumentService()

ALLOWED_EXTENSIONS = {"pdf", "txt"}


@router.post("/upload", response_model=DocumentResponse)
async def upload_document(file: UploadFile = File(...)):

    file_extension = file.filename.split(".")[-1].lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    document = service.save_document(file.filename, file_extension)

    return document
