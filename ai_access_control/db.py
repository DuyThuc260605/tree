from sqlmodel import create_engine, SQLModel, Session

SQLITE_URL = "sqlite:///ai_access_control.db"
engine = create_engine(SQLITE_URL, echo=False)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    return Session(engine)
