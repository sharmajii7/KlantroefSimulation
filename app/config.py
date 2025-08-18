import os

JWT_SECRET = os.getenv("JWT_SECRET", "dev_jwt_secret_change_me")
JWT_ALG = os.getenv("JWT_ALG", "HS256")
LINK_SIGNING_SECRET = os.getenv("LINK_SIGNING_SECRET", "dev_link_secret_change_me").encode()
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
SECURE_LINK_TTL_MINUTES = int(os.getenv("SECURE_LINK_TTL_MINUTES", "10"))
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploads")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///app.db")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

os.makedirs(UPLOAD_DIR, exist_ok=True)
