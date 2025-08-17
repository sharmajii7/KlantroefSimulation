from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import engine
from app.models import AdminUser
from app.schemas import SignupRequest, TokenResponse
from app.auth_utils import hash_password, verify_password, create_access_token
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup", response_model=TokenResponse, status_code=201)
def signup(body: SignupRequest):
    with Session(engine) as session:
        existing = session.exec(select(AdminUser).where(AdminUser.email == body.email)).first()
        if existing:
            raise HTTPException(status_code=409, detail="Email already registered")
        user = AdminUser(email=body.email, hashed_password=hash_password(body.password))
        session.add(user)
        session.commit()
        session.refresh(user)
        return TokenResponse(access_token=create_access_token(user.id))

@router.post("/login", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    with Session(engine) as session:
        user = session.exec(select(AdminUser).where(AdminUser.email == form_data.username)).first()
        if not user or not verify_password(form_data.password, user.hashed_password):
            raise HTTPException(status_code=401, detail="Incorrect email or password")
        return TokenResponse(access_token=create_access_token(user.id))
