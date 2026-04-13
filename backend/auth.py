from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str):
    password = password.strip()[:50]   # 🔥 SAFE LIMIT (not 72 anymore)
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str):
    plain = plain.strip()[:50]
    return pwd_context.verify(plain, hashed)