from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.database import create_db_and_tables
from app.config import UPLOAD_DIR
from app.routes import auth_routes, media_routes, stream_routes
from app.limiter import limiter
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse

app = FastAPI(title="Media Platform Backend", version="1.0.0")

app.include_router(auth_routes.router)
app.include_router(media_routes.router)
app.include_router(stream_routes.router)

app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

@app.get("/uploads/{path:path}", name="static_file")
def static_file(path: str):
    return {"ok": True}

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.state.limiter = limiter

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request, exc):
    return JSONResponse(
        status_code=429,
        content={"detail": "Too many requests, slow down!"}
    )

