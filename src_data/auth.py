import jwt
from jwt import PyJWTError
from fastapi import status, HTTPException, Depends
from fastapi.security import APIKeyHeader

SECRET_KEY = "arlando"
ALGORITHM = "HS256"
api_key_header = APIKeyHeader(name="Authorization", auto_error=False)

def decode_jwt_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user = payload.get("user")
        if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found in token")
        return {"user": user}
    except PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")

def get_current_user(token: str = Depends(api_key_header)):
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing Authorization header")
    if token.startswith("Bearer "):
        token = token[7:]
    return decode_jwt_token(token)
