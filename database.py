import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()




#         DATABASE_URL=postgresql://postgres:Paavan%40278@localhost:5432/openai 

# SECRET_KEY=6hQ9!zV4@pL7#mR2$wT8&xF1^bS3*eN5+yU0!kG7#jR4@mH2%vD8
# ALGORITHM=HS256
# ACCESS_TOKEN_EXPIRE_MINUTES=1440

# SMTP_HOST=smtp.gmail.com
# SMTP_PORT=587
# SMTP_USER=Paavanahuja278@gmail.com
# SMTP_PASS=zfbh xzna pcsm lgpe
# EMAIL_FROM=Paavanahuja278@gmail.com
# OTP_EXPIRE_MINUTES=5

# #GROQ API KEY
# GROQ_API_KEY= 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
# #GROQ model
# GROQ_MODEL=openai/gpt-oss-20b


