import requests
from jose import jwt, JWTError
from typing import Optional
from app.config import SUPABASE_JWKS_URL

ALGORITHM = "ES256"


def get_jwks():
    response = requests.get(SUPABASE_JWKS_URL)
    response.raise_for_status()
    return response.json()


def verify_jwt(token: str) -> Optional[dict]:
    try:
        jwks = get_jwks()
        payload = jwt.decode(
            token,
            jwks,
            algorithms=[ALGORITHM],
            audience="authenticated"
        )
        return payload
    except JWTError:
        return None
