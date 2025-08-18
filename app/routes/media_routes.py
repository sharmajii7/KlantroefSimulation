import os, redis, json
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, Form, File, UploadFile, Request, HTTPException
from sqlmodel import Session, select, func
from app.database import engine
from app.models import MediaAsset, MediaViewLog
from app.schemas import MediaCreateRequest, MediaResponse, MediaAnalyticsResponse
from app.auth_utils import get_current_user
from app.config import UPLOAD_DIR, REDIS_URL
from app.limiter import limiter

router = APIRouter(prefix="/media", tags=["Media"])

redis_client = redis.Redis.from_url(REDIS_URL, decode_responses=True)

@router.post("", response_model=MediaResponse, status_code=201)
def create_media(body: MediaCreateRequest, current_user=Depends(get_current_user)):
    media = MediaAsset(title=body.title, type=body.type, file_url=body.file_url)
    with Session(engine) as session:
        session.add(media)
        session.commit()
        session.refresh(media)
        return MediaResponse(**media.model_dump())

@router.post("/upload", response_model=MediaResponse, status_code=201)
async def upload_media(
    request: Request,
    file: UploadFile = File(...),
    title: str = Form(...),
    type: str = Form(...),
    current_user=Depends(get_current_user),
):
    safe_name = f"{int(datetime.now(timezone.utc).timestamp())}_{file.filename}"
    dest_path = os.path.join(UPLOAD_DIR, safe_name)

    with open(dest_path, "wb") as out:
        out.write(await file.read())

    file_url = request.url_for("static_file", path=safe_name)
    media = MediaAsset(title=title, type=type.lower(), file_url=str(file_url))

    with Session(engine) as session:
        session.add(media)
        session.commit()
        session.refresh(media)
        return MediaResponse(**media.model_dump())

@router.post("/{media_id}/view")
@limiter.limit("5/minute")   # ⏳ limit: 5 logs/min per IP
def log_media_view(media_id: int, request: Request, current_user=Depends(get_current_user)):
    """Log a media view with IP + timestamp."""
    with Session(engine) as session:
        media = session.get(MediaAsset, media_id)
        if not media:
            raise HTTPException(status_code=404, detail="Media not found")

        log = MediaViewLog(media_id=media_id, viewed_by_ip=request.client.host)
        session.add(log)
        session.commit()
        return {"message": "View logged"}

@router.get("/{media_id}/analytics", response_model=MediaAnalyticsResponse)
def get_media_analytics(media_id: int, current_user=Depends(get_current_user)):
    """Aggregate analytics: total views, unique IPs, views per day with Redis cache."""

    cache_key = f"media:{media_id}:analytics"
    cached = redis_client.get(cache_key)
    if cached:
        return MediaAnalyticsResponse(**json.loads(cached))

    with Session(engine) as session:
        media = session.get(MediaAsset, media_id)
        if not media:
            raise HTTPException(status_code=404, detail="Media not found")

        total_views = session.exec(
            select(func.count(MediaViewLog.id)).where(MediaViewLog.media_id == media_id)
        ).one()

        unique_ips = session.exec(
            select(func.count(func.distinct(MediaViewLog.viewed_by_ip))).where(MediaViewLog.media_id == media_id)
        ).one()

        rows = session.exec(
            select(
                func.date(MediaViewLog.timestamp),
                func.count(MediaViewLog.id)
            ).where(MediaViewLog.media_id == media_id)
             .group_by(func.date(MediaViewLog.timestamp))
        ).all()

        views_per_day = {str(date): count for date, count in rows}

        result = MediaAnalyticsResponse(
            total_views=total_views,
            unique_ips=unique_ips,
            views_per_day=views_per_day
        )

        # Cache for 60 seconds
        redis_client.setex(cache_key, 60, result.model_dump_json())
        return result

