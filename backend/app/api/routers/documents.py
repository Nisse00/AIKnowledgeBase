from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.entities import Collection, Document, User
from app.schemas.documents import CollectionCreate, DocumentCreateResponse
from app.services.auth import get_current_user

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("/collections")
def create_collection(
    payload: CollectionCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> dict:
    collection = Collection(
        user_id=user.id,
        name=payload.name,
        description=payload.description,
    )
    db.add(collection)
    db.commit()
    db.refresh(collection)
    return {"id": collection.id, "name": collection.name}


@router.post("/upload", response_model=DocumentCreateResponse)
async def upload_document(
    collection_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> DocumentCreateResponse:
    # v1 scaffold: metadata-only persistence, storage/worker integration next.
    document = Document(
        user_id=user.id,
        collection_id=collection_id,
        filename=file.filename or "unknown",
        status="queued",
    )
    db.add(document)
    db.commit()
    db.refresh(document)
    return DocumentCreateResponse(
        id=document.id,
        filename=document.filename,
        status=document.status,
    )
