from pydantic import BaseModel
from typing import List, Optional

class ChatRequest(BaseModel):
    message: str
    user_id: str

class ChatResponse(BaseModel):
    response: str
    suggestions: Optional[List[str]] = None
    action: Optional[dict] = None

class SyncResponse(BaseModel):
    status: str
    items_synced: int
