import hmac, hashlib
from app.config import LINK_SIGNING_SECRET

def sign_link(media_id: int, exp_ts: int) -> str:
    msg = f"{media_id}:{exp_ts}".encode()
    return hmac.new(LINK_SIGNING_SECRET, msg, hashlib.sha256).hexdigest()
