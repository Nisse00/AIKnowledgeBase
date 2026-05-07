from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.entities import User
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.auth import get_current_user
from app.services.retrieval import retrieve_context

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
def ask_question(
    payload: ChatRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> ChatResponse:
    _ = db, user
    contexts = retrieve_context(payload.collection_id, payload.question)
    # v1 scaffold: this is where prompt template + LLM call goes.
    answer = (
        "This is a placeholder answer. Wire your LLM call in this route "
        "using the retrieved contexts."
    )
    return ChatResponse(answer=answer, sources=contexts)
