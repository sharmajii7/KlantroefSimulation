from datetime import datetime, timedelta, timezone
import hmac
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlmodel import Session
from app.database import engine
from app.models import MediaAsset, MediaViewLog
from app.schemas import StreamURLResponse
from app.auth_utils import get_current_user
from app.link_utils import sign_link
from app.config import SECURE_LINK_TTL_MINUTES

router = APIRouter(tags=["Streaming"])

@router.get("/media/{media_id}/stream-url", response_model=StreamURLResponse)
def get_stream_url(media_id: int, request: Request, current_user=Depends(get_current_user)):
    with Session(engine) as session:
        media = session.get(MediaAsset, media_id)
        if not media:
            raise HTTPException(status_code=404, detail="Media not found")

    expires_at = datetime.now(timezone.utc) + timedelta(minutes=SECURE_LINK_TTL_MINUTES)
    exp_ts = int(expires_at.timestamp())
    sig = sign_link(media_id, exp_ts)
    url = str(request.url_for("stream")) + f"?m={media_id}&exp={exp_ts}&sig={sig}"
    return StreamURLResponse(url=url, expires_at=expires_at)

@router.get("/stream")
def stream(request: Request, m: int, exp: int, sig: str):
    if sig != sign_link(m, exp):
        raise HTTPException(status_code=403, detail="Invalid signature")
    if int(datetime.now(timezone.utc).timestamp()) > exp:
        raise HTTPException(status_code=410, detail="Link expired")

    with Session(engine) as session:
        media = session.get(MediaAsset, m)
        if not media:
            raise HTTPException(status_code=404, detail="Media not found")

        session.add(MediaViewLog(media_id=m, viewed_by_ip=request.client.host))
        session.commit()

        return RedirectResponse(url=media.file_url, status_code=307)
