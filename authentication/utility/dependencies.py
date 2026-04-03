from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
import os
from dotenv import load_dotenv

load_dotenv()

security = HTTPBearer()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")

def getCurrentUser(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        user_id = payload.get("id")
        username = payload.get("sub")

        if not user_id or not username:
            raise HTTPException(status_code=401, detail="Invalid token")

        return {
            "id": user_id,
            "username": username
        }

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    

    

