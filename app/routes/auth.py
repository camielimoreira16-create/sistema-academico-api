from fastapi import APIRouter, HTTPException
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from jose import jwt
from datetime import datetime, timedelta

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

# =========================
# AUTHORIZATION BUTTON
# =========================

security = HTTPBearer()

# =========================
# JWT CONFIG
# =========================

SECRET_KEY = "camila123"

ALGORITHM = "HS256"

# =========================
# SCHEMA LOGIN
# =========================

class LoginSchema(BaseModel):
    username: str
    password: str

# =========================
# LOGIN
# =========================

@router.post("/login")
def login(user: LoginSchema):

    # usuario prueba
    if user.username != "admin" or user.password != "123456":

        raise HTTPException(
            status_code=401,
            detail="Credenciales incorrectas"
        )

    expire = datetime.utcnow() + timedelta(hours=2)

    token = jwt.encode(
        {
            "sub": user.username,
            "exp": expire
        },
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }