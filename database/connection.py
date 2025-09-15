from sqlmodel import SQLModel, Session, create_engine
from models.events import Event

DATABASE_FILE  = "planner.db"
DATABASE_URL = f"sqlite:///{DATABASE_FILE }"

connect_args = {"check_same_thread": False}

engine = create_engine(
    DATABASE_URL,
    echo=True,
    connect_args= {"check_same_thread": False}
)

def conn():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session