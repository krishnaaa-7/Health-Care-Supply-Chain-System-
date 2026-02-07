from sqlalchemy import create_engine
from config import DATABASE, BASE_DIR
import os

def get_engine():
    if DATABASE["type"] == "sqlite":
        db_path = os.path.join(BASE_DIR, DATABASE["name"])
        engine = create_engine(f"sqlite:///{db_path}")
        return engine
    else:
        raise ValueError("Unsupported database type")
