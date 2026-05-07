from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.entities import User
from app.services.auth import get_current_user

router = APIRouter(prefix="/search", tags=["search"])


@router.get("")
def semantic_search(
    collection_id: int = Query(...),
    query: str = Query(...),
    limit: int = Query(5, ge=1, le=20),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> dict:
    _ = db, user
    # v1 scaffold: response shape for frontend integration.
    return {
        "query": query,
        "collection_id": collection_id,
        "results": [
            {
                "document_id": 0,
                "chunk_id": 0,
                "score": 0.0,
                "text": "Semantic search placeholder. Connect pgvector query next.",
            }
        ][:limit],
    }
