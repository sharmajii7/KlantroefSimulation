from datetime import datetime, timezone
from typing import Optional
from sqlmodel import SQLModel, Field
from pydantic import EmailStr

class AdminUser(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: EmailStr = Field(unique=True, index=True)
    hashed_password: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class MediaAsset(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    type: str  # "video" | "audio"
    file_url: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class MediaViewLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    media_id: int = Field(index=True, foreign_key="mediaasset.id")
    viewed_by_ip: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), index=True)
