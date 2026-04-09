from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#DATABASE_URL = "postgresql://memorytune_user:memorytune_pass@localhost:5433/memorytune"
DATABASE_URL = "sqlite:///./memorytune.db"

#engine = create_engine(
#    DATABASE_URL,
#    echo=True
#)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()