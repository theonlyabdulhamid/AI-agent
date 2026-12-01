from fastapi import APIRouter
from app.schemas.document import QuestionRequest
from fastapi import UploadFile, File
from fastapi import HTTPException, status
import fitz
from app.services.document_processor import process_document

router = APIRouter()


@router.get("/")
def home():
    return {"message": "Welcome to AI Research Assistant!"}


@router.get("/health")
def health_check():
    return {"status": "healthy"}


@router.post("/ask")
def ask_question(request: QuestionRequest):
    return {"received_question": request.question}


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(
            detail="Only Pdf files are allowed", status_code=status.HTTP_400_BAD_REQUEST
        )
    content = await file.read()
    try:
        pdf = fitz.open(stream=content, filetype="pdf")

        extracted_text = ""
        for page_number, page in enumerate(pdf):
            extracted_text += f"Page {page_number+1}\n{page.get_text()}\n"
        if not extracted_text.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No extractable text found in this PDF",
            )
    except fitz.FileDataError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid or corrupted PDF"
        )
    process_document(extracted_text, file.filename)

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "extracted_text": extracted_text,
        "page_count": len(pdf),
    }
