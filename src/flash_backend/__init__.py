from sqlmodel import SQLModel, create_engine
import os


def run():
    database_url: str = (
        f"sqlite:///{os.environ.get('SNAP_COMMON', '.') + '/backend.db'}"
    )
    connect_args = {"check_same_thread": False}
    engine = create_engine(database_url, echo=False, connect_args=connect_args)
    SQLModel.metadata.create_all(engine)
