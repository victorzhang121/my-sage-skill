from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from database import get_db, SageConversation, SageMessage, User
from auth import get_current_user
import httpx

router = APIRouter(prefix="/sage", tags=["Sage AI"])


class ConversationCreate(BaseModel):
    title: str = "新对话"


class ConversationResponse(BaseModel):
    id: int
    title: str
    updated_at: datetime

    class Config:
        from_attributes = True


class MessageCreate(BaseModel):
    conversation_id: int
    user_message: str


class MessageResponse(BaseModel):
    id: int
    role: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


API_KEY = ""
MODEL = "qwen-plus"


@router.get("/conversations", response_model=List[ConversationResponse])
def list_conversations(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(SageConversation).filter(
        SageConversation.user_id == current_user.id
    ).order_by(SageConversation.updated_at.desc()).all()


@router.post("/conversations", response_model=ConversationResponse)
def create_conversation(req: ConversationCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    conv = SageConversation(user_id=current_user.id, title=req.title)
    db.add(conv)
    db.commit()
    db.refresh(conv)
    return conv


@router.get("/conversations/{conv_id}/messages", response_model=List[MessageResponse])
def get_messages(conv_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    conv = db.query(SageConversation).filter(
        SageConversation.id == conv_id,
        SageConversation.user_id == current_user.id
    ).first()
    if not conv:
        raise HTTPException(status_code=404, detail="对话不存在")
    return db.query(SageMessage).filter(
        SageMessage.conversation_id == conv_id
    ).order_by(SageMessage.created_at.asc()).all()


@router.post("/chat", response_model=MessageResponse)
async def chat(req: MessageCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 确认对话归属
    conv = db.query(SageConversation).filter(
        SageConversation.id == req.conversation_id,
        SageConversation.user_id == current_user.id
    ).first()
    if not conv:
        raise HTTPException(status_code=404, detail="对话不存在")

    # 获取历史消息，构建上下文
    history = db.query(SageMessage).filter(
        SageMessage.conversation_id == req.conversation_id
    ).order_by(SageMessage.created_at.asc()).all()

    messages_payload = []
    for m in history:
        messages_payload.append({"role": m.role, "content": m.content})
    messages_payload.append({"role": "user", "content": req.user_message})

    # 调用千问 API
    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            resp = await client.post(
                "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions",
                headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
                json={"model": MODEL, "messages": messages_payload}
            )
            resp.raise_for_status()
            data = resp.json()
            ai_content = data["choices"][0]["message"]["content"]
        except httpx.HTTPStatusError as e:
            raise HTTPException(status_code=502, detail=f"AI 服务调用失败：{e.response.text}")
        except Exception as e:
            raise HTTPException(status_code=502, detail=f"AI 服务异常：{str(e)}")

    # 保存用户消息和 AI 回复
    user_msg = SageMessage(conversation_id=req.conversation_id, role="user", content=req.user_message)
    ai_msg = SageMessage(conversation_id=req.conversation_id, role="assistant", content=ai_content)
    db.add(user_msg)
    db.add(ai_msg)
    conv.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(ai_msg)
    return ai_msg


@router.delete("/conversations/{conv_id}")
def delete_conversation(conv_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    conv = db.query(SageConversation).filter(
        SageConversation.id == conv_id,
        SageConversation.user_id == current_user.id
    ).first()
    if not conv:
        raise HTTPException(status_code=404, detail="对话不存在")
    db.query(SageMessage).filter(SageMessage.conversation_id == conv_id).delete()
    db.delete(conv)
    db.commit()
    return {"message": "对话已删除"}
