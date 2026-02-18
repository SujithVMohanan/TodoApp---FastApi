from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy.orm import Session
from typing import Annotated

from auth import hash_password, verify_password, create_access_token, decode_token
from helpers import get_db
import models


router = APIRouter(prefix="/users", tags=["users"])

db_dependency = Annotated[Session, Depends(get_db)]
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/login-token")


# =========================
# RESPONSE MODELS
# =========================

class UserResponse(BaseModel):
    id: int
    name: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class UserRequest(BaseModel):
    name: str = Field(min_length=1)
    password: str = Field(min_length=4)
    is_active: bool = True


# =========================
# LOGIN (OAuth2 Compatible)
# =========================

@router.post("/login-token")
def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: db_dependency
):
    user = db.query(models.Users).filter(
        models.Users.name == form_data.username
    ).first()

    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    access_token = create_access_token({"sub": user.name})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# =========================
# GET CURRENT USER
# =========================

def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: db_dependency
):
    payload = decode_token(token)

    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    username = payload.get("sub")

    user = db.query(models.Users).filter(
        models.Users.name == username
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user


# =========================
# GET LOGGED-IN USER
# =========================

@router.get("/me", response_model=UserResponse)
def read_me(current_user: Annotated[models.Users, Depends(get_current_user)]):
    return current_user


# =========================
# LIST USERS (PROTECTED)
# =========================

@router.get(
    "/list-users",
    response_model=list[UserResponse],
    status_code=status.HTTP_200_OK
)
def get_users(
    db: db_dependency,
    current_user: Annotated[models.Users, Depends(get_current_user)]
):
    return db.query(models.Users).all()


# =========================
# CREATE USER
# =========================

@router.post(
    "/add-user",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(data: UserRequest, db: db_dependency):
    existing_user = db.query(models.Users).filter(
        models.Users.name == data.name
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists"
        )

    new_user = models.Users(
        name=data.name,
        password=hash_password(data.password),  # 🔥 Hash password
        is_active=data.is_active
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# =========================
# UPDATE USER
# =========================

@router.put(
    "/update-user/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
def update_user(
    user_id: int,
    data: UserRequest,
    db: db_dependency,
    current_user: Annotated[models.Users, Depends(get_current_user)]
):
    user = db.query(models.Users).filter(
        models.Users.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    user.name = data.name
    user.password = hash_password(data.password)
    user.is_active = data.is_active

    db.commit()
    db.refresh(user)

    return user


class LoginRequest(BaseModel):
    name:str
    password: str

@router.post("/login")
def login(data: LoginRequest, db: db_dependency):
    user = db.query(models.Users).filter(models.Users.name == data.name).first()

    if not user or not verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token({"sub": user.name})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
