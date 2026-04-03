from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["sha256_crypt"], deprecated="auto")

def hashPassword(password: str) -> str:
    if not password:
        return "Wrong Input!"
    return pwd_context.hash(password.strip())

def verifyPassword(plain_password: str, hashed_password: str) -> bool:
    if not plain_password:
        return False
    return pwd_context.verify(plain_password.strip(), hashed_password)
