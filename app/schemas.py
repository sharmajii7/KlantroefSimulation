from datetime import datetime
from pydantic import BaseModel, EmailStr, field_validator
from typing import Dict

class SignupRequest(BaseModel):
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def strong_password(cls, v: str):
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters long")
        return v

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class MediaCreateRequest(BaseModel):
    title: str
    type: str
    file_url: str

    @field_validator("type")
    @classmethod
    def validate_type(cls, v: str):
        if v.lower() not in {"video", "audio"}:
            raise ValueError("type must be 'video' or 'audio'")
        return v.lower()

class MediaResponse(BaseModel):
    id: int
    title: str
    type: str
    file_url: str
    created_at: datetime

class StreamURLResponse(BaseModel):
    url: str
    expires_at: datetime

class MediaAnalyticsResponse(BaseModel):
    total_views: int
    unique_ips: int
    views_per_day: Dict[str, int]
